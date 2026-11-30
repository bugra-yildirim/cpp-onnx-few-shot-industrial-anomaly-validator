# Foundation checks

Run from the shared checkout in Ubuntu with `promptad-repro` activated.

```bash
python -m pip install -r requirements/tooling.txt
python -m pip install --no-deps .
python -c "import promptad_lite; print(promptad_lite.__version__)"
python -m ruff check .
python -m pytest -q
python -B scripts/verify_upstream.py
python -B scripts/audit_environment.py
cmake --preset debug
cmake --build --preset debug
ctest --preset debug
cmake --preset release
cmake --build --preset release
ctest --preset release
```

Audit schema 2 retains platform, Python, CPU, torch/CUDA, NVIDIA, packages and Git sections. Package entries now carry status, required flag and version or error. A failed Git status has a null dirty flag. Overall error produces exit 1 while preserving the partial report. Missing optional modules and an absent NVIDIA diagnostic tool are explicit observations. Broken installed modules and required failures produce an error. Tests exercise these distinctions. Default output uses a timestamp. Explicit `--output PATH` refuses to overwrite an existing report.

Project lint covers the new package, upstream verifier, audit and foundation tests. Upstream code, historical evidence and the inactive host coordinator have their own scope. The first CI job uses only lightweight Python dependencies and synthetic Git fixtures. The live audit and pinned-upstream check run locally in the repro environment.

CMake presets put build products in the user's Linux cache. Debug and Release each run a small executable check. Full ONNX inference and sanitizers enter when runtime code is implemented.
