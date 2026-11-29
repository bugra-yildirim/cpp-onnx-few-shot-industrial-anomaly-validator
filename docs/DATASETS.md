# Dataset governance - initial record

Dataset download/preparation, local presence, counts, licenses/use terms and
checksums are **NOT VERIFIED** by recovery/workspace setup. No dataset is included.

| Dataset | Planned role | Official source |
|---|---|---|
| MVTec AD | Primary reproduction/development benchmark | https://www.mvtec.com/company/research/datasets/mvtec-ad |
| VisA | Mandatory cross-dataset validation | https://github.com/amazon-science/spot-diff |
| Aircraft data | Conditional external-domain demo after provenance/annotation audit | Not selected |

Before use, record dataset identity/version, source, license/use terms, preparation
script/version, category/sample counts, exclusions, split manifests and feasible
index checksums. Do not infer permission to redistribute from download access.

Keep actual datasets on Linux storage outside the source checkout. Resolve
`PROMPTAD_DATA_ROOT` (machine-specific) plus relative dataset paths in versioned
configs. Do not encode workstation absolute paths as experiment identity.

Support samples come only from the normal training pool. Selection APIs must not
receive test images, labels, masks or metrics. Sort/record explicit sample lists;
do not rely on implicit filesystem order. Pilot categories are chosen after audit.

Use small synthetic/deterministic fixtures in Git. Real-data golden outputs need
provenance, shape/dtype/contract, code/environment identity and checksums. Large
datasets/checkpoints/galleries remain outside normal Git history.
