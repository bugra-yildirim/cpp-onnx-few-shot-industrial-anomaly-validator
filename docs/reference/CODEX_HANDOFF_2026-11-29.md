# PromptAD-Lite — Codex Project Handoff

**Aktarım tarihi:** 29 Kasım 2026  
**Proje:** `cpp-onnx-few-shot-industrial-anomaly-validator`  
**Kontrol dokümanı:** PAD-ENG-PLAN v2.0, 12 Ağustos 2026  
**Durum:** Phase 0 başlatılmış; mevcut repository durumunun yeniden doğrulanması gerekiyor.  
**Muhatap:** Codex — devam eden projeyi devralacak mühendislik asistanı.

## 1. Görev ve çalışma yetkisi

Mevcut projeyi devral ve kaldığı doğrulanmış noktadan geliştir. Yeni bir proje oluşturma veya daha önce yapılmış işleri yeniden yapma. Önce yerel repository'yi, ortamları, Git geçmişini, upstream'i, raporları ve testleri incele; bulgulara göre gerçek durumu belirle. Bu dosya hem proje bağlamını hem de uygulama yönergesini içerir.

- Ana teknik otorite: `PromptAD_Lite_ONNX_CPP_Teknik_Proje_Plani_v2.0_Master(2).pdf` (dosya adında `(2)` olmayan sürüm de aynı içerik ise kullanılabilir).
- Chat 00 / Project Control Master promptu: `Pasted text(20260811-233625).txt` — governance ve handoff kuralları.
- Master Plan'ın Annex D (Learning-First), E (Phase 0), F (Testing/DoD/Upstream), G (Engineering/Reproducibility) bölümlerini ilgili görevlerde uygula. Ana plan ile ekler çelişirse ana planı esas al.
- Yerel `AGENTS.md`, `README.md`, karar kayıtları ve mevcut uygulamayı oku. Çelişki veya önemli sapma varsa gerekçesiyle kaydet; sessizce bir politikayı değiştirme.
- Plan bir araştırma ve mühendislik prototipi içindir; sertifikasyon, üretim hattı uygunluğu veya safety-critical iddiası yapılmayacak.
- Codex'e aktarım, Learning Gate'in kaldırıldığı anlamına gelmez. Düşük öğrenme değerli boilerplate, test altyapısı, dokümantasyon ve mekanik işleri Codex üstlenebilir. Kritik mantıkta kullanıcı-öncelikli çalışma korunur. Kullanıcı açıkça tam implementasyon isterse gerçekleştirebilirsin; öğrenme doğrulamasını ayrı ve açık durumda tut, otomatik PASS verme.
- Çalışma sırasını, tamamlanmış işleri ve test kanıtlarını görünür tut. Onay gerektirmeyen güvenli ve geri alınabilir adımları ilerlet; ana mimari, kapsam veya gate değişikliğinde dur ve kullanıcıya karar özeti sun.

## 2. Bilinen çalışma ortamı ve geçmiş ilerleme

Aşağıdaki bilgiler canlı makine denetimi değil, geçmiş proje kayıtlarından alınmış başlangıç ipuçlarıdır. Özellikle Ağustos 2026 kayıtları eski olabilir.

| Bilgi | Son bilinen değer | Güven durumu |
|---|---|---|
| Repository | `/home/halit/projects/cpp-onnx-few-shot-industrial-anomaly-validator` | 15 Ağustos 2026 tarihli `Day 01 - Start ONNX.md` notunda kayıtlı; kontrol et |
| GitHub | `bugra-yildirim/cpp-onnx-few-shot-industrial-anomaly-validator` | Aynı geçmiş notta kayıtlı; remote'u doğrula |
| Platform | Windows 10 → WSL2 → Ubuntu 26.04 LTS | Geçmiş not; dağıtım ve sürümü yeniden doğrula |
| GPU | NVIDIA RTX 3050 Ti, 4 GB VRAM | Master Plan geliştirme donanımı; mevcut donanımı kontrol et |
| İlk audit | `nvidia-smi` çalışıyordu; `nvcc` yoktu | Tarihsel bulgu, güncel değil |
| İlk sistem Python'u | `/usr/bin/python3`, Python 3.14.4 | Tarihsel bulgu; repro environment Python'u ile karıştırma |
| İlk araç durumu | Conda/Mamba, gcc/g++, CMake, clang ve nvcc başlangıçta yoktu | Tarihsel bulgu; bunların şu an eksik olduğunu varsayma |
| Phase 0 WP0.1–0.3 | Geçmiş notta tamamlanmış, WP0.4 sıradaki olarak belirtilmiş | Kanıtları tekrar kontrol et |
| WP0.5 | Phase 0 çalışma sohbetinde environment audit scripti ve Python/PowerShell işleri incelenmiş; Git/WSL tekrarları planlanmış | Öğrenme çalışması mevcut; script ve JSON'un güncel/başarılı durumu doğrulanmadı |
| WP0.4 ve sonrası | Tamamlanma durumları, test/CI sonuçları, SHA'lar ve snapshot bilinmiyor | Repository ve loglarla doğrula |
| Phase 0 kapanışı | Onaylı kapanış/handoff bulunmadı | Phase 1'e geçmiş kabul etme |

