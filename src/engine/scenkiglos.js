// Odgłosy scenek między maskami (scenki.js): krótkie i rzadkie, tą samą syntezą i głosami co imiona person (voices.js), bez plików dźwiękowych.
// Grają tylko przy włączonym dźwięku strony; bez niego nie powstaje AudioContext. Każda scenka ma własny węzeł głośności, więc przerwanie od razu ją wycisza.
import { soundOn, audio } from '@/lib/sound';
import { blip } from './voices';

const ton = (c, o, t, { f, d, g = .3, typ = 'sine', lp = 0, a = .01 }) => {                   // pojedynczy ton: f = kolejne wysokości, d = czas, g = głośność, a = narastanie
  const q = c.createOscillator(), e = c.createGain(); q.type = typ; f.forEach((v, i) => (i ? q.frequency.exponentialRampToValueAtTime(v, t + d * i / (f.length - 1)) : q.frequency.setValueAtTime(v, t)));
  e.gain.setValueAtTime(.0001, t); e.gain.linearRampToValueAtTime(g, t + a); e.gain.setValueAtTime(g, t + Math.max(a, d * .5)); e.gain.exponentialRampToValueAtTime(.0001, t + d);
  if (lp) { const b = c.createBiquadFilter(); b.type = 'lowpass'; b.frequency.value = lp; b.Q.value = 3; q.connect(b); b.connect(e); } else q.connect(e); e.connect(o); q.start(t); q.stop(t + d + .02);
};
const slowo = (c, o, t, k, s, dt, g) => { const v = c.createGain(); v.gain.value = g; v.connect(o); [...s].forEach((ch, i) => blip(c, v, k, ch, i, i === s.length - 1, t + i * dt)); };   // kilka liter głosem persony
const pomruk = (c, o, t, g = .5, d = .7) => { ton(c, o, t, { f: [92, 74, 66], d, g, typ: 'sawtooth', lp: 340, a: .06 }); ton(c, o, t, { f: [46, 38], d, g: g * .7, a: .06 }); };
const pisk = (c, o, t, g = .5, s = 'aiaiai') => { slowo(c, o, t, 0, s, .055, g); ton(c, o, t, { f: [980, 1500, 1180], d: s.length * .055, g: .05 * g, typ: 'square', lp: 2600 }); };

// [czas w scence, co zagrać]; kolejność jak w SCENKI
const PLAN = [
  [[1.63, (c, o, t) => { slowo(c, o, t, 1, 'bu', .10, 1); }], [1.80, (c, o, t) => pisk(c, o, t, .8, 'aiaiaiai')], [2.55, (c, o, t) => slowo(c, o, t, 1, 'hehehe', .13, .55)],                                                 // Bu!: okrzyk, jąkany pisk, chichot
    [5.62, (c, o, t) => ton(c, o, t, { f: [110, 84, 58], d: .8, g: .45, typ: 'sawtooth', lp: 300, a: .16 })]],                                                                                                         // …i westchnienie Stoira
  [[2.12, (c, o, t) => pomruk(c, o, t, .55, .9)]],                                                                                                                                                                     // Karcące: pomruk
  [[.52, (c, o, t) => pisk(c, o, t, .4, 'ai')], [1.93, (c, o, t) => { ton(c, o, t, { f: [190, 520, 330], d: .22, g: .4, typ: 'triangle' }); slowo(c, o, t + .05, 1, 'p', .1, .5); }],                                     // Kawałek: odpada, odbicie rogiem
    [2.72, (c, o, t) => pomruk(c, o, t, .3, .4)], [4.5, (c, o, t) => pisk(c, o, t, .6, 'aia')]],                                                                                                                       // Stoir go zatrzymuje, Anxtan wciska
  [[.9, (c, o, t) => { slowo(c, o, t, 0, 'psiupsiu', .06, .16); slowo(c, o, t + .28, 1, 'mhm', .11, .14); }], [2.1, (c, o, t) => { slowo(c, o, t, 1, 'hihi', .09, .14); slowo(c, o, t + .2, 0, 'siuspsiu', .055, .16); }],   // Szept: ciche szepty na zmianę
    [3.42, (c, o, t) => pomruk(c, o, t, .5, .55)], [3.72, (c, o, t) => pisk(c, o, t, .35, 'ii')]],
  [.25, .95, 1.6].flatMap(t0 => [[t0, (c, o, t) => slowo(c, o, t, 2, 's', .1, .32)], [t0 + .30, (c, o, t) => slowo(c, o, t, 1, 's', .1, .30)]]).concat([[3.76, (c, o, t) => pomruk(c, o, t, .4, .6)]]),               // Lustro: blip Stoira i echo Nugis
  [[.4, (c, o, t) => { const e = c.createGain(), b = c.createBiquadFilter(), D = 9.1; b.type = 'lowpass'; b.frequency.setValueAtTime(110, t); b.frequency.linearRampToValueAtTime(260, t + D); e.connect(o); b.connect(e);        // Wpatrzone: bardzo cichy, narastający niski ton; milknie, gdy maski znieruchomieją
    e.gain.setValueAtTime(.0001, t); e.gain.exponentialRampToValueAtTime(.16, t + D); e.gain.linearRampToValueAtTime(.0001, t + D + .06); [48, 48.7, 72.4].forEach((f, i) => { const q = c.createOscillator(); q.type = i ? 'sawtooth' : 'sine'; q.frequency.value = f; q.connect(b); q.start(t); q.stop(t + D + .1); }); }]],
];

export function glosy() {
  let bus = null;
  const ucisz = () => { if (!bus) return; const { g, c } = bus, t = c.currentTime; bus = null; g.gain.cancelScheduledValues(t); g.gain.setValueAtTime(g.gain.value, t); g.gain.linearRampToValueAtTime(0, t + .03); setTimeout(() => g.disconnect(), 80); };
  const wyl = e => { if (!e.detail) ucisz(); }, kar = () => { if (document.hidden) ucisz(); };
  addEventListener('krzyk-sound', wyl); document.addEventListener('visibilitychange', kar);
  return { ucisz, koniec() { ucisz(); removeEventListener('krzyk-sound', wyl); document.removeEventListener('visibilitychange', kar); },
    graj(i, a, b) {                                                                             // odgłosy z przedziału czasu (a, b]
      for (const [t, f] of PLAN[i] || []) if (t > a && t <= b) { if (!soundOn() || document.hidden) return; const au = audio(); if (!au || au.ctx.state !== 'running') return;
        if (!bus) { const g = au.ctx.createGain(); g.connect(au.master); bus = { g, c: au.ctx }; } f(au.ctx, bus.g, au.ctx.currentTime + .005); } } };
}
