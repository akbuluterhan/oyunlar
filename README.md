# Oyunlar

Tarayıcıda oynanan, kurulum gerektirmeyen oyunlar. Ana sayfa (`index.html`) tüm oyunlara bağlantı verir.

Adres (GitHub Pages açıkken): https://akbuluterhan.github.io/oyunlar/

## Ada Learns

`ada/index.html` tek dosyadır. 4 yaşındaki Ada için İngilizce renk, şekil ve sayı oyunu. Okuma gerektirmez, her şey resim ve ses. Telefon yatay tutulur.

- Başlangıçta 5 büyük düğme: **renkler**, **şekiller**, **sayılar**, **toplama/çıkarma** ya da **hepsi karışık**.
- Toplama/çıkarma: 1–5 arası sayılarla ("What is two plus three?", "Five take away two. How many are left?"). Sayıların altında elmalar var, çıkarmada götürülenlerin üstü çizili. Ayarlardan sadece toplama seçilebilir.
- Her soruda 3 seçenek var. Soru İngilizce sesli sorulur ("Find red!", "Where is the circle?", "Find number five!"). Sarı **hoparlör** düğmesi soruyu tekrar söyler.
- Yanlış seçimde kart sallanıp soluklaşır ve ne olduğu söylenir ("That's blue. Find red!"), sonra soru tekrarlanır. Ceza yok.
- Doğru cevapta konfeti, kelime bir kez daha söylenir ("Red!", "Three plus two is five!"), sonra Ada'nın avatarı çıkar ve yanındaki hayvan arkadaş kendi sesini çıkarır (havlama, miyav, kükreme, balina şarkısı...). Sesli övgü ("Great job!" vb.) yok.
- Her tur bitince sürpriz: yeni bir **hayvan arkadaş** gelir ve kalır. Sıra: tek boynuzlu at Sparkle, köpek Buddy, kaplan Stripes, balina Bubbles, kedi Kitty, yunus Splash, tavşan Hoppy, panda Bamboo, aslan Leo, fil Ellie, penguen Pip, baykuş Hoot, zürafa Gigi, maymun Momo, kurbağa Ribbit, kaplumbağa Shelly (16 arkadaş). Daha önce kazanılanlar korunur; sıradaki her zaman listede henüz kazanılmamış ilk hayvandır. Gelince kendi sesini çıkarır ve adı bir kez İngilizce söylenir ("A tiger!"). Başlangıç ekranında hepsi Ada'nın altında durur. Hangisine dokunulursa o seçilir ve konuşur; oyunda sadece seçilen arkadaş Ada'nın yanında görünür (sağ üstte ve kutlamalarda). Yeni kazanılan arkadaş otomatik seçilir. Ayarlardan sıfırlanabilir.
- Oyun sırasında avatar sağ üstte durur, üstte yıldızlar doldukça tur ilerler. Tur bitince büyük kutlama.
- **Ayarlar** (başlangıç ekranında sağ alttaki dişli, ebeveyn için): Ada'nın fotoğrafını avatar yap (sadece telefonda saklanır), sayılar 1–5 ya da 1–10, tur 5 ya da 10 soru, ses testi.

