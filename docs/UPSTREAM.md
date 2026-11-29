# Official PromptAD upstream

| Field | Value |
|---|---|
| Official repository | https://github.com/FuNz-0/PromptAD |
| Paper | PromptAD: Learning Prompts with only Normal Samples for Few-Shot Anomaly Detection, CVPR 2024 |
| Paper URL | https://arxiv.org/abs/2404.05231 |
| Local path | `third_party/PromptAD` |
| Pinned revision | `0f86ce0dc1ed59007d51348d8d566aed31360cf9` |
| Recorded pin date | 2026-08-15T00:11:48+03:00 |
| Recorded license | Unlicense / public-domain dedication; see actual upstream LICENSE |
| Role | Reference reproduction before project-owned extensions |

The gitlink, upstream HEAD and clean content were verified during recovery and
workspace setup. Live Linux revalidation is pending WSL startup. No upstream
source modification is part of this setup. Checkout-local Windows Git settings
are metadata configuration, not source changes.

Keep upstream read-only by convention. Use adapter/wrapper first, a minimal
documented compatibility patch if needed, and a separately decided fork only if
substantial changes are required. Do not move project logic into the submodule.

The original installer has a duplicated `pip3` token and unpinned upgrade commands.
It is dependency-intent evidence, not a reproducible recipe to execute blindly.
The future `scripts/verify_upstream.py` must check initialization, Git identity,
expected gitlink/actual SHA and tracked/untracked dirty state; it is not yet built.

Preserve original [upstream identity evidence](../reports/phase_00/upstream_identity.md)
and [third-party notices](../THIRD_PARTY_NOTICES.md). Review model-weight and dataset
terms separately before redistribution; repository license does not settle those.
