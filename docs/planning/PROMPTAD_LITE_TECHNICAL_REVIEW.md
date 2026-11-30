# PromptAD-Lite technical review

2026-11-30. Input to the next planning discussion. Findings are from source inspection at project `2fcb032`, upstream `0f86ce0`, and existing evidence. No new model run or benchmark.

## Objective and current evidence

The [Master Plan](../reference/PAD-ENG-PLAN-v2.0.pdf) defines Lite as a project variant of the [CVPR 2024 few-shot PromptAD method](https://openaccess.thecvf.com/content/CVPR2024/html/Li_PromptAD_Learning_Prompts_with_only_Normal_Samples_for_Few-Shot_Anomaly_Detection_CVPR_2024_paper.html). A category is adapted offline with 1, 2 or 4 normal support images. Online inference should produce an image anomaly score and a spatial anomaly map. The technical contribution is a measured quality/resource trade-off and an independently checkable CPU deployment of the selected candidate.

The source pin, WSL environment startup and CUDA arithmetic are verified. Model fit, weight and dataset readiness, upstream model results, Lite gains and deployment parity are open. The [status record](../PROJECT_STATUS.md) distinguishes the completed verifier from these milestones.

## Findings that change experiment design

| Finding in the pinned implementation | Consequence for evaluation |
|---|---|
| The [classification](../../third_party/PromptAD/train_cls.py) and [segmentation](../../third_party/PromptAD/train_seg.py) trainers pass the test loader into each epoch's evaluation and save the best image or pixel AUROC respectively. Their prompt settings and losses also differ. | Report upstream-faithful reproduction with its checkpoint rule. For controlled Full/Lite comparisons, predeclare training duration or a separate development rule, train task-specific artifacts, freeze choices, then score the held-out evaluation once per locked configuration. Preserve both protocol identities. |
| The [dataset](../../third_party/PromptAD/datasets/dataset.py) returns OpenCV BGR pixels resized to 1024 square. Both trainers convert BGR to RGB on support data and pass the evaluation array directly to PIL. Model resize/crop defaults to 240, output/evaluation size to 400. | Check known red/blue pixels, non-square geometry, mask alignment and actual tensor values at each boundary. Keep upstream behavior traceable. Measure a consistent-RGB correction separately on development data before adopting it for controlled comparisons. |
| The [MVTec loader](../../third_party/PromptAD/datasets/mvtec.py) indexes an unsorted normal-file glob with stored positional indices. Both dataset loaders read shot lists from disk. | Capture the actual resolved support filenames and order for reproduction. Use a stable candidate list and save selected IDs in project experiments. Separate training and selector seeds. |
| The [model](../../third_party/PromptAD/PromptAD/model.py) caches two text vectors and two normal patch galleries. Segmentation fuses local text and gallery scores, resizes and smooths. The classification model returns a global text score and a visual map. [Metric code](../../third_party/PromptAD/utils/metrics.py) combines the map maximum and text score before AUROC. | Include task-specific text artifacts, score fusion, and map postprocessing in the deployment contract. Check raw scores as well as rankings. The implemented reciprocal fusion has no factor of two. Prompt count primarily changes offline work once the text vectors are cached. |
| The [visual transformer](../../third_party/PromptAD/PromptAD/CLIPAD/transformer.py) replaces attention modules on first forward and captures intermediate outputs via hooks on blocks 2 and 7 (zero-based). The model sets its precision to fp16 internally. | Verify first and repeated forwards. When preparing export, materialize the initialized encoder and compare all four reference outputs. Check a float32 CPU reference against the CUDA reference separately from exporter/runtime differences. For a smaller input grid, validate positional embeddings and gallery shapes. |

## Experiments worth carrying into planning

1. After Phase 0 gates and review, check assets and run one category, one support image, one prompt update and both inference paths on the 4 GB GPU. Record configuration, shapes, peak VRAM and stage time. Then run the full reference schedule on a pilot category. Keep the diagnostic and baseline results distinct. If memory is exhausted, locate the failing stage and first test smaller evaluation batches for equivalent per-image scores.
2. Freeze the Full comparison protocol. Use a texture and an object category for development, with a VisA pilot before broader confirmation. Measure image and pixel AUROC, pixel AUPR or region overlap for localization, paired per-category changes and worst-case behavior. Predeclare the primary metric, allowed loss and CPU budget before confirmation.
3. Compare seeded Random, K-center and K-medoids on the same normal candidate pool with fixed representation, k and training conditions. Define the first center explicitly, especially at k=1. Charge all candidate feature extraction to offline setup. Separate selecting whole support images from compressing patch vectors inside their galleries.
4. Test the Master Plan's first three changes independently against Full using identical support IDs. Lower actual encoder input size (check small defects), remove one gallery feature level (check localization), and keep representative patches per gallery (check search time and memory). Record batch-one end-to-end CPU latency, stage breakdown, peak RAM, shared encoder bytes and per-category bytes. Removing an output alone need not save transformer computation. Choose subsequent prompt/backbone experiments from the measured bottleneck.
5. Cross Full/Lite with Random/Smart and confirm the locked decision on VisA with the same selection and acceptance rules. Retain a negative result when benefits fall below the predeclared threshold. A method can be useful for memory even if CPU latency barely changes, provided memory is the declared objective.
6. Package only the visual encoder in ONNX. Keep input conversion, category/task artifacts, scoring and map processing explicit. Compare fixed inputs stage by stage across PyTorch, Python ORT and C++17 ORT CPU. Use asymmetric color fixtures and real reference outputs. Record CPU, thread count, warm-up, repetitions, p50/p95 and I/O boundary for the final Release benchmark. Native Windows trials follow Linux.

## Final subgoal agreed during replanning

After CPU validation, run the C++ application on a simulated embedded board. Use the same model artifacts and reference images to compare anomaly scores and maps within the established CPU tolerances. Choose the board and simulator during replanning. This trial checks portability and output correctness. Physical-board latency and power require hardware measurements.

## Decisions for the next discussion

- Select the primary deployment constraint and target CPU. Batch-one end-to-end p95 is a proposed default. Set numerical budgets after measuring Full and before final evaluation. The plan's example quality/resource numbers are provisional.
- Agree which categories or splits are exploratory and which stay held out. Choose the checkpoint rule and handling of the color discrepancy for the controlled baseline.
- Agree the hardware/time budget and minimum evidence for continuing to a larger run. Preserve mandatory MVTec/VisA coverage, learning and phase gates. Ask the user to trace one actual score and diagnose one deliberately broken color/layout fixture as learning evidence when that work begins.

The next activity is collaborative replanning. D2 remains the first unfinished engineering package under the existing plan.