Geçmiş WP0.4 sırası ile WP0.5 inceleme sohbeti birbirinden farklı zamanlara ait bağlamlardır. Daha ileri çalışma yapılmış olabilir; birini diğerini geçersiz kılmak için kullanma. **Kesin bir son checkpoint veya tamamlanma yüzdesi bilinmiyor.**

Windows tarafından erişim gerekirse WSL dağıtımını tespit ederek Linux repo yoluna eriş. Linux veri yoğun işlerini `/mnt/c` altına taşıma. Repo bulunmazsa kullanıcıya bildir; yeni clone/ikinci repo yaratmadan önce mevcut çalışma kopyasını araştır. GitHub adresi geçmişte bilinen remote'dur, mevcut yerel çalışmaların yerine geçmez.

## 3. İlk çalışma: read-only recovery audit

İlk işlem kurulum değil, mevcut durumu tespit etmektir. Dosyalara dokunmadan önce mümkün olan aşağıdaki kontrolleri yap. Komutlar örnektir; bulunduğun shell'e uyarlaman gerekir. Windows PowerShell ile WSL komutlarını karıştırma.

1. Aktif işletim sistemi, WSL dağıtımı, çalışma dizini ve gerçek repo kökünü tespit et (`wsl -l -v` Windows'ta; `pwd`, `git rev-parse --show-toplevel` Linux'ta).
2. `git status --short --branch`, `git log -n 15 --oneline`, `git remote -v`, `git rev-parse HEAD`, `git submodule status --recursive`, `.gitmodules` ve upstream HEAD/dirty durumunu incele. Remote adreslerinde gömülü credential varsa rapora yazma. Kullanıcının değişikliklerini koru; dirty tree'yi temizlemek adına reset/checkout/clean/stash yapma.
3. Mevcut dosya ağacını, README/AGENTS, docs, configs, reports, environments/locks, tests, scripts, cpp ve `.github/workflows` içeriğini incele. `scripts/audit_environment.py`, `scripts/verify_upstream.py`, `reports/phase_00/environment_audit.json` ve R0 kayıtlarının varlığını kontrol et.
4. Conda/Mamba ve mevcut env'leri, `promptad-repro` kimliğini, Python/PyTorch/CUDA, GPU görünürlüğünü, compiler/CMake/Ruff/pytest durumunu tespit et. Sistemdeki Python sürümünü upstream gereksinimi sayma. Var olan ortamı silme veya yükseltme.
5. Mevcut smoke testleri ve CI kayıtlarını oku; ilk read-only inceleme sonrasında uygun mevcut ortamda güvenli doğrulama testlerini çalıştır. Çalıştırılmamış test için PASS yazma; CI gerçekten yeşil değilse yeşil sayma.
6. Mevcut phase report, verification matrix, ADR, error ledger, learning notları ve commit geçmişinden WP durumunu çıkar. Sırf dosya var diye görev DONE sayma.

Audit sonrasında kısa bir durum tablosu sun:

| WP | Durum | Kanıt (dosya/commit/test) | Eksik / sonraki iş |
|---|---|---|---|
| WP0.1–WP0.11 | PASS / PARTIAL / OPEN / BLOCKED / UNKNOWN | Gerçek kanıt | ... |

Ardından `current_phase`, `next_work_package`, mevcut riskler, korunması gereken kullanıcı değişiklikleri ve kısa uygulama planını belirt. İlk eksik WP'yi seç; önceki PASS işlerini yeniden yapma. Audit kanıtı eksikse gereken en küçük doğrulamayı yap. Bu recovery audit, yeni bir faz veya scope değişikliği değildir.

## 4. Projenin amacı ve araştırma soruları

Endüstriyel görsel kusurların az örnekle tespiti ve araştırma kodundan doğrulanmış C++ deployment zincirine geçiş. Defekt etiketlerine olan ihtiyacı azaltmak için az sayıda normal referans görüntüsü kullanılır. Dört temel katkı:

1. Official PromptAD (CVPR 2024) reproduction: MVTec AD ve VisA, 1/2/4-shot, image-level ve pixel-level sonuçlar.
2. Smart Support Selection: Random baseline, K-center/farthest-point, K-medoids; normal training pool'dan temsil gücü yüksek örnekler seçmek.
3. PromptAD-Lite: projeye ait, resmi PromptAD sürümü olmayan export/deployment odaklı hafif varyant. Kontrollü ablation ile metrik, gecikme, bellek ve paket boyutu trade-off'u.
4. Modern C++17 ONNX Runtime Validator: Python/PyTorch → Python ORT → C++ ORT arasında preprocessing, feature, score, anomaly map ve metrik parity; benchmark ve reproducible release.

Araştırma soruları (Master §5): resmi model donanımımızda yeniden üretilebilir mi; seçim yöntemleri ortalamayı/variance/worst-case davranışı iyileştiriyor mu; modelin hangi bileşenleri azaltılabilir; Lite modelde smart selection etkisi değişiyor mu; üç runtime sayısal olarak uyumlu mu; VisA'ya genellenebiliyor mu; veri uygunsa dış-domain aircraft demosu anlamlı mı?

