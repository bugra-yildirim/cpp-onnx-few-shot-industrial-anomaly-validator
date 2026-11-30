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

The gitlink, upstream HEAD and clean content were verified during recovery/setup
and live Linux validation on 2026-11-30. WP0.3's recurring verifier is implemented
and passes in WSL. No upstream source was modified. Checkout-local Windows Git
settings are metadata configuration, not source changes.

Keep upstream read-only by convention. Use adapter/wrapper first, a minimal
documented compatibility patch if needed, and a separately decided fork only if
substantial changes are required. Do not move project logic into the submodule.

The original installer has a duplicated `pip3` token and unpinned upgrade commands.
It is dependency-intent evidence, not a reproducible recipe to execute blindly.
Run the project-owned verifier from the existing Linux repro environment:

```bash
python -B scripts/verify_upstream.py
```

It reads the expected pin from committed HEAD, validates registered/initialized
submodule identity and rejects SHA mismatch, tracked/untracked dirt, missing
Git, failed commands and ten-second command timeout. Exit 0 includes expected/
actual SHA and clean status; failures exit nonzero with a diagnostic. It does not
repair/fetch/repin. Ignored artifacts and unrelated parent dirt are permitted.
`--project-root PATH` selects a different parent root for offline fixtures.

See [WP0.3 evidence](../reports/phase_00/wp0_3_verifier_2026-11-30/README.md):
18 Linux tests, 12 preauthored black-box cases and real pinned-upstream success.
This is local identity/state verification, not remote authentication/model smoke.

Preserve original [upstream identity evidence](../reports/phase_00/upstream_identity.md)
and [third-party notices](../THIRD_PARTY_NOTICES.md). Review model-weight and dataset
terms separately before redistribution; repository license does not settle those.
