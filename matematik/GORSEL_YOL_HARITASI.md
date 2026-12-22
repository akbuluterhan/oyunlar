# Matematik Adası: Görsel Yol Haritası

Amaç, oyunu "düz çizim + emoji" görünümünden canlı ve tutarlı bir çizgi film görünümüne taşımak. Bunu
yaparken eski telefonlarda da akıcı kalmalı ve internetsiz çalışmalı.

Her aşama ayrı bir PR olarak gelir. Birleşince **Kontrol APK** ile telefonda denenir, geri bildirime
göre ince ayar yapılır, sonra sıradaki aşamaya geçilir.

Boyut: **K** küçük (1 oturum), **O** orta (2-3 oturum), **B** büyük (birkaç oturum).

## Tamamlanan

- [x] Tüylü canavarlar: ayrı ayrı sallanan tüy tutamları ve gövde dokusu.
- [x] Parça parça hareket: canavar nefes alır, kollar, kanatlar ve boynuzlar oynar, gözler bakar. Atlas'ın pelerini, başı ve kolu hareket eder.
- [x] Canvas efekt motoru: alev, kor, duman, kıvılcım, ışık, dallanan şimşek.
- [x] Yürüyen Ateş ve Elektro Şok yeniden yapıldı.

## Aşama 1: Savaş efektlerini tamamlamak (K-O)

Savaş, çocuğun en çok baktığı ekran. Önce burası bitsin.

- [ ] **Kar Fırtınası** canvas ile: dönen kar tanecikleri, buz kristalinin büyümesi, canavarın üstünü kırağı kaplaması, buz kırılması.
- [ ] **Normal saldırı** asaya göre değişsin (yıldız, şimşek, ateş, buz, gökkuşağı): emoji mermi yerine parlayan mermi, iz ve asaya özel vuruş patlaması.
- [ ] **Vuruş geri bildirimi:** canavarın vurulduğu yerde beyaz parlama, kısa ağır çekim (hit-stop), ince ekran sarsıntısı.
- [ ] **Canavar yenilince:** tüyleri savrulan devrilme, yıldızlar ve toz canvas ile, altın paraların saçılıp sayaca uçması.
- [ ] **Yanlış cevapta:** canavarın itişinde toz ve hız çizgileri, Atlas'ın sendelemesi.
- [ ] **Performans koruması:** Veli ekranında "Düşük grafik" seçeneği. Kare hızı düşerse parçacık ve tüy sayısı kendiliğinden azalsın.

## Aşama 2: Karakterler (O-B)

- [ ] **Atlas'ın gövdesi başıyla aynı tarzda olsun.** Şu an baş yumuşak gölgeli bir portre, gövde ise düz vektör çizim; bu uyumsuzluk "karton" hissini artırıyor. Gövde, kıyafetler ve pelerin gölge, ışık ve kumaş kıvrımlarıyla yeniden çizilecek.
- [ ] **Atlas'ın pozları:** zafer sevinci, üzülme, şaşırma, koşarak gelme. Asa savurma hareketi daha akıcı olacak.
- [ ] **Dostlar** (köpek, kedi, baykuş, dinozor, ejderha) canavarlar gibi tüylü ve parça parça hareketli olacak: kuyruk, kulak, nefes alma.
- [ ] **Canavar ifadeleri:** soru gelince düşünme, kızma, korkma, acıyla gözlerini kısma. Duruma göre ağız ve kaş değişecek.
- [ ] **Adaya özel canavar malzemesi:** volkanda lav çatlakları ve kor, gölde ıslak parlaklık ve damla, bulut adasında yarı saydam pamuk tüy, kalede zırh parçaları.
- [ ] **Boss'lar:** daha büyük ve ayrıntılı gövde, aura, pelerin ya da taht, giriş sahnesi (yakın çekim ve isim kartı).

## Aşama 3: Dünya ve haritalar (O-B)

- [ ] **Emojileri kendi çizimlerimizle değiştirmek.** Oyunda yaklaşık 150 emoji var (konu simgeleri, ağaçlar, deniz canlıları, dükkân eşyaları). Emojiler her telefonda farklı görünüyor (Samsung, Xiaomi ve iPhone'da başka başka çizimler). Hepsi tek tarzda SVG simgelere dönecek. En çok göze batan ada haritasıyla başlanacak.
- [ ] **Canlı deniz:** haritada dalgalanan su, kıyı köpüğü, yüzen balıklar ve kayıklar.
- [ ] **Savaş arka planı katmanlı (paralaks):** uzak dağlar, kayan bulutlar, adaya özel hareketli süsler (volkan dumanı, çöl serabı, göl yansıması).
- [ ] **Ana ekran:** düz mavi desen yerine hafif hareketli bir ada manzarası.
- [ ] **Işık ve hava:** adaya göre gün batımı, sis, kar; boss savaşında kararan gökyüzü.

## Aşama 4: Geçişler ve ödül anları (K-O)

- [ ] Ekranlar arasında yumuşak geçişler: harita yakınlaşması, savaşa dalış.
- [ ] Yıldız kazanma, rozet ve gizemli ödül açılışında parlama, konfeti, sandık açılma animasyonu.
- [ ] Gemi yolculuğu sahnesinde dalga, köpük ve rüzgârda dalgalanan yelken.
- [ ] Düğmelere basınca küçük esneme ve ışık geri bildirimi.

## Aşama 5: Dışarıdan destek gerekirse (isteğe bağlı)

Kod ve çizimle yapılabilecekleri Claude yapar. Şunlar ise bir insan illüstratör ya da hazır varlık gerektirir:

- Elle çizilmiş, resim kitabı kalitesinde arka planlar ve karakterler.
- Rive ile kemikli karakter animasyonu: oynatıcısı ücretsiz (MIT), karakteri birinin çizmesi gerekir.
- Kenney.nl gibi CC0 lisanslı ücretsiz görsel paketleri.

## Kurallar

- Her şey internetsiz çalışır. Dış kütüphane eklenirse dosyası depoya konur, CDN kullanılmaz.
- Hedef: orta seviye bir Android telefonda savaş sırasında akıcı 60 kare/saniye; eski telefonda en az 30.
- Ekran hareketini azaltma tercihi açık olan cihazlarda süs animasyonları kapanır.
- Her PR'da önce/sonra ekran görüntüsü olur.
