# PromptAD-Lite phase plan

Prepared 2026-11-30 for user review. Implementation resumes on the user's instruction, directly in Codex with WSL validation. Evren is inactive. Phase numbers and R0–R8 refer to the [Master Plan v2.0](../reference/PAD-ENG-PLAN-v2.0.pdf). The board trial is the additional final technical objective.

## Purpose and working rules

- Use 1, 2 or 4 healthy support images of a product to adapt PromptAD offline. For a new image, return a defect score and a map showing suspect regions.
- Establish a trustworthy Full reference, measure the effect of support selection, and find which simplifications save resources at an acceptable quality cost. Deliver a CPU application and check its portability on a simulated board.
- Use [current status](../PROJECT_STATUS.md) for completed work and the [technical review](PROMPTAD_LITE_TECHNICAL_REVIEW.md) for source findings. Source and notes share one checkout. Large assets, environments and builds live on Linux outside it.
- For each meaningful run, record code, environment, dataset/split, actual support IDs, seeds, settings and outputs. Close a phase with engineering checks, experimental evidence, user learning evidence, a report and updated decisions/risks. At critical steps the user predicts, implements or traces a small piece, diagnoses a fault and revisits it later. Record pending learning separately.

## Phase 0 — Finish the working environment (in progress)

- **Input.** Verified upstream pin, working WSL/CUDA smoke, existing repro environment and recorded audit failures.
- Compare upstream dependency needs with installed Conda/pip packages. Fix the audit's failed Git result, missing GPU utility and optional-package handling. Preserve earlier reports.
- Complete the Python test/lint setup and a C++17 Debug/Release build with CTest. Capture exact package versions and run minimal CI.
- **Check.** Reproduce each audit defect and verify its fix. Run the repaired audit in WSL, the Python and C++ checks, and observe actual CI results. Record outstanding learning and obtain closure review before Phase 1.
- **Output.** R0, a reproducible environment and tested Python/C++ foundations. D2 is the first unfinished package in the [delivery plan](PHASE_00_DELIVERY_PLAN.md).

## Phase 1A — Prepare data and obtain the first model output

- **Input.** Reviewed R0, official MVTec AD and VisA sources, upstream loader and required pretrained weights. Check local availability, provenance, terms and storage before acquisition.
- Arrange images and masks by dataset, category and split. Count files, check unreadable or duplicate images, missing or misaligned masks, and overlap across splits. Preserve raw inputs and log every exclusion or preparation fix.
- Reserve held-out evaluation data. List training-normal candidates and resolve the upstream support indices to actual filenames. Test RGB/BGR, resize, crop and mask alignment with a known-color example and a real overlay.
- **Train and check.** On MVTec, start with one category, one normal support and one prompt update. Trace the image score and pixel map, measure time and peak GPU memory, then run the reference schedule on pilot categories. Diagnose the failing stage if 4 GB VRAM limits the run.
- **Output.** Verified data inventory, split and support lists, weight identity, first repeatable scores/maps and an image-to-output trace.

## Phase 1B — Train and lock the Full reference

- **Input.** Audited data, verified weights, pilot evidence and recorded official settings.
- Use 1/2/4 healthy images to adapt the prompts for each category and build normal patch galleries. Preserve the separate image and pixel tasks. Run a VisA pilot and broaden MVTec coverage as the measured budget allows.
- Report the official scripts' test-AUROC checkpoint selection and color behavior in the reproduction results. For the controlled comparison, fix the training duration or an independent development rule in advance. Evaluate a consistent-color correction on development data and record the decision.
- **Check.** Verify metric calculations on small known examples. Compare results by category, inspect maps and repeat a recorded run. Keep all development and official pilot samples used for decisions outside confirmatory evaluation.
- **Output.** R1 with Full results, deviations, locked environment, settings, selection rule, reference outputs and support IDs. Start the development environment only after this lock.

## Phase 1.1 — Select healthy examples

- **Input.** Locked Full reference and the normal training pool for each category.
- Compare seeded random selection, K-center (cover different appearances) and K-medoids (pick representative real images). Record feature representation, first-center rule, IDs, selection seed and training seed.
- Adapt Full with each selected 1/2/4-image set. Keep the training protocol and candidate pool fixed, then repeat across seeds.
- **Check.** Verify repeatability and training-only access. Compare paired differences, averages, spread and worst case. Measure the cost of scanning the full pool separately from selecting the images.
- **Output.** R2, reproducible support lists and the smart selection method to compare against Random.

