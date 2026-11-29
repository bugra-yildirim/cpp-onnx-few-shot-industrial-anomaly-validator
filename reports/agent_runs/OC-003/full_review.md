# Recovered complete worker text - OC-003

Controller assembled text blocks only; no reasoning retained. Original stop-only report is preserved.

I'll read the entry docs and the review draft first.



Taslağı ve zorunlu giriş belgelerini (PROJECT_STATUS, HANDOFF, ADR-0001, WORKSPACE, AGENT_WORKFLOW) okudum. PDF'in tamamını okumadım; yalnızca taslaktaki seçilmiş atıfları değerlendirdim. Taslak PROPOSED'dır.

**1. Mantıksal bağ**
Amaç → üç eşit sonuç → hipotezler → aşama kapıları → WP0.3 zinciri genel olarak tutarlı ve bağımlılık sırası doğru. Zayıf nokta: aşama tablosundaki "gerekli kanıt" çoğu yerde etiket düzeyinde ("R1 with protocol", "R2 decision"); hangi artefaktın, hangi bağımsız komutla üretileceği belirsiz. Ayrıca amaçta "explainable" var ama hiçbir aşamada explainability kabul ölçütü yok. Öğrenme de üç eşit sonuçtan biri olmasına rağmen aşama çıktılarına somut olarak bağlanmamış.

**2. Maddi boşluklar (sıralı)**
1. **Donanım/asset go-no-go — şimdi karar, ölçüm sonra.** 4 GB VRAM bir kısıt; tam model sığmazsa hangi fallback ve hangi durma kuralı geçerli olacak? Pilot öncesi bu karar yoksa 1A kapısı belirsiz kalır. Toleranslar ölçümle ertelenebilir.
2. **Seçim embedding'i ve leakage sınırı — şimdi karar.** Hangi katman/normalizasyon, Full/Lite arasında aynı support manifesti kullanılacak mı? Bu netleşmezse RQ2–RQ4 karşılaştırmaları confounded olur.
3. **Deployment sözleşmesi — semantik şimdi, tolerans sonra.** Çıktı katmanları/şekiller, preprocessing'in graph dışı kalması, skor/füzyon/interpolasyon ve artefakt sürümlemesi export'tan önce tanımlanmalı. Sayısal toleranslar ölçülmeli; uydurulmamalı.
4. **Explainability ve öğrenme kabulü — şimdi karar.** "Explainable" için hangi çıktı/kanıt kabul edilecek? Learning Gate'te kim, hangi artefaktla, hangi asgari kanıtla karar verecek? Skor iddiası üretilmemeli.
5. **WP0.3 test zemini — şimdi karar.** `stdlib unittest` mi proje pytest mi, host-only mı Linux mu? Bu seçim WP0.6/WP0.4'ü farkında olmadan önceden belirlememeli. Kategori/seed/bütçe ise pilot sonrası ertelenebilir; ancak onaylayıcı karşılaştırmadan önce ön-kayıt zorunlu olmalı.

**3. WP0.3 anlamlı mı?**
Evet: küçük, deterministik, gerçek bir sınırı olan ve model/dataset gerektirmeyen bir ilk kod denemesi. Ancak kabul, worker'ın kendi yazdığı testlere dayanamaz. Bağımsızlık için: controller dağıtımdan önce kabul oracle'ını ve worker'a göstermediği fixture'ları yazmalı; ayrı bir acceptance komutu/inceleyici temiz bir fixture üzerinde çalıştırmalı; eksik Git, timeout, wrong SHA, dirty tree ve parent-repo fallback negatifleri failing-first gösterilmeli; diff/hash ve upstream değişmezliği kanıtlanmalı. Kullanıcı, learning PASS'ten önce Git kimliği/fallback tahmini ve küçük debug/transfer görevi yapmalı. Engineering ve learning sonuçları ayrı raporlanmalı.

**4. Kapı zayıflaması**
Taslak açıkça kapı kapatmıyor, Phase 1 başlatmıyor ve ADR'leri koruyor. Yine de üç prosedürel risk var: host-only kontrolün Linux kanıtı yerine geçtiği izlenimi; "as resources allow" ve koşullu aircraft demo ifadelerinin zorunlu asgari kapsamı aşındırması; worker'ın acceptance case'lerini "scaffold" etmesinin örtük self-approval'a dönüşmesi. Mimari/protokol/öğrenme kapıları kasıtlı olarak zayıflatılmamış; risk uygulama disiplininde.

**5. Öneri**
WP0.3 dağıtımından önce controller'a ait, worker'dan bağımsız acceptance oracle'ını ve held-out fixture'ları

...ve host/Linux etiketli kanıt ayrımını bu pakete bağlayın.

**Sonuç:** Taslak yönü doğru; şimdi karar gerektiren dört nokta (donanım go-no-go kuralı, seçim/leakage sözleşmesi, deployment semantiği, explainability + öğrenme kabul artefaktı) açıkken 1A'ya geçilmemeli. WP0.3 uygundur, koşulu bağımsız oracle ve held-out negatif fixture'lardır. Kapı zayıflaması yok; disiplin riski var. Hiçbir model/GPU/kapı sonucu doğrulanmış sayılmadı.

OC-003 COMPLETE
