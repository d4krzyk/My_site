// Głos Anxtan w chwili przebudzenia (komora.html): sama synteza WebAudio, bez plików. Jeden AudioContext, tworzony dopiero po kliknięciu maski i tylko przy włączonym dźwięku strony.
// Zdarzenia są funkcją czasu od kliknięcia (T z komory: LK drżenie, RU ruszenie na nas, SKR przestrach, FL lot do rogu), więc zawsze trafiają w animację, także gdy dźwięk włączy się w połowie.
import { VKEY, glosnosc } from './muzyka.js';
const KEY = 'krzyk-sound', on = () => { try { return localStorage.getItem(KEY) === 'on'; } catch (e) { return false; } };
const hs = (a, b = 0) => { const s = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lerp = (a, b, k) => a + (b - a) * k;

// Rozpisuje całą sekwencję na ctx (też OfflineAudioContext: podgląd i test poziomów). t0 = chwila kliknięcia w czasie ctx, from = ile sekund już minęło (wcześniejsze zdarzenia przepadają). Zwraca czas końca.
export function przebudzenie(ctx, dest, t0, T, from = 0) {
  const { LK, RU, SKR, FL, still, port } = T, side = port ? -.45 : -.75, at = a => t0 + a, SR = ctx.sampleRate;
  // tor: szyna → kompresor → miękki ogranicznik (nigdy ponad .42) → wyjście; do tego krótki pogłos kanału
  const bus = ctx.createGain(), comp = ctx.createDynamicsCompressor(), lim = ctx.createWaveShaper(), out = ctx.createGain(), wet = ctx.createGain(), rev = ctx.createConvolver();
  comp.threshold.value = -20; comp.ratio.value = 6; comp.attack.value = .004; comp.release.value = .16; bus.gain.value = .8; wet.gain.value = .42;
  lim.curve = Float32Array.from({ length: 1025 }, (_, i) => .42 * Math.tanh((i / 512 - 1) * 2.2)); out.gain.value = .9;
  { const n = SR * 1.5 | 0, b = ctx.createBuffer(2, n, SR); for (let c = 0; c < 2; c++) { const d = b.getChannelData(c); let lp = 0; for (let i = 0; i < n; i++) { const u = i / n; lp += ((hs(i, c + 3) * 2 - 1) - lp) * (.5 - .4 * u); d[i] = lp * Math.pow(1 - u, 3.2) * (i < SR * .012 ? 0 : 1); } } rev.buffer = b; }
  bus.connect(comp); { const hp = ctx.createBiquadFilter(); hp.type = 'highpass'; hp.frequency.value = 320; bus.connect(hp); hp.connect(wet); } wet.connect(rev); rev.connect(comp); comp.connect(lim); lim.connect(out); out.connect(dest);
  const NB = ctx.createBuffer(1, SR, SR); { const d = NB.getChannelData(0); for (let i = 0; i < SR; i++) d[i] = hs(i, 17) * 2 - 1; }
  const noise = (a, len) => { const s = ctx.createBufferSource(); s.buffer = NB; s.loop = true; s.start(at(a), hs(a, 5) * .9); s.stop(at(a + len)); return s; };
  const gain = v => { const g = ctx.createGain(); g.gain.value = v; return g; }, bpf = (f, q, type = 'bandpass') => { const b = ctx.createBiquadFilter(); b.type = type; b.frequency.value = f; b.Q.value = q; return b; };
  const pan = p => { if (!ctx.createStereoPanner) return gain(1); const n = ctx.createStereoPanner(); n.pan.value = p; return n; };
  const osc = (type, f, a, len) => { const o = ctx.createOscillator(); o.type = type; o.frequency.setValueAtTime(f, at(a)); o.start(at(a)); o.stop(at(a + len)); return o; };
  const ch = (...n) => { n.reduce((p, q) => (p.connect(q), q)); return n[0]; }, ok = a => a >= from - .001;

  // stuk porcelany: kilka nieharmonicznych, szybko gasnących tonów i krótki trzask
  const clack = (a, f, v, p, seed) => { if (!ok(a)) return; const P = pan(p); P.connect(bus);
    [1, 2.31, 3.87, 5.43].forEach((m, i) => { const g = gain(0), d = (.085 - i * .014) * (.8 + hs(seed, i) * .5); g.gain.setValueAtTime(0, at(a)); g.gain.linearRampToValueAtTime(v * [.5, .38, .26, .14][i], at(a + .0015)); g.gain.exponentialRampToValueAtTime(1e-4, at(a + d)); ch(osc('sine', f * m * (1 + (hs(seed, i + 7) - .5) * .05), a, d + .01), g, P); });
    const g = gain(0); g.gain.setValueAtTime(v * .5, at(a)); g.gain.exponentialRampToValueAtTime(1e-4, at(a + .018)); ch(noise(a, .03), bpf(f * 2.6, 1.2), g, P); };
  // sylaba odwróconej mowy (jak blip Anxtan w src/engine/voices.js): narasta i nagle się urywa, formant skacze
  const syl = (a, i, v, dst, pitch = 1, d = .05) => { if (!ok(a)) return; const r = hs(i, 1), f = (420 + r * 760) * pitch * (i % 9 === 8 ? 1.8 : 1), g = gain(0); g.gain.setValueAtTime(1e-4, at(a)); g.gain.linearRampToValueAtTime(v, at(a + d * .85)); g.gain.linearRampToValueAtTime(1e-4, at(a + d * .97));
    const o = osc('square', f, a, d + .01); o.frequency.exponentialRampToValueAtTime(f * (.82 + hs(i, 5) * .36), at(a + d)); ch(o, bpf(620 + hs(i, 3) * 1900, 5), g, dst); ch(noise(a, d), bpf(2200 + hs(i, 4) * 2200, 2.5), gain(.35), g); };

  // 1. zbieranie kawałków: szmer oderwania, stuk domknięcia i cichsze dogrywki, gdy kawałek drży na miejscu (czasy z maskMove: szczęka, skroń, czoło)
  [['G', -.25, 1180], ['B', .3, 1560], ['A', .12, 1370]].forEach(([, p, f], j) => { const s = .8 + j * .42;
    [0, .05, .13].forEach((d, i) => clack(s + d + hs(j, i) * .02, f * (.9 + hs(j, i + 3) * .5), .10 - i * .02, p, j * 9 + i));
    clack(s + .8, f, .5, p, j * 9 + 4); clack(s + .86, f * 1.27, .24, p, j * 9 + 5); clack(s + .94, f * 1.12, .12, p, j * 9 + 6); if (!still) clack(s + 1.45, f * 1.4, .10, p, j * 9 + 7); });
  if (still) {   // ograniczenie animacji: maska nie podlatuje, więc bez wdechu i krzyku; samo ciche mamrotanie w drodze do rogu
    const P = pan(0); P.pan && (P.pan.setValueAtTime(0, at(FL[0])), P.pan.linearRampToValueAtTime(side, at(FL[1]))); P.connect(bus); for (let i = 0; i < 26; i++) syl(FL[0] + i * .075, i, .3 * (1 - i / 30), P); return at(FL[1] + 1.8); }

  // 2. drżenie: nerwowe dukanie, coraz gęstsze i wyższe, ze szczękaniem porcelany
  { let a = LK, i = 0; while (a < RU + .1) { const k = cl((a - LK) / (RU - LK)), st = hs(i, 9) < .3; syl(a, i, .2 + .22 * k, bus, 1 + .25 * k); if (st) syl(a + .028, i, .15 + .15 * k, bus, .8); if (i % 3 === 1) clack(a + .02, 2100 + hs(i, 2) * 900, .06 + .06 * k, (hs(i, 6) - .5) * .5, 60 + i); a += lerp(.085, .038, k) + (hs(i, 8) < .12 ? .07 : 0); i++; } }
  // 3. dolot: wdech, szept i pisk; głośność jak 1/odległość wzdłuż tej samej krzywej co ruch maski (run w komora.html), ucięte w chwili przestrachu
  if (from < SKR) { const s = Math.max(RU, from), len = SKR - s, N = 48, vol = [], fr = [], br = []; for (let i = 0; i <= N; i++) { const x = cl((s + len * i / N - RU) / (SKR - RU)), run = (1 - Math.pow(.125, Math.pow(x, 1.5))) / .875, near = .92 / lerp(6.6, .92, run); vol.push(near * cl(x * 6)); fr.push(430 * Math.pow(5.2, Math.pow(x, 1.4))); br.push(700 + 3900 * Math.pow(x, 1.6)); }
    const curve = (p, c, k = 1) => p.setValueCurveAtTime(Float32Array.from(c, v => v * k), at(s), len - .012), cut = gain(1); cut.gain.setValueAtTime(1, at(SKR - .012)); cut.gain.linearRampToValueAtTime(0, at(SKR)); cut.connect(bus);
    { const b = bpf(700, 1.6), g = gain(0); curve(b.frequency, br); curve(g.gain, vol, .85); ch(noise(s, len), b, g, cut); }                                  // wdech
    { const g = gain(0), am = gain(.5), lf = osc('square', 23, s, len); curve(g.gain, vol, .5); lf.frequency.linearRampToValueAtTime(41, at(SKR)); ch(lf, gain(.5), am.gain); ch(noise(s, len), bpf(3100, 5), am, g, cut); }   // szept: poszatkowany
    [['triangle', 1, .17], ['sawtooth', 1.007, .06], ['sine', 2.02, .06]].forEach(([w, m, v]) => { const o = osc(w, 430 * m, s, len), g = gain(0), vb = osc('sine', 31, s, len), vg = gain(22); curve(o.frequency, fr, m); curve(g.gain, vol, v); ch(vb, vg, o.frequency); ch(o, g, cut); }); }   // pisk
  // 4. przestrach: krótki, urwany krzyk i trzask zapalanych świateł
  if (ok(SKR)) { const d = .21, g = gain(0); g.gain.setValueAtTime(0, at(SKR)); g.gain.linearRampToValueAtTime(1, at(SKR + .006)); g.gain.setValueAtTime(1, at(SKR + d * .55)); g.gain.linearRampToValueAtTime(.8, at(SKR + d - .008)); g.gain.linearRampToValueAtTime(0, at(SKR + d)); g.connect(bus);
    const F = [[1150, 3, 1.1], [2350, 4, 1], [3500, 5, .6]].map(([f, q, v]) => { const b = bpf(f, q); ch(b, gain(v), g); return b; });
    const rough = osc('sawtooth', 74, SKR, d), rg = gain(150); rough.connect(rg);
    [0, 13, -17].forEach((dt, i) => { const o = osc('sawtooth', 760, SKR, d); o.detune.value = dt; o.frequency.exponentialRampToValueAtTime(1460, at(SKR + .045)); o.frequency.exponentialRampToValueAtTime(1180, at(SKR + d)); rg.connect(o.frequency); const m = gain(.42); o.connect(m); F.forEach(b => m.connect(b)); });
    { const n = noise(SKR, d), m = gain(.5); n.connect(m); m.connect(F[1]); m.connect(F[2]); }
    { const l = SKR + .015, k = gain(0), o = osc('sine', 128, l, .3); o.frequency.exponentialRampToValueAtTime(44, at(l + .16)); k.gain.setValueAtTime(0, at(l)); k.gain.linearRampToValueAtTime(.95, at(l + .003)); k.gain.exponentialRampToValueAtTime(1e-3, at(l + .26)); ch(o, k, bus);
      const h = gain(0); h.gain.setValueAtTime(0, at(l)); h.gain.linearRampToValueAtTime(.8, at(l + .002)); h.gain.exponentialRampToValueAtTime(1e-3, at(l + .07)); ch(noise(l, .09), bpf(1700, .7), h, bus); } }
  // 5. ucieczka: urwany oddech i coraz cichsze, ciemniejsze mamrotanie, które przesuwa się w lewo razem z maską
  { const P = pan(0), lp = bpf(5200, .5, 'lowpass'), a0 = SKR + .42, a1 = FL[1] + .9; if (P.pan) { P.pan.setValueAtTime(0, at(FL[0])); P.pan.linearRampToValueAtTime(side, at(FL[1])); } lp.frequency.setValueAtTime(5200, at(a0)); lp.frequency.exponentialRampToValueAtTime(900, at(a1)); ch(lp, P, bus);
    if (ok(a0 - .1)) { const g = gain(0); g.gain.setValueAtTime(0, at(a0 - .1)); g.gain.linearRampToValueAtTime(.3, at(a0 + .08)); g.gain.linearRampToValueAtTime(0, at(a0 + .12)); ch(noise(a0 - .1, .24), bpf(1900, 1.4), g, lp); }
    let a = a0 + .16, i = 40; while (a < a1) { const k = (a - a0) / (a1 - a0); syl(a, i, .85 * Math.pow(1 - k, 1.4), lp, 1.05 - .3 * k, .05 + .02 * k); a += lerp(.05, .1, k) + (hs(i, 8) < .16 ? .12 : 0); i++; } }
  return at(FL[1] + .9 + 1.6);
}

// Sterowanie na żywo: start(t) po kliknięciu; słucha wyłącznika dźwięku strony (ten sam localStorage, zdarzenia ze strony i z innych ramek).
export function glos(T) {
  let ctx = null, born = null, timer = 0, vol = null;                                             // born: performance.now() kliknięcia
  const stop = () => { clearTimeout(timer); if (ctx) { const c = ctx; ctx = null; try { c.suspend().then(() => c.close()).catch(() => {}); } catch (e) {} } };
  const age = () => (performance.now() - born) / 1000, END = T.FL[1] + 2.6;
  const play = () => { if (ctx || born === null || !on() || age() > END) return; try { ctx = new (window.AudioContext || window.webkitAudioContext)(); } catch (e) { return; } const c = ctx; const g = vol = c.createGain(); g.gain.value = glosnosc(); g.connect(c.destination);
    c.resume().then(() => { if (ctx !== c) return; const a = age(), lat = c.outputLatency || c.baseLatency || 0; przebudzenie(c, g, c.currentTime + .03 - a - lat, T, a); timer = setTimeout(stop, (END - a) * 1000 + 300); }).catch(() => {}); };
  const sync = () => on() ? play() : stop(), W = [window]; try { if (window.top !== window && window.top.document) W.push(window.top); } catch (e) {}
  addEventListener('storage', e => { if (e.key === KEY || e.key === null) sync(); else if (e.key === VKEY && ctx) vol.gain.setTargetAtTime(glosnosc(), ctx.currentTime, .03); }); W.forEach(w => w.addEventListener('krzyk-sound', sync));
  addEventListener('pagehide', () => { stop(); W.forEach(w => w.removeEventListener('krzyk-sound', sync)); });
  return { start: () => { if (born !== null) return; born = performance.now(); play(); }, stan: () => ctx ? ctx.state : null };
}
