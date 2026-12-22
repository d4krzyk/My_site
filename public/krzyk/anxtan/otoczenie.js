// Otoczenie komory Anxtan: każde źródło (nurt kanału, strumień z rury, krople, wentylator, świetlówki, projektor, zegar, radio, szczury, wiatr w szybie) gra ze swojego miejsca w scenie,
// a słuchacz stoi i obraca się razem z kamerą. Wspólny pogłos liczony z szumu naśladuje murowany kanał: źródło blisko słychać wprost, daleko głównie jego odbicie (dźwięk wprost słabnie z odległością, pogłos prawie nie).
// Tu są też dźwięki pierwszego planu: brodzenie przy przejściu do strefy i z powrotem, dźwięk każdego przedmiotu i odłożenie go. Na ich czas otoczenie schodzi w tło, tak samo jak muzyka.
// Gra tylko przy włączonym dźwięku strony; bez niego nie powstaje AudioContext i nie pobierają się pliki. Próbki w snd/ (nagrania CC0, źródła w ../CREDITS.txt), świetlówki, krople, szczury i wiatr to synteza.
import { VKEY, glosnosc } from './muzyka.js';
const KEY = 'krzyk-sound', on = () => { try { return localStorage.getItem(KEY) === 'on'; } catch (e) { return false; } };
const BASE = .22, PETLE = { woda: 12, leje: 6, wiatrak: 6, proj: 6, tyka: 6 };                 // głośność główna jak na stronie; długość pętli (pliki mają po 0,1 s zapasu z obu stron)
// głośność dźwięków pierwszego planu (wyrównana: pliki mają różną) i na ile sekund prowadzą
const PLAN = { ide1: 1.25, ide2: 1.2, wracam: 1.5, odkladam: .8, 'p-crt': 1.5, 'p-phone': 2, 'p-clock': 3, 'p-radio': 1, 'p-drugs': 2.5, 'p-skeleton': 2.2, 'p-bottle': 2.3, 'p-projector': 2.2, 'p-reel': .9 };
// źródła: g głośność, od: odległość, od której słabnie, w: ile idzie w pogłos
const ZR = { woda: { g: .85, od: 2.2, w: .28 }, woda2: { g: .8, od: 2.6, w: .4 }, leje: { g: .95, od: 1.6, w: .4 }, wiatrak: { g: .75, od: 2.2, w: .3 }, proj: { g: .55, od: 1.5, w: .14 }, tyka: { g: 1.1, od: 1.2, w: .14 }, radio: { g: .07, od: .9, w: .1 },
  f1: { g: .10, od: 1.3, w: .1 }, f2: { g: .16, od: 1.3, w: .18 }, cage: { g: .08, od: 1.5, w: .14 }, szczury: { g: .5, od: 1.4, w: .3 }, szyb: { g: .4, od: 1.8, w: .4 } };

