# Reproduction environment records

Captured on 2026-11-30 after the Phase 0 tooling additions.

- `environment.repro.yml` expresses the Python/pip intent. Resolve the pip requirements path from this directory.
- `conda-explicit-linux-64.txt` records Conda package URLs, including builds and channels.
- `pip-resolved.txt` records all observed Python distributions, including CUDA 11.8 PyTorch wheels. Install the project wheel from the matching checkout when restoring.

The original installer requests setuptools 59.5.0. The live check finds that version, a pip-owned Conda-list entry, and no setuptools Conda metadata file. The historical 84.0.0 ownership discrepancy is absent in the current environment. No repair was needed. A staged restore needs the Conda packages followed by the pip overlay, then project installation and the documented checks. Fresh restoration was tested under a separate Linux cache prefix. Every pinned pip version matched, pip check passed, all 26 tests passed, and imports/CUDA plus the live audit passed. See the restoration evidence linked in R0.

Pip's observed freeze contains build-machine file URLs for pip/packaging and a local checkout URL for this project. The requirements file normalizes pip and packaging to their observed versions and leaves project installation to the matching checkout.

The Python package uses setuptools 75.8.2 only inside pip's isolated build environment. This leaves the repro environment's setuptools 59.5.0 in place. Existing packages were retained when adding pytest 8.3.5 and Ruff 0.11.13.

See [R0](../reports/phase_00/foundation_2026-11-30/R0.md) for actual checks and outstanding gates. The Phase 1 dataset/model protocol lock comes later.
