// dźwięk strony: jedno miejsce prawdy dla głosów person i ikonki w rogu. Stan pamięta przeglądarka ('on' | 'off'); domyślnie wyłączony i bez wyboru.
// Wybór pada klikiem (ekran bramy albo ikonka), więc AudioContext można od razu utworzyć; po odświeżeniu strony przeglądarka blokuje dźwięk do pierwszego gestu.
const KEY = 'krzyk-sound';
// głośność całej strony (plus i minus nad ikonką): 1–VMAX, domyślnie VDEF; volGain = 1 przy domyślnej, a ucho słyszy równe kroki
const VKEY = 'krzyk-vol', BASE = .22;
export const VMAX = 8, VDEF = 5;
export function volume() { try { const v = parseInt(localStorage.getItem(VKEY), 10); return v >= 1 && v <= VMAX ? v : VDEF; } catch (e) { return VDEF; } }
export const volGain = () => Math.pow(volume() / VDEF, 1.6);
export function setVolume(v) {
  try { localStorage.setItem(VKEY, String(Math.max(1, Math.min(VMAX, v)))); } catch (e) {}
  if (ctx) master.gain.setTargetAtTime(BASE * volGain(), ctx.currentTime, .03);                    // płynnie, bez trzasku
  window.dispatchEvent(new CustomEvent('krzyk-vol', { detail: volume() }));
}
let ctx = null, master = null;
export function soundChoice() { try { const v = localStorage.getItem(KEY); return v === 'on' || v === 'off' ? v : null; } catch (e) { return null; } }
export const soundOn = () => soundChoice() === 'on';
export function audio() {
  if (typeof window === 'undefined') return null;
  if (!ctx) { try { ctx = new (window.AudioContext || window.webkitAudioContext)(); master = ctx.createGain(); master.gain.value = BASE * volGain(); master.connect(ctx.destination); } catch (e) { return null; } }
  if (ctx.state === 'suspended') ctx.resume().catch(() => {});
  return { ctx, master };
}
export function setSound(on) {
  try { localStorage.setItem(KEY, on ? 'on' : 'off'); } catch (e) {}
  if (on) audio();
  window.dispatchEvent(new CustomEvent('krzyk-sound', { detail: on }));
}
if (typeof window !== 'undefined') {
  const wake = () => { if (soundOn()) audio(); removeEventListener('pointerdown', wake, true); removeEventListener('keydown', wake, true); };
  addEventListener('pointerdown', wake, true); addEventListener('keydown', wake, true);
}
