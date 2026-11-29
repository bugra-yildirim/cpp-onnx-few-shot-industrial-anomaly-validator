# OC-006 - Prepare offline upstream verifier fixtures

The user authorized D1/WP0.3. Its user-first prediction/small implementation is
pending in parallel. This task is fixture/test scaffolding only: do not implement
the critical verifier, provide its solution, or claim the package/learning done.
The controller already checked clean parent and upstream pin. Do not call Git
shell commands against the real checkout; only the exact granted test commands
may run. Read the known relevant files, not a whole-repository audit.

Only write `tests/foundation/test_verify_upstream.py`, standard-library unittest.
Production `scripts/verify_upstream.py` does not exist yet and must remain absent.
Temporary local Git fixture repositories are allowed within test execution only;
use Linux tempfile paths and local per-command identity/file-transport settings,
never network, global Git configuration or real-upstream modifications.

## Future production contract to exercise

The CLI is `python scripts/verify_upstream.py [--project-root PATH]`; default root
comes from the script location. It reads the committed parent gitlink, validates
registered submodule initialization/own repository identity, matches actual HEAD
and checks tracked/untracked dirt. Success prints expected/actual SHA and clean
status, exit 0; every invalid/command-error result is nonzero with a diagnostic.
It is read-only; no fetch, repin, repair or cleanup. No second hard-coded SHA.

Build realistic tiny parent/source/submodule fixtures with an actual committed
gitlink and .gitmodules registration, using only local Git. Exercise CLI via
the running Linux Python executable and absolute project script path. Isolate
fixture mutation in temporary directories, and clean only those directories.

Cases for this scaffolding task: clean registered pinned checkout; missing path;
uninitialized/empty submodule parent fallback; missing/mismatched registration;
wrong actual HEAD; tracked modification; untracked file; nonzero Git command;
missing Git executable. Test expected summary for success and actionable failure
diagnostics/return codes, so a nonexistent CLI cannot make negative tests falsely
pass. A later production task will add focused missing-Git/timeout mocks as needed
once its internal seam is known; do not invent arbitrary implementation internals.

Do not skip the whole suite to disguise absent production code, and do not add
a fake verifier to make it green. If production is absent, run fixture-only tests
proving local Gitlink/registration/setup identities and teardown are sound;
test classes/methods for future CLI behavior must still exist and remain honest
about their not-yet-passing state. Avoid redundant tests mirroring setup code.

## Allowed verification

The controller will do independent acceptance. You may run the whole suite to
demonstrate the expected missing-production failures and/or the fixture-only
class. Use these exact granted commands:

```text
wsl.exe -d Ubuntu --exec /home/halit/miniforge3/envs/promptad-repro/bin/python -B -m unittest discover -s /mnt/d/Github/PromptAD_Lite/tests/foundation -p test_verify_upstream.py -v
```

Name the fixture-only class `GitFixtureTests`, with no dependency on verifier
existence. It is separately runnable by the additional exact command in JSON.
Use Python 3.10-compatible code, explicit subprocess timeouts and useful failure
messages. No new dependency, audit fix, package/CMake/CI work, Git commit/push,
queue changes or learning scores. Report fixture checks and future CLI failures
separately in at most 350 words. End with `OC-006 COMPLETE` when scaffolding ends.
