// dźwięki działu Krzyk: wejście (kolaż, wywoływany stempel, maszyna do pisania), kafelki (najechanie, rozpad i powrót, pięć przejść) i niebo ekranu wyboru person.
// Próbki w public/krzyk/snd; każda jest zmiksowana dokładnie pod czasy swojej animacji, więc zmieniając animację, trzeba zmiksować próbkę od nowa. Odtwarzacz: probki.js.
import { probki } from './probki';
import { audio, soundOn, tloPod } from '../lib/sound';
import { asset } from '../lib/base';

// rozpad i powrót kafelków są tylko tłem dla dźwięku wybranego przejścia (decyzja autora 2026-12-22)
const SND = { kolaz: 1.35, stempel: 1.9, klaw1: .5, klaw2: .5, klaw3: .5, klaw4: .5, 'na-muz': .5, 'na-per': .42, 'na-obr': .45, 'na-tel': .22, rozpad: .28, powrot: .24,
  sluchawki: 3.2, portal: 1.55, kaseta: 2, kamera: 1.65, telefon: 1.5, wybor: 1.9, niebo: .75 };
const GLOWNE = ['kolaz', 'sluchawki', 'portal', 'kaseta', 'kamera', 'telefon', 'wybor'];
const P = probki(SND, n => asset(`/krzyk/snd/${n}.mp3`), 'krzyk', GLOWNE);
let cicho = () => {};   // najechanie na kafelek milknie, gdy rusza przejście
export const graj = (n, ...r) => { if (GLOWNE.includes(n) || n === 'rozpad') cicho(.2); return P.graj(n, ...r); };
const WEJSCIE = ['kolaz', 'stempel', 'klaw1', 'klaw2', 'klaw3', 'klaw4'], RESZTA = Object.keys(SND).filter(n => !WEJSCIE.includes(n) && n !== 'niebo');
// najpierw wejście, reszta po chwili; niebo dopiero, gdy ekran wyboru person zbliży się do okna
export function initKrzykGlos() { P.init(WEJSCIE); const id = setTimeout(() => P.init(RESZTA), 1500), f = e => { if (e.detail) P.przygotuj(RESZTA); }; addEventListener('krzyk-sound', f);
  return () => { clearTimeout(id); removeEventListener('krzyk-sound', f); P.cisza(); }; }

// maszyna do pisania: jedno uderzenie na literę (spacja ciszej), bez powtórzeń tej samej próbki pod rząd
let kl = 0; export const klawisz = ch => { kl = (kl + 1 + Math.floor(Math.random() * 3)) % 4; graj(`klaw${kl + 1}`, 0, 0, ch === ' ' ? .45 : .75 + Math.random() * .4); };

// najechanie na kafelek: przedmiot odzywa się raz, nie częściej niż co 0,7 s
const NA = { walkman: 'na-muz', heads: 'na-per', minidv: 'na-obr', phone: 'na-tel' }, kiedy = {};
export const najedz = kind => { const t = performance.now(); if (t - (kiedy[kind] || -1e4) < 700) return; kiedy[kind] = t; cicho(.1); cicho = P.graj(NA[kind]); };

