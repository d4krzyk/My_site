// Zapas pikseli dla płócien, z których powstają tekstury (wspólny dla strony i ramek lokacji).
// Gdy telefon uśpi kartę, przeglądarka gubi grafikę: three.js wgrywa po powrocie tekstury od nowa, ale płótna 2D są już wtedy puste
// (także te z willReadFrequently), więc modele wracały czarne. Dlatego kopia pikseli leży w zwykłej pamięci i po powrocie trafia z powrotem na płótno.
const L = new Set();
const zdejmij = e => { const c = e.c.deref(); if (!c) { L.delete(e); return; } if (!c.width || !c.height) return;
  try { const x = c.getContext('2d', { willReadFrequently: true }); if (x && !(x.isContextLost && x.isContextLost())) e.px = x.getImageData(0, 0, c.width, c.height); } catch (_) {} };

// s: tekstura z płótna albo samo płótno (źródło, z którego rysują się inne płótna); zwraca to, co dostała
export function zapas(s) {
  const t = s.isTexture ? s : null, c = t ? t.image : s; if (!c || !c.getContext) return s;
  const e = { c: new WeakRef(c), t: t && new WeakRef(t), px: null }; L.add(e);
  setTimeout(() => zdejmij(e), 0);                                            // płótno jest już narysowane; kopia także dla tekstur, których gość jeszcze nie widział
  if (t) { t.onUpdate = () => { t.onUpdate = null; zdejmij(e); }; t.addEventListener('dispose', () => L.delete(e)); }   // i przy pierwszym wgraniu (płótna rysowane później)
  return s;
}
const oddaj = () => L.forEach(e => { const c = e.c.deref(), t = e.t && e.t.deref(); if (!c) { L.delete(e); return; }
  if (e.px && c.width === e.px.width && c.height === e.px.height) c.getContext('2d').putImageData(e.px, 0, 0); if (t) t.needsUpdate = true; });

// podpiąć do płótna każdego renderera WebGL: po odzyskaniu kontekstu płótna dostają swoje piksele (drugi raz po chwili, gdyby grafika wstawała dłużej).
// Zmiana rozmiaru tam i z powrotem jest konieczna: bez niej Chrome kopiuje z odzyskanego płótna WebGL na płótno 2D (drawImage) sam pusty obraz
export const pilnuj = cv => cv.addEventListener('webglcontextrestored', () => { const wstan = () => { oddaj(); cv.width += 1; cv.width -= 1; }; wstan(); setTimeout(wstan, 600); });

// Uśpienie karty: płótna z listy dostają świeżą kopię (ekrany i wyświetlacze się zmieniają), a płótna widoczne na stronie kopię na czas uśpienia.
// Próbka (małe płótno poza stroną) mówi po powrocie, czy grafika naprawdę zginęła; tylko wtedy puste płótna strony dostają swój obraz z powrotem
// (te, które rysują się co klatkę, zdążą się same narysować i nie są puste).
let W = [], P = null;
const pusto = c => { const d = new Uint32Array(c.getContext('2d').getImageData(0, 0, c.width, c.height).data.buffer); for (let i = 0; i < d.length; i++) if (d[i]) return false; return true; };
const uspij = () => { L.forEach(zdejmij); W = [];
  P = document.createElement('canvas'); P.width = P.height = 2; const x = P.getContext('2d'); if (!x) { P = null; return; } x.fillStyle = '#fff'; x.fillRect(0, 0, 2, 2);
  document.querySelectorAll('canvas').forEach(c => { try { const y = c.width && c.height && c.getContext('2d'); if (y) W.push([c, y.getImageData(0, 0, c.width, c.height)]); } catch (_) {} }); };
const obudz = () => { if (!P || !pusto(P)) return; P = null;
  W.forEach(([c, px]) => { if (c.isConnected && c.width === px.width && c.height === px.height && pusto(c)) c.getContext('2d').putImageData(px, 0, 0); }); W = []; };
if (typeof document !== 'undefined') document.addEventListener('visibilitychange', () => { if (document.hidden) uspij(); else [60, 400, 1200].forEach(ms => setTimeout(obudz, ms)); });
