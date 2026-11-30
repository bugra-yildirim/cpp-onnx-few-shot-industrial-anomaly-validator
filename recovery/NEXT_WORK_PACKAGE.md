# WP0.3 contract and deferred learning - engineering complete

2026-11-30: D1 engineering PASS after direct implementation, 18 Linux tests,
12 preauthored black-box cases and real pinned-upstream success. Actual evidence:
reports/phase_00/wp0_3_verifier_2026-11-30/README.md. Do not repeat this work.
Next planned delivery is D2 (WP0.4 review, then WP0.5 audit repairs); see current
PROJECT_STATUS and delivery plan. Learning remains PENDING.

Prerequisite satisfied 2026-11-30: WSL startup, active shared Git path/pin and
initial repro/CUDA smoke passed; see reports/resume_2026-11-30/post_restart_check.json.
Use `/mnt/d/Github/PromptAD_Lite` (Windows `D:\Github\PromptAD_Lite`). The old Linux
checkout is retained only as recovery history; see `docs/WORKSPACE.md` and ADR-0001.
Do not run development or install packages in the extracted forensic snapshot.

Existing pinning and provenance are verified. This task adds the missing
verifier; it does not reinitialize, update, fetch or repin PromptAD.

Current execution: Codex implements directly in this chat and validates in WSL
under docs/adr/0003-direct-codex-execution.md. The user's "devam edelim" resumed
D1, which is now delivered. No new OpenCode job is needed. The user delegated engineering;
do not require repeating that permission or the deferred learning exercise before
implementation. Keep actual user learning assessment PENDING until evidenced.

## Contract

- Project-owned entry point: `scripts/verify_upstream.py`.
- Read the expected gitlink from the project's committed tree; do not create a
  second independent hard-coded SHA that can drift from the committed pin.
- Validate the submodule path and registration, initialization, its own Git
  repository identity, actual HEAD, and tracked/untracked dirty state.
- An empty submodule directory must fail: `git -C path rev-parse` can otherwise
  discover the parent repository and return a misleading success.
- Nonzero subprocess status, missing executable and timeout are explicit errors,
  never an empty clean state. Do not mutate either worktree or Git configuration.
- Success: clear expected/actual SHA summary, clean status and exit 0.
- Failure: actionable diagnostic and nonzero exit; no automatic repair.
- Use standard-library-only code; no ML import required for Git verification.

## Verification plan

Use temporary local Git repositories, no network and no real upstream changes.
Cover matching initialized/clean submodule, absent/uninitialized path, parent-Git
fallback, wrong SHA, tracked modification, untracked file and command failure.
Document the contract and exact verification command/results. Preserve any
unexpected user change instead of cleaning it to make a test pass.

## Learning-first handoff (Turkish)

Durum: **PENDING**. Explain/Trace/Implement/Debug puanları değerlendirilmedi.

**TEMEL / BİLİNMELİ:** `git status` başarısız olduğunda boş stdout, clean kanıtı
değildir. Komutun return code'u, repository kimliği ve beklenen revision birlikte
doğrulanmalıdır. Submodule pinning mevcut bağımlılığı değiştirmeden tekrar
doğrulayabilmeyi sağlar.

Canlı ortam geri geldi; sıradaki kullanıcı görevi:

1. Tahmin: boş bir `third_party/PromptAD` klasöründe `git rev-parse HEAD`
   hangi repository'yi bulabilir ve bu neden risklidir?
2. Contract: başarılı komut ile başarısız komutun çıktısını küçük bir dictionary
   ile ayır; Git failure için `dirty=False` üretme.
3. Küçük eşdeğer kontrolü önce kendin yaz; geçici fixture üzerinde normal/bozuk
   durumları dene. Gerekirse kavramsal ipucu, sonra kısmi iskelet kullanılır.
4. Transfer: mevcut audit scriptinin `collect_git_info()` akışına aynı kuralı
   uygula; hata kök nedenini açıkla ve regression testinin neyi yakaladığını anlat.
5. Sonraki oturum ve faz sonunda cold recall/from-scratch kanıtını kaydet.

Kritik mantığın tam çözümü bu recovery kaydında verilmedi. Çalışan test veya
AI üretimi kod tek başına Learning Gate PASS anlamına gelmez.