Ses telefonun metin okuma motorundan gelir (Android'de Google). Uygulamanın tamamı İngilizce: sorular, övgüler, ayarlar.

**Android uygulaması (APK):** `ada/android/` içinde, Gradle'sız küçük bir WebView sarmalayıcı. Oyunu telefonun içine koyar (internetsiz çalışır), yatay ve tam ekran açılır, konuşmayı Android'in kendi metin okuma motoruyla yapar.

```
SDK=/android/sdk PHOTO=/yol/ada.jpg ada/android/build.sh
```

`PHOTO` verilirse o fotoğraf hem varsayılan avatar hem uygulama ikonu olur. Fotoğraf depoya konmaz, sadece APK'nın içine girer. Güncellemeyi eski uygulamanın üstüne kurmak için aynı imza anahtarı (`KEYSTORE`) gerekir.

## Matematik Adası

2. sınıf matematik müfredatını (MEB Türkiye Yüzyılı Maarif Modeli) oyunla tekrar etmek için macera oyunu. 6 ada (tema), 26 bölüm (konu) ve 6 boss: doğru cevaplar canavarlara vurur, altınlarla Atlas'a kostüm alınır. Arena modu ve veli bölümü var.

- Web / PWA: `matematik/` (iPhone'da Safari → Paylaş → Ana Ekrana Ekle; Android'de Chrome → Ana ekrana ekle)
- Android ve iOS uygulaması: `matematik-app/` (kurulum için o klasördeki README)
- Müfredat ve konuların eşlemesi: `matematik/MUFREDAT.md`

## Bilgi Arenası

`bilgiarena/index.html` tek dosyadır. Yukarıdan bakışlı arena dövüş oyunu, ama eğitici.

- Üstte bir soru çıkar; arenaya 4 cevap kristali dağılır. Rakip çeteyle savaşırken **doğru kristali** topla.
- Doğru cevap: puan, +20 can ve süper gücün dolar. Yanlış kristal: can kaybı ve seri sıfırlanır.
- Her 5 doğru cevapta seviye atlanır; sorular zorlaşır, rakipler çoğalır.
- **4 kahraman:** Kıvılcım (ateş saçlı, hızlı, ateş çemberi), Kaya (dev eldivenli, yer sarsıntısı), Bulut (uzun menzil, iyileşme + yavaşlatma), Volt (zincir şimşek).
- **Rakip çete:** Yumruk (koşup vurur), Sapan (uzaktan taş atar), Dev (yavaş ama çok güçlü, 2. seviyeden sonra).
- **Elenince oyun bitmez:** "ELENDİN!" yazısı çıkar, 10 saniye yerde yatarsın, sonra ortada yeniden doğarsın (2,5 saniye korumalı). Puanın ve soruların durur.
- **Maç süresi:** 3 dakika, 5 dakika ya da süresiz. Duraklat menüsünden maçı istediğin an bitirebilirsin.
- **Dersler:** Matematik, İngilizce, Başkentler, Fen, Karışık.
- Çalılara saklanınca rakipler seni göremez. Maç sonunda yanlış yaptığın sorular doğru cevaplarıyla listelenir.

**Klavye:** WASD / ok tuşları yürü · fare ile nişan + tıkla ateş · Boşluk en yakın rakibe ateş · E / Shift süper · P duraklat

**Telefon:** Sol tarafta parmağını sürükle, sağdaki ATEŞ ve SÜPER tuşları.

**Android uygulaması (APK):** `bilgiarena/BilgiArenasi.apk` dosyasını telefona indir ve aç. Android 7.0 ve üstü. İnternet gerekmez, yatay ekranda tam ekran açılır. Telefon "bilinmeyen uygulama" uyarısı verirse, dosyayı açtığın uygulamaya (Chrome, Dosyalar) **Bu kaynaktan izin ver** de. APK'yı yeniden üretmek için: `python3 bilgiarena/android/build.py` (Java 17+ ve Python Pillow gerekir, Android SDK gerekmez).

## Küp Atölyesi

`kupler/index.html` tek dosyadır. "Şekil kaç küpten oluşur?" sorularını 3 boyutlu incelemek için.

- Şekli fareyle sürükleyerek çevir, tekerlekle yakınlaştır. Hazır bakışlar: kitaptaki gibi, önden, üstten, soldan, sağdan, arkadan.
- **Ayır:** küpleri birbirinden uzaklaştırır, her küp tek tek görünür. **Katlar:** üst katları gizler.
- **Resimde saklı kalan küpler:** kitaptaki açıdan görünmeyen küpleri mavi yapar.
- **Sütun sayıları:** üstten bakıp her sütunun kaç katlı olduğunu yazar ve toplar.
- **Say / Küp ekle / Küp sil:** küplere tıklayarak say ya da kendi şeklini kur.
- **Yeni soru üret:** Kolay, Orta ya da Zor seç. Uygulama rastgele bir şekil kurar ve kitaptaki gibi dört şık sunar. Orta ve Zor sorularda resimde saklı kalan küpler bulunur. Yanlış şıklardan biri her zaman "yalnızca görünen küpleri saymak"tır.
- **Önce cevapla, sonra incele:** açıkken şekil cevaptan önce çevrilemez, sadece küplere tıklanarak sayılabilir. Yanlış cevapta saklı küpler mavi gösterilir.
- Hazır şekiller: Soru 15 (Deneme 1, kitaptaki şıklarla), Merdiven, Kale, Çukur, Boş.
- **Kitaptan fotoğraf:** yapamadığın sorunun fotoğrafını çek, seç, sürükle-bırak ya da yapıştır. Fotoğraf sahnenin köşesinde durur (büyütülür, tam ekran açılır, gizlenir).
- **Fotoğraftan çiz (Claude):** fotoğraf yüklenince Claude şekli fotoğraftaki gibi, küplerin renkleriyle çizer; kitaptaki şıkları da okuyup soruyu dört şıkla sorar. Resimde görünmeyen destek küpleri gri çizilir. Bunun için bir kere "Claude ayarı"na Anthropic API anahtarı girilir (platform.claude.com → API Keys). Anahtar sadece o cihazda saklanır; her çizimde fotoğraf Anthropic'e gönderilir ve hesaptan birkaç sent düşer. Anahtar yoksa ya da çizim yanlışsa şekil ızgaradan elle kurulur: her kareye dokundukça o sütundaki küp sayısı artar (sağ tık geri alır). Fotoğraf ve şekil sadece bu cihazda saklanır.
- **Renkli küpler:** küpler kitaptaki gibi her biri ayrı renkte. "Boya" aracıyla bir küpün rengi değiştirilir. "Yüz renkleri" seçilirse eski görünüm gelir (ön kırmızı, üst yeşil, yan sarı).

## Küp Atölyesi: Android uygulaması

`kupler-app/android/` klasörü Küp Atölyesi'ni internetsiz çalışan bir Android uygulamasına sarar (paket adı `io.github.akbuluterhan.kupler`). Three.js, Baloo 2 yazı tipi ve Anthropic SDK'sı (`anthropic-sdk.js`, tarayıcı için paketlenmiş) `kupler/` içinde durur, uygulamaya gömülür. İnternet sadece "Fotoğraftan çiz" için gerekir. "Fotoğraf yükle"ye dokununca galeri, dosyalar ya da kamera açılır.

GitHub Actions her gönderimde paketi derler: **Actions → Küp Atölyesi Android → son çalışma → Artifacts** altında `kupler-N` zip'i iner (`.apk` telefona kurmak için, `.aab` Play Console için).

**Telefona tek bağlantıyla kurmak:** main dalına her gönderimden sonra en yeni APK şuraya konur:
https://github.com/akbuluterhan/oyunlar/releases/download/kupler-son/kupler.apk
Telefonda bu bağlantıyı aç, indir, dosyaya dokun. İlk seferde Android "bilinmeyen kaynaklardan yükleme" izni ister.

**İmza:** `KUPLER_KEYSTORE_BASE64` ve `KUPLER_KEYSTORE_PASSWORD` secret'ları yoksa paket her derlemede farklı bir debug anahtarıyla imzalanır. Telefonda çalışır, ama yeni sürümü eskisinin üstüne kurmak için önce eskisini silmek gerekir (kayıtlı fotoğraf da silinir). Sabit bir anahtar için bu iki secret'ı ekle (Vırak'taki gibi, anahtar takma adı `upload`).

## Yıldız Kalkanı

`yildiz/index.html` tek dosyadır. Eski Atari oyunları tarzında dikey uzay atış oyunu.

- Parmağını ekranın herhangi bir yerine koy ve sürükle. Gemi kendiliğinden ateş eder.
- Düşmanlar dalgalar halinde gelir: dalan pembe okçular, zikzak çizen camgöbeği böcekler, ateş eden yeşil uçan daireler, vurunca ikiye bölünen göktaşları.
- Her 5. dalgada ana gemi gelir; canı yarıya inince öfkelenir.
- **P** ateş gücü (4 seviye), **S** 10 saniyelik kalkan, **B** bomba (ekrandaki mermileri siler), **+** fazladan can.
- Vurulunca ateş gücü bir seviye düşer. 3 canla başlarsın, en fazla 5 can.

**Klavye:** ok tuşları / WASD hareket · P veya Esc duraklat

## Demir Kafa

`demirkafa/index.html` tek dosyadır. Yan kaydırmalı aksiyon platform oyunu. Baretli inşaat işçisi Demir Kafa, deli bilimci Dr. Balçık'ın yeşil mutantlarını temizliyor.

- **3 bölüm:** Gökdelen Çatıları, Metro Tünelleri, Balçık Fabrikası (sonunda boss dövüşü)
- **3 silah:** Perçin tabancası (sınırsız), Çivi saçar (pompalı tüfek gibi), Kaynak ışını (düşmanları deler)
- Kart anahtarını bul, çıkış kapısına ulaş. Kontrol noktaları, kırılabilir kasalar, patlayan variller var.
- Kafesteki kedileri kurtar (+500). 100 cıvata = +1 can. Düşmanların üstüne zıplayıp ezebilirsin.

**Klavye:** ← → / A D yürü · Boşluk / ↑ zıpla · X / J ateş · C / Q silah değiştir · ↓ + zıpla platformdan in · P duraklat · M ses

**Telefon:** Ekrandaki tuşlar. Yatay tutmak daha rahat.

## Vırak

Android telefonda (tarayıcıda) oynanan kurbağa oyunu. `virak/index.html` tek dosyadır.

- Ekrana dokun: kurbağa dilini oraya fırlatır. Sinek, güve, yusufçuk yakala.
- Ateş böceği (sarı, parlayan): 50 puan ve +1 can.
- Sarı-siyah arıyı yeme: can kaybedersin.
- Kırmızı eşek arısı bir nilüferin üstünde uyarı verip dalar. Başka nilüfere dokunarak zıpla ve kaç.
- Açlık çubuğu boşalırsa can gider. Arka arkaya yakaladıkça çarpan artar (en fazla x5).

## Vırak: Google Play Store

`virak-app/android/` klasörü oyunu çevrimdışı, tam ekran çalışan bir Android uygulamasına sarar (paket adı `io.github.akbuluterhan.virak`).
GitHub Actions her gönderimde paketi derler: **Actions → Android paketi → son çalışma → Artifacts** altında `virak-N` zip'i iner. İçinde:

- `virak-N.aab`: Play Console'a yüklenecek paket.
- `virak-N.apk`: Telefona doğrudan kurup denemek için.

**Play için imza:** Depoda Settings → Secrets and variables → Actions → New repository secret ile iki secret ekle:
`VIRAK_KEYSTORE_BASE64` ve `VIRAK_KEYSTORE_PASSWORD`. Bunlar yoksa paket debug anahtarıyla imzalanır; telefonda çalışır ama Play kabul etmez.

**Mağaza için hazır dosyalar:** `virak-app/play-store/` (512 simge, 1024x500 tanıtım görseli, 3 ekran görüntüsü).
Gizlilik politikası: https://akbuluterhan.github.io/oyunlar/gizlilik.html

## Telefonda açmak

Android'de Chrome ile aç, sağ üstteki menüden **Ana ekrana ekle** de. Oyun ikonuyla ana ekrana gelir ve tam ekran açılır.

**GitHub Pages'i açmak (bir kere):** Depo → Settings → Pages → Source: "Deploy from a branch", Branch: `main`, klasör: `/ (root)` → Save. Bir iki dakika içinde adres çalışır.
