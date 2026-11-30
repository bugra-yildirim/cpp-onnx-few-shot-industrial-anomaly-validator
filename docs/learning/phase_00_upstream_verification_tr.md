# WP0.3 - Upstream doğrulama öğrenme kaydı

Tarih: 2026-11-30. Durum: PENDING; puan veya mastery sonucu yok.

Kullanıcı ilk iş paketinin tamamlanmasını onayladı. Kritik doğrulama mantığının
uygulanmasından önce şu mini alıştırma soruldu; henüz yanıt/deneme kaydı yok:

1. Boş bir third_party/PromptAD klasöründe git rev-parse HEAD hangi repository'yi
   bulabilir?
2. returncode=128 ve boş stdout neden clean kanıtı değildir?
3. classify_git_result(returncode, stdout) için başarılı temiz/kirli ve başarısız
   komut durumlarını dictionary ile ayıran küçük bir Python denemesi yap.

Yanıt beklerken yalnızca test/fixture iskeleti hazırlanabilir. Tam kritik çözüm
verilmedi; kullanıcı kodu/yanıtı adına örnek kanıt üretilmedi. Explain/Trace/
Implement/Debug, transfer ve sonraki cold recall değerlendirilmedi.

Güncelleme: Kullanıcı “önerdiğinle devam et yetki sence” diyerek mühendislik
uygulamasını devretti. Bu, kullanıcı denemesi veya mastery kanıtı değildir.
Devam istendiğinde agent-led uygulama yapılabilir; öğrenme borcu/değerlendirmesi
PENDING kalır. Aynı yetki tekrar sorulmaz. Sonrasında kullanıcı ara istedi;
aktif fixture görevi durduruldu ve henüz verifier/test kodu oluşmadı.

Son karar: Kodlama ve testler bu sohbet üzerinden Codex ile yapılacak; Evren
yalnızca ayrıca kararlaştırılan isteğe bağlı inceleme için korunuyor. Plan v2 ve
ADR-0003 güncellendi. Kullanıcı “başla” demeden uygulama başlamayacak. Mühendislik
yetkisi korunuyor; önceki mini alıştırma tekrar şart koşulmayacak ve öğrenme
kanıtı olmadan PASS/puan verilmeyecek.

Uygulama sonucu: Kullanıcının “devam edelim” talebiyle WP0.3 mühendislik kısmı
doğrudan Codex tarafından tamamlandı. 18 Linux testi, önceden hazırlanmış 12
kara kutu senaryosu ve gerçek upstream doğrulaması başarılı. Bu sonuçlar kullanıcı
implementasyonu/Debug becerisi kanıtı değildir. Explain/Trace/Implement/Debug,
transfer ve cold recall hâlâ PENDING; puan verilmedi. Mühendislik kanıtları:
reports/phase_00/wp0_3_verifier_2026-11-30/README.md.