## Phase 2 — Develop Lite

- **Input.** Full model, fixed support lists, reference metrics and measured resource use.
- Test three changes individually: lower encoder input resolution, use fewer intermediate feature levels, and store fewer representative patches in the gallery. Rebuild the affected artifacts and retrain prompts when their features change.
- **Check.** On the same development examples, compare image scores, small-defect localization, latency, memory and package size. Check that each candidate can expose the outputs needed for ONNX. Consider fewer prompts or a smaller encoder if the observed bottleneck justifies the work. Distillation is a later option if quality recovery is needed.
- **Output.** R3, one row per change with costs and benefits, and a Lite candidate. Record failed trade-offs explicitly.

## Phase 2.1 — Test the final scientific comparison

- **Input.** Full, a Lite candidate, Random and Smart support lists, reserved MVTec and VisA evaluation cases.
- Before viewing final results, freeze configurations, selection rules, primary metric, allowed quality loss and resource objective. Batch-one CPU latency is proposed; choose the target CPU and budget from reference measurements. If a pass/fail threshold is required, calibrate it using separate development data.
- **Test.** Run Full/Random, Full/Smart, Lite/Random and Lite/Smart at 1/2/4 shots. Share support IDs between Full and Lite for each selection method. Compare image/pixel AUROC and pixel precision-recall or region overlap. Report paired category/seed results, uncertainty and worst cases on both datasets.
- **Output.** R4, the four-system results, and an evidence-based deployment decision. If Lite misses its criteria, report the shortfall and revisit it on development data before making a new claim.

## Phase 3A — Export and verify ONNX

- **Input.** Locked deployment candidate, PyTorch outputs, task-specific text features and normal galleries.
- Export only the visual encoder. Version the encoder, external float32 text/gallery files, preprocessing, score fusion, tensor names/shapes and checksums.
- **Check.** Trace first and repeated encoder calls. Separate precision changes from export differences. Compare PyTorch and Python ONNX Runtime features, scores and maps on fixed synthetic and real inputs. Record accepted numerical tolerances.
- **Output.** R5 and a versioned CPU inference package verified in Python.

## Phase 3B and Phase 4 — Build the CPU application, then measure it

- **Input.** Verified ONNX package, fixed inputs, reference tensors, scores, maps and tolerances.
- **3B implementation.** Build a C++17 application that loads the package, reads a new image, preprocesses it, runs ONNX Runtime CPU and produces the fused score and map.
- **3B checks.** Compare each stage against Python. Test color/layout faults, invalid packages and buffer handling. Run CTest, compiler checks and sanitizers.
- **4 validation.** Compare metrics on a broader evaluation set. Benchmark a Release build on the stated CPU with fixed threads, warm-up and repeats. Report median and p95 latency, peak memory, package size and time per stage. Use matching conditions for the Full/Lite resource comparison.
- **Output.** A tested CPU executable, R6 and a reproducible quality/resource comparison.

## Phase 5 and late Windows trial — Check deployment beyond the primary setup

- **Input.** Validated Linux application, model package and reference images. The aircraft demonstration also needs suitable images, usage rights and provenance.
- Run the native Windows CPU build against the Linux reference. Record platform-specific fixes and rerun the same inputs.
- **Conditional aircraft demo.** Audit the available data and annotations first. Record qualitative results and limitations if suitable, or the reason for skipping the demo.
- **Output.** Windows trial record and R7 aircraft findings or justified skip.

## Final technical objective — Run on a simulated board

- **Input.** Validated CPU package, reference images, Linux scores/maps and tolerances.
- Choose a board and simulator with a supported OS, CPU architecture, memory configuration and compatible ONNX Runtime. Build for that target and load the same model artifacts.
- **Check.** Run healthy and defective examples inside the simulated board. Compare scores and maps with the Linux reference and record setup and any portability fixes. Physical latency and power need hardware measurements.
- **Output.** Repeatable board demonstration with its configuration and pass/fail evidence.

## Final delivery

- **Input.** Source, application, model package and phase evidence including the board trial.
- **Check.** Review requirements, learning evidence, risks, licenses and reproducibility. Exercise the documented demo and verify package integrity.
- **Output.** R8, system card, installation/demo instructions, example maps, benchmark results, Docker demo, component inventory and versioned release assets. Remote publication follows explicit authorization.
