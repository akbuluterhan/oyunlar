import sys
src=sys.argv[1]
out=sys.argv[2]
s=open(src).read()
def rep(a,b):
    global s
    assert s.count(a)==1, a; s=s.replace(a,b)
rep("const KEY = 'atlasMatematik.v1';","const KEY = 'atlasMatematik.kontrol';")
rep("if ('serviceWorker' in navigator && location.protocol.startsWith('http')) navigator.serviceWorker.register('sw.js').catch(() => { });","")
rep("const unlocked = i => i === 0 || (store.bosses[THEMES[i - 1].id] || 0) > 0;","const unlocked = i => true;")
rep("const bossOpen = th => th.topics.every(t => tstat(t.id).best > 0);","const bossOpen = th => true;")
rep("let LIMITS = true;","let LIMITS = false;")
import re
s=re.sub(r'<title>[^<]*</title>','<title>Kontrol</title>',s,count=1)
panel = r'''
<style>
.scene.fs .bt-coin { left: calc(env(safe-area-inset-left, 0px) + 68px) !important; }
#dbgBtn { position: fixed; left: 10px; bottom: calc(env(safe-area-inset-bottom, 0px) + 10px); z-index: 400; width: 48px; height: 48px; border-radius: 50%; border: 0; background: #23304a; color: #fff; font-size: 1.4rem; box-shadow: 0 4px 12px rgba(0,0,0,.35); margin: 0; padding: 0; }
#qWin { position: fixed; right: 10px; bottom: calc(env(safe-area-inset-bottom, 0px) + 10px); z-index: 400; width: auto; margin: 0; padding: 10px 16px; border-radius: 24px; border: 0; background: #ffb703; color: #23304a; font-weight: 900; font-size: 1rem; box-shadow: 0 4px 12px rgba(0,0,0,.35); }
#dbg { position: fixed; left: 10px; right: 10px; bottom: calc(env(safe-area-inset-bottom, 0px) + 66px); z-index: 400; background: #fff; border-radius: 16px; padding: 12px; box-shadow: 0 8px 30px rgba(0,0,0,.35); display: none; max-height: 70vh; overflow: auto; font-size: .9rem; color: #23304a; }
#dbg.on { display: block; }
#dbg h4 { margin: 4px 0 8px; font-size: 1rem; }
#dbg .row { display: flex; gap: 6px; flex-wrap: wrap; align-items: center; margin-bottom: 8px; }
#dbg button { width: auto; margin: 0; padding: 8px 10px; font-size: .85rem; border-radius: 10px; border: 0; background: #eef2f8; color: #23304a; font-weight: 800; box-shadow: none; }
#dbg button.pri { background: #3a86ff; color: #fff; }
#dbg select { padding: 6px; border-radius: 8px; font-weight: 800; }
.kontrolTag { position: fixed; top: 4px; left: 50%; transform: translateX(-50%); z-index: 399; background: #e0503a; color: #fff; font-size: .7rem; font-weight: 900; padding: 1px 8px; border-radius: 8px; pointer-events: none; }
</style>
<div class="kontrolTag">KONTROL SÜRÜMÜ</div>
<button id="dbgBtn" aria-label="Kontrol paneli">🛠</button>
<button id="qWin" style="display:none">⚡ Kazan</button>
<div id="dbg">
  <h4>🛠 Kontrol paneli</h4>
  <div class="row">Ada: <select id="dbgI"></select></div>
  <div class="row"><button class="pri" id="dCine">🎬 Sadece ara sahne</button><button class="pri" id="dSail">⛵ Ara sahne + harita yolculuğu</button></div>
  <div class="row"><button id="dBoss">👑 Bu adanın boss'una gir</button><button id="dWin">⚡ Savaşı hemen kazan</button></div>
  <div class="row"><button id="dPass">✅ Bu adanın bölümlerini geçmiş say</button><button id="dIsl">🏝️ Ada iç haritası</button></div>
  <div class="row"><button id="dAll">🔓 Tüm adaları aç</button><button id="dGold">🪙 +500 altın</button><button id="dReset">🗑️ Sıfırla</button></div>
  <div class="row"><button id="dMys">🎁 Boss'ta gizemli ödül hep düşsün</button><button id="dAtk">🔥 Saldırı gücü ver</button><button id="dDef">🛡️ Kalkan ver</button><button id="dGuard">🐶 Dost her yanlışta korusun</button></div>
  <div class="row"><button id="dTime">⏱ Oyun süresini bitir (mola ekranı)</button><button id="dShopT">🛒 Dükkân süresini 10 sn'ye indir</button></div>
  <div class="row" style="opacity:.7">Bu sürümde tüm adalar ve boss'lar açık; süre sınırları kapalı (⏱ düğmeleri sınırları açıp dener). Savaşta sağ alttaki ⚡ Kazan ile anında kazanırsın. Kayıt gerçek oyundan ayrıdır.</div>
</div>
<script>
(() => {
  const P = document.getElementById('dbg'), sel = document.getElementById('dbgI'), $d = id => document.getElementById(id);
  THEMES.forEach((th, i) => sel.insertAdjacentHTML('beforeend', `<option value="${i}">${i + 1}. ${ISLANDS[th.id].name}</option>`));
  const I = () => +sel.value, close = () => P.classList.remove('on');
  const openUpTo = i => { for (let k = 0; k < i; k++) { const th = THEMES[k]; th.topics.forEach(t => { if (!tstat(t.id).best) tstat(t.id).best = 3; }); store.bosses[th.id] = store.bosses[th.id] || 3; } };
  const passTopics = i => THEMES[i].topics.forEach(t => { if (!tstat(t.id).best) tstat(t.id).best = 3; });
  const inBattle = () => B && document.getElementById('goal') && !document.getElementById('sail') && !document.querySelector('.cine');
  setInterval(() => { $d('qWin').style.display = inBattle() ? 'block' : 'none'; }, 300);
  $d('qWin').onclick = () => { if (inBattle()) { B.dmg = B.maxHp; B.hp = 0; finish(true); } };
  $d('dbgBtn').onclick = () => P.classList.toggle('on');
  $d('dCine').onclick = () => { close(); const i = Math.min(I(), THEMES.length - 2); cinematic(i); };
  $d('dSail').onclick = () => { close(); const i = Math.min(I(), THEMES.length - 2); openUpTo(i); passTopics(i); store.bosses[THEMES[i].id] = store.bosses[THEMES[i].id] || 3; delete store.bosses[THEMES[i + 1].id]; save(); cinematic(i).then(() => map({ sail: i, boarded: true })); };
  $d('dBoss').onclick = () => { close(); openUpTo(I()); passTopics(I()); save(); startBattle({ mode: 'boss', island: THEMES[I()].id }); };
  $d('dWin').onclick = () => { close(); if (typeof B === 'undefined' || !B || !document.getElementById('back')) { alert('Önce bir savaşa gir.'); return; } B.dmg = B.maxHp; B.hp = 0; finish(true); };
  $d('dPass').onclick = () => { close(); openUpTo(I()); passTopics(I()); save(); islandMap(I()); };
  $d('dIsl').onclick = () => { close(); openUpTo(I()); save(); islandMap(I()); };
  $d('dAll').onclick = () => { close(); openUpTo(THEMES.length); save(); map(); };
  $d('dTime').onclick = () => { close(); LIMITS = true; const S = sess(); S.play = playLimit(); save(); map(); };
  $d('dShopT').onclick = () => { close(); LIMITS = true; const S = sess(); S.wins = Math.max(S.wins, SHOP_WINS); S.shop = SHOP_MIN * 6e4 - 10e3; save(); shop('hat'); };
  const givePw = k => { const ids = Object.keys(POWERS).filter(id => POWERS[id].k === k); store.powers = store.powers || []; store.powers.push({ id: pick(ids), n: POWER_N }); save(); };
  $d('dMys').onclick = () => { MYS_CHANCE = 1; $d('dMys').textContent = '🎁 Gizemli ödül: her boss'; };
  $d('dAtk').onclick = () => { givePw('atk'); close(); alert('Saldırı gücü eklendi. Savaşa girerken seçebilirsin.'); };
  $d('dDef').onclick = () => { givePw('def'); close(); alert('Kalkan eklendi. Savaşa girerken seçebilirsin.'); };
  $d('dGuard').onclick = () => { GUARD_CHANCE = 1; $d('dGuard').textContent = '🐶 Dost koruması: her yanlışta (tokluk ≥%70)'; };
  $d('dGold').onclick = () => { store.coins += 500; save(); close(); map(); };
  $d('dReset').onclick = () => { if (confirm('Kontrol sürümünün kaydı silinsin mi?')) { localStorage.removeItem(KEY); location.reload(); } };
})();
</script>
'''
i=s.rindex('</body>')
s=s[:i]+panel+s[i:]
open(out,'w').write(s)
print('ok')
