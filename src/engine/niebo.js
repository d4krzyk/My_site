// tło ekranu wyboru person: ciemne, eteryczne niebo „między wymiarami” (wzór stylu: warstwa nieba z Jazz Jackrabbit 2, ale ciemna).
// Tylko płaska paralaksa: 2–3 warstwy smug chmur przesuwają się poziomo z różną prędkością, bez chmur w perspektywie.
// Tekstura (public/krzyk/niebo.png, z paczki CC0 Screaming Brain Studios) to trzy warstwy 256×96 zapisane jako indeksy jednej rampy (32 poziomy).
// Barwy wg referencji demosceny (CLAUDE.md, „Plasma Effect”): piksel to tylko indeks palety (suma indeksów warstw i LUT wiersza), a ruch barw
// fiolet → cyjan → fiolet robi cykl palety (64 wpisy przeliczane raz na klatkę), bez liczenia RGB na piksel i bez trygonometrii w pętli pikseli.
// Ekran wyboru jest pokryty niebem w całości; na telefonie niebo wystaje poza sekcję i tam brzeg rozpuszcza się w tło strony ditherem Bayera (piksele przezroczyste). Piksele kwadratowe: płótno = rozmiar / PX, rozmiar CSS = płótno × PX.
import { RM, loop } from './core';

const TW = 256, TH = 96, NL = 64;
const BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
// Wygląd (wariant „eter”, wybrany przez autora z trzech): eteryczna czerń, przez którą prześwituje mocny, nasycony kolor (jak eteryczne tła w grach PS1):
// dolne poziomy rampy (cut) to prawie czysta czerń, powyżej ostro rośnie nasycona barwa, a najwyższe poziomy dostają rozbłysk (glow).
// Trzy warstwy [nr tekstury, waga, prędkość px/s, rozciągnięcie w poziomie]; wolny cykl fiolet ↔ cyjan całego nieba (period s), z lekkim przesunięciem między poziomami (band).
const SKY = { L: [[1, 1, 1.6, .55], [0, .8, 4.2, .8], [2, .55, 9, 1.15]], dark: [2, 0, 6], vio: [138, 22, 255], cya: [0, 214, 255], cut: .36, gamma: 1.5, glow: .45,
  period: 36, band: .012, bias: [.45, 1, .5] };
// barwa nieba obudzonej persony (najechanie na maskę): Anxtan cyjan, Nugis fiolet, Stoir bordowa czerwień; bez najechania wraca wolny cykl fiolet ↔ cyjan
const PCOL = [[0, 214, 255], [150, 30, 255], [140, 0, 30]];

