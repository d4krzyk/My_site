// Dźwięki wejścia do lokacji Anxtan (wejscie.html): nocna ulica, metal wypychany przez twarz, łapa, spadanie szybem z hasłami i plansza ładowania.
// Próbki w snd/ (nagrania CC0 zmiksowane skryptem, źródła w ../CREDITS.txt) pobierają się i grają tylko przy włączonym dźwięku strony. `lapa` i `szyb` są zmiksowane pod czasy animacji
// (0 = kliknięcie w twarz; szyb rusza po YANK + SF), więc zmieniając ruch w ulica.html, trzeba zmiksować je od nowa. Dźwięk włączony w połowie albo spóźniony plik wchodzi od właściwego miejsca.
import { VKEY, glosnosc } from './muzyka.js';
const KEY = 'krzyk-sound', on = () => { try { return localStorage.getItem(KEY) === 'on'; } catch (e) { return false; } };
const SND = { ulica: .5, pokrywa: 1.3, stuk1: 1.4, stuk2: 1.4, lapa: 1.95, szyb: 1.45, plansza: .9, podmuch: .8, trzepot: .5, szura: .42, bar1: .66, bar2: .66, pies1: .68, pies2: .62, pies3: .65 }, PETLA = { ulica: 32, pokrywa: 7.3, plansza: 5, podmuch: 8, trzepot: 6, szura: 4.1 };   // głośność; długość pętli (plik ma po 0,1 s zapasu z obu stron)
const WIATR = ['podmuch', 'trzepot', 'szura'];   // podmuchy i gazety: głośność i strona co klatkę z tej samej funkcji wiatru i fizyki, co obraz (gazety.js)
// z daleka, jeden dźwięk na raz: saksofon z baru za rogiem (dwie frazy na zmianę) i rzadko pies; strona oraz sekundy: pierwsze odezwanie i przerwa po końcu [od, do]
const DAL = { bar: { p: ['bar1', 'bar2'], pan: () => .45, na: [4, 8], co: [28, 55] }, pies: { p: ['pies1', 'pies2', 'pies3'], pan: () => (Math.random() < .5 ? -.75 : .7), na: [16, 34], co: [50, 110] } }, ODDALI = [...DAL.bar.p, ...DAL.pies.p];
const BASE = .22, SZYB = .5 + 7.221;                                              // głośność główna jak na stronie (lib/sound.js); początek spadania