## 5. Kilitli mimari ve teknik sınırlar

```mermaid
flowchart TD
    A[Official PromptAD / pinned upstream] --> B[Python reproduction / promptad-repro]
    B --> C[Baseline lock]
    C --> D[Project-owned development / promptad-dev]
    D --> E[Smart selection + Lite ablations]
    E --> F[Final candidate lock]
    F --> G[ONNX visual encoder + versioned artifacts]
    G --> H[Python ORT parity]
    H --> I[C++17 / OpenCV / ORT CPU runtime]
    I --> J[Golden parity / metrics / benchmark / release]
```

- Primary platform: Windows host + WSL2/Ubuntu; Linux dosya sistemi üzerinde geliştirme, C++ Linux parity öncelikli. Windows native C++ daha sonra opsiyonel portability hedefi.
- Official upstream `third_party/PromptAD/` altında pinned Git submodule; read-only by convention. Önce adapter/wrapper, gerekirse minimal belgelenmiş compatibility patch, substantial değişiklikte ancak karar sonrası fork. `scripts/verify_upstream.py` initialization, SHA ve dirty state kontrolü.
- `promptad-repro`: conservative, upstream-compatible, baseline lock sonrasında referans laboratuvarı. Python 3.10 uyumlu upstream ortamı hedefleniyor; exact paket kombinasyonu gerçek uyumluluk kanıtından sonra dondurulur. `promptad-dev`: baseline kilitlendikten sonra oluşturulan, proje kodu/ablations/export ortamı.
- PyTorch/Python araştırma ve artifact üretimi; ONNX yalnız visual encoder; prompt learner, training loss ve training-only graph C++'a taşınmaz. Öğrenilmiş text features, normal feature galleries ve metadata ayrı artifactlar olarak taşınır.
- Preprocessing ONNX graph dışında, Python ve C++ ortak versioned contract'a bağlı. C++17 + OpenCV + ONNX Runtime CPU-first. TensorRT/OpenVINO/FPGA/NPU, C++ training, cloud orchestration, büyük dashboard çekirdek kapsamda değil.
- Dataset ve büyük checkpoint/artifact'lar normal Git geçmişi dışında; gerçek veri yeniden dağıtılmadan lisans/izin kontrolü. Just-in-time tooling; ihtiyaç ortaya çıkmadan MLflow, vcpkg/ORT, Netron, Docker, geniş güvenlik araçları vb. kurma.
- Exact PyTorch/CUDA, ONNX opset, tolerans, input resolution, feature layers, gallery compression, K-center initialization, benchmark thread/warm-up/repeat değerleri henüz kanıta bağlı dinamik kararlar. Örnek config değerlerini nihai tasarım olarak sabitleme.

## 6. Phase 0 — sıradaki ana çalışma

Amaç model sonucu değil; yeniden kurulabilir repository/environment/build/test/CI temeli. Master §8'in sırasını koru. Mevcut uygulama ilerideyse kanıtlarla işaretle ve ilk eksikten devam et.

| WP | İş | Beklenen çıktı / doğrulama |
|---|---|---|
| 0.1 | Mevcut Windows/WSL/GPU/toolchain audit | Kurulumdan önce mevcut durum, donanım ve araçlar kaydı |
| 0.2 | Linux repo + `.gitignore` | Projeye ait düzenli repo; veri, checkpoint, secret ve büyük dosya koruması |
| 0.3 | Official PromptAD upstream | Pinned submodule, SHA, lisans/atıf, doğrulama scripti, clean state |
| 0.4 | `promptad-repro` | Upstream dependency intent analizi, minimum uyumlu ortam, Python/PyTorch doğrulaması |
| 0.5 | Environment audit | `scripts/audit_environment.py` → `reports/phase_00/environment_audit.json`; çalışır ve açıklanabilir |
| 0.6 | Python skeleton | Import edilebilir project package, `pyproject.toml`, Ruff, pytest smoke |
| 0.7 | C++/CMake skeleton | Compiler doğrulaması, Debug/Release presets, minimal executable + CTest smoke |
| 0.8 | Minimal GitHub Actions CI | Python Ruff + pytest; CMake configure/build + CTest; gerçek run evidence |
| 0.9 | Initial docs/ADRs | README, `docs/UPSTREAM.md`, `docs/DATASETS.md`, `docs/coding_standard.md`, ilk ADR'ler |
| 0.10 | Working repro environment snapshot | `environments/environment.repro.yml` + exact resolved snapshot/lock; smoke ve compatibility sonrası |
| 0.11 | Closure | Engineering/Validation/Learning evidence, R0, risk/decision/verification güncellemesi, checkpoint/tag ve handoff |

