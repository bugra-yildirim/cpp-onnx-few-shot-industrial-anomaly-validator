# Coding and verification standard - initial foundation

Project source, comments, public docs and commits are English. Turkish learning
notes belong under `docs/learning/`. Keep modules small with explicit contracts.

## Python

- Public type hints and concise purpose/assumption docstrings.
- Document/validate tensor shape, dtype, layout and mutation at boundaries.
- Core algorithms are importable/testable; scripts orchestrate and notebooks explore.
- Use config/named constants rather than unexplained values. Centralize seeds
  when experiment implementation starts; seed alone is not reproducibility.
- No silent failure. Check subprocess exit status; command failure is not clean
  state. Handle expected absent optional packages explicitly; propagate real errors.
- Use Ruff and pytest when WP0.6 is implemented. No configured tools or successful
  checks are implied by this document's existence.

## C++

C++17, RAII, explicit ownership/lifetime and boundary validation. Avoid needless
tensor copies; justify reference/value/move decisions. Keep scoring/metrics
independent of ORT. Enable warnings for project targets. Introduce clang-tidy and
ASan/UBSan at appropriate implementation stages; TSan only for meaningful concurrency.
Use Debug/sanitizer builds for diagnosis and Release for performance measurement.

## Verification and evidence

T0 static, T1 unit, T2 contract, T3 integration, T4 golden/parity, T5 E2E smoke,
T6 regression, T7 benchmark. Apply layers by risk; benchmark is separate from
correctness. Meaningful logic needs happy/edge/invalid cases and relevant
determinism/leakage/numerical checks. Avoid arbitrary coverage thresholds.

Bug flow: reproduce -> failing case where feasible -> root cause -> fix -> green
regression -> error ledger. Do not change golden values only to make a test pass.
Keep test data tiny and deterministic; file-writing tests use temporary folders.
Do not add implementation-mirroring tests for mechanical documentation edits.

Every experiment records code/upstream/environment/resolved config, data protocol,
seed/support manifest, artifacts/checksums, metrics/deviations and run status.
Every phase keeps actual test evidence, learning results and report. Do not label
unrun checks PASS or empty CI status green.
