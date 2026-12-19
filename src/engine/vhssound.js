// dźwięki magnetowidu VHS w pokoju z telewizorem. Główne efekty to próbki z plików (public/krzyk/snd/*.mp3, przycięte z nagrań od autora, zob. SND niżej),
// wczytywane leniwie (fetch + decodeAudioData) dopiero przy włączonym dźwięku; dopóki plik nie jest wczytany albo się nie wczyta, gra stary dźwięk
// syntezowany WebAudio (stuk, silnik, bęben, klaps, syk). Klik pilota i pisk zatrzaśnięcia ścieżki są zawsze syntezowane.
// Wszystko gra tylko przy włączonym dźwięku (ikonka oscyloskopu); wspólny AudioContext i głośność główna pochodzą z lib/sound.
import { audio, soundOn } from '../lib/sound';

// próbki: nazwa pliku → [głośność, źródło]. Źródła (pliki od autora, Pixabay / freesound), fragmenty w sekundach oryginału:
//   in     59_vhs_casette_in (freesound_community-59_vhs_casette_in-105092)      2.70–4.85: popchnięcie klapki, wciągnięcie i zatrzask (≈+0.4 s), ładowanie taśmy
//   play   59_vhs_casette_in                                                     5.02–5.46: klaps przekaźnika „play” po załadowaniu
//   pause  vhs-caset (u_8e8ungop1x-vhs-caset-220318)                             1.885–2.13: dwa krótkie kliknięcia mechanizmu
//   eject  60_vhs_casette_out (freesound_community-60_vhs_casette_out-86997)     5.15–6.75: silnik, wyskok kasety po 0.85 s (EJ), wybrzmienie
//   switch vhs-startup (freesound_community-vhs-startup-6088) 0.22–1.12 + creepy-distortion (freesound_community-creepy-distortion-29539) 0.03–0.53 ciszej:
//          przekaźnik i szum telewizora z brzęczeniem przy zmianie utworu
//   error  creepy-distortion 15.2–16.5: brzęczące zakłócenie przy błędzie taśmy
//   hiss   real-vhs (dewyproductions2022-real-vhs-169982) 100–104.6: pętla 4 s szumu taśmy na niebieskim ekranie
//   static vhs-startup 0.85–2.2: pętla 1.15 s szumu telewizora na ekranie „BRAK SYGNAŁU”
// Pętle mają 0.1 s zapasu z obu stron (koniec przed początkiem i początek za końcem), więc opóźnienie dekodera mp3 nie rozrywa szwu.
const SND = { in: .9, play: .8, pause: .7, eject: .9, switch: .95, error: .35, hiss: .16, static: .35 };
const LOOP = { hiss: 4, static: 1.15 }, PAD = .1;
export const EJ = 850;   // ms od kliknięcia do wyskoku kasety w próbce „eject”: tyle kaseta czeka w magnetowidzie, zanim zacznie wyjeżdżać
let base = null, loading = false; const buf = {};
const decode = (ctx, ab) => new Promise((res, rej) => { const r = ctx.decodeAudioData(ab, res, rej); if (r && r.catch) r.catch(rej); });   // forma z callbackiem dla starszego Safari
function preload() {
  if (loading || !base || !soundOn()) return; const a = audio(); if (!a) return; loading = true;
  Object.keys(SND).forEach(n => fetch(base + n + '.mp3').then(r => (r.ok ? r.arrayBuffer() : Promise.reject())).then(ab => decode(a.ctx, ab)).then(b => { buf[n] = b; }).catch(() => {}));
}
// adres katalogu z próbkami (muzyka.js liczy go względem clips.json, bo strona żyje pod /My_site)
export function setBase(u) { base = u; preload(); }
const beds = new Set();
if (typeof window !== 'undefined') addEventListener('krzyk-sound', e => { if (e.detail) preload(); else beds.forEach(b => b.halt()); });
// próbka jednorazowa; zwraca false, gdy pliku jeszcze nie ma (wtedy gra dźwięk syntezowany)
function sample(n, d = 0) {
  const a = A(); if (!a) return true; preload(); const b = buf[n]; if (!b) return false; const { ctx, master } = a, t = ctx.currentTime + d;
  const s = ctx.createBufferSource(); s.buffer = b; const g = ctx.createGain(); g.gain.value = SND[n]; s.connect(g); g.connect(master); s.start(t); return true;
}
// pętla z próbki: wejście i wyjście przez krótkie wyciszenie; null, gdy pliku jeszcze nie ma
function loopSrc(n, fin = .25) {
  const a = A(); if (!a) return null; preload(); const b = buf[n]; if (!b) return null; const { ctx, master } = a, t = ctx.currentTime;
  const s = ctx.createBufferSource(); s.buffer = b; s.loop = true; s.loopStart = PAD; s.loopEnd = PAD + LOOP[n];
  const g = ctx.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(SND[n], t + fin); s.connect(g); g.connect(master); s.start(t, PAD);
  return { stop() { const n2 = ctx.currentTime; g.gain.cancelScheduledValues(n2); g.gain.setValueAtTime(g.gain.value, n2); g.gain.linearRampToValueAtTime(0.0001, n2 + .15); setTimeout(() => { try { s.stop(); } catch (e) {} }, 220); } };
}
// dźwięk tła (pętla) pilnowany przez stronę: keep() woła pętla animacji pokoju co klatkę; gdy przestanie (pokój poza oknem, karta w tle),
// po 0.45 s dźwięk cichnie, a wraca przy kolejnym keep(). make() zwraca {stop} albo null (spróbuje znowu przy następnym keep).
function bed(make) {
  let cur = null, dead = false, last = 0, tm = 0;
  const b = { halt() { if (cur) { cur.stop(); cur = null; } if (tm) { clearInterval(tm); tm = 0; } },
    keep() { if (dead) return; last = performance.now(); if (!cur && soundOn()) cur = make();
      if (!tm) tm = setInterval(() => { if (performance.now() - last > 450) b.halt(); }, 150); },
    stop() { dead = true; b.halt(); beds.delete(b); } };
  beds.add(b); if (soundOn()) cur = make(); return b;
}
const A = () => (soundOn() ? audio() : null);
const noise = ctx => { if (!noise.b || noise.c !== ctx) { const n = ctx.sampleRate * 2, b = ctx.createBuffer(1, n, ctx.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = Math.random() * 2 - 1; noise.b = b; noise.c = ctx; } return noise.b; };
// krótki wybuch szumu przez filtr (kliknięcia, stuknięcia)
function burst(ctx, out, t, dur, type, f, q, gain) {
  const s = ctx.createBufferSource(); s.buffer = noise(ctx); const fl = ctx.createBiquadFilter(); fl.type = type; fl.frequency.value = f; fl.Q.value = q;
  const g = ctx.createGain(); g.gain.setValueAtTime(gain, t); g.gain.exponentialRampToValueAtTime(0.0001, t + dur); s.connect(fl); fl.connect(g); g.connect(out); s.start(t, Math.random() * 1.5, dur + .02);
}
// ton z płynną zmianą wysokości i obwiednią (stuk, świst, pisk)
function tone(ctx, out, t, dur, type, f0, f1, gain, att = .004) {
  const o = ctx.createOscillator(); o.type = type; o.frequency.setValueAtTime(f0, t); if (f1 !== f0) o.frequency.exponentialRampToValueAtTime(f1, t + dur);
  const g = ctx.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(gain, t + att); g.gain.exponentialRampToValueAtTime(0.0001, t + dur); o.connect(g); g.connect(out); o.start(t); o.stop(t + dur + .02);
}

// kaseta wchodzi do kieszeni: głuchy stuk i zatrzask
export function tapeThunk(d = 0) {
  const a = A(); if (!a) return; const { ctx, master } = a, t = ctx.currentTime + d;
  tone(ctx, master, t, .2, 'sine', 120, 42, 1);
  tone(ctx, master, t + .02, .08, 'triangle', 280, 140, .28);
  burst(ctx, master, t, .05, 'bandpass', 1700, 1.4, .55);
  burst(ctx, master, t + .12, .03, 'bandpass', 2700, 2, .3);
}
// silnik i przekładnie ładowania taśmy; rev = wysuwanie (obroty maleją)
export function loadWhirr(dur = 1.4, d = 0, rev = false) {
  const a = A(); if (!a) return; const { ctx, master } = a, t = ctx.currentTime + d;
  const o = ctx.createOscillator(); o.type = 'sawtooth'; o.frequency.setValueAtTime(rev ? 96 : 56, t); o.frequency.linearRampToValueAtTime(rev ? 54 : 96, t + dur);
  const lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 540; lp.Q.value = .8;
  const g = ctx.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(.3, t + .15); g.gain.setValueAtTime(.3, t + dur - .2); g.gain.linearRampToValueAtTime(0.0001, t + dur);
  o.connect(lp); lp.connect(g); g.connect(master); o.start(t); o.stop(t + dur + .02);
  burst(ctx, master, t, dur, 'bandpass', 900, .9, .09);
  for (let x = .05; x < dur - .05; x += .055 + Math.random() * .025) burst(ctx, master, t + x, .01, 'highpass', 2800, .7, .1);   // zęby przekładni
}
// bęben głowic rozpędza się: narastający świst z lekkim drżeniem
export function drumSpin(d = 0) {
  const a = A(); if (!a) return; const { ctx, master } = a, t = ctx.currentTime + d, dur = .95;
  const o = ctx.createOscillator(); o.type = 'triangle'; o.frequency.setValueAtTime(150, t); o.frequency.exponentialRampToValueAtTime(430, t + dur);
  const lfo = ctx.createOscillator(), lg = ctx.createGain(); lfo.frequency.value = 22; lg.gain.value = 6; lfo.connect(lg); lg.connect(o.frequency);
  const g = ctx.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(.17, t + dur * .8); g.gain.linearRampToValueAtTime(.07, t + dur);
  o.connect(g); g.connect(master); o.start(t); lfo.start(t); o.stop(t + dur + .02); lfo.stop(t + dur + .02);
  burst(ctx, master, t, dur, 'bandpass', 3800, 1, .05);
}
// klaps przycisku „play” (przekaźnik)
export function playClunk(d = 0) {
  const a = A(); if (!a) return; const { ctx, master } = a, t = ctx.currentTime + d;
  burst(ctx, master, t, .07, 'lowpass', 420, .8, .7); tone(ctx, master, t, .1, 'sine', 88, 55, .6); burst(ctx, master, t + .01, .02, 'bandpass', 2300, 1.5, .25);
}
// (synteza) szum śledzenia na niebieskim ekranie: syk i pulsujący pomruk, gdy pasmo przechodzi przez ekran; zwraca obiekt z stop() albo null
function synthHiss() {
  const a = A(); if (!a) return null; const { ctx, master } = a, t = ctx.currentTime;
  const s = ctx.createBufferSource(); s.buffer = noise(ctx); s.loop = true; const bp = ctx.createBiquadFilter(); bp.type = 'bandpass'; bp.frequency.value = 2600; bp.Q.value = .6;
  const g = ctx.createGain(); g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(.1, t + .2);
  const lfo = ctx.createOscillator(), lg = ctx.createGain(); lfo.frequency.value = .47; lg.gain.value = .05; lfo.connect(lg); lg.connect(g.gain);   // pasmo przechodzi co ~2 s
  const hum = ctx.createOscillator(); hum.type = 'sine'; hum.frequency.value = 100; const hg = ctx.createGain(); hg.gain.value = .03; hum.connect(hg); hg.connect(master);
  s.connect(bp); bp.connect(g); g.connect(master); s.start(t); lfo.start(t); hum.start(t);
  let done = false;
  return { stop() { if (done) return; done = true; const n = ctx.currentTime; g.gain.cancelScheduledValues(n); g.gain.setValueAtTime(g.gain.value, n); g.gain.linearRampToValueAtTime(0.0001, n + .12); hg.gain.linearRampToValueAtTime(0.0001, n + .12);
    setTimeout(() => { try { s.stop(); lfo.stop(); hum.stop(); } catch (e) {} }, 220); } };
}
// zatrzaśnięcie ścieżki: krótki pisk, szum odpływa
export function trackLock() {
  const a = A(); if (!a) return; const { ctx, master } = a, t = ctx.currentTime;
  tone(ctx, master, t, .18, 'sine', 2200, 900, .55); tone(ctx, master, t, .16, 'sine', 62, 40, .6);
}
// pilot: klik przycisku i krótki sygnał
export function remoteClick() {
  const a = A(); if (!a) return; const { ctx, master } = a, t = ctx.currentTime;
  burst(ctx, master, t, .012, 'bandpass', 3200, 1.2, .35); tone(ctx, master, t + .012, .018, 'square', 1100, 1100, .16); tone(ctx, master, t + .07, .022, 'square', 2600, 2600, .09);
}

// ---- zdarzenia magnetowidu (próbka z pliku, a bez niej synteza)
// kaseta wchodzi w kieszeń: wołane, gdy dotyka klapki (0.6 s przed pełnym wsunięciem); zatrzask w próbce wypada tuż przed końcem ruchu, potem ładowanie taśmy
export function tapeIn() { if (!sample('in')) { tapeThunk(.6); loadWhirr(.75, .74); drumSpin(.8); } }
// rusza odtwarzanie (koniec rozruchu)
export function playStart() { if (!sample('play')) playClunk(); }
// pauza, wznowienie i „od początku”
export function pauseClick() { if (!sample('pause')) playClunk(); }
// zmiana utworu: przekaźnik i krótki szum telewizora z brzęczeniem
export function switchNoise() { if (!sample('switch')) { loadWhirr(.6, 0); drumSpin(.1); } }
// wysuwanie: silnik, a po EJ ms wyskok kasety (muzyka.js zaczyna wtedy ruch kasety)
export function ejectSeq() { if (!sample('eject')) { loadWhirr(EJ / 1000, 0, true); tapeThunk(EJ / 1000); } }
// błąd taśmy (film się nie wczytał): krótkie zakłócenie; bez pliku cisza
export function tapeError() { sample('error'); }
// szum śledzenia na niebieskim ekranie, aż film ruszy: {keep(), stop()}
export function trackingHiss() { return bed(() => loopSrc('hiss') || synthHiss()); }
// cichy szum telewizora na pustym ekranie („BRAK SYGNAŁU”, „BŁĄD TAŚMY”); woła się co klatkę z on = czy ekran jest pusty
let ns = null;
export const noSignalOn = () => !!ns;   // dla testów: czy gra szum pustego ekranu
export function noSignal(on) { if (on) { if (!ns) ns = bed(() => loopSrc('static', .6)); ns.keep(); } else if (ns) { ns.stop(); ns = null; } }
