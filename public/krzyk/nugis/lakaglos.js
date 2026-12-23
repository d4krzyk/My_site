// Dźwięki łąki Nugis (laka.html): wiatr nad polem, kroki w trawie, klik i drobne odgłosy postaci. Wszystko ledwo słyszalne (prośba autora 2026-12-23).
// Postać nie ma głosu: słychać tylko oddech we śnie i to, co naprawdę robi hałas (kurtka, zegarek, dłonie na kolanach, but w trawie, trzepnięcie włosów).
// Próbki w snd/ (źródła w ../CREDITS.txt) pobierają się i grają tylko przy włączonym dźwięku strony. Zdarzenia wynikają ze stanu postaci (klatka), a nie z zegara, więc zawsze pasują do ruchu.
import { VKEY, glosnosc } from '../anxtan/muzyka.js';
const KEY = 'krzyk-sound', on = () => { try { return localStorage.getItem(KEY) === 'on'; } catch (e) { return false; } };
const SND = { laka: .5, szur: .30, krok: .34, klik: .42, kurtka: .26, zegarek: .20, grzywka: .22, kolana: .40, nuda: .28, sen: .34, znak: .14 }, ILE = { krok: 6, klik: 3, kurtka: 3, sen: 2 }, PETLA = { laka: 24, szur: 4 };   // głośność, liczba odmian, długość pętli (plik ma po 0,1 s zapasu)
const BASE = .22, SEN = 4.4;                                                       // głośność główna jak na stronie; okres oddechu taki sam jak ruch głowy w emotki.js

