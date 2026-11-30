# Phase 0 - Çalışma alanı ve öğrenme kaydı

Tarih: 2026-11-29. Learning Gate: **PENDING**.
Explain/Trace/Implement/Debug puanları henüz değerlendirilmedi.

Kullanıcı kararı: kod, Git geçmişi, notlar ve agent belgeleri Windows klasöründe;
Python/CUDA/C++ çalıştırma ve ilk doğrulama WSL'de. Windows-native denemeler sonda.
Bu düzen öğrenme gate'lerini veya mevcut environment'ı değiştirmez.

**TEMEL / BİLİNMELİ**

- Dosyanın bulunduğu işletim sistemi ile programın çalıştığı ortam ayrı kavramlar.
  PowerShell Python'u, Linux `promptad-repro` Python'u değildir.
- Kaynak kod paylaşılabilir; Linux environment/derlenmiş binary doğrudan Windows'a
  taşınıp aynı runtime gibi kullanılamaz.
- Git commit kodu kaydeder; environment, config ve data protocol ayrıca gerekir.
- Submodule gitlink belirli upstream revision'ını gösterir. Klasör varlığı veya
  başarısız `git status` sonrası boş çıktı, doğru/clean upstream kanıtı değildir.
- Bu oturumdaki dosya/dokümantasyon düzenlemesi, model veya Linux smoke başarısı değildir.

Agent-assisted iş: kurtarma, boilerplate ve dokümantasyon. Kritik verifier/audit
mantığı değiştirilmedi. Sonraki uygulama/tahmin/debug görevi:
`recovery/NEXT_WORK_PACKAGE.md`. Cold recall ve from-scratch transfer kanıtı açık.

Kullanıcıya sorulacak başlangıç recall başlıkları: aktif Python kimliği, Git
return code vs stdout, submodule parent-repo fallback, code+env+config ayrımı.
Gerçek cevap/uygulama kanıtı olmadan bu nottan skor veya mastery sonucu çıkarma.

## 2026-11-30 uygulama kaydı

Ortam raporu, Python ve C++ temelleri ajan tarafından uygulandı ve test edildi. Kullanıcıya Git hatası ile temiz durum ayrımı ve Debug/Release kullanımı soruldu. Yanıt ve uygulama/hatırlama kanıtı henüz değerlendirilmedi. Öğrenme PENDING.
