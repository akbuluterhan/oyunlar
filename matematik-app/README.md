# Kim Korkar Matematikten? Android ve iOS uygulaması

Uygulamanın tek kaynağı `../matematik/` klasörüdür. Bu klasör onu [Capacitor](https://capacitorjs.com) ile
Android (`android/`) ve iOS (`ios/`) yerel uygulamalarına sarar. Bir soruyu değiştirmek için
`matematik/index.html` dosyasını düzenlemek yeter; iki telefon uygulaması da aynı kodu kullanır.

## Android

**Hazır APK:** Depoda `main` dalına her gönderimde GitHub Actions APK'yı derler.
- Depo → **Releases** → "Kim Korkar Matematikten? (Android)" → `atlas-matematik.apk` dosyasını telefona indir.
- Dosyaya dokun. Telefon "bilinmeyen kaynaklardan yükleme" izni isterse Chrome'a (veya Dosyalar'a) bu izni ver, sonra **Yükle**.

**Kendin derlemek istersen** (Android Studio ve JDK 21 gerekir):

```bash
npm install
npm run android   # web dosyalarını kopyalar, eşitler ve Android Studio'yu açar
```

Android Studio'da telefonu USB ile bağla ve ▶ (Run) düğmesine bas.

## iPhone

iOS uygulaması derlemek için **Mac ve Xcode** şarttır (Apple'ın kuralı).

```bash
npm install
npm run ios       # web dosyalarını kopyalar, eşitler ve Xcode'u açar
```

Xcode'da:
1. Sol üstte **App** projesini seç → **Signing & Capabilities** → **Team** kısmına kendi Apple kimliğini ekle.
2. Gerekirse **Bundle Identifier**'ı benzersiz yap (ör. `com.soyadin.atlasmatematik`).
3. iPhone'u kabloyla bağla, cihazı seç, ▶ düğmesine bas.
4. İlk açılışta iPhone'da: Ayarlar → Genel → VPN ve Cihaz Yönetimi → geliştiriciye güven.

Ücretsiz Apple kimliğiyle yüklenen uygulama 7 gün sonra yeniden yüklenmelidir. Kalıcı kurulum için
Apple Developer Program (yıllık ücretli) ve TestFlight gerekir.

**Mac yoksa:** iPhone'da Safari ile web sürümünü açıp Paylaş → **Ana Ekrana Ekle** de. Uygulama ikonla
ana ekrana gelir, tam ekran ve internetsiz çalışır.

## Notlar

- Capacitor 7 kullanılıyor (Node 20+ ile çalışır).
- İkon ve açılış ekranı kaynakları `assets/` içinde; değiştirince `npx capacitor-assets generate` çalıştır.
