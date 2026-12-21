// tło ekranu wyboru person: ciemne, eteryczne niebo „między wymiarami”, widziane jak wnętrze korytarza na wprost (wg szkicu autora, 2026-12-19).
// Góra ekranu to sufit, dół to podłoga: nieskończone płaszczyzny (w lewo i w prawo bez końca, jak Mode 7 / niebo z Jazz Jackrabbit 2), które w perspektywie
// uciekają ku środkowi, gdzie jest ciemny pas horyzontu („wgłębienie”, tekstura ginie w mgle). Na każdej płaszczyźnie leży kilka warstw mgły z dymnego
// szumu na różnych wysokościach (bliższa warstwa: większe teksele, szybszy przesuw), każda faluje jak wstążka z imion person (fala biegnąca wzdłuż
// ekranu, zmienna amplituda jak skręt, jaśniejsze pasma tam, gdzie wstążka się obraca); warstwy są półprzezroczyste z ditherem Bayera. Szum przesuwa się
// bokiem z prawa do lewa (oś X świata, nie w głąb). Sinusy z LUT (referencja demosceny w CLAUDE.md: Twister / sine scroller), mgła i jasność z LUT;
// barwy robi cykl palety (64 wpisy przeliczane raz na klatkę).
// Tekstura (public/krzyk/niebo.png): 4 kafle szumu 128×128 bez szwów z paczki CC0 Screaming Brain Studios „Noise”, skala szarości; każdy kafel ma mipy
// (128, 64, 32, 16, 8), żeby daleko przy horyzoncie nie było migotania i mory. Teksel jest kwadratowy w świecie płaszczyzny.
// Na telefonie niebo wystaje poza sekcję o zakładkę (--kp-bleed) i tam rozpuszcza się w tło strony ditherem Bayera. Piksele kwadratowe: płótno = rozmiar / PX.
import { RM, loop } from './core';

const TS = 128, NT = 4, NL = 64, MIPS = 5;
const BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
// Warstwy mgły (od najdalszej do najbliższej): [kafel, wysokość płaszczyzny (1 = najdalej od oka; mniejsza = bliżej, większe teksele, szybciej),
// prędkość wiatru (texele/s w lewo), krzywa krycia [lo, hi] (poniżej lo przezroczysto), jasność, fala [amplituda (px płótna), długość (px), prędkość (rad/s)]].
// Kafle (płynące włókna, odmiana B wybrana przez autora): 0 Melt 14, 1 Melt 06, 2 SuperPerlin 14, 3 Turbulence 11.
const LAYERS = [[0, 1, 6, [.3, .85], .7, [2.5, 150, .9]], [1, .82, 7, [.35, .85], .85, [3.5, 120, -1.1]], [3, .66, 8.5, [.45, .9], 1, [5, 95, 1.3]], [2, .52, 10, [.45, .9], 1.15, [7, 80, -1.5]]];
// Barwy (wariant „eter”, wybrany przez autora): eteryczna czerń, przez którą prześwituje mocny, nasycony kolor; dolne poziomy rampy (cut) to czerń,
// najwyższe dostają rozbłysk (glow). Wolny cykl fiolet ↔ cyjan całego nieba (period s), z lekkim przesunięciem między poziomami (band).
const SKY = { dark: [2, 0, 6], vio: [138, 22, 255], cya: [0, 214, 255], cut: .16, gamma: 1.5, glow: .45, period: 36, band: .012 };
// barwa nieba obudzonej persony (najechanie na maskę): Anxtan cyjan, Nugis fiolet, Stoir bordowa czerwień; bez najechania wraca wolny cykl fiolet ↔ cyjan
const PCOL = [[0, 214, 255], [150, 30, 255], [140, 0, 30]];
// Geometria: BH to połowa wysokości ciemnego pasa horyzontu (część widocznej wysokości); TEX: ile pikseli płótna ma teksel przy krawędzi ekranu
// (płaszczyzna o wysokości 1); FOG: krzywa mgły ku horyzontowi; VOID: jasność pustki (prześwity między warstwami i pas horyzontu).
const GEO = { kom: { BH: .1 }, tel: { BH: .07 }, TEX: 1.8, FOG: .55, VOID: .16 };
const SIN = Float32Array.from({ length: 1024 }, (_, i) => Math.sin(i / 1024 * Math.PI * 2)), sn = a => SIN[(Math.round(a * 162.97) % 1024 + 1024) % 1024];   // LUT sinusa (1024 kroki na okres)