export function lakaGlos() {
  const buf = {}, tlo = {}, nr = {}; let ctx = null, master = null, duck = 1, idD = 0, p = null, nudaT = 0, znakT = 12 + Math.random() * 10, kolana = 0;
  const wczytaj = n => buf[n] || (buf[n] = fetch(new URL(`snd/${n}.mp3`, import.meta.url)).then(r => (r.ok ? r.arrayBuffer() : Promise.reject(new Error(n))))
    .then(ab => new Promise((ok, zle) => { const O = window.OfflineAudioContext || window.webkitOfflineAudioContext, q = new O(1, 1, 44100).decodeAudioData(ab, ok, zle); if (q && q.catch) q.catch(zle); })).then(b => (buf[n].b = b)).catch(() => { delete buf[n]; return null; }));
  const audio = () => { if (!ctx) { try { ctx = new (window.AudioContext || window.webkitAudioContext)(); master = ctx.createGain(); master.gain.value = BASE * glosnosc(); master.connect(ctx.destination); } catch (e) { return null; } } if (ctx.state === 'suspended') ctx.resume().catch(() => {}); return ctx; };
  const slychac = () => on() && !document.hidden;
  const pliki = n => (ILE[n] ? Array.from({ length: ILE[n] }, (_, i) => `${n}${i + 1}`) : [n]);
  const lacz = (s, v, pan) => { const g = ctx.createGain(); g.gain.value = v; s.connect(g); if (ctx.createStereoPanner) { const w = ctx.createStereoPanner(); w.pan.value = Math.max(-1, Math.min(1, pan)); g.connect(w); w.connect(master); } else g.connect(master); return g; };
  // pojedynczy odgłos: tylko z już wczytanej próbki (spóźniony krok byłby gorszy niż żaden)
  const graj = (n, v = 1, pan = 0, tempo = 1) => { if (!slychac() || !ctx || ctx.state !== 'running') return; const L = pliki(n), i = nr[n] = ((nr[n] ?? -1) + 1) % L.length, b = buf[L[i]] && buf[L[i]].b; if (!b) return;
    const s = ctx.createBufferSource(); s.buffer = b; s.playbackRate.value = tempo; lacz(s, SND[n] * v * duck, pan); s.start(); if (window.__glosTest) window.__glosTest.push(L[i]); };
  const petla = async n => { if (tlo[n] || !slychac()) return; const m = tlo[n] = { k: n === 'laka' ? 1 : 0 }, b = await wczytaj(n); if (!b || !audio() || tlo[n] !== m || !slychac()) { if (tlo[n] === m) delete tlo[n]; return; }
    const s = ctx.createBufferSource(); s.buffer = b; s.loop = true; s.loopStart = .1; s.loopEnd = .1 + PETLA[n]; m.g = lacz(s, 0, 0); m.s = s; m.g.gain.setTargetAtTime(SND[n] * m.k * duck, ctx.currentTime, .9); s.start(0, .1); if (window.__glosTest) window.__glosTest.push(n); };
  const stan = () => { if (!slychac()) { for (const n of Object.keys(tlo)) { const m = tlo[n]; delete tlo[n]; if (m.s) { m.g.gain.setTargetAtTime(0, ctx.currentTime, .06); try { m.s.stop(ctx.currentTime + .4); } catch (e) {} } } return; } audio(); Object.keys(PETLA).forEach(petla); Object.keys(SND).filter(n => !PETLA[n]).flatMap(pliki).forEach(wczytaj); };
  const poziom = (n, k, c = .12) => { const m = tlo[n]; if (!m) return; m.k = k; if (m.g) m.g.gain.setTargetAtTime(SND[n] * k * duck, ctx.currentTime, c); };
  addEventListener('storage', e => { if (e.key === KEY || e.key === null) stan(); else if (e.key === VKEY && ctx) master.gain.setTargetAtTime(BASE * glosnosc(), ctx.currentTime, .03); });
  document.addEventListener('visibilitychange', stan); const budz = () => { if (slychac() && ctx) audio(); }; addEventListener('pointerdown', budz, true); addEventListener('keydown', budz, true); stan();
  return {
    // s: { dt, v prędkość, bieg, f faza kroku, pan, dal odległość, e emotka, tg czas potrząśnięcia (−1: nie), zeg sekunda zerkania na zegarek, zad zadyszka, bez sekundy bezczynności, znak {pan}, stuk licznik przestawień stóp, beton }
    klatka(s) { const q = p; p = s; if (!q || !ctx) return; const d = 1 / (1 + Math.max(0, s.dal - 8) * .055), l = .9 + Math.random() * .2, przez = x => q.f % 1 < x !== s.f % 1 < x && s.f % 1 >= x;      // im dalej, tym ciszej
      if (s.v > .25 && (przez(.05) || przez(.55))) graj('krok', d * (s.bieg ? 1.35 : .6 + .3 * Math.min(1, s.v)) * l * (s.beton ? .8 : 1), s.pan, (s.beton ? .74 : s.bieg ? 1.06 : .94) * l);
      if (s.stuk !== q.stuk) graj('krok', d * .55 * l, s.pan, (s.beton ? .74 : .9) * l);      // obrót w miejscu: każde przestawienie stopy
      poziom('szur', (s.beton ? 0 : Math.min(1, s.v / 5)) * d); if (tlo.szur && tlo.szur.g) tlo.szur.s.playbackRate.value = .9 + Math.min(.2, s.v * .04);
      if (s.tg >= 0 && q.tg < 0) graj('grzywka', d, s.pan, l);
      const stoi = s.v < .05 && s.zad <= 0; if (stoi && s.bez < 115) { if (q.zeg < 1.25 && s.zeg >= 1.25 || q.zeg < 5.3 && s.zeg >= 5.3) graj('kurtka', d * .8, s.pan, l); if (q.zeg < 2.25 && s.zeg >= 2.25) graj('zegarek', d, s.pan); }
      if (s.zad > 0 && q.zad <= 0) kolana = .45; if (kolana > 0 && (kolana -= s.dt) <= 0) graj('kolana', d, s.pan); if (q.zad > .5 && s.zad <= .5) graj('kurtka', d, s.pan);
      if (s.e === 7) { if (q.e !== 7) nudaT = .5; if ((nudaT -= s.dt) <= 0) { nudaT = 1.5; graj('nuda', d * l, s.pan, l); } }
      if (s.bez >= 121) { const a = (q.bez / SEN + .75) % 1, b = (s.bez / SEN + .75) % 1; if (b < a) graj('sen', d, s.pan); } else if (q.bez >= 121) graj('kurtka', d, s.pan);      // wdech, gdy głowa się unosi
      if ((znakT -= s.dt) <= 0) { znakT = 26 + Math.random() * 30; if (s.znak !== null) graj('znak', .8 + Math.random() * .4, s.znak, .92 + Math.random() * .12); } },
    klik(pan, sila) { graj('klik', .55 + .45 * Math.min(1, sila), pan * .8, .94 + Math.random() * .12); },
    scisz(s) { duck = .35; Object.keys(tlo).forEach(n => poziom(n, tlo[n].k)); clearTimeout(idD); idD = setTimeout(() => { duck = 1; Object.keys(tlo).forEach(n => poziom(n, tlo[n].k, .4)); }, s * 1000); },   // karty strony prowadzą: łąka schodzi w tło
    info: () => ({ graja: Object.keys(tlo).filter(n => tlo[n].g), wczytane: Object.keys(buf).length }),
  };
}