export function initNiebo(cv, url) {
  const V = SKY, x = cv.getContext('2d');
  let tex = null, W = 0, H = 0, img = null, buf = null, rowM = null, edge = null, stopped = false;
  const PX = () => (innerWidth <= 700 ? 3 : 4);
  // paleta: indeks 0 = najciemniej; barwa poziomu przechodzi przez fiolet do cyjanu, a faza (czas + przesunięcie wg poziomu) to właściwy cykl palety
  const pal = new Uint32Array(NL), mix = (a, b, k) => a + (b - a) * k;
  let hotK = -1, hotW = 0, from = PCOL[0];                   // hotW: 0 = cykl, 1 = barwa persony (przejście płynne, ok. 0,8 s)
  const onHot = e => { hotK = e.detail >= 0 ? e.detail : -1; if (RM && tex) draw(0); }; addEventListener('krzyk-persona-hot', onHot);
  const palette = t => { const ph = t / 1000 / V.period * Math.PI * 2;
    for (let i = 0; i < NL; i++) { const k = Math.max(0, (i / (NL - 1) - V.cut) / (1 - V.cut)), v = Math.min(1, Math.pow(k, V.gamma) * 1.25), c = .5 - .5 * Math.cos(ph + i * V.band);   // c: 0 = fiolet, 1 = cyjan
      const g2 = Math.max(0, (k - .7) / .3) * V.glow;                                                    // rozbłysk najjaśniejszych smug
      const col = [0, 1, 2].map(q => { const sat = mix(mix(V.vio[q], V.cya[q], c), from[q], hotW); return mix(mix(V.dark[q], sat, v), Math.min(255, sat * 1.6 + 40), g2 * .75); });   // rozbłysk w jaśniejszy odcień tej samej barwy (nie w biel)
      pal[i] = 0xff000000 | (Math.round(col[2]) << 16) | (Math.round(col[1]) << 8) | Math.round(col[0]); } };
  // zakładka (--kp-bleed): niebo wystaje nad i pod sekcję i rozpuszcza się ditherem właśnie tam, więc sam ekran wyboru (cały ekran) jest pokryty w całości,
  // a przejście widać tylko w trakcie przewijania (telefon: palcem; komputer: awaryjnie, np. paskiem, bo skok sekcjami staje równo z ekranem)
  let BR = 0;
  const size = () => { const px = PX(), w = cv.parentElement.clientWidth, h0 = cv.parentElement.clientHeight; if (!w || !h0) return false;
    const bl = Math.round(parseFloat(getComputedStyle(cv).getPropertyValue('--kp-bleed')) || 0), h = h0 + 2 * bl;
    const nw = Math.ceil(w / px), nh = Math.ceil(h / px), br = Math.round(bl / px); if (nw === W && nh === H && br === BR && img) return true;
    W = nw; H = nh; BR = br; cv.width = W; cv.height = H; cv.style.width = W * px + 'px'; cv.style.height = H * px + 'px'; cv.style.top = -bl + 'px';
    img = x.createImageData(W, H); buf = new Uint32Array(img.data.buffer);
    // LUT wiersza: jaśniejsze pasmo „między wymiarami” nieco poniżej środka, ciemniej u góry i u dołu (mnożnik w stałym przecinku 8.8)
    rowM = new Uint16Array(H); edge = new Uint8Array(H); const [b0, b1, b2] = V.bias;
    for (let y = 0; y < H; y++) { const k = y / (H - 1), m = k < .56 ? b0 + (b1 - b0) * Math.sin(k / .56 * Math.PI / 2) : b1 + (b2 - b1) * (1 - Math.cos((k - .56) / .44 * Math.PI / 2));
      rowM[y] = Math.round(m * 256); edge[y] = BR ? Math.max(0, Math.min(16, Math.round(Math.min(y, H - 1 - y) / BR * 16))) : 16; }   // 16 = pełny piksel, mniej = rozpuszcza się ditherem (tylko w zakładce)
    return true; };
  const t0 = performance.now();   // cykl barw liczy się od startu (zaczyna od fioletu), a przesuw warstw z czasu pętli
  const draw = t => {
    if (!tex || !size()) return;
    if (hotK >= 0) { const tgt = PCOL[hotK]; from = from.map((v, q) => v + (tgt[q] - v) * (RM ? 1 : .25)); }   // zmiana persony: barwa przechodzi z poprzedniej
    hotW = RM ? (hotK >= 0 ? 1 : 0) : Math.max(0, Math.min(1, hotW + (hotK >= 0 ? .12 : -.08)));
    palette(RM ? 0 : performance.now() - t0);
    const L = V.L, nL = L.length, sum = L.reduce((a, l) => a + l[1], 0), norm = Math.round((NL - 1) / (31 * sum) * 256 * 1.25);
    const ux = new Int32Array(nL), du = new Int32Array(nL), w = new Int32Array(nL), base = new Int32Array(nL);
    L.forEach((l, j) => { du[j] = Math.round(TW / W * l[3] * 65536 * (W / 360)) >> 0; w[j] = Math.round(l[1] * 256); });
    for (let y = 0; y < H; y++) {
      const ty = Math.min(TH - 1, (y * TH / H) | 0), m = rowM[y], ed = edge[y], by = (y & 3) * 4;
      for (let j = 0; j < nL; j++) { base[j] = (L[j][0] * TH + ty) * TW; ux[j] = Math.round((RM ? j * 37 : t / 1000 * L[j][2] * (TW / 360) + j * 37) * 65536) | 0; }
      let o = y * W;
      for (let xx = 0; xx < W; xx++, o++) {
        if (ed < 16 && BAY[by + (xx & 3)] >= ed) { buf[o] = 0; for (let j = 0; j < nL; j++) ux[j] += du[j]; continue; }
        let s = 0; for (let j = 0; j < nL; j++) { s += tex[base[j] + ((ux[j] >> 16) & (TW - 1))] * w[j]; ux[j] += du[j]; }
        let v = ((s >> 8) * norm >> 8) * m >> 8; if (v > NL - 1) v = NL - 1;
        buf[o] = pal[v];
      }
    }
    x.putImageData(img, 0, 0); };
  const im = new Image(); im.decoding = 'async';
  im.onload = () => { if (stopped) return; const c = document.createElement('canvas'); c.width = TW; c.height = TH * 3; const g = c.getContext('2d'); g.drawImage(im, 0, 0);
    const d = g.getImageData(0, 0, TW, TH * 3).data; tex = new Uint8Array(TW * TH * 3); for (let i = 0; i < tex.length; i++) tex[i] = d[i * 4] >> 3; draw(0); };
  im.src = url;
  const ro = new ResizeObserver(() => { if (tex) draw(0); }); ro.observe(cv.parentElement);
  if (!RM) loop(cv, 12, t => draw(t));                    // niska liczba klatek wystarcza (ruch o całe piksele, jak w starych grach)
  return () => { stopped = true; ro.disconnect(); removeEventListener('krzyk-persona-hot', onHot); };
}