WP0.5 audit kapsamı: OS/platform/Python, CPU/GPU/CUDA visibility, PyTorch/CUDA state, kuruluysa ONNX/ORT providers ve OpenCV/NumPy sürümleri, proje ve upstream Git SHA/dirty state. Optional package yoksa açıkça kaydet; yokluğu otomatik olarak zorunlu dependency hatası sayma. JSON çıktısı gerçek çalışma koşullarını raporlamalı. Kullanıcı kritik script akışını açıklayıp benzerini yazabilmeli. Phase 0 minimal tooling: Git, Conda/Mamba, Python, PyTorch, pytest, Ruff, C++ compiler, CMake ve minimal CTest/GoogleTest desteği.

### Phase 0 çıkış kriterleri

**Engineering:** repo temiz; upstream pinned/verified ve upstream ile proje kodu ayrı; kullanılabilir ve tekrar kurulabilir repro environment; audit çalışıyor; Python/C++ smoke ve CI green; Git geçmişinde secret/data/checkpoint bulunmaması; R0, gerekli docs, ADR ve snapshot mevcut. Kullanıcıya ait devam eden değişiklikleri silerek clean state yaratma.

**Validation:** Phase 0 model experiment fazı değildir. Mevcut ortam, upstream, smoke, build, CI ve repo doğrulama kanıtları Engineering Gate ile birlikte değerlendirilir. Ayrı model experiment gate `N/A` olabilir; zorunlu teknik doğrulamalar N/A olamaz.

**Learning:** kullanıcı environment isolation, pinning, submodules, smoke/unit test farkı, CMake Debug/Release, code+environment+config reproducibility konularını açıklar; akışı izler; küçük environment-report görevini kopyalamadan yapar; hataları teşhis eder. §10'daki rubrik ve from-scratch/cold recall gerekir. Gerçek kullanıcı kanıtı yoksa PENDING.

**Closure:** R0 + verification/risk/decision kayıtları + phase tag/checkpoint + handoff. Bir gate eksikse Phase 0 kapanmış sayılmaz. Sonraki faz için kullanıcı/Chat 00 onayı alınır.

## 7. Kalan fazların resmi yol haritası

Master §23.4'ün ayrıntılı numaralandırmasını kullan. Önceki Chat 00 isimlendirmesi ve PDF kapak şeması C++ runtime'ı Phase 4 olarak gruplayabiliyor; burada normatif detay takvimi esas alınmıştır. Bu, teknik kapsam değişikliği değildir.

| Faz | İş | Çıktı / gate |
|---|---|---|
| 1A | MVTec pilot official PromptAD reproduction | Image/pixel tensor flow açıklanabilir |
| 1B | VisA pilot + daha geniş reproduction | R1; baseline/config/environment locked |
| 1.1A | Random/K-center/K-medoids | Determinism/leakage/unit/contract testleri ve support manifests |
| 1.1B | Multi-seed karşılaştırma | R2; confirmatory evidence ile smart candidate seçimi |
| 2A | Resolution/layer/gallery ablations | Resource–metric trade-off gösterilir |
| 2B | Prompt/backbone/export audit | R3 Lite candidate; export path validated |
| 2.1 | Full/Lite × Random/Smart | Dört sistem tablosu; VisA generalization (R4); final candidate lock |
| 3A | ONNX package + Python ORT | R5; feature/score/map parity accepted |
| 3B | C++ runtime + golden | Working validator; golden/contract/sanitizer gates |
| 4 | Broader C++ evaluation + benchmark | R6; metric parity + benchmark protocol complete |
| 5 | Aircraft external-domain demo, yalnız veri uygunsa | R7; dürüst sınırlamalar veya gerekçeli skip |
| Final | Release/evidence/portfolio | R8; v1.0.0 ancak mandatory criteria kanıtlanırsa |

### Phase 1 — Reproduction

- Resmi upstream'i değiştirmeden ya da yalnız kayıtlı compatibility adaptasyonu ile çalıştır. Dataset audit ve upstream preprocessing semantics; pilot MVTec'te bir texture, bir regular object, bir small/localized-defect category; exact kategoriler audit sonrası seçilecek.
- 1/2/4-shot support manifests; image/global feature/text feature/score ve patch feature/similarity map/fusion/interpolation/postprocessing akışlarını izle. Checkpoint/text/gallery içeriklerini incele. Metrikleri synthetic fixtures ve bağımsız project wrappers ile doğrula.
- VisA pilotu zorunlu; baseline'ı environment/config/protocol/deviations ile dondurmadan selector/Lite geliştirme. R1 çıktıları: `reports/phase_01_reproduction/` altında dataset audit, environment audit, support manifests, MVTec/VisA sonuçları, sample maps, reproduction summary ve known deviations.

### Phase 1.1 — Support selection

Random (seeded), K-center/farthest-point (coverage), K-medoids (gerçek medoid örnekler). Girdi `[N,D]` normal training embeddings + sample IDs, shot count, method, seed; input mutate edilmez. Selector API test data/labels/masks/metrics almaz; 1-shot K-center initialization ayrı karar. Aynı kategori/protokol, çoklu seed, paired delta, mean/std/worst-case; embedding çıkarma maliyeti selection süresinden ayrı raporlanır.

### Phase 2 / 2.1 — Lite ve interaction

