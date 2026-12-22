// Muzyka komory Anxtan: powolny doom jazz „ze starego głośnika projektora”. Rusza po zapaleniu świateł i tylko przy włączonym dźwięku strony; wtedy dopiero pobiera się plik.
// Plik gra przez <audio> (strumień, bez dekodowania całości do pamięci), kończy się wybrzmieniem i rusza od nowa jak szpula. Głośność i barwa zależą od miejsca (STREFY),
// a gdy odzywa się Anxtan, muzyka przycicha (sciszNa). Kontekst dźwięku podaje komora.
const KEY = 'krzyk-sound', on = () => { try { return localStorage.getItem(KEY) === 'on'; } catch (e) { return false; } };
// głośność strony (plus i minus przy ikonce dźwięku, src/lib/sound.js: ten sam klucz i wzór)
export const VKEY = 'krzyk-vol', glosnosc = () => { try { const v = parseInt(localStorage.getItem(VKEY), 10); return Math.pow((v >= 1 && v <= 8 ? v : 5) / 5, 1.6); } catch (e) { return 1; } };
// strefa: [głośność, odcięcie góry w Hz]: przy ekranie słychać głośnik z bliska, w biurze gra zza ściany
const STREFY = { main: [.19, 3200], screen: [.29, 9000], tech: [.15, 1700], office: [.125, 1100] };

export function muzykaKomory(dajCtx, plik) {
  let el = null, g = null, f = null, ctx = null, chce = false, strefa = 'main', duck = 1, tm = 0;
  const ustaw = (czas = .5) => { if (!g) return; const [v, hz] = STREFY[strefa] || STREFY.main, t = ctx.currentTime; g.gain.setTargetAtTime(v * duck * glosnosc(), t, czas); f.frequency.setTargetAtTime(hz, t, czas); };
  const graj = () => {
    if (!chce || !on() || document.hidden) return;
    if (!el) { ctx = dajCtx(); if (!ctx) return; el = new Audio(plik); el.loop = true; el.preload = 'auto';
      const s = ctx.createMediaElementSource(el); f = ctx.createBiquadFilter(); f.type = 'lowpass'; f.Q.value = .5; f.frequency.value = 900; g = ctx.createGain(); g.gain.value = 0; s.connect(f); f.connect(g); g.connect(ctx.destination); }
    if (ctx.state === 'suspended') ctx.resume().catch(() => {});
    const p = el.play(); if (p) p.catch(() => {}); ustaw(1.6);
  };
  const stop = () => { if (el) { el.pause(); g.gain.cancelScheduledValues(ctx.currentTime); g.gain.value = 0; } };
  const stan = () => (on() && !document.hidden ? graj() : stop());
  addEventListener('storage', e => { if (e.key === KEY || e.key === null) stan(); else if (e.key === VKEY) ustaw(.05); }); document.addEventListener('visibilitychange', stan); addEventListener('pagehide', stop);
  return {
    start() { if (!chce) { chce = true; graj(); } },
    strefa(n) { if (n !== strefa) { strefa = n; ustaw(); } },
    sciszNa(s) { duck = .3; ustaw(.12); clearTimeout(tm); tm = setTimeout(() => { duck = 1; ustaw(.7); }, s * 1000); },
    stan: () => ({ gra: !!el && !el.paused, t: el ? el.currentTime : 0, strefa, g: g ? g.gain.value : 0 }),
  };
}