export function ulicaGlos() {
  const buf = {}, gra = {}; let ctx = null, master = null, faza = 'ulica', t0 = 0, metal = 0, podm = 0, str = 0, zyje = true, tlo = 1, idT = 0;
  const wczytaj = n => buf[n] || (buf[n] = fetch(new URL(`snd/${n}.mp3`, import.meta.url)).then(r => (r.ok ? r.arrayBuffer() : Promise.reject(new Error(n))))
    .then(ab => new Promise((ok, zle) => { const O = window.OfflineAudioContext || window.webkitOfflineAudioContext, p = new O(1, 1, 44100).decodeAudioData(ab, ok, zle); if (p && p.catch) p.catch(zle); })).catch(() => { delete buf[n]; return null; }));
  const audio = () => { if (!ctx) { try { ctx = new (window.AudioContext || window.webkitAudioContext)(); master = ctx.createGain(); master.gain.value = BASE * glosnosc(); master.connect(ctx.destination); } catch (e) { return null; } } if (ctx.state === 'suspended') ctx.resume().catch(() => {}); return ctx; };
  const slychac = () => zyje && on() && !document.hidden;
  const gotowy = () => (ctx.state === 'running' ? Promise.resolve() : new Promise(ok => { const f = () => { if (ctx.state === 'running') { ctx.removeEventListener('statechange', f); ok(); } }; ctx.addEventListener('statechange', f); }));
  const cichnij = (n, czas) => { const q = gra[n]; delete gra[n]; if (!q || !q.g) return; q.g.gain.setTargetAtTime(0, ctx.currentTime, czas / 3); try { q.s.stop(ctx.currentTime + czas * 1.7); } catch (e) {} };
  // start: chwila (performance.now), od której próbka powinna grać; pętla: od razu, z wejściem `w` s
  const zagraj = async (n, start, v = 1, w = 0) => {
    if (gra[n] || !slychac()) return; const moj = gra[n] = {}, b = await wczytaj(n); if (!b || !audio()) { if (gra[n] === moj) delete gra[n]; return; }
    await gotowy(); if (gra[n] !== moj || !slychac()) { if (gra[n] === moj) delete gra[n]; return; }
    const s = ctx.createBufferSource(), g = ctx.createGain(), P = PETLA[n]; s.buffer = b; s.connect(g); const pan = (WIATR.includes(n) || ODDALI.includes(n)) && ctx.createStereoPanner ? ctx.createStereoPanner() : null; if (pan) { g.connect(pan); pan.connect(master); } else g.connect(master); if (pan && start && start.pan) { pan.pan.value = start.pan; start = performance.now(); }
    if (P) { s.loop = true; s.loopStart = .1; s.loopEnd = .1 + P; g.gain.value = 0; g.gain.setTargetAtTime(SND[n] * v, ctx.currentTime, w / 3 || .01); s.start(0, .1); }
    else { const d = (start - performance.now()) / 1000; if (-d > b.duration - .1) { delete gra[n]; return; } g.gain.value = SND[n] * v; s.start(ctx.currentTime + Math.max(0, d), Math.max(0, -d)); s.onended = () => { if (gra[n] === moj) delete gra[n]; }; }
    moj.s = s; moj.g = g; moj.pan = pan; if (window.__glosTest) window.__glosTest.push(n);
  };
  // jeden dźwięk prowadzi: na s sekund ulica schodzi w tło (łapa, stuk w pokrywę, karty na stronie)
  const scisz = s => { tlo = .35; const u = () => { for (const n of ['ulica', ...ODDALI]) { const q = gra[n]; if (q && q.g) q.g.gain.setTargetAtTime(SND[n] * tlo, ctx.currentTime, .12); } }; u(); clearTimeout(idT); idT = setTimeout(() => { tlo = 1; u(); }, s * 1000); };
  // odgłosy z oddali: nic się nie dzieje, dopóki ulicy nie słychać
  const los = ([a, b]) => (a + Math.random() * (b - a)) * 1000, kiedy = {}, ktora = { bar: Math.random() < .5 ? 0 : 1, pies: Math.floor(Math.random() * 3) };
  const zdala = setInterval(() => { if (faza !== 'ulica' || !gra.ulica || !gra.ulica.g || !slychac()) return; const t = performance.now();
    for (const [n, d] of Object.entries(DAL)) { if (d.p.some(x => gra[x])) { kiedy[n] = t + los(d.co); continue; } if (!kiedy[n]) kiedy[n] = t + los(d.na); if (t >= kiedy[n]) zagraj(d.p[ktora[n]++ % d.p.length], { pan: d.pan() }, tlo); } }, 500);
  // co ma grać w tej chwili (też po włączeniu dźwięku i po powrocie na kartę)
  const stan = () => {
    if (!slychac()) { Object.keys(gra).forEach(n => cichnij(n, .15)); return; }
    if (faza === 'ulica') { zagraj('ulica', 0, tlo, 2.5); zagraj('pokrywa', 0, 0); WIATR.forEach(n => zagraj(n, 0, 0)); ['lapa', 'szyb', 'stuk1', 'stuk2'].forEach(wczytaj); }
    else if (faza === 'lapa') { zagraj('lapa', t0); zagraj('szyb', t0 + SZYB * 1000); }
    else if (faza === 'plansza') zagraj('plansza', 0, 1, .6);
  };
  const naZmiane = e => { if (e.key === KEY || e.key === null) stan(); else if (e.key === VKEY && ctx) master.gain.setTargetAtTime(BASE * glosnosc(), ctx.currentTime, .03); };
  addEventListener('storage', naZmiane); document.addEventListener('visibilitychange', stan); const budz = () => { if (slychac() && ctx) audio(); }; addEventListener('pointerdown', budz, true); addEventListener('keydown', budz, true);
  stan(); let co = 0;
  return {
    pokrywa(k) { const d = Math.abs(k - metal); metal = k; const q = gra.pokrywa; if (q && q.g) q.g.gain.setTargetAtTime(SND.pokrywa * Math.min(1, k * .45 + d * 4), ctx.currentTime, .12); },   // jęczy, dopóki twarz naciska, najgłośniej, gdy się rusza
    // d: { w: wiatr (m/s), trzepot, tp, szur, sp: siła i strona (−1 lewa … 1 prawa) }; podmuch idzie z lewej w prawo, tak jak gazety
    wiatr(d) { const p = Math.max(0, Math.min(1, (d.w - .9) / 4.6)), u = (n, v, pan) => { const q = gra[n]; if (!q || !q.g) return; q.g.gain.setTargetAtTime(SND[n] * v * tlo, ctx.currentTime, .1); if (q.pan) q.pan.pan.setTargetAtTime(pan, ctx.currentTime, .1); };
      u('podmuch', Math.pow(p, 1.4), str); podm += (p - podm) * .1; str += (Math.max(-.5, Math.min(.5, (podm - p) * 3)) - str) * .12; u('trzepot', d.trzepot, d.tp * .8); u('szura', d.szur, d.sp * .8);
      for (const n of ODDALI) { const q = gra[n]; if (q && q.g) /* podmuch zagłusza to, co daleko */ q.g.gain.setTargetAtTime(SND[n] * tlo * (1 - .5 * p), ctx.currentTime, .4); } },
    scisz,
    stuk() { if (faza === 'ulica') scisz(.9); const n = `stuk${(co ^= 1) + 1}`; cichnij(n, .03); zagraj(n, performance.now()); },
    klik(minelo = 0) { faza = 'lapa'; t0 = performance.now() - minelo * 1000; ['pokrywa', 'trzepot', 'szura'].forEach(n => cichnij(n, .3)); ODDALI.forEach(n => cichnij(n, 1.8)); cichnij('podmuch', 2.5); scisz(9); stan(); const id = setInterval(() => { const h = (performance.now() - t0) / 1000; if (h > 6.6 || faza !== 'lapa') { clearInterval(id); cichnij('ulica', 1.6); } }, 100); },   // ulica milknie, gdy znikamy w otworze
    plansza() { faza = 'plansza'; ['ulica', 'pokrywa', 'lapa', ...WIATR, ...ODDALI].forEach(n => cichnij(n, .4)); stan(); },
    koniec() { faza = 'koniec'; zyje = false; clearInterval(zdala); Object.keys(gra).forEach(n => cichnij(n, .5)); removeEventListener('storage', naZmiane); document.removeEventListener('visibilitychange', stan); removeEventListener('pointerdown', budz, true); removeEventListener('keydown', budz, true); if (ctx) setTimeout(() => ctx.close().catch(() => {}), 1200); },
    dal: n => { kiedy[n] = 1; },   // hak testowy: odezwij się teraz
    info: () => ({ faza, graja: Object.keys(gra).filter(n => gra[n].g), metal }),
  };
}
