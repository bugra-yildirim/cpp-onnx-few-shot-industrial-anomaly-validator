"""Controller-authored offline oracle, independent of worker test additions."""
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

module_path = Path(sys.argv[1]).resolve()
spec = importlib.util.spec_from_file_location('subject', module_path)
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)


class Workspace:
    def snapshot(self):
        return {'files': {}, 'head': 'a' * 40, 'branch': 'probe', 'upstream_head': 'b' * 40}


class Transcript:
    def __init__(self, messages, active=False):
        self.messages, self.active = messages, active

    def call(self, operation, **kwargs):
        if operation == 'session.active':
            return {'data': {'session': {}} if self.active else {}}
        if operation == 'session.get':
            return {'data': {'outcome': 'succeeded'}}
        raise AssertionError(operation)

    def export(self, session):
        return {'messages': self.messages}


def assistant(text, finish='stop', **extra):
    return {'type': 'assistant', 'finish': finish,
            'content': [{'type': 'text', 'text': text}], **extra}


prompt = {'type': 'user', 'id': 'current-prompt'}
idle = {'type': 'idle', 'outcome': 'succeeded'}
first = assistant('FIRST VISIBLE BLOCK', 'length')
first['content'].extend([
    {'type': 'reasoning', 'text': 'PRIVATE REASONING SENTINEL'},
    {'type': 'tool', 'name': 'read', 'state': {'status': 'completed', 'content': 'TOOL PAYLOAD SENTINEL'}},
])
cases = [
    ('continuation', [assistant('OLD TASK SENTINEL'), idle, prompt, first,
                      assistant('SECOND VISIBLE BLOCK PROBE COMPLETE'), idle],
     'REVIEW_READY', ['FIRST VISIBLE BLOCK', 'SECOND VISIBLE BLOCK PROBE COMPLETE'], False),
    ('length_only', [prompt, assistant('PROBE COMPLETE', 'length'), idle], 'FAILED', [], False),
    ('stop_then_length', [prompt, assistant('PROBE COMPLETE'), assistant('unfinished', 'length'), idle],
     'FAILED', [], False),
    ('unsuccessful_idle', [prompt, assistant('PROBE COMPLETE'), {'type': 'idle', 'outcome': 'error'}],
     'FAILED', [], False),
    ('active_worker', [prompt, assistant('PROBE COMPLETE'), idle], 'RUNNING', [], True),
    ('old_idle_only', [idle, prompt, assistant('PROBE COMPLETE')], 'RUNNING', [], False),
    ('missing_current_prompt', [assistant('PROBE COMPLETE'), idle], 'RUNNING', [], False),
    ('text_stop_then_empty_error', [prompt, assistant('PROBE COMPLETE'),
        {'type': 'assistant', 'finish': 'error', 'content': []}, idle], 'FAILED', [], False),
    ('length_then_empty_stop', [prompt, assistant('PROBE COMPLETE', 'length'),
        {'type': 'assistant', 'finish': 'stop', 'content': []}, idle],
     'REVIEW_READY', ['PROBE COMPLETE'], False),
]
results = []
for name, messages, expected, included, active in cases:
    with tempfile.TemporaryDirectory(prefix='oc004_', dir=Path('tmp').resolve()) as folder:
        root = Path(folder)
        assert root.resolve().parent == Path('tmp').resolve()
        workspace = Workspace()
        queue = subject.Coordinator(root, {}, Transcript(messages, active), workspace, now=lambda: 101)
        job = {'id': 'PROBE', 'session_id': 'session', 'message_id': 'current-prompt',
               'started_at': 100, 'status': 'RUNNING', 'events': [],
               'spec': {'write_paths': [], 'completion_marker': 'PROBE COMPLETE'},
               'before': workspace.snapshot()}
        queue.poll(job)
        path = root / 'reports/agent_runs/PROBE/worker_report.md'
        report = path.read_text(encoding='utf-8') if path.exists() else ''
        checks = {'status': job['status'] == expected,
                  'visible_text': all(s in report for s in included),
                  'no_private_or_old_text': not any(s in report for s in
                      ['OLD TASK SENTINEL', 'PRIVATE REASONING SENTINEL', 'TOOL PAYLOAD SENTINEL'])}
        if included:
            checks['order'] = all(report.index(a) < report.index(b) for a, b in zip(included, included[1:])) if checks['visible_text'] else False
        results.append({'case': name, 'expected': expected, 'actual': job['status'],
                        'checks': checks, 'pass': all(checks.values())})
print(json.dumps({'subject': str(module_path), 'cases': results,
                  'passed': sum(r['pass'] for r in results), 'total': len(results)}, indent=2))
sys.exit(0 if all(r['pass'] for r in results) else 1)
