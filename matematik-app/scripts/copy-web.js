// Uygulamanın tek kaynağı ../matematik klasörüdür. Bu betik onu www/ içine kopyalar;
// Capacitor da www/ içeriğini Android ve iOS projelerine yerleştirir.
const fs = require('fs');
const path = require('path');
const src = path.join(__dirname, '..', '..', 'matematik');
const dst = path.join(__dirname, '..', 'www');
fs.rmSync(dst, { recursive: true, force: true });
fs.mkdirSync(dst, { recursive: true });
for (const f of fs.readdirSync(src)) {
  if (f === 'sw.js') continue; // yerel uygulamada service worker gerekmez
  fs.copyFileSync(path.join(src, f), path.join(dst, f));
}
console.log('Web dosyaları www/ içine kopyalandı.');