Bir deneyde tek primary variable; support manifest ve diğer ilgili değişkenleri kontrol et. Ablation sırası: L1 resolution, L2 feature layers, L3 gallery compression, L4 prompt context/anomaly count, L5 smaller export-friendly OpenCLIP-compatible backbone, L6 distillation yalnız gerekiyorsa. En az üç kontrollü ablation mandatory. İlk planlama hedefi yaklaşık 1–2 yüzde puan metrik kaybını aşmadan en az bir kaynakta örneğin ≥%30 kazanç; hard gate değil, evidence sonrası karar. Dört kombinasyon: Full+Random, Full+Smart, Lite+Random, Lite+Smart; 1-shot ve worst-case'e dikkat; VisA'da genelleme.

### Phase 3A — ONNX deployment package

`artifacts/deployment/<model_id>/` altında `visual_encoder.onnx`, `text_features.f32`, `feature_gallery_l1.f32`, `feature_gallery_l2.f32` (seçili katmanlara göre), `deployment_config.json`, `category_manifest.json`, `thresholds.json`, `artifact_checksums.json`, `RELEASE_MANIFEST.json`, `README.md`.

- Input float32 NCHW RGB, batch=1 ilk hedef; global embedding `[N,D]` ve isimli patch outputs. Dynamic batch ancak doğrulanırsa.
- Contract: package/contract/preprocessing/scorer versions, minimum runtime version, names/shapes/dtypes/layout/color/resize/normalization, artifact paths/shapes/byte order/byte counts/SHA-256, ONNX opset. Unknown version/mismatch fail fast.
- ONNX checker + shape inference + Python ORT smoke ve PyTorch/ORT feature/score/map parity; graph audit. Annex B yapısal örnek, gerçek şema ve toleranslar kanıt sonrası kilitlenir.

### Phase 3B / 4 — Modern C++17 Runtime

Package validation → OpenCV decode/BGR→RGB/resize/crop/float/normalize/NCHW → ORT inference → cosine similarity/text/gallery scoring → image score/pixel anomaly map → optional metrics/reports/benchmark.

CLI: `anomaly_validator inspect`, `infer`, `evaluate`, `benchmark`, `parity`. `main.cpp` yalnız orchestration; RAII, açık ownership/lifetime, minimize tensor copies, explicit error handling, shape/dtype/name validation. Pure scoring/metrics ORT'den bağımsız test edilebilir.

CMake targets (plan): `anomaly_core`, `anomaly_runtime`, `anomaly_cli`, `anomaly_unit_tests`, `anomaly_integration_tests`. Bileşenler: AppConfig, ModelContract, ArtifactLoader, DatasetScanner, ImagePreprocessor, OnnxVisualEncoder, FeatureTensor, FeatureGallery, SimilarityEngine, AnomalyScorer, AnomalyMapGenerator, MetricsCalculator, BenchmarkTimer, ReportWriter, DeploymentPipeline.

### Phase 5 / Final

Aircraft demo ancak provenance/license/normal-support/defect diversity/annotation audit uygunsa yapılır. Bounding-box varsa coarse localization; MVTec/VisA ile eşdeğer bilimsel benchmark iddiası yok. Uygun değilse gerekçeyi R7 kaydında tut. Final release: R0–R8, verification matrix, ADRs, risk register, system card, source/ONNX package, golden/parity/benchmark evidence, CPU Docker demo, SBOM, CHANGELOG, release manifest, checksums, Git tag, İngilizce README ve portföy varlıkları. Önceki sürümler yeniden kurulabilir kalmalı; geliştirme v0.x.y, tam doğrulanmış ilk sürüm v1.0.0.

## 8. Veri, deney ve reproducibility kuralları

- Primary benchmarks MVTec AD + VisA; normal training pool dışından support seçme. Test görüntüleri, labels, masks veya metrics selector API'sine verilmez. Split/support/category manifests açık dosya listeleri içerir; implicit filesystem order'a güvenme.
- `PROMPTAD_DATA_ROOT` makineye özgü dataset root; config'te relative dataset path. `docs/DATASETS.md` ve `dataset_manifest.json`: dataset identity/version, counts, provenance, license/use terms, preparation script ve mümkünse index checksum.
- Pilot A: MVTec 3 kategori, 1/4-shot, yaklaşık 2 seed; Pilot B: 3 kategori, 1/2/4-shot, yaklaşık 3 seed; Expansion: daha geniş MVTec, mümkünse yaklaşık 5 seed; Cross-dataset VisA 3–5 seed mümkünse. Kaynak maliyetini ölç; tüm kombinasyonları körlemesine çalıştırma.
- Image AUROC varsayılan primary metric; Image AUPR, Pixel AUROC/AUPR/AUPRO (PRO), gerektiğinde F1. Operational threshold final test labels ile seçilmez. Confirmatory candidate/config/primary metric/decision rule önceden kilitlenir; exploratory/confirmatory sonuçları ayrı raporlanır; matched paired deltas, effect size, mean/std, worst-case ve anlamlıysa confidence interval. Test sonuçlarıyla tekrarlı tuning yapma.
- Config precedence: schema defaults → YAML → CLI overrides → `resolved_config.yaml`. `schema_version` zorunlu; merkezi seed utility Python/NumPy/PyTorch CPU/CUDA; deterministic diagnostic ve research/performance mode ayrımı. Seed tek başına reproducibility değildir.
- Her deney: project/upstream SHA, environment ID/audit, resolved config, dataset/protocol/category, shot count, support manifest, method, seed, model variant, preprocessing/metric versions, artifacts/checksums, metrics/logs, warnings/deviations, run status. Raw data/checkpoint'leri Git'e ekleme.

