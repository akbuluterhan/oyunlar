#!/usr/bin/env python3
"""Bilgi Arenası için Android APK'sı üretir (Android SDK gerektirmez).

Gerekenler: Java 17+ (javac, keytool), Python 3 + Pillow, internet (Maven Central ve Google Fonts).
Çalıştır:  python3 bilgiarena/android/build.py
Çıktı:     bilgiarena/BilgiArenasi.apk

Araçlar: Android API stub'ları ve dx (dex derleyici) ile apksig (imzalama) Maven Central'dan indirilir.
AndroidManifest.xml ve resources.arsc ikili biçimleri bu betikte yazılır.
İmza anahtarı bilgiarena/android/.keystore/ altında tutulur (depoya girmez). Aynı anahtarla
imzalanan yeni sürümler eskisinin üstüne kurulur; anahtar kaybolursa uygulamayı silip yeniden kurmak gerekir.
"""
import io, os, re, struct, subprocess, sys, shutil, tempfile, urllib.request, zipfile
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
GAME = os.path.dirname(HERE)
OUT = os.path.join(GAME, "BilgiArenasi.apk")
CACHE = os.path.join(HERE, ".cache")
KEYDIR = os.path.join(HERE, ".keystore")
PKG, LABEL, VCODE, VNAME = "com.akbuluterhan.bilgiarena", "Bilgi Arenası", 2, "1.1"
MIN_SDK, TARGET_SDK = 24, 34  # Android 7.0+: yalnız v2 imza yeterli
M = "https://repo1.maven.org/maven2/"
LIBS = {
    "android.jar": M + "com/google/android/android/4.1.1.4/android-4.1.1.4.jar",
    "dx.jar": M + "com/jakewharton/android/repackaged/dalvik-dx/16.0.1/dalvik-dx-16.0.1.jar",
    "apksig.jar": M + "com/android/tools/build/apksig/2.3.0/apksig-2.3.0.jar",
}
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60).read()


def lib(name):
    p = os.path.join(CACHE, name)
    if not os.path.exists(p):
        os.makedirs(CACHE, exist_ok=True)
        open(p, "wb").write(get(LIBS[name]))
    return p


def run(*cmd):
    subprocess.run(cmd, check=True)


