# Foundation checks

Uses Python 3.10+ standard-library unittest and local Git; no ML imports, network,
package installation or real-upstream mutation. Git fixture repositories live in
temporary Linux directories, outside the shared source checkout.

```bash
cd /mnt/d/Github/PromptAD_Lite
source /home/halit/miniforge3/etc/profile.d/conda.sh
conda activate promptad-repro
python -B -m unittest discover -s tests/foundation -p test_verify_upstream.py -v
python -B scripts/verify_upstream.py
```

The 18 verifier tests cover valid identity, paths with spaces, committed pins
versus staged index, registration/initialization, parent-repository fallback,
dirty state, command failures, read-only operation and environment redirection.
An additional 12-case black-box run is recorded in
`reports/phase_00/wp0_3_verifier_2026-11-30/`. Native Windows trials are deferred.
These tests do not complete the future pytest/Ruff/CMake/CI foundation or assess
user learning. No coordinator test/provider service is required to run them.