## 9. Yazılım mimarisi ve mühendislik standartları

Planlanan repo ağacı (tüm klasörleri ilk günden yaratmak zorunlu değil; mevcut düzeni denetle):

```text
cpp-onnx-few-shot-industrial-anomaly-validator/
├── README.md, CHANGELOG.md, LICENSE, CITATION.cff, THIRD_PARTY_NOTICES.md
├── pyproject.toml, CMakePresets.json, vcpkg.json
├── third_party/PromptAD/                 # pinned submodule
├── environments/
│   ├── environment.repro.yml
│   ├── environment.dev.yml               # baseline lock sonrası
│   └── locks/
├── configs/{reproduction,selection,lite,deployment}/
├── src/promptad_deploy/
│   ├── config/       # typed schema
│   ├── data/         # mvtec, visa, support_pool
│   ├── models/       # upstream_adapter, promptad_lite
│   ├── features/     # extractor
│   ├── selection/    # random, kcenter, kmedoids
│   ├── evaluation/   # image_metrics, pixel_metrics
│   ├── experiments/  # runner
│   ├── deployment/   # export_encoder, build_artifacts, validate_onnx
│   └── reporting/    # report_builder
├── scripts/
├── tests/{python,fixtures,golden}/
├── cpp/{include,src,app,tests}/
├── docs/{architecture,adr,learning,verification}/
├── reports/
├── artifacts/
├── security/
├── docker/
└── .github/workflows/
```

Python: public type hints ve concise docstrings; shapes/layout/dtypes açık; magic numbers config/named constants; silent exceptions yok; notebooks exploration, core pipeline importable/testable. C++: warnings, RAII, explicit ownership, boundary validation, no unnecessary large tensor copies; clang-tidy, ASan/UBSan covered targets, TSan only meaningful concurrency. Release benchmark Debug/sanitizer build ile ölçülmez. Public docs ve code English; learning notes Türkçe olabilir. Öğrenme için EN/TR kısa açıklamalar kullanıcı isterse ayrı learning notes veya uygun kısa yorumlarla sağlanır.

### Verification (Master §18 / Annex F)

| Katman | Amaç |
|---|---|
| T0 Static | Ruff, gerekli type checks, compiler warnings/clang-tidy |
| T1 Unit | Pure logic: selectors, similarity, metrics, normalization |
| T2 Contract | RGB/BGR, HWC/NCHW, dtype/shape/resize/byte order/names |
| T3 Integration | Bileşen zincirleri ve artifact loading |
| T4 Golden/Parity | Reference tensors/features/scores/maps/metrics |
| T5 E2E Smoke | Küçük gerçekçi uçtan uca çalışma |
| T6 Regression | Anlamlı bug tekrarını engelleme |
| T7 Benchmark/non-functional | Latency/memory/package size, correctness'ten ayrı |

Her önemli modülde happy/edge/invalid case ve risk bazlı ek test. Bug: reproduce → failing test where feasible → root cause → fix → green test → regression + Error Ledger. Golden fixture küçük, deterministik, insan tarafından kontrol edilebilir; gerçek data golden provenance + SHA-256, contract/version/shape/dtype bilgileri içerir. Testi yeşile çevirmek için golden değerleri gerekçesiz değiştirme.

Parity ilk diagnostic hedefleri (kesin kabul limitleri değil): ONNX feature max abs error ~1e-4; score MAE ~1e-4; map MAE ~1e-4–1e-3; AUROC farkı ~0.5 yüzde puanın altında. Nihai toleranslar dtype/operator/interpolation ve gerçek parity kanıtı ile kilitlenir. Benchmark kaydı: CPU/GPU/RAM, OS/WSL, compiler/flags/build type, ORT/provider, threads/batch/resolution/model ID, warm-up/repeats/stage boundaries/I/O dahil mi, mean/median/P95/FPS/memory/package size.

### Requirement ve evidence takibi

Master §5.2 requirement ID'lerini koru: `REQ-UPSTREAM-001`, `REQ-ENV-001`, `REQ-DATA-001`, `REQ-DATA-002`, `REQ-REPRO-001`, `REQ-MODEL-001`, `REQ-SEL-001`, `REQ-LITE-001`, `REQ-ONNX-001`, `REQ-CONTRACT-001`, `REQ-CPP-001`, `REQ-PARITY-001`, `REQ-TEST-001`, `REQ-CPP-HARDEN-001`, `REQ-SEC-001`, `REQ-REL-001`, `REQ-LEARN-001`, `REQ-DOC-001`.

Requirement → Design → Implementation → Verification → Evidence. Verification Matrix (Annex H): ID, requirement, design element, verification method, acceptance criterion, evidence path, status. Her mandatory requirement kabul kriteri ve gerçek kanıt olmadan kapatılmaz.

