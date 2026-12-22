// dźwięki bramy: zejście (kamień, ogień sztandarów, pękająca ramka), dno (niskie uderzenie, daleki gong, wyłaniające się karty), spalenie karty, kurtyna znaków.
// Próbki w public/gate/snd (nagrania CC0 zmiksowane skryptem, źródła w public/krzyk/CREDITS.txt), pobierane tylko przy włączonym dźwięku strony.
// Dekoduje je OfflineAudioContext, więc przed pierwszym gestem gościa nie powstaje zwykły AudioContext. Spóźniona próbka wchodzi od właściwego miejsca, a nie od początku.
import { audio, soundOn } from '../lib/sound';
import { asset } from '../lib/base';

const SND = { dol: 2.2, dno: 2.2, karta: 2.6, kurtyna: 2.2 };   // głośność (głośność główna strony jest niska)
const buf = {}, gra = new Set(); let gen = 0;
const wczytaj = n => buf[n] || (buf[n] = fetch(asset(`/gate/snd/${n}.mp3`)).then(r => (r.ok ? r.arrayBuffer() : Promise.reject(new Error(n))))
  .then(ab => new Promise((ok, zle) => { const O = window.OfflineAudioContext || window.webkitOfflineAudioContext, p = new O(1, 1, 44100).decodeAudioData(ab, ok, zle); if (p && p.catch) p.catch(zle); }))
  .catch(() => { delete buf[n]; return null; }));
const przygotuj = () => { if (soundOn()) Object.keys(SND).forEach(wczytaj); };
export function cisza() { gen++; gra.forEach(s => { try { s.stop(); } catch (e) {} }); gra.clear(); }

// zagraj próbkę za `za` sekund; pan od -1 (lewo) do 1 (prawo)
export function graj(n, za = 0, pan = 0) {
  if (!soundOn()) return; const g0 = gen, t0 = performance.now() + za * 1000; audio();   // wywołanie w kliknięciu budzi dźwięk
  wczytaj(n).then(b => {
    if (!b || g0 !== gen || !soundOn()) return; const a = audio(); if (!a) return; const { ctx, master } = a;
    const d = (t0 - performance.now()) / 1000, off = Math.max(0, -d); if (off > b.duration * .6) return;
    const s = ctx.createBufferSource(), g = ctx.createGain(); s.buffer = b; g.gain.value = SND[n]; s.connect(g);
    if (pan && ctx.createStereoPanner) { const p = ctx.createStereoPanner(); p.pan.value = pan; g.connect(p); p.connect(master); } else g.connect(master);
    s.onended = () => gra.delete(s); gra.add(s); s.start(ctx.currentTime + Math.max(0, d), off);
    if (window.__krzykTest) (window.__krzykTest.brama ||= []).push(n);
  });
}
let on = false;
export function initBramaGlos() { przygotuj(); if (on) return; on = true; addEventListener('krzyk-sound', e => { if (e.detail) przygotuj(); else cisza(); }); }
