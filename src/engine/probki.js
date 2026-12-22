// odtwarzacz próbek strony (brama, Krzyk): pliki mp3 zmiksowane z nagrań CC0 (źródła w public/krzyk/CREDITS.txt), pobierane tylko przy włączonym dźwięku.
// Dekoduje je OfflineAudioContext, więc przed pierwszym gestem gościa nie powstaje zwykły AudioContext. Spóźniona próbka (wczytywanie, przeglądarka czekająca na gest)
// wchodzi od właściwego miejsca, a nie od początku, a zbyt spóźniona nie gra wcale.
import { audio, soundOn, glowny } from '../lib/sound';

// czeka, aż dźwięk naprawdę ruszy (po odświeżeniu strony przeglądarka wstrzymuje go do pierwszego gestu)
const gotowy = ctx => (ctx.state === 'running' ? Promise.resolve() : new Promise(ok => { const f = () => { if (ctx.state === 'running') { ctx.removeEventListener('statechange', f); ok(); } }; ctx.addEventListener('statechange', f); }));

// Jeden dźwięk prowadzi, reszta jest tłem: próbka z listy `glowne` ucisza końcówkę głównej próbki z innego miejsca strony (np. kurtynę, gdy rusza kolaż)
// i na swój czas przygasza tło (`glowny` i `tloPod` w lib/sound).
let prowadzi = null;
// snd: { nazwa: głośność }, url: nazwa → adres, hak: nazwa listy w window.__krzykTest (testy), glowne: próbki pierwszego planu
export function probki(snd, url, hak, glowne = []) {
  const buf = {}, gra = new Set(), byly = new Set(); let gen = 0;
  const wczytaj = n => buf[n] || (buf[n] = fetch(url(n)).then(r => (r.ok ? r.arrayBuffer() : Promise.reject(new Error(n))))
    .then(ab => new Promise((ok, zle) => { const O = window.OfflineAudioContext || window.webkitOfflineAudioContext, p = new O(1, 1, 44100).decodeAudioData(ab, ok, zle); if (p && p.catch) p.catch(zle); }))
    .catch(() => { delete buf[n]; return null; }));
  const przygotuj = (l = Object.keys(snd)) => { if (soundOn()) l.forEach(wczytaj); };
  const cisza = () => { gen++; gra.forEach(s => { try { s.stop(); } catch (e) {} }); gra.clear(); };
  // zagraj próbkę za `za` sekund; pan od -1 (lewo) do 1 (prawo), v: mnożnik głośności; zwraca funkcję, która ją wycisza
  const graj = (n, za = 0, pan = 0, v = 1) => {
    if (!soundOn()) return () => {}; const g0 = gen, t0 = performance.now() + za * 1000; let koniec = false, wezel = null; audio();   // wywołanie w kliknięciu budzi dźwięk
    wczytaj(n).then(async b => {
      const a = b && audio(); if (!a) return; const { ctx, master } = a; await gotowy(ctx);
      if (koniec || g0 !== gen || !soundOn()) return;
      const d = (t0 - performance.now()) / 1000, off = Math.max(0, -d); if (off > b.duration * .6) return;
      const s = ctx.createBufferSource(), g = ctx.createGain(); s.buffer = b; g.gain.value = snd[n] * v; s.connect(g);
      if (pan && ctx.createStereoPanner) { const p = ctx.createStereoPanner(); p.pan.value = pan; g.connect(p); p.connect(master); } else g.connect(master);
      s.onended = () => gra.delete(s); gra.add(s); byly.add(n); s.start(ctx.currentTime + Math.max(0, d), off); wezel = { ctx, s, g };
      if (glowne.includes(n)) { if (prowadzi && prowadzi.hak !== hak) prowadzi.zgas(.5); prowadzi = { hak, zgas }; glowny(b.duration - off); }
      if (window.__krzykTest) (window.__krzykTest[hak] ||= []).push(n);
    });
    const zgas = (czas = .15) => { koniec = true; if (!wezel) return; const { ctx, s, g } = wezel; g.gain.setTargetAtTime(0, ctx.currentTime, czas / 3); try { s.stop(ctx.currentTime + czas * 1.6); } catch (e) {} };
    return zgas;
  };
  // pętla tła: plik ma `sek` sekund i po 0,1 s zapasu z obu stron (opóźnienie dekodera mp3 nie rozrywa szwu). glosnosc(v, czas) ustawia poziom (0..1), 0 na dłużej zatrzymuje dopiero koniec()
  const petla = (n, sek) => {
    let q = null, v = 0, zyje = true;
    const wlacz = async () => { const moj = q = {}, b = await wczytaj(n), a = b && audio(); if (a) await gotowy(a.ctx); if (q !== moj) return; if (!a || !zyje || !soundOn() || !v) { q = null; return; }
      const { ctx, master } = a, s = ctx.createBufferSource(), g = ctx.createGain(); s.buffer = b; s.loop = true; s.loopStart = .1; s.loopEnd = .1 + sek; g.gain.value = 0; s.connect(g); g.connect(master); s.start(0, .1); Object.assign(moj, { ctx, s, g }); g.gain.setTargetAtTime(snd[n] * v, ctx.currentTime, .8);
      byly.add(n); if (window.__krzykTest) (window.__krzykTest[hak] ||= []).push(n); };
    const wylacz = (czas = .3) => { const o = q; q = null; if (!o || !o.g) return; const t = o.ctx.currentTime; o.g.gain.setTargetAtTime(0, t, czas); try { o.s.stop(t + czas * 6); } catch (e) {} };
    const glosnosc = (w, czas = .4) => { v = w; if (!zyje) return; if (!soundOn()) { wylacz(.05); return; } if (!q) { if (v > 0) wlacz(); } else if (q.g) q.g.gain.setTargetAtTime(snd[n] * v, q.ctx.currentTime, czas); };
    const zmiana = () => glosnosc(v); addEventListener('krzyk-sound', zmiana);
    return { glosnosc, koniec(czas) { zyje = false; removeEventListener('krzyk-sound', zmiana); wylacz(czas); }, gra: () => !!(q && q.g) };
  };
  let on = false;
  // pierwsze: próbki potrzebne od razu; wyłączenie dźwięku ucisza wszystko
  const init = pierwsze => { przygotuj(pierwsze); if (on) return; on = true; addEventListener('krzyk-sound', e => { if (e.detail) przygotuj(pierwsze); else cisza(); }); };
  return { graj, cisza, przygotuj, wczytaj, init, gotowy, petla, byl: n => byly.has(n) };
}
