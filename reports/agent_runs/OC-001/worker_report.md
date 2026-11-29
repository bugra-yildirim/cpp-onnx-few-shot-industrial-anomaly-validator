# OpenCode worker final report - OC-001

Captured from the authorized pilot session; PASS labels below refer only to scoped checks.

# OC-001 Raporu (Repo: D:\Github\PromptAD_Lite, HEAD 61c4680, dal chore/workspace-handoff; izin kapsamı repo-göreli yollara düzeltildi)

- **B1 — Parser uyumluluğu (PASS):** `host_evidence_admin.json` BOM'lu (`utf8_bom=true`); düz `utf-8` → JSONDecodeError, `utf-8-sig` → PASS. `host_evidence.json` BOM'suz, iki parser da PASS. Yani başarısızlık kodlamaya özgü; geçmiş başarılı ayrıştırmanın "yanlış" olduğu kanıtlanmaz — parser/encoding sözleşmesi belirtilmeli.
- **B2 — Normalizasyon (PASS):** worktree 4971 bayt, commit blob'u 4784 bayt; CRLF→LF sonrası eşit (`true`). Kaynak bozulması değil, `.gitattributes` `eol=lf`/`core.autocrlf=false` normalizasyonu. Ham snapshot hash'leri ile blob hash'leri ayrı domain.
- **B4 — Kapsam farkı (PASS):** setup commit'inde tanımlı kapsam tam 17 Markdown / 47 link üretir; 23/52 daha geniş kapsam. Tek başına fark tutarsızlık kanıtlamaz; kapsam tanımı farklı.
- **B3 — PDF (PARTIAL):** çıkarım kullanılabilir (67 sayfa); yalnız sayfa 11–12 okundu: Phase 0 amacı tekrarlanabilir/denetlenebilir temel; kapılar Engineering, Learning, Documentation. Tüm PDF incelenmedi.

Dosya değiştirilmedi; runtime testleri NOT RUN. `OC-001 COMPLETE`