# ---------- ikili XML (AXML) ----------
def string_pool(strings):
    offs, data = [], b""
    for s in strings:
        offs.append(len(data))
        u = s.encode("utf-16-le")
        data += struct.pack("<H", len(u) // 2) + u + b"\0\0"
    data += b"\0" * (-len(data) % 4)
    hdr = 28
    start = hdr + 4 * len(strings)
    body = b"".join(struct.pack("<I", o) for o in offs) + data
    return struct.pack("<HHIIIIII", 1, hdr, hdr + len(body), len(strings), 0, 0, start, 0) + body


ANDROID_NS = "http://schemas.android.com/apk/res/android"
ATTR = {"theme": 0x01010000, "label": 0x01010001, "icon": 0x01010002, "name": 0x01010003,
        "exported": 0x01010010, "screenOrientation": 0x0101001E, "configChanges": 0x0101001F,
        "minSdkVersion": 0x0101020C, "versionCode": 0x0101021B, "versionName": 0x0101021C,
        "targetSdkVersion": 0x01010270, "hardwareAccelerated": 0x010102D3}
T_REF, T_STR, T_DEC, T_HEX, T_BOOL = 0x01, 0x03, 0x10, 0x11, 0x12


def axml(tree):
    """tree: (etiket, [(ad, tür, değer), ...], [çocuklar]). 'android:' önekli adlar çerçeve özniteliğidir."""
    attrs_used, others = [], []

    def walk(n):
        tag, attrs, kids = n
        others.append(tag)
        for name, t, v in attrs:
            if name.startswith("android:"):
                attrs_used.append(name[8:])
            else:
                others.append(name)
            if t == T_STR:
                others.append(v)
        for k in kids:
            walk(k)
    walk(tree)
    res_names = sorted(set(attrs_used), key=lambda a: ATTR[a])
    strings = res_names + ["android", ANDROID_NS]
    for s in others:
        if s not in strings:
            strings.append(s)
    idx = strings.index
    NONE = 0xFFFFFFFF
    chunks = [string_pool(strings)]
    chunks.append(struct.pack("<HHI", 0x0180, 8, 8 + 4 * len(res_names)) + b"".join(struct.pack("<I", ATTR[a]) for a in res_names))
    chunks.append(struct.pack("<HHIIIII", 0x0100, 16, 24, 1, NONE, idx("android"), idx(ANDROID_NS)))

    def emit(n):
        tag, attrs, kids = n
        rows = []
        for name, t, v in attrs:
            ns = name.startswith("android:")
            key = name[8:] if ns else name
            if t == T_STR:
                raw, data = idx(v), idx(v)
            elif t == T_BOOL:
                raw, data = NONE, NONE if v else 0
            else:
                raw, data = NONE, v
            rows.append(((ATTR[key] if ns else 0), struct.pack("<IIIHBBI", idx(ANDROID_NS) if ns else NONE, idx(key), raw, 8, 0, t, data)))
        rows.sort(key=lambda r: r[0])  # Android öznitelikleri kaynak kimliğine göre sıralı bekler
        body = struct.pack("<IIHHHHHH", NONE, idx(tag), 20, 20, len(rows), 0, 0, 0) + b"".join(r[1] for r in rows)
        chunks.append(struct.pack("<HHIII", 0x0102, 16, 16 + len(body), 1, NONE) + body)
        for k in kids:
            emit(k)
        chunks.append(struct.pack("<HHIIIII", 0x0103, 16, 24, 1, NONE, NONE, idx(tag)))
    emit(tree)
    chunks.append(struct.pack("<HHIIIII", 0x0101, 16, 24, 1, NONE, idx("android"), idx(ANDROID_NS)))
    body = b"".join(chunks)
    return struct.pack("<HHI", 3, 8, 8 + len(body)) + body


ICON_ID = 0x7F010000


def manifest():
    activity = ("activity", [
        ("android:name", T_STR, PKG + ".MainActivity"),
        ("android:exported", T_BOOL, True),
        ("android:screenOrientation", T_DEC, 6),          # sensorLandscape
        ("android:configChanges", T_HEX, 0x0DA0),         # orientation|keyboardHidden|screenSize|screenLayout|smallestScreenSize
        ("android:theme", T_REF, 0x0103000A),             # Theme.Black.NoTitleBar.Fullscreen
    ], [("intent-filter", [], [
        ("action", [("android:name", T_STR, "android.intent.action.MAIN")], []),
        ("category", [("android:name", T_STR, "android.intent.category.LAUNCHER")], []),
    ])])
    return axml(("manifest", [
        ("android:versionCode", T_DEC, VCODE), ("android:versionName", T_STR, VNAME), ("package", T_STR, PKG),
    ], [
        ("uses-sdk", [("android:minSdkVersion", T_DEC, MIN_SDK), ("android:targetSdkVersion", T_DEC, TARGET_SDK)], []),
        ("uses-permission", [("android:name", T_STR, "android.permission.INTERNET")], []),
        ("application", [("android:label", T_STR, LABEL), ("android:icon", T_REF, ICON_ID),
                         ("android:hardwareAccelerated", T_BOOL, True)], [activity]),
    ]))


# ---------- resources.arsc: tek kaynak, drawable/icon ----------
def arsc(icon_path):
    gpool = string_pool([icon_path])
    tpool, kpool = string_pool(["drawable"]), string_pool(["icon"])
    spec = struct.pack("<HHIBBHI", 0x0202, 16, 20, 1, 0, 0, 1) + struct.pack("<I", 0)
    config = bytearray(64)
    struct.pack_into("<I", config, 0, 64)
    struct.pack_into("<H", config, 14, 640)  # xxxhdpi
    entries = struct.pack("<HHI", 8, 0, 0) + struct.pack("<HBBI", 8, 0, T_STR, 0)
    thdr = 20 + 64
    ttype = struct.pack("<HHIBBHII", 0x0201, thdr, thdr + 4 + len(entries), 1, 0, 0, 1, thdr + 4) + bytes(config) + struct.pack("<I", 0) + entries
    phdr = 288
    name = PKG.encode("utf-16-le").ljust(256, b"\0")
    pbody = tpool + kpool + spec + ttype
    pkg = struct.pack("<HHII", 0x0200, phdr, phdr + len(pbody), 0x7F) + name + struct.pack("<IIIII", phdr, 0, phdr + len(tpool), 0, 0) + pbody
    body = gpool + pkg
    return struct.pack("<HHII", 2, 12, 12 + len(body), 1) + body


# ---------- simge ----------
def icon_png():
    S = 512
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((16, 16, S - 16, S - 16), 110, fill="#143b3e")
    d.rounded_rectangle((44, 44, S - 44, S - 44), 88, fill="#ecd6a4")
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((250, 60, 470, 280), fill=(255, 210, 63, 170))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(30)))
    import math
    cx, cy, r = 360, 170, 80
    hexa = [(cx + r * math.cos(math.radians(60 * i + 30)), cy + r * math.sin(math.radians(60 * i + 30))) for i in range(6)]
    d.polygon(hexa, fill="#7b3fe4")
    d.polygon([(cx, cy - r), (cx + 69, cy - 40), (cx, cy), (cx - 69, cy - 40)], fill="#b58cff")
    d.ellipse((120, 400, 330, 450), fill=(0, 0, 0, 50))
    d.polygon([(190, 200), (225, 110), (260, 200)], fill="#ffd23f")
    d.ellipse((115, 185, 335, 405), fill="#ff7a1a")
    d.ellipse((150, 215, 215, 280), fill=(255, 255, 255, 90))
    for ex in (185, 260):
        d.ellipse((ex - 26, 255, ex + 26, 307), fill="white")
        d.ellipse((ex - 6, 270, ex + 20, 296), fill="#1a1a1a")
    out = io.BytesIO()
    im.resize((192, 192), Image.LANCZOS).save(out, "PNG", optimize=True)
    return out.getvalue()


