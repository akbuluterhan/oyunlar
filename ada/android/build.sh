#!/usr/bin/env bash
# Builds ada.apk from ../index.html without Gradle.
# Needs: JDK 17+, Android build-tools 35 and platform android-35 (ANDROID_HOME or SDK=...).
# Optional: PHOTO=/path/to/face.jpg bundles that picture as the default avatar (it is never committed).
# Signing: KEYSTORE (default ~/.android/ada.keystore) is created on first run; keep it to install updates over the old app.
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
SDK="${SDK:-${ANDROID_HOME:-$HOME/Android/Sdk}}"
BT="$SDK/build-tools/${BUILD_TOOLS:-35.0.1}"
ANDROID_JAR="$SDK/platforms/android-35/android.jar"
KEYSTORE="${KEYSTORE:-$HOME/.android/ada.keystore}"
OUT="${OUT:-$HERE/ada.apk}"
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT

[ -f "$ANDROID_JAR" ] || { echo "android.jar not found under $SDK"; exit 1; }

# assets: the web game
mkdir -p "$W/assets/fonts" "$W/res/mipmap-xxxhdpi" "$W/res/mipmap-xxhdpi" "$W/res/mipmap-xhdpi" "$W/classes"
cp "$HERE/../index.html" "$HERE/../manifest.webmanifest" "$W/assets/"
cp "$HERE"/../fonts/*.woff2 "$W/assets/fonts/"
if [ -n "${PHOTO:-}" ]; then cp "$PHOTO" "$W/assets/ada.jpg"; fi

# launcher icon: the photo (if given) or the web icon, in a circle on yellow
python3 - "$W/res" "${PHOTO:-$HERE/../icon-512.png}" <<'PY'
import sys
from PIL import Image, ImageDraw, ImageOps
res, src = sys.argv[1], sys.argv[2]
im = ImageOps.fit(Image.open(src).convert("RGB"), (512, 512))
for folder, n in (("mipmap-xxxhdpi", 192), ("mipmap-xxhdpi", 144), ("mipmap-xhdpi", 96)):
    canvas = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    ImageDraw.Draw(canvas).ellipse((0, 0, n - 1, n - 1), fill=(255, 201, 60, 255))
    inner = int(n * 0.86); off = (n - inner) // 2
    face = im.resize((inner, inner), Image.LANCZOS)
    mask = Image.new("L", (inner, inner), 0); ImageDraw.Draw(mask).ellipse((0, 0, inner - 1, inner - 1), fill=255)
    canvas.paste(face, (off, off), mask)
    canvas.save(f"{res}/{folder}/ic_launcher.png")
PY

"$BT/aapt2" compile --dir "$W/res" -o "$W/res.zip"
"$BT/aapt2" link -o "$W/base.apk" -I "$ANDROID_JAR" --manifest "$HERE/AndroidManifest.xml" -A "$W/assets" "$W/res.zip"
javac -nowarn -source 11 -target 11 -classpath "$ANDROID_JAR" -d "$W/classes" $(find "$HERE/src" -name '*.java') 2>&1 | grep -v "bootstrap classpath\|^warning\|^1 warning" || true
"$BT/d8" --min-api 24 --lib "$ANDROID_JAR" --output "$W" $(find "$W/classes" -name '*.class')
(cd "$W" && zip -q -j base.apk classes.dex)
"$BT/zipalign" -f 4 "$W/base.apk" "$W/aligned.apk"

if [ ! -f "$KEYSTORE" ]; then
  mkdir -p "$(dirname "$KEYSTORE")"
  keytool -genkeypair -keystore "$KEYSTORE" -storepass android -keypass android -alias ada \
    -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Ada Learns" >/dev/null 2>&1
fi
"$BT/apksigner" sign --ks "$KEYSTORE" --ks-pass pass:android --ks-key-alias ada --v4-signing-enabled false --out "$OUT" "$W/aligned.apk"
"$BT/apksigner" verify "$OUT"
echo "built $OUT"
