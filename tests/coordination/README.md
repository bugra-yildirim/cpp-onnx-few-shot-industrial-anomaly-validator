# Host coordinator tests

These standard-library unittest cases cover project-local coordination only;
they do not implement the application's future pytest/Ruff/ML/C++ smoke suite.

```powershell
python -X utf8 -m unittest discover -s tests/coordination -v
```

Fake OpenCode and a virtual clock exercise duplicate submission/lost ACK,
restart/recovery, long waiting and RPC errors, stale completion, scope changes,
deadline/budget stops, manual acceptance, locks and atomic state failure. Fixtures
are confined to the repository's ignored tmp/coordinator_tests path and verified
before cleanup. No provider calls, WSL invocation or dependency install occurs.

The suite now has 30 tests, including truncated-continuation report retention,
old/private-text exclusion and textless terminal completion/error behavior.
OC-005 acceptance also used nine independent controller cases retained under
reports/agent_runs/OC-004/controller_probe.py; these are separate from this suite.

On this managed Windows Codex environment, TemporaryDirectory fixture ACLs were
unusable inside the sandbox; the successful run used sandbox escalation with
the same bounded fixture paths. This is separate from application permissions.