# ---------- oyun dosyaları (yazı tipi gömülü, internetsiz çalışır) ----------
def game_assets():
    html = open(os.path.join(GAME, "index.html"), encoding="utf-8").read()
    m = re.search(r'<link href="(https://fonts\.googleapis\.com/css2[^"]+)" rel="stylesheet">', html)
    files = {}
    if m:
        css = get(m.group(1).replace("&amp;", "&")).decode()
        css = re.sub(r"/\* (?!latin)[\w-]+ \*/\s*@font-face\s*{[^}]*}", "", css)  # yalnız latin + latin-ext
        for i, url in enumerate(dict.fromkeys(re.findall(r"url\((https://[^)]+)\)", css))):
            files[f"fonts/f{i}.woff2"] = get(url)
            css = css.replace(url, f"f{i}.woff2")  # fonts.css ile aynı klasörde
        files["fonts/fonts.css"] = css.encode()
        html = html.replace(m.group(0), '<link href="fonts/fonts.css" rel="stylesheet">')
        html = html.replace('<link rel="preconnect" href="https://fonts.googleapis.com">\n', "")
    files["index.html"] = html.encode("utf-8")
    return files


def aligned_zip(path, entries):
    """entries: (ad, veri, sıkıştır). Sıkıştırılmamış dosyalar 4 bayta hizalanır (zipalign)."""
    with open(path, "wb") as f, zipfile.ZipFile(f, "w") as z:
        for name, data, comp in entries:
            zi = zipfile.ZipInfo(name, (2024, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED if comp else zipfile.ZIP_STORED
            if not comp:
                start = f.tell() + 30 + len(name.encode())
                zi.extra = b"\0" * (-start % 4)
            z.writestr(zi, data)


def main():
    for t in ("javac", "java", "keytool"):
        if not shutil.which(t):
            sys.exit(f"{t} bulunamadı")
    tmp = tempfile.mkdtemp()
    cls = os.path.join(tmp, "classes")
    run("javac", "--release", "8", "-nowarn", "-cp", lib("android.jar"), "-d", cls, os.path.join(HERE, "MainActivity.java"))
    run("java", "-cp", lib("dx.jar"), "com.android.dx.command.Main", "--dex", f"--min-sdk-version={MIN_SDK}", "--output=" + os.path.join(tmp, "classes.dex"), cls)
    icon_path = "res/drawable-xxxhdpi-v4/icon.png"
    entries = [("AndroidManifest.xml", manifest(), True), ("classes.dex", open(os.path.join(tmp, "classes.dex"), "rb").read(), True),
               ("resources.arsc", arsc(icon_path), False), (icon_path, icon_png(), False)]
    entries += [("assets/" + n, d, not n.endswith(".woff2")) for n, d in sorted(game_assets().items())]
    raw = os.path.join(tmp, "unsigned.apk")
    aligned_zip(raw, entries)

    os.makedirs(KEYDIR, exist_ok=True)
    ks, pw = os.path.join(KEYDIR, "bilgiarena.p12"), "bilgiarena"
    if not os.path.exists(ks):
        run("keytool", "-genkeypair", "-keystore", ks, "-storetype", "PKCS12", "-storepass", pw, "-keypass", pw,
            "-alias", "bilgi", "-keyalg", "RSA", "-keysize", "2048", "-validity", "10000", "-dname", "CN=Bilgi Arenasi")
    sdir = os.path.join(tmp, "sign")
    run("javac", "-nowarn", "-cp", lib("apksig.jar"), "-d", sdir, os.path.join(HERE, "Sign.java"))
    run("java", "--add-exports=java.base/sun.security.x509=ALL-UNNAMED", "--add-exports=java.base/sun.security.pkcs=ALL-UNNAMED", "--add-exports=java.base/sun.security.util=ALL-UNNAMED", "-cp", sdir + os.pathsep + lib("apksig.jar"), "Sign", raw, OUT, ks, pw, "bilgi")
    shutil.rmtree(tmp)
    print(f"Hazır: {OUT} ({os.path.getsize(OUT) // 1024} KB)")


if __name__ == "__main__":
    main()
