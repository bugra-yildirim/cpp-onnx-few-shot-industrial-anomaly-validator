"""Independent black-box verifier acceptance. Run with the existing Linux Python."""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

SCRIPT = Path(sys.argv[1]).resolve()


def git(root, *args):
    command = ['git', '--no-optional-locks', '-c', 'user.name=Controller fixture',
               '-c', 'user.email=fixture@example.invalid', '-C', str(root), *args]
    r = subprocess.run(command, capture_output=True, text=True, timeout=20)
    if r.returncode:
        raise RuntimeError(f'Fixture Git failed: {args}: {r.stderr}')
    return r.stdout.strip()


def fixture(base):
    source, project = base / 'local_source', base / 'project'
    source.mkdir()
    project.mkdir()
    git(source, 'init', '-q')
    (source / 'sample.txt').write_text('one\n')
    git(source, 'add', 'sample.txt')
    git(source, 'commit', '-qm', 'first fixture revision')
    old = git(source, 'rev-parse', 'HEAD')
    (source / 'sample.txt').write_text('two\n')
    git(source, 'commit', '-qam', 'second fixture revision')
    expected = git(source, 'rev-parse', 'HEAD')
    git(project, 'init', '-q')
    git(project, '-c', 'protocol.file.allow=always', 'submodule', 'add', '-q', str(source), 'third_party/PromptAD')
    git(project, 'commit', '-qm', 'pin fixture dependency')
    return project, project / 'third_party/PromptAD', expected, old


def source_snapshot(root):
    return {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob('*') if p.is_file()}


def invoke(project, env=None):
    r = subprocess.run([sys.executable, '-B', str(SCRIPT), '--project-root', str(project)],
                       capture_output=True, text=True, timeout=35, env=env)
    return r.returncode, r.stdout, r.stderr


results = []
names = ['clean_pin', 'wrong_head', 'tracked_dirty', 'untracked_dirty', 'missing_path',
         'empty_parent_fallback', 'wrong_registration', 'missing_committed_registration',
         'not_a_project', 'missing_git', 'git_exit_128', 'git_timeout']
for name in names:
    with tempfile.TemporaryDirectory(prefix='promptad_controller_') as folder:
        base = Path(folder).resolve()
        assert base.parent == Path(tempfile.gettempdir()).resolve()
        project, upstream, expected, old = fixture(base)
        environment = None
        if name == 'wrong_head':
            git(upstream, 'checkout', '-q', '--detach', old)
        elif name == 'tracked_dirty':
            (upstream / 'sample.txt').write_text('changed\n')
        elif name == 'untracked_dirty':
            (upstream / 'unexpected.txt').write_text('untracked\n')
        elif name in ['missing_path', 'empty_parent_fallback']:
            upstream.rename(base / 'parked_upstream')
            if name == 'empty_parent_fallback':
                upstream.mkdir()
                assert git(upstream, 'rev-parse', '--show-toplevel') == str(project)
        elif name == 'wrong_registration':
            path = project / '.gitmodules'
            path.write_text(path.read_text().replace('path = third_party/PromptAD', 'path = third_party/Wrong'))
        elif name == 'missing_committed_registration':
            git(project, 'rm', '-q', '.gitmodules')
            git(project, 'commit', '-qm', 'remove registration from committed tree')
        elif name == 'not_a_project':
            project = base / 'empty'
            project.mkdir()
        elif name in ['missing_git', 'git_exit_128', 'git_timeout']:
            shim = base / 'command_bin'
            shim.mkdir()
            if name == 'git_exit_128':
                executable = shim / 'git'
                executable.write_text('#!/bin/sh\necho "controller forced Git failure" >&2\nexit 128\n')
                executable.chmod(0o755)
            elif name == 'git_timeout':
                executable = shim / 'git'
                executable.write_text(f'#!{sys.executable}\nimport time\ntime.sleep(25)\n')
                executable.chmod(0o755)
            environment = dict(os.environ, PATH=str(shim))
        before = source_snapshot(project)
        started = time.monotonic()
        code, stdout, stderr = invoke(project, environment)
        elapsed = time.monotonic() - started
        after = source_snapshot(project)
        output = stdout + stderr
        checks = {'return_code': code == 0 if name == 'clean_pin' else code != 0,
                  'diagnostic': bool(output.strip()), 'no_traceback': 'Traceback' not in output,
                  'no_file_mutation': before == after}
        if name == 'clean_pin':
            checks.update({'both_shas': output.count(expected) >= 2,
                           'clean_summary': 'clean' in output.lower()})
        if name == 'git_timeout':
            checks['bounded_timeout'] = elapsed < 15 and 'timeout' in output.lower().replace('timed out', 'timeout')
        results.append({'case': name, 'exit_code': code, 'elapsed_seconds': round(elapsed, 3), 'stdout': stdout, 'stderr': stderr,
                        'checks': checks, 'pass': all(checks.values())})
print(json.dumps({'subject': str(SCRIPT), 'cases': results,
                  'passed': sum(r['pass'] for r in results), 'total': len(results)}, indent=2))
sys.exit(0 if all(r['pass'] for r in results) else 1)