export function otoczenieKomory({ port, miejsca, naPlan }) {
  let ctx = null, out, tlo, tloLP, sucho, mokro, szum = null, chce = false, duck = 1, idD = 0, blisko = 1, ost = null, kropla = 0, kapie = 0, metro = 14, ruch = null, licz = 0;
  const buf = {}, W = {}, graly = [];
  const wczytaj = n => buf[n] || (buf[n] = fetch(new URL(`snd/${n}.mp3`, import.meta.url)).then(r => (r.ok ? r.arrayBuffer() : Promise.reject(new Error(n)))).then(ab => new Promise((ok, zle) => { const p = ctx.decodeAudioData(ab, ok, zle); if (p && p.catch) p.catch(zle); })).catch(() => { delete buf[n]; return null; }));
  const slychac = () => chce && on() && !document.hidden;
  const gain = v => { const g = ctx.createGain(); g.gain.value = v; return g; }, filtr = (typ, f, q = .7) => { const b = ctx.createBiquadFilter(); b.type = typ; b.frequency.value = f; b.Q.value = q; return b; }, lacz = (...n) => { n.reduce((a, b) => (a.connect(b), b)); return n[0]; };
  // pogłos kanału: krótkie odbicia od bliskich ścian, potem ok. 3,2 s wybrzmiewania; góra gaśnie szybciej niż dół (mokry mur)
  const odbicia = () => { const SR = ctx.sampleRate, n = SR * 3.2 | 0, b = ctx.createBuffer(2, n, SR); let s = 7; const los = () => { s = (s * 16807) % 2147483647; return s / 1073741823.5 - 1; };
    for (let c = 0; c < 2; c++) { const d = b.getChannelData(c); let l = 0, suma = 0; for (let i = SR * .016 | 0; i < n; i++) { const t = i / SR, k = .42 * Math.exp(-t * 1.5) + .035; l += (los() - l) * k; d[i] = l * Math.exp(-t * 2.15) * Math.min(1, (t - .016) * 40) / Math.sqrt(k); }
      [[.011, .8], [.019, -.6], [.027, .5], [.038, -.42], [.052, .34], [.071, -.26]].forEach(([t, v], i) => { d[(t * (1 + (c ? .13 : 0) + i * .004)) * SR | 0] += v * 6; });
      for (let i = 0; i < n; i++) suma += d[i] * d[i]; const q = 1 / Math.sqrt(suma); for (let i = 0; i < n; i++) d[i] *= q; } return b; };
  const ustawP = (p, v, czas = .05) => { if (p.positionX) { const t = ctx.currentTime; p.positionX.setTargetAtTime(v.x, t, czas); p.positionY.setTargetAtTime(v.y, t, czas); p.positionZ.setTargetAtTime(v.z, t, czas); } else p.setPosition(v.x, v.y, v.z); };
  const panner = (v, od) => { const p = ctx.createPanner(); p.panningModel = port ? 'equalpower' : 'HRTF'; p.distanceModel = 'inverse'; p.refDistance = od; p.rolloffFactor = 1.35; if (p.positionX) { p.positionX.value = v.x; p.positionY.value = v.y; p.positionZ.value = v.z; } else p.setPosition(v.x, v.y, v.z); return p; };
  // źródło w scenie: we → k (włączanie) → wprost przez panner i osobno w pogłos
  const zrodlo = (n, v) => { const Z = ZR[n], k = gain(0), p = panner(v, Z.od), g = gain(Z.g), w = gain(Z.g * Z.w); k.connect(g); g.connect(p); p.connect(sucho); k.connect(w); w.connect(mokro); return W[n] = { we: k, p, v: -1, ust(x, czas = .12) { if (Math.abs(x - this.v) < .004) return; this.v = x; k.gain.setTargetAtTime(x, ctx.currentTime, czas); } }; };
  const petla = async (plik, z, od = 0) => { const b = await wczytaj(plik); if (!b || !ctx) return; const s = ctx.createBufferSource(); s.buffer = b; s.loop = true; s.loopStart = .1; s.loopEnd = .1 + PETLE[plik]; s.connect(z.we); s.start(0, .1 + od); };
  const zloz = () => {
    try { ctx = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { return false; }
    out = gain(BASE * glosnosc()); out.connect(ctx.destination); tlo = gain(0); tloLP = filtr('lowpass', 16000); tlo.connect(tloLP); tloLP.connect(out); sucho = gain(1); sucho.connect(tlo); mokro = ctx.createConvolver(); mokro.normalize = false; mokro.buffer = odbicia(); lacz(mokro, filtr('highpass', 90), tlo);
    szum = ctx.createBuffer(1, ctx.sampleRate * 3, ctx.sampleRate); { const d = szum.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; }
    const M = miejsca(), sz = () => { const s = ctx.createBufferSource(); s.buffer = szum; s.loop = true; s.start(0, Math.random() * 2); return s; }, osc = (typ, f, ds = 0) => { const o = ctx.createOscillator(); o.type = typ; o.frequency.value = f; o.detune.value = ds; o.start(); return o; };
    petla('woda', zrodlo('woda', M.woda)); petla('woda', zrodlo('woda2', M.woda2), 5.3); petla('leje', zrodlo('leje', M.leje)); if (M.wiatrak) petla('wiatrak', zrodlo('wiatrak', M.wiatrak)); petla('proj', zrodlo('proj', M.proj)); petla('tyka', zrodlo('tyka', M.tyka));
    // świetlówki i lampa: brzęczenie dwóch połówek sieci (100 Hz i harmoniczne)
    for (const [n, ds] of [['f1', 0], ['f2', 9], ['cage', -14]]) { const z = zrodlo(n, M[n]), a = osc('sawtooth', 100, ds), h = filtr('highpass', 180), l = filtr('lowpass', n === 'cage' ? 1500 : 3200); lacz(a, h, l, z.we); }
    lacz(sz(), filtr('bandpass', 2300, .8), zrodlo('radio', M.radio).we);
    { const z = zrodlo('szyb', M.szyb), f = filtr('bandpass', 260, 1.6), l = osc('sine', .07), lg = gain(110); lacz(l, lg); lg.connect(f.frequency); lacz(sz(), f, z.we); z.ust(1, 1.5); }
    // szczury: drobne pazurki (gęste, krótkie trzaski), miejsce jedzie za chmarą
    { const SR = ctx.sampleRate, b = ctx.createBuffer(1, SR * 2, SR), d = b.getChannelData(0); for (let k = 0; k < 110; k++) { const i0 = Math.random() * (d.length - 700) | 0, v = .15 + Math.random() * .85, n = 200 + Math.random() * 400 | 0; for (let i = 0; i < n; i++) d[i0 + i] += (Math.random() * 2 - 1) * v * Math.exp(-i / (n * .22)); }
      const s = ctx.createBufferSource(); s.buffer = b; s.loop = true; s.start(); lacz(s, filtr('bandpass', 2900, .7), zrodlo('szczury', M.szyb).we); }
    ruch = { g: gain(0), f: filtr('bandpass', 500, .9) }; lacz(sz(), ruch.f, ruch.g, out);
    Object.keys(PLAN).forEach(n => wczytaj(n)); return true;
  };
  const poziom = (czas = .4) => { if (ctx) { const t = ctx.currentTime; tlo.gain.setTargetAtTime(slychac() ? duck * blisko : 0, t, czas); tloLP.frequency.setTargetAtTime(blisko < 1 ? 1500 : 16000, t, czas); } };
  const stan = () => { if (slychac()) { if (!ctx && !zloz()) return; if (ctx.state === 'suspended') ctx.resume().catch(() => {}); poziom(.8); } else if (ctx && ctx.state === 'running') { tlo.gain.cancelScheduledValues(ctx.currentTime); tlo.gain.value = 0; ctx.suspend().catch(() => {}); } };
  addEventListener('storage', e => { if (e.key === KEY || e.key === null) stan(); else if (e.key === VKEY && ctx) out.gain.setTargetAtTime(BASE * glosnosc(), ctx.currentTime, .03); });
  document.addEventListener('visibilitychange', stan); for (const n of ['pointerdown', 'keydown']) addEventListener(n, () => { if (slychac() && ctx && ctx.state === 'suspended') ctx.resume().catch(() => {}); }, true);
  const sciszNa = s => { duck = .35; poziom(.12); clearTimeout(idD); idD = setTimeout(() => { duck = 1; poziom(.7); }, s * 1000); };
  // dźwięk pierwszego planu; pogl: ile idzie w pogłos kanału
  let teraz = null;
  const plan = async (n, pogl, prowadzi) => { if (!slychac() || !ctx) return; const moj = licz = licz + 1, t0 = performance.now(), b = await wczytaj(n); if (!b || moj !== licz || !slychac()) return; const d = (performance.now() - t0) / 1000; if (d > .6) return;
    if (teraz) { const t = ctx.currentTime; teraz.g.gain.setTargetAtTime(0, t, .06); try { teraz.s.stop(t + .4); } catch (e) {} }
    const s = ctx.createBufferSource(), g = gain(PLAN[n]), w = gain(pogl); s.buffer = b; s.connect(g); g.connect(out); g.connect(w); w.connect(pogloP()); s.start(); teraz = { s, g }; graly.push(n); if (prowadzi) { sciszNa(b.duration * .8); if (naPlan) naPlan(b.duration * .8); } };
  let pp = null; const pogloP = () => { if (!pp) { pp = ctx.createConvolver(); pp.normalize = false; pp.buffer = mokro.buffer; pp.connect(out); } return pp; };   // pogłos pierwszego planu nie przycicha z tłem
  // kropla: krótki ton idący w górę (pęcherzyk), prawie samo echo
  const kap = (v, g, f) => { const t = ctx.currentTime + .02, o = ctx.createOscillator(), k = gain(0), p = panner(v, 1.6), w = gain(.5), d = .035 + Math.random() * .03; o.frequency.setValueAtTime(f, t); o.frequency.exponentialRampToValueAtTime(f * (1.6 + Math.random() * .7), t + d);
    k.gain.setValueAtTime(0, t); k.gain.linearRampToValueAtTime(g, t + .002); k.gain.exponentialRampToValueAtTime(1e-4, t + d * 1.6); o.connect(k); k.connect(p); p.connect(sucho); k.connect(w); w.connect(mokro); o.start(t); o.stop(t + .2); o.onended = () => { p.disconnect(); w.disconnect(); }; };
  const pisk = v => { const t = ctx.currentTime + .02, o = ctx.createOscillator(), k = gain(0), p = panner(v, 1.2), w = gain(.4), f = 2600 + Math.random() * 900; o.type = 'triangle'; o.frequency.setValueAtTime(f, t); o.frequency.linearRampToValueAtTime(f * 1.35, t + .04); o.frequency.linearRampToValueAtTime(f * .9, t + .1); k.gain.setValueAtTime(0, t); k.gain.linearRampToValueAtTime(.05, t + .01); k.gain.linearRampToValueAtTime(0, t + .1); o.connect(k); k.connect(p); p.connect(sucho); k.connect(w); w.connect(mokro); o.start(t); o.stop(t + .15); o.onended = () => { p.disconnect(); w.disconnect(); }; };
  // daleki pociąg za ścianą: co kilkadziesiąt sekund niski pomruk narasta i odchodzi
  const pociag = () => { const t = ctx.currentTime, s = ctx.createBufferSource(), g = gain(0), p = ctx.createStereoPanner ? ctx.createStereoPanner() : gain(1), k = Math.random() < .5 ? -1 : 1; s.buffer = szum; s.loop = true; if (p.pan) { p.pan.setValueAtTime(-.7 * k, t); p.pan.linearRampToValueAtTime(.7 * k, t + 9); }
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(1.5, t + 4); g.gain.linearRampToValueAtTime(0, t + 9); lacz(s, filtr('lowpass', 85, .9), g, p, tlo); s.start(t); s.stop(t + 9.2); };

  return {
    start() { if (!chce) { chce = true; stan(); } },
    // klatka komory: E = { t, cam (Object3D), swiatla: { f1, f2, cage }, proj, leje, szczury: Vector3 | null, prad, dokrec }; dokrec: kursor obraca kadr tylko o kilkanaście stopni, więc głowa słuchacza skręca mocniej niż obraz, żeby było to słychać
    krok(E) {
      if (!ctx || !slychac()) return; const L = ctx.listener, t = ctx.currentTime, e = E.cam.matrixWorld.elements, dt = ost === null ? 0 : Math.min(.2, Math.max(0, E.t - ost)); ost = E.t;
      const P = [e[12], e[13], e[14]], q = E.dokrec || 0, F = [-e[8] * Math.cos(q) - e[10] * Math.sin(q), -e[9], e[8] * Math.sin(q) - e[10] * Math.cos(q)], G = [e[4], e[5], e[6]];
      if (L.positionX) { [['positionX', P[0]], ['positionY', P[1]], ['positionZ', P[2]], ['forwardX', F[0]], ['forwardY', F[1]], ['forwardZ', F[2]], ['upX', G[0]], ['upY', G[1]], ['upZ', G[2]]].forEach(([n, v]) => L[n].setTargetAtTime(v, t, .04)); } else { L.setPosition(...P); L.setOrientation(...F, ...G); }
      W.woda.ust(1, 1.2); W.woda2.ust(1, 1.2); W.leje.ust(E.leje); if (W.wiatrak) W.wiatrak.ust(1, 1.2); W.proj.ust(E.proj, .25); W.tyka.ust(1, 1.2); W.radio.ust(E.prad, .4); for (const n of ['f1', 'f2', 'cage']) W[n].ust(E.swiatla[n], .012);
      if (E.szczury) { ustawP(W.szczury.p, E.szczury); W.szczury.ust(1, .2); if (Math.random() < dt * 1.6) pisk(E.szczury); } else W.szczury.ust(0, .5);
      const M = miejsca(); if ((kapie -= dt) < 0) { kapie = .38 + Math.random() * .16; kap(M.kapie, .10, 900 + Math.random() * 200); }                          // rura po lewej w głębi kapie równo
      if ((kropla -= dt) < 0) { kropla = .9 + Math.random() * 3.2; kap({ x: (Math.random() - .5) * 6, y: -.3, z: 1 - Math.random() * 12 }, .14 + Math.random() * .14, 620 + Math.random() * 900); }   // pojedyncze krople ze sklepienia, gdziekolwiek
      if ((metro -= dt) < 0) { metro = 38 + Math.random() * 35; pociag(); }
    },
    strefa(z) { plan(z ? (licz % 2 ? 'ide1' : 'ide2') : 'wracam', .55, true); },
    przedmiot(id) { blisko = .5; poziom(.25); if (PLAN['p-' + id]) plan('p-' + id, .16, true); },
    odloz() { blisko = 1; poziom(.4); plan('odkladam', .3, false); },
    // zbliżanie i oddalanie oglądanego przedmiotu: ledwo słyszalny ruch powietrza, wyżej przy zbliżaniu
    zblizenie(v) { if (!ruch || !slychac()) return; const t = ctx.currentTime; ruch.g.gain.setTargetAtTime(Math.min(.22, Math.abs(v) * .3), t, .08); ruch.f.frequency.setTargetAtTime(v > 0 ? 850 : 420, t, .12); },
    sciszNa,
    stan: () => ({ gra: !!ctx && ctx.state === 'running' && slychac(), zrodla: Object.keys(W), graly: [...graly], tlo: tlo ? tlo.gain.value : 0 }),
    __wezly: () => ({ ctx, tlo: tloLP, out }),
  };
}