// niebo między wymiarami: pętla, która wyłania się, gdy ekran wyboru wjeżdża w okno, i gaśnie po wyjściu. Obudzona maska zabarwia je własnym akordem (zdarzenie `krzyk-persona-hot`,
// to samo, które barwi obraz): Anxtan wysokie, drżące szkło, Nugis ciepły, szeroki dur, Stoir niskie, puste kwinty jak organy.
const AKORD = [{ f: [622.3, 659.3, 932.3], typ: 'sine', lfo: 7.3, gl: .35, v: .07, hz: 5000 }, { f: [220, 277.2, 329.6, 493.9], typ: 'triangle', lfo: .45, gl: .2, v: .1, hz: 2400 }, { f: [73.4, 110, 146.8, 220.5], typ: 'sawtooth', lfo: .16, gl: .15, v: .12, hz: 420 }];
export function nieboGlos(el) {
  let gen = null, k = 0, hot = -1, zyje = true, zgas = false, tlo = 1;
  const wlacz = async () => {
    if (gen || !soundOn() || !zyje) return; const moj = gen = {}; const b = await P.wczytaj('niebo'), a = b && audio(); if (!a) { if (gen === moj) gen = null; return; }
    const { ctx, master } = a; await P.gotowy(ctx); if (gen !== moj || !zyje || !soundOn()) { if (gen === moj) gen = null; return; }
    const g = ctx.createGain(); g.gain.value = 0; g.connect(master); const s = ctx.createBufferSource(); s.buffer = b; s.loop = true; s.loopStart = .1; s.loopEnd = .1 + 26; s.connect(g); s.start(0, .1);   // zapas 0,1 s z obu stron: opóźnienie dekodera mp3 nie rozrywa szwu
    const osc = [], barwy = AKORD.map(A => { const w = ctx.createGain(), f = ctx.createBiquadFilter(); w.gain.value = 0; f.type = 'lowpass'; f.frequency.value = A.hz; f.connect(w); w.connect(g);
      const d = ctx.createGain(), l = ctx.createOscillator(), lg = ctx.createGain(); d.gain.value = 1 - A.gl; l.frequency.value = A.lfo; lg.gain.value = A.gl; l.connect(lg); lg.connect(d.gain); d.connect(f); l.start(); osc.push(l);
      A.f.forEach((h, i) => { for (const c of [-5, 6]) { const o = ctx.createOscillator(); o.type = A.typ; o.frequency.value = h; o.detune.value = c + i * 2; o.connect(d); o.start(); osc.push(o); } }); return w; });
    Object.assign(moj, { ctx, g, s, osc, barwy }); ustaw();
    if (window.__krzykTest) (window.__krzykTest.krzyk ||= []).push('niebo');
  };
  const wylacz = () => { const q = gen; gen = null; if (!q || !q.ctx) return; const t = q.ctx.currentTime; q.g.gain.setTargetAtTime(0, t, .25); [q.s, ...q.osc].forEach(o => { try { o.stop(t + 1.5); } catch (e) {} }); setTimeout(() => q.g.disconnect(), 1700); };
  const ustaw = () => { if (!gen || !gen.ctx) return; const t = gen.ctx.currentTime; gen.g.gain.setTargetAtTime(document.hidden || zgas ? 0 : SND.niebo * k * tlo, t, zgas || tlo < 1 ? .35 : .5); gen.barwy.forEach((w, i) => w.gain.setTargetAtTime(i === hot ? AKORD[i].v : 0, t, i === hot ? .45 : .7)); };
  const stan = () => { if (k > 0 && soundOn()) { if (gen) ustaw(); else wlacz(); } else if (gen) wylacz(); };
  const io = new IntersectionObserver(es => { const e = es[es.length - 1], h = Math.min(e.boundingClientRect.height, innerHeight) || 1, q = e.isIntersecting ? Math.min(1, e.intersectionRect.height / h) : 0; k = q < .15 ? 0 : q * q; stan(); }, { threshold: [0, .15, .3, .45, .6, .75, .9, 1] });
  const naHot = e => { hot = e.detail; ustaw(); }, naDzwiek = () => stan(), naKarte = () => ustaw(), zgasnij = () => { zgas = true; ustaw(); }, wroc = () => { zgas = false; ustaw(); };
  const bezTla = tloPod(v => { tlo = v; ustaw(); });   // inny dźwięk prowadzi (przejście, imię persony, scenka, karty): niebo schodzi na jego czas w tło
  io.observe(el); addEventListener('krzyk-persona-hot', naHot); addEventListener('krzyk-sound', naDzwiek); addEventListener('krzyk-persona-wybor', zgasnij); addEventListener('pageshow', wroc); document.addEventListener('visibilitychange', naKarte);
  if (window.__krzykTest) window.__krzykTest.nieboGlos = () => ({ gra: !!(gen && gen.ctx), k, hot, tlo, g: gen && gen.g ? gen.g.gain.value : 0 });
  return () => { zyje = false; bezTla(); io.disconnect(); removeEventListener('krzyk-persona-hot', naHot); removeEventListener('krzyk-sound', naDzwiek); removeEventListener('krzyk-persona-wybor', zgasnij); removeEventListener('pageshow', wroc); document.removeEventListener('visibilitychange', naKarte); wylacz(); };
}