Git: main + short-lived feature/fix/docs branches; küçük anlamlı commit, issue acceptance/test plan; PR review WHAT/WHY/HOW TESTED/RISK/REPRODUCIBILITY/UPSTREAM IMPACT. Kullanıcı değişikliklerini koru; force push, destructive reset/clean, branch/remote silme, secret içeriği okuma/yayınlama yok. Push/merge/release veya önemli destructive işlem öncesi izin al. Dependency/license/secret scanning ve release SBOM; lisansları ve veri/pretrained weight redistribution koşullarını doğrula; checksum mismatch fail fast. Secret/token değerlerini çıktılara veya Git'e yazma.

## 10. Learning-first ve oturum protokolü

Master §21 ve Annex D bağlayıcıdır. Kullanıcı mühendislik yetkinliği kazanmak istiyor; repository'nin çalışması tek başına öğrenme kanıtı değildir. Ezberde tutulması gereken temel komut/kavramları ayrıca **TEMEL / BİLİNMELİ** olarak işaretle. Açıklamalar teknik, kısa, Türkçe; temel terimler English korunabilir.

Kritik modül döngüsü:

`Why/Context → Contract → Prediction → User Implementation → Test → Fault Injection → Debug/Explain → Transfer → Cold Recall → Refactor → Evidence/Documentation → Commit`

- Help ladder: no hint → small conceptual hint → guiding question → pseudocode/partial scaffold → full solution only if necessary. Çözüm gösterildiyse farklı bağlamda yeniden sınama.
- Oturum: 3–5 dk cold recall; hedef ve kavram; prediction; küçük kullanıcı görevi; test; fault injection/debug; mikro sınav (3–6 kısa, neden/ne olur/hangi test sorusu); refactor; kısa öğrenme notu; commit/checkpoint; sonraki recall konuları.
- Cold recall: bir sonraki oturum, yaklaşık üç oturum sonra, faz sonunda. Transfer farklı örnek üzerinde; teach-back yeni bir mühendise anlatır gibi; interleaving; her ana fazda kodu görmeden from-scratch checkpoint. Fault injection kontrollü fixture/test üzerinde, gerçek repo/veriye zarar vermeden.
- Learning Gate dört boyut: Explain (purpose, assumption, trade-off, failure modes), Trace (data/control flow, state/shape/dtype, interfaces), Implement (kopyalamadan benzer küçük parça), Debug (root cause).
- Rubrik 0–4: 0 bilmiyor, 1 görünce tanıyor, 2 açıklıyor, 3 uyguluyor, 4 sıfırdan uyguluyor ve debug ediyor. Normal hedef ≥3; kritik contracts, tensor layout, C++ ownership/lifetime, parity, data leakage, reproducibility için 4 hedefi. Gerçek kullanıcı değerlendirmesi olmadan skor uydurma.
- Codex çalışma biçimi: repo taraması, mekanik kurulum planı, test, raporlama ve düşük değerli boilerplate otomatik ilerleyebilir. Kritik algoritma/contract/debug görevi için kullanıcıya kısa uygulanabilir egzersiz bırak. Kullanıcı açıkça agent-led implementasyon seçerse engineering çalışmalarını sürdür; ayrı learning debt kaydına ekle ve Learning Gate PENDING tut. Phase closure öncesi bu debt çözülmelidir; değişiklik gerekiyorsa Master karar sürecine taşı.

## 11. Proje yönetimi, eskalasyon ve kararlar

`00 - Project Control / Master` proje seviyesindeki karar merkezidir. Codex bu aktarımla Phase 0 çalışma ajanı rolünde başlar. Lokal bug/dependency/CMake/syntax sorunu çözülebilir. Şu konularda kendi kendine Master Plan değiştirme:

- Locked core decision, ana mimari, scope, quality gate veya bilimsel protokol değişikliği.
- Birden çok fazı etkileyen problem, önemli runtime/dependency/compatibility stratejisi, dataset/benchmark metodolojisi değişikliği.
- Sistemik reproducibility, security, license veya release riski; önemli alternatif seçimi; kaynak dokümanlar arası çelişki.
- Faz kapanışı veya Learning Gate'in değiştirilmesi.

Kullanıcıya/Master'a şu formatla sun: problem, mevcut plan, seçenekler, öneri, evidence, etkilenen fazlar, risk, version impact. ADR: Context, Decision, Alternatives, Rationale/Evidence, Consequences, Revisit condition; Status Proposed/Accepted/Superseded. Kararı yalnız chat'e bırakma. Risk register: risk, severity, mitigation, status, evidence, residual risk, reopen trigger. Error Ledger: problem, root cause, detection, fix, test/regression prevention, remaining risk.

Başlıca riskler: 4 GB VRAM ve upstream dependency uyumu; reproduction deviation; ONNX unsupported ops; Python/C++ preprocessing mismatch; leakage (critical); uncontrolled ablations; aircraft data provenance; license/large files; C++ metric/buffer defects; AI-generated code not understood (critical); scope creep; supply-chain vulnerabilities.