export function initNiebo(cv, url) {
  const V = SKY, x = cv.getContext('2d');
  let mip = null, W = 0, H = 0, img = null, buf = null, edge = null, stopped = false, R = null;
  const PX = () => (innerWidth <= 700 ? 3 : 4);
  // paleta: indeks 0 = najciemniej; barwa poziomu przechodzi przez fiolet do cyjanu, a faza (czas + przesunięcie wg poziomu) to właściwy cykl palety
  const pal = new Uint32Array(NL), mix = (a, b, k) => a + (b - a) * k;
  let hotK = -1, hotW = 0, from = PCOL[0];                   // hotW: 0 = cykl, 1 = barwa persony (przejście płynne, ok. 0,8 s)
  const onHot = e => { hotK = e.detail >= 0 ? e.detail : -1; if (RM && mip) draw(0); }; addEventListener('krzyk-persona-hot', onHot);
  const palette = t => { const ph = t / 1000 / V.period * Math.PI * 2;
    for (let i = 0; i < NL; i++) { const k = Math.max(0, (i / (NL - 1) - V.cut) / (1 - V.cut)), v = Math.min(1, Math.pow(k, V.gamma) * 1.25), c = .5 - .5 * Math.cos(ph + i * V.band);   // c: 0 = fiolet, 1 = cyjan
      const g2 = Math.max(0, (k - .7) / .3) * V.glow;                                                    // rozbłysk najjaśniejszych smug
      const col = [0, 1, 2].map(q => { const sat = mix(mix(V.vio[q], V.cya[q], c), from[q], hotW); return mix(mix(V.dark[q], sat, v), Math.min(255, sat * 1.6 + 40), g2 * .75); });   // rozbłysk w jaśniejszy odcień tej samej barwy (nie w biel)
      pal[i] = 0xff000000 | (Math.round(col[2]) << 16) | (Math.round(col[1]) << 8) | Math.round(col[0]); } };

  // LUT wiersza (przeliczany tylko przy zmianie rozmiaru): rodzaj wiersza, odległość od środka d, krok tekstury na piksel (16.16), wiersz tekstury,
  // poziom mip, mgła (0..256) i połowa szerokości trapezu (dalej pustka). Kamera w środku korytarza: wiersz w odległości d od środka leży
  // na głębokości Z = F / d, punkt x na X = (x − cx) / d (w jednostkach wysokości sufitu); teksel kwadratowy w świecie: u = X · S, v = Z · S.
  let BR = 0, held = false;
  const size = () => { const px = PX(), w = cv.parentElement.clientWidth, h0 = cv.parentElement.clientHeight; if (!w || !h0) return false;
    const bl = Math.round(parseFloat(getComputedStyle(cv).getPropertyValue('--kp-bleed')) || 0), h = h0 + 2 * bl;
    const nw = Math.ceil(w / px), nh = Math.ceil(h / px), br = Math.round(bl / px); if (nw === W && nh === H && br === BR && img) return true;
    W = nw; H = nh; BR = br; cv.width = W; cv.height = H; cv.style.width = W * px + 'px'; cv.style.height = H * px + 'px'; cv.style.top = -bl + 'px';
    img = x.createImageData(W, H); buf = new Uint32Array(img.data.buffer);
    edge = new Uint8Array(H);
    for (let y = 0; y < H; y++) edge[y] = BR ? Math.max(0, Math.min(16, Math.round(Math.min(y, H - 1 - y) / BR * 16))) : 16;   // 16 = pełny piksel, mniej = rozpuszcza się ditherem (tylko w zakładce)
    const g = W < H ? GEO.tel : GEO.kom, Hv = H - 2 * BR, half = Hv / 2;
    R = { cy: H / 2, cx: W / 2, half, bh: Math.max(3, Math.round(Hv * g.BH)), F: half, S: half / GEO.TEX, wv: L.map(() => new Float32Array(W)), tw: L.map(() => new Uint16Array(W)) };
    const bh = R.bh; R.FOGL = Uint16Array.from({ length: Math.ceil((half - bh) * 4) + 1 }, (_, i) => Math.round(256 * Math.pow(Math.min(1, i / 4 / (half - bh)), GEO.FOG)));   // mgła ku horyzontowi (LUT co 1/4 piksela)
    return true; };

  const t0 = performance.now();   // cykl barw liczy się od startu (zaczyna od fioletu), a przesuw z czasu pętli
  const L = LAYERS, nL = L.length;
  // krycie warstwy z wartości szumu: 0..16 (porównywane z progiem Bayera), jasność: indeks palety 0..63 (jaśniejszy środek smugi)
  const ALPHA = L.map(([, , , [lo, hi]]) => Uint8Array.from({ length: 256 }, (_, a) => Math.round(16 * Math.max(0, Math.min(1, (a / 255 - lo) / (hi - lo))))));
  const SHADE = L.map(([, , , [lo], br]) => Uint16Array.from({ length: 256 }, (_, a) => Math.round(Math.min(63, (NL - 1) * br * (.35 + .65 * Math.max(0, (a / 255 - lo) / (1 - lo)))))));

  const draw = t => {
    if (!mip || !size()) return;
    if (hotK >= 0) { const tgt = PCOL[hotK]; from = from.map((v, q) => v + (tgt[q] - v) * (RM ? 1 : .25)); }   // zmiana persony: barwa przechodzi z poprzedniej
    hotW = RM ? (hotK >= 0 ? 1 : 0) : Math.max(0, Math.min(1, hotW + (hotK >= 0 ? .12 : -.08)));
    palette(RM ? 0 : held ? t : performance.now() - t0);
    const s = (RM ? 0 : t) / 1000, { cy, cx, bh, F, S, wv, tw, FOGL } = R;
    // fala wstążki na kolumnę (raz na klatkę): przesunięcie głębokości (px) i jasność skrętu (0..256), z LUT sinusa
    L.forEach(([, , , , , [amp, len, sp]], j) => { const k = Math.PI * 2 / len, w = wv[j], q = tw[j];
      for (let xx = 0; xx < W; xx++) { const ph = xx * k + s * sp + j * 1.7, tws = sn(xx * k * .37 - s * sp * .6 + j);   // skręt: wolniejsza fala modulująca amplitudę
        w[xx] = amp * sn(ph) * (.55 + .45 * tws); q[xx] = Math.round(256 * (.78 + .22 * sn(ph + Math.PI / 2) * tws)); } });
    const sc = L.map(l => (s * l[2]) % TS), vt = mip[L[0][0]][0], vS = TS - 1, vu = Math.round(s * 2.5 % TS * 65536), vk = Math.round(GEO.VOID * 63 * 256);
    for (let y = 0; y < H; y++) {
      const ed = edge[y], by = (y & 3) * 4, ceil = y + .5 < cy, d = Math.abs(y + .5 - cy), voff = ceil ? 0 : 61, vrowV = ((y >> 1) & vS) * TS;
      let o = y * W;
      for (let xx = 0; xx < W; xx++, o++) {
        const dz = BAY[by + (xx & 3)];
        if (ed < 16 && dz >= ed) { buf[o] = 0; continue; }
        let v = -1;
        for (let j = nL - 1; j >= 0 && v < 0; j--) {                                              // od najbliższej: pierwsza kryjąca warstwa wygrywa
          const dd = d + (ceil ? -wv[j][xx] : wv[j][xx]); if (dd <= bh) continue;                 // fala: sufit i podłoga falują w przeciwne strony
          const l = L[j], hS = l[1] * S, st = hS / dd, lv = st < 2 ? 0 : st < 4 ? 1 : st < 8 ? 2 : st < 16 ? 3 : 4, ts = TS >> lv;
          const u = ((xx - cx) * st + sc[j] + j * 41 + 8192) >> lv, vv = (F * st + voff + j * 29) >> lv;
          const a = mip[l[0]][lv][(vv & (ts - 1)) * ts + (u & (ts - 1))];
          if (ALPHA[j][a] <= BAY[(by + ((xx + j * 2) & 3) + j * 4) & 15]) continue;                // półprzezroczystość: dither Bayera (każda warstwa z przesuniętym wzorem)
          const f = FOGL[Math.min(FOGL.length - 1, (dd - bh) * 4 | 0)];
          v = Math.min(NL - 1, (SHADE[j][a] * f * tw[j][xx] / 256 + dz * 16) / 256 | 0);               // mgła ku horyzontowi i jasność skrętu wstążki
        }
        if (v < 0) { const q = vt[vrowV + ((((xx * 65536) >> 1) + vu >> 16) & vS)]; v = (q * vk + dz * 16 * 255) / (255 * 256) | 0; }   // pustka: płaski, bardzo słaby dym
        buf[o] = pal[v];
      }
    }
    x.putImageData(img, 0, 0); };

  // kafle i ich mipy (średnia z 2×2, kafel dalej bez szwów)
  const im = new Image(); im.decoding = 'async';
  im.onload = () => { if (stopped) return; const c = document.createElement('canvas'); c.width = TS; c.height = TS * NT; const g = c.getContext('2d'); g.drawImage(im, 0, 0);
    const d = g.getImageData(0, 0, TS, TS * NT).data;
    mip = Array.from({ length: NT }, (_, k) => { const lv = [Uint8Array.from({ length: TS * TS }, (_, i) => d[(k * TS * TS + i) * 4])];
      for (let m = 1; m < MIPS; m++) { const p = lv[m - 1], ps = TS >> (m - 1), n = ps >> 1, q = new Uint8Array(n * n);
        for (let yy = 0; yy < n; yy++) for (let xx = 0; xx < n; xx++) { const i = yy * 2 * ps + xx * 2; q[yy * n + xx] = (p[i] + p[i + 1] + p[i + ps] + p[i + ps + 1] + 2) >> 2; }
        lv.push(q); }
      return lv; });
    draw(0); };
  im.src = url;
  const ro = new ResizeObserver(() => { if (mip) draw(0); }); ro.observe(cv.parentElement);
  if (window.__krzykTest) window.__krzykTest.niebo = { hold: () => { held = true; }, draw: (t, hot) => { if (hot != null) { hotK = hot; hotW = hot >= 0 ? 1 : 0; from = hot >= 0 ? PCOL[hot] : from; } draw(t); } };   // hak do nagrań klatka po klatce
  if (!RM) loop(cv, 12, t => { if (!held) draw(t); });                    // niska liczba klatek wystarcza (ruch o całe piksele, jak w starych grach)
  return () => { stopped = true; ro.disconnect(); removeEventListener('krzyk-persona-hot', onHot); };
}