## 12. Proje durumu kaydı ve Phase 0 handoff

Mevcut repo içinde eşdeğer bir takip dokümanı varsa onu kullan. Yoksa audit sonrası `docs/PROJECT_STATUS.md` oluşturmayı öner (bu dosya yolu aktarım için öneri, Master'ın zorunlu dosya adı değil). Tek doğruluk kaynağı olsun; status'u her anlamlı work package sonrası evidence ile güncelle. R0 ve diğer raporları gerçek çıktılara bağla. Geçmiş kanıt bulunamazsa `UNKNOWN`/`NOT RUN`; asla uydurma.

Phase 0 kapanmaya aday olduğunda aşağıdaki handoff'u doldur ve kullanıcı/Master'a sun. Bu aşamada Phase 1'i otomatik başlatma.

```yaml
project: cpp-onnx-few-shot-industrial-anomaly-validator
current_phase: Phase 0 - Engineering Foundation
phase_status: READY_FOR_MASTER_REVIEW # veya BLOCKED / FAIL / IN_PROGRESS
completed: []
engineering_gate:
  status: PENDING
  evidence: []
validation_gate:
  status: PENDING
  rationale: Phase 0 teknik doğrulama; model experiment uygulanmaz
  evidence: []
learning_gate:
  status: PENDING
  explain: null
  trace: null
  implement: null
  debug: null
  cold_recall: []
  from_scratch_transfer_evidence: []
  learning_debt: []
git:
  project_sha: null
  upstream_sha: null
  tag_checkpoint: null
environment:
  identity: null
  snapshot: null
locked_decisions: []
adr_created_updated: []
important_artifacts: []
test_status:
  python: NOT_RUN
  cpp: NOT_RUN
  ci: UNKNOWN
error_ledger: []
known_issues: []
risks: []
open_questions: []
phase_report:
  id: R0
  status: PENDING
  path: null
next_phase: Phase 1 - PromptAD Reproduction
next_first_task: Dataset/upstream loader and preprocessing audit, subject to R0 approval
master_review_required: true
```

`PHASE DONE = Engineering + Validation/Experiment + Learning + Phase Report + updated risk/decision evidence`. `MODULE DONE = Implementation + Verification + Documentation + Learning + meaningful Commit`. `EXPERIMENT DONE = Result + Protocol + Code + Environment + Resolved Config + Support/Data Manifest + Artifacts + Deviations`. Handoff bir gate'in geçtiğini iddia etmek için değil, durumunu ve kanıtını aktarmak için kullanılır.

## 13. Kaynaklar ve referanslar

Ana kaynaklar: PAD-ENG-PLAN v2.0 §2–27 ve Annex A–K; Chat 00 Master prompt v1.0; önceki Phase 0 startup promptu; geçmiş `Day 01 - Start ONNX.md` notundan erişilebilen durum özeti ve Phase 0 WP0.5 öğrenme sohbeti. Son iki kaynak canlı repo kanıtı değildir. Proje dokümanlarını repo içinde veya Codex Sources alanında bul; bulunamazsa belirt, bu özetten eksik normatif ayrıntı uydurma.

Master Plan'daki dış referanslar (aktarım sırasında güncel URL/versiyon/erişim koşulları yeniden doğrulanmadı):

- PromptAD official repository: https://github.com/FuNz-0/PromptAD
- PromptAD paper (CVPR 2024): https://arxiv.org/abs/2404.05231
- MVTec AD: https://www.mvtec.com/company/research/datasets/mvtec-ad
- VisA: https://github.com/amazon-science/spot-diff
- ONNX Runtime: https://onnxruntime.ai/docs/
- PyTorch ONNX: https://pytorch.org/docs/stable/onnx.html
- CMake: https://cmake.org/documentation/
- GoogleTest: https://google.github.io/googletest/
- GitHub Actions: https://docs.github.com/actions
- vcpkg: https://learn.microsoft.com/vcpkg/
- MLflow: https://mlflow.org/docs/latest/ml/tracking/
- Docker: https://docs.docker.com/

Master'ın ISO/IEC/IEEE 12207, ISO/IEC 25010, ISO/IEC/IEEE 29119, NIST SSDF, NIST AI RMF, ISO/IEC 23894 ve CISA SBOM referansları yalnız mühendislik rehberidir; formal compliance/certification iddiası değildir.

## 14. Codex'e ilk görev

**Bu dosyayı ve Master Plan v2.0'ı oku. Mevcut WSL repository'sini bul ve önce read-only recovery audit yap. Geçmiş görevleri yeniden başlatmadan gerçek WP0.1–WP0.11 durumunu kanıtlarıyla çıkar. Tamamlananları koru; ilk eksik Phase 0 work package için kısa plan oluştur ve güvenli, geri alınabilir işleri uygula. Her değişikliği test et ve kaydet. Kritik öğrenme adımlarını kullanıcı-öncelikli yürüt; onaysız mimari/kapsam değişikliği, gereksiz yeni bağımlılık, destructive Git işlemi veya Phase 1'e erken geçiş yapma. Phase 0 çıkışında R0, gate kanıtları ve handoff'u sun.**
