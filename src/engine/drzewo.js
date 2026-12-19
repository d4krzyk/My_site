// drzewo za oknem pokoju (okno.js) w stylu pixel artu: ugięty pień z korzeniami i skośnymi bruzdami kory, konary, korona ułożona w kopułę
// z kilku mas, a każda masa z zaokrąglonych kęp (jasny wierzch od słońca, ciemny spód, cień własny dołu korony). Zimą gołe gałęzie
// sympodialne (kontynuacja i boczna na zmianę stron, zwężają się do 1 px), w listopadzie te same gałęzie z resztkami liści.
// Kołysanie przesuwa całe masy o pełne piksele, więc kępy się nie rozrywają. Bez losowości w czasie: kształt z ziarna.
// Rysuje do bufora kodów (Uint8Array w×h): 0 puste, 1-5 liście (cień wewnętrzny, cień, baza, światło, akcent), 6-9 kora (cień, ciemna,
// środek, światło), 10-11 kwiaty, 13 śnieg, 16-20 liście drugiej barwy (jesień: czerwieńsze masy)
const rng = s => () => (s = (s * 16807) % 2147483647) / 2147483647;
export const vnoise = (x, y, sc) => { const fx = x / sc, fy = y / sc, ix = Math.floor(fx), iy = Math.floor(fy), u = fx - ix, v = fy - iy, s = t => t * t * (3 - 2 * t);
  const a = hash(ix, iy), b = hash(ix + 1, iy), c = hash(ix, iy + 1), d = hash(ix + 1, iy + 1); return a + (b - a) * s(u) + (c - a) * s(v) + (a - b - c + d) * s(u) * s(v); };
const hash = (a, b) => { let h = (a * 374761393 + b * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };

// obrys korony (środek i półosie, względem podstawy pnia): spłaszczona elipsa, szersza niż wyższa, z dodatkowym płatem liści
// wysuniętym w lewo (w stronę pochylenia drzewa)
export const CROWN = { c: [-3, -38], r: [24, 15], lobe: { c: [-23, -34], r: [11, 8.5] } };
// współrzędne bryły do cieniowania: jedna gładka bryła dla całej korony, po lewej rozciągnięta na płat (bez osobnego, ciemnego brzegu płata)
const crownUV = (x, y) => { const L = CROWN.lobe, ext = CROWN.c[0] - (L.c[0] - L.r[0]) - 2;
  if (x >= CROWN.c[0]) return [(x - CROWN.c[0]) / CROWN.r[0], (y - CROWN.c[1]) / CROWN.r[1]];
  const t = Math.min(1, (CROWN.c[0] - x) / ext), k = t * t * (3 - 2 * t), cy = CROWN.c[1] + (L.c[1] - CROWN.c[1]) * k, ry = CROWN.r[1] + (L.r[1] + 2 - CROWN.r[1]) * k;
  return [(x - CROWN.c[0]) / ext, (y - cy) / ry]; };   // płat ma własny pion światła: jego wierzch też jest jasny

// faktura listowia: drobne kiście liści (komórki Voronoi ok. 3,4 px, każda jak mała kulka: jaśniejsza od słońca, ciemniejsza po drugiej
// stronie, ciemniejsza szczelina między kiściami po stronie cienia), liczona we współrzędnych drzewa, więc przy kołysaniu jedzie z masą
const leafTex = (x, y, lx, ly) => { const S = 3.4, gx = Math.floor(x / S), gy = Math.floor(y / S); let d1 = 1e9, d2 = 1e9, bx = 0, by = 0;
  for (let j = -1; j <= 1; j++) for (let i = -1; i <= 1; i++) { const cx = (gx + i + .15 + hash(gx + i, gy + j) * .7) * S, cy = (gy + j + .15 + hash(gy + j + 31, gx + i + 7) * .7) * S, d = (x - cx) ** 2 + (y - cy) ** 2;
    if (d < d1) { d2 = d1; d1 = d; bx = x - cx; by = y - cy; } else if (d < d2) d2 = d; }
  const R = S * .75, dot = (bx * lx + by * ly) / R, gap = Math.sqrt(d2) - Math.sqrt(d1) < .7;
  return Math.max(-1, Math.min(1, dot)) - (gap && dot < .2 ? .45 : 0); };

// kształt: stały, z ziarna. Współrzędne względem podstawy pnia (0,0), y w górę ujemne
export function buildTree(seed = 7, tseed = 3) {
  let r = rng(seed);
  // pień: krzywa od podstawy do rozwidlenia; całe drzewo jest lekko pochylone w lewo (lean() niżej, jak w ref. 13)
  const fork = [-1, -17];
  const trunk = { p: [[0, 0], [2, -6], [1, -12], fork], r0: 3.3, r1: 2.3 };
  // korona: pełna, zaokrąglona kopuła (nadelipsa CC/CR, najszersza w połowie wysokości, płaski spód nad pniem), zbudowana z kęp:
  // pierścień kęp na obrysie (ich zewnętrzny brzeg dotyka obrysu, więc sylwetka jest okrągła i falista), rząd kęp na płaskim spodzie i kępy w środku
  const clumps = [], CC = CROWN.c, CR = CROWN.r, pe = 2 / 2.15;
  const ring = 13;
  for (let k = 0; k < ring; k++) {
    const th = Math.PI * (.86 + 1.28 * k / (ring - 1)) + (r() - .5) * .12, ct = Math.cos(th), st = Math.sin(th);
    const ex = Math.sign(ct) * Math.abs(ct) ** pe, ey = Math.sign(st) * Math.abs(st) ** pe, rr = 5 + r() * 1.8;
    clumps.push({ c: [CC[0] + ex * (CR[0] - rr * .8), CC[1] + ey * (CR[1] - rr * .75)], r: rr, ph: r() * 6.283, v: r() });
  }
  for (let k = 0; k < 5; k++) { const f = k / 4 - .5; clumps.push({ c: [CC[0] + f * CR[0] * 1.35 + (r() - .5) * 2, CC[1] + CR[1] * .55 + r()], r: 5 + r() * 1.2, ph: r() * 6.283, v: r() }); }
  for (let y = -1; y <= 1; y++) for (let x = -1.5; x <= 1.5; x++) { if (Math.abs(x) > 1 && y) continue;
    clumps.push({ c: [CC[0] + x * CR[0] * .36 + (r() - .5) * 3, CC[1] + y * CR[1] * .4 + (r() - .5) * 2], r: 5.5 + r() * 1.5, ph: r() * 6.283, v: r() }); }
  // lewy płat: kępy na jego lewym, górnym i dolnym obrysie oraz dwie w środku
  { const L = CROWN.lobe; for (let k = 0; k < 6; k++) { const th = Math.PI * (.55 + 1.05 * k / 5) + (r() - .5) * .15, rr = 4.6 + r() * 1.4;
      clumps.push({ c: [L.c[0] + Math.cos(th) * (L.r[0] - rr * .8), L.c[1] + Math.sin(th) * (L.r[1] - rr * .75)], r: rr, ph: r() * 6.283, v: r() }); }
    for (const f of [-.3, .35]) clumps.push({ c: [L.c[0] + f * L.r[0], L.c[1] + (r() - .5) * 2], r: 5 + r(), ph: r() * 6.283, v: r() }); }
  // grupy kołysania (masy): lewa, prawa, wierzch, środek
  clumps.forEach(K => { const dx = K.c[0] - CC[0], dy = K.c[1] - CC[1]; K.m = dx < -CR[0] * .38 ? 0 : dx > CR[0] * .38 ? 1 : dy < -CR[1] * .3 ? 2 : 3; });
  const MASS = [0, 1, 2, 3].map(m => { const L = clumps.filter(K => K.m === m); return { c: [L.reduce((a, K) => a + K.c[0], 0) / L.length, L.reduce((a, K) => a + K.c[1], 0) / L.length] }; });
  // kolejność: od dołu do góry (górna kępa zachodzi na dolną spodem), w rzędzie od środka na boki
  clumps.sort((a, b) => (b.c[1] - a.c[1]) || (Math.abs(a.c[0] - CC[0]) - Math.abs(b.c[0] - CC[0])));
  // gołe gałęzie: drzewo binarne. Każda gałąź dzieli się na dwie (czasem trzy) cieńsze pod kątem ok. 25–45°, lekko falując i zawijając ku górze;
  // długość to część drogi do obrysu kopuły (CE, CER), więc końcówki układają się w zaokrągloną, wachlarzowatą sylwetkę
  const twigs = [], ends = []; r = rng(tseed);   // z osobnego ziarna: zmiana korony nie przestawia gałęzi
  const CE = [0, -33], CER = [31, 23];
  const reach = (x, y, a) => { const ux = Math.sin(a) / CER[0], uy = -Math.cos(a) / CER[1], px = (x - CE[0]) / CER[0], py = (y - CE[1]) / CER[1];
    const A = ux * ux + uy * uy, B = 2 * (px * ux + py * uy), C = px * px + py * py - 1; return Math.max(1.5, (-B + Math.sqrt(Math.max(0, B * B - 4 * A * C))) / (2 * A)); };
  const grow = (x, y, ang, th, d, m) => {
    const D = reach(x, y, ang), len = d >= 4 ? D * (.6 + r() * .35) : D * (d === 1 ? .42 : .4) * (.85 + r() * .3), segs = 3, pts = [[x, y]]; let a = ang;
    const bend = (r() - .5) * .3;
    for (let s = 0; s < segs; s++) { a += bend + (r() - .5) * .25; a *= .94; x += Math.sin(a) * len / segs; y -= Math.cos(a) * len / segs; pts.push([x, y]); }   // zawija ku górze
    if (d >= 3 && ends.some(e => Math.hypot(e[0] - x, e[1] - y) < 2.4)) return;   // bez splątania: końcówka nie ląduje przy innej
    ends.push([x, y]); twigs.push({ p: pts, r0: th, r1: Math.max(.5, th * .8), d, m });
    if (d >= 4 || len < 1.6) { if (d >= 4 && len > 3 && r() < .6) for (const f of [-1, 1]) { const ex = x + Math.sin(a + f * .5) * 2.2, ey = y - Math.cos(a + f * .5) * 2.2; if (ends.some(e => Math.hypot(e[0] - ex, e[1] - ey) < 1.6)) continue; ends.push([ex, ey]); twigs.push({ p: [[x, y], [ex, ey]], r0: .5, r1: .5, d: 5, m }); } return; }   // widełki Y na końcach
    const n = d >= 2 && d <= 3 && r() < .2 ? 3 : 2, spr = .42 + r() * .3;
    for (let k = 0; k < n; k++) { const f = n === 2 ? (k ? 1 : -1) : k - 1;
      grow(x, y, Math.max(-1.45, Math.min(1.45, a + f * spr * (n === 3 ? .9 : 1) + (r() - .5) * .15)), th * (n === 3 ? .5 : .6), d + 1, m); }
  };
  [[-.95, 2.2, 0], [-.05, 2.3, 2], [.9, 2.2, 1]].forEach(([a, th, m]) => grow(fork[0], fork[1], a, th, 1, m));
  // pochylenie w lewo: pień przechyla się mocniej, korona i gałęzie przesuwają się już tylko trochę (ścinanie zależne od wysokości)
  const lean = ([x, y]) => [x + (y > -17 ? .17 * y : -2.9 + .07 * (y + 17)), y];
  trunk.p = trunk.p.map(lean); for (const tw of twigs) tw.p = tw.p.map(lean);
  return { trunk, MASS, clumps, twigs };
}

// bezier przez punkty (kwadratowa/kubiczna) → gęsta łamana
const curve = (p, n = 12) => { const out = [];
  for (let i = 0; i <= n; i++) { const t = i / n; let q = p.map(v => v.slice());
    while (q.length > 1) { const nq = []; for (let k = 0; k < q.length - 1; k++) nq.push([q[k][0] + (q[k + 1][0] - q[k][0]) * t, q[k][1] + (q[k + 1][1] - q[k][1]) * t]); q = nq; }
    out.push(q[0]); } return out; };

// o: { w, h, ox, oy (podstawa pnia w buforze), kind: 'leaf' | 'bloom' (wiosna) | 'sparse' (listopad) | 'bare' (zima), snow, ls (-1 słońce z lewej, 1 z prawej),
//      sway: { amp, lean (w pikselach), t }, alt (jesień: kępy w trzech odcieniach) }
export function renderTree(T, o) {
  const { w, h, ox, oy, ls } = o, buf = new Uint8Array(w * h);
  const set = (x, y, c) => { x |= 0; y |= 0; if (x >= 0 && y >= 0 && x < w && y < h) buf[y * w + x] = c; };
  const get = (x, y) => (x >= 0 && y >= 0 && x < w && y < h) ? buf[y * w + x] : 0;
  // kołysanie: każda masa przesuwa się w całości o pełne piksele (kępy się nie rozrywają)
  const sw = o.sway || { amp: 0, lean: 0, t: 0 };
  const off = T.MASS.map((M, i) => { const hgt = -M.c[1] / 45; const s = Math.sin(sw.t / (2300 + i * 370) + i * 1.7) * sw.amp + Math.sin(sw.t / 900 + i) * sw.amp * .25 + sw.lean;
    return [Math.round(s * hgt), Math.round(Math.abs(s * hgt) * .25)]; });
  const bare = o.kind === 'bare', sparse = o.kind === 'sparse', CC = CROWN.c, CR = CROWN.r;
  // konar/gałąź jako rura o zmiennym promieniu: cieniowanie w poprzek (ciemny bok, środek, jasny brzeg) i skręcone bruzdy kory
  const tube = (pts, r0, r1, groove) => {
    const put = set;
    const n = pts.length - 1, L = []; let tot = 0; for (let i = 0; i < n; i++) { const d = Math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]); L.push(d); tot += d; }
    if (r0 < .95) { // cienka gałązka: linia 1 px bez dublowanych pikseli i bez schodków w kształcie L (pixel-perfect)
      const P = []; for (let i = 0; i < n; i++) { const a = pts[i], b = pts[i + 1], st = Math.max(1, Math.ceil(Math.max(Math.abs(b[0] - a[0]), Math.abs(b[1] - a[1]))));
        for (let s = 0; s <= st; s++) { const x = Math.round(ox + a[0] + (b[0] - a[0]) * s / st), y = Math.round(oy + a[1] + (b[1] - a[1]) * s / st), q = P[P.length - 1]; if (!q || q[0] !== x || q[1] !== y) P.push([x, y]); } }
      const out = []; for (let i = 0; i < P.length; i++) { const p = P[i], q = out[out.length - 1], nx = P[i + 1];
        if (q && nx && Math.abs(q[0] - nx[0]) === 1 && Math.abs(q[1] - nx[1]) === 1 && (p[0] === q[0] || p[1] === q[1])) continue; out.push(p); }
      for (const [x, y] of out) if (!get(x, y) || get(x, y) >= 6) put(x, y, 7); return; }
    let acc = 0;
    for (let i = 0; i < n; i++) { const a = pts[i], b = pts[i + 1], dx = b[0] - a[0], dy = b[1] - a[1], ll = L[i] || 1;
      const ra = r0 + (r1 - r0) * acc / tot, rb = r0 + (r1 - r0) * (acc + ll) / tot, R = Math.max(ra, rb);
      for (let y = Math.floor(Math.min(a[1], b[1]) - R - 1); y <= Math.ceil(Math.max(a[1], b[1]) + R + 1); y++)
        for (let x = Math.floor(Math.min(a[0], b[0]) - R - 1); x <= Math.ceil(Math.max(a[0], b[0]) + R + 1); x++) {
          const px = x + .5 - a[0] - .5, py = y + .5 - a[1] - .5; let k = (px * dx + py * dy) / (ll * ll); k = Math.max(0, Math.min(1, k));
          const cx = dx * k, cy = dy * k, rr = ra + (rb - ra) * k, s = ((px - cx) * -dy + (py - cy) * dx) / ll;   // s: odległość w poprzek, znak = strona
          if (Math.hypot(px - cx, py - cy) > rr) continue;
          const side = (s / rr) * (dy < 0 ? 1 : -1) * ls;   // >0: strona światła
          let c = side > .45 && rr >= 1.4 ? 9 : side > -.2 ? 8 : side > -.7 ? 7 : 6;
          if (groove && rr >= 2 && c >= 7 && hash(Math.round(s * 1.3 + (acc + k * ll) * .35), 3) < .28) c = c === 9 ? 8 : 7;   // bruzdy biegną skośnie (skręt pnia)
          put(ox + x, oy + y, c);
        }
      acc += ll; }
  };
  // pień i korzenie
  const tp = curve(T.trunk.p, 10);
  tube(tp, T.trunk.r0, T.trunk.r1, true);
  for (const [dx, len] of [[-1, 4], [1, 5], [-1, 2.5]]) { const sx = dx * 2; tube([[sx, -1.5], [sx + dx * len * .6, -.4], [sx + dx * len, .3]].map(p => p), 1.2, .6, false); }
  set(ox - 3, oy, 6); set(ox + 3, oy, 6);
  // konary (końce idą za swoją masą)
  // konary i gałęzie (końce idą za swoją masą); z liśćmi tylko grubsze poziomy, widoczne w kieszeniach cienia korony
  // z liśćmi: konary (poziom 1) widać pod koroną, cieńsze gałęzie tylko w prześwitach korony (osobny bufor), więc nic nie wystaje z liści
  const leafy = !bare && !sparse, drawTw = f => { for (const tw of T.twigs) { if (!f(tw)) continue; const e = off[tw.m]; tube(tw.p.map(q => [q[0] + e[0] * (q[1] < -26 ? 1 : .5), q[1] + e[1]]), tw.r0, tw.r1, tw.r0 > 1.5); } };
  drawTw(tw => !leafy || tw.d < 2);
  const keep = leafy ? buf.slice() : null; if (leafy) drawTw(tw => tw.d >= 2 && tw.d <= 3);
  const wood = buf.slice(); if (keep) buf.set(keep);
  // śnieg na gałęziach: biel na pikselach kory z pustym miejscem nad sobą, na łagodnych gałęziach
  if (o.snow) { const isB = c => c >= 6 && c <= 9, snow = [];
    for (let y = 1; y < Math.min(h, oy - 14); y++) for (let x = 1; x < w - 1; x++) { const c = buf[y * w + x]; if (!isB(c) || buf[(y - 1) * w + x]) continue;
      const ul = isB(buf[(y - 1) * w + x - 1]), ur = isB(buf[(y - 1) * w + x + 1]), l = isB(buf[y * w + x - 1]), rr = isB(buf[y * w + x + 1]);
      if (ul && ur) continue;                                            // wnętrze rozwidlenia
      if ((l || rr) && !(ul && !rr) && !(ur && !l) || (l && rr)) snow.push([x, y - 1]);   // łagodny wierzch gałęzi; stromy brzeg zostaje goły
      else if ((ul || ur) && (l || rr) && hash(x, y) < .5) snow.push([x, y - 1]); }
    for (const [x, y] of snow) set(x, y, 13); }
  if (bare) return buf;
  // korona
  const nearWood = (X, Y) => { for (let j = -2; j <= 1; j++) for (let i = -2; i <= 2; i++) { const c = wood[(Y + j) * w + X + i]; if (c >= 6 && c <= 9) return true; } return false; };
  const Lx = ls * .55, Ly = -.62, Lz = .56, Ln = Math.hypot(Lx, Ly, Lz), l2 = Math.hypot(Lx, Ly);
  // światło bryły korony: strona od słońca tylko trochę jaśniejsza od przeciwnej (słabsza składowa pozioma), żeby brzeg po stronie
  // cienia (zwłaszcza lewy płat) nie odstawał ciemną plamą; główna różnica to jasny wierzch i ciemniejszy spód
  const gloF = (U, V, Wz) => Math.max(-.15, (U * Lx * .25 + V * Ly + (.45 + .55 * Wz) * Lz) / Ln);
  // odcień liścia: bryła korony daje jasny wierzch od słońca i ciemniejszy spód (najciemniej płynnie w głębi nad pniem), kępa łagodny garb, a drobne kiście fakturę (bez pasów i kresek)
  const leafShade = (xw, yw, glo, loc, U, V) => { const val = .62 * glo + .25 * loc - Math.max(0, V - .35) * (1 - Math.abs(U)) * .9 + .27 * leafTex(xw + .5, yw + .5, Lx / l2, Ly / l2) + (hash(xw, yw) - .5) * .08;
    let c = val > .55 ? 5 : val > .25 ? 4 : val > -.12 ? 3 : val > -.45 ? 2 : 1;
    return c; };
  // wypełnienie bryły pod kępami: bez dziur z niebem między kępami (kołysze się ze środkową masą); w listopadzie bez niego
  if (!sparse) for (const [B, m] of [[CROWN, 3], [CROWN.lobe, 0]]) { const e = off[m], bc = B.c, br = B.r;
    for (let y = Math.floor(bc[1] - br[1]); y <= bc[1] + br[1]; y++) for (let x = Math.floor(bc[0] - br[0]); x <= bc[0] + br[0]; x++) {
      const U = (x + .5 - bc[0]) / (br[0] - 4), V = (y + .5 - bc[1]) / (br[1] - 4); if (Math.abs(U) ** 2.15 + Math.abs(V) ** 2.15 > 1 || V > .75) continue;
      const [gU, gV] = crownUV(x + .5, y + .5), gW = Math.sqrt(Math.max(0, 1 - Math.min(1, gU * gU + gV * gV)));
      set(ox + x + e[0], oy + y + e[1], leafShade(x, y, gloF(gU, gV, gW), .3, gU, gV)); } }
  T.clumps.forEach((K, ci) => {
    const e = off[K.m], cx = K.c[0] + e[0], cy = K.c[1] + e[1], R = K.r, Ry = R * (.82 + K.v * .18);
    const hc = hash(ci, 77), base = o.alt ? (hc > .8 ? 20 : 0) : 0;   // jesień: pojedyncze kępy złotsze
    for (let y = Math.floor(cy - Ry - 2); y <= Math.ceil(cy + Ry + 1); y++) for (let x = Math.floor(cx - R - 2); x <= Math.ceil(cx + R + 2); x++) {
      const u = (x + .5 - cx) / R, v = (y + .5 - cy) / Ry, th = Math.atan2(v, u), q = Math.hypot(u, v);
      const edge = 1 + (v < .2 ? .09 * Math.cos(th * 6 + K.ph) : -.04);   // falbanki liści na wierzchu, płaski spód
      const top = v < .3, hv = hash(x * 3 + 1, y * 5 + 2);
      if (q > edge + (top && hv < .22 ? .2 : 0)) continue;   // pojedyncze listki wystają z wierzchu kępy
      if (top && q > edge - .14 && hv > .7) continue;        // wcięcia w brzegu kępy
      if (sparse && (vnoise(x * 1.4 + 5, y * 1.4, 2.6) < .5 || !nearWood(ox + x, oy + y))) continue;   // listopad: płaty liści przy gałęziach, w tym samym okrągłym obrysie
      const wz = Math.sqrt(Math.max(0, 1 - Math.min(1, q * q)));
      const loc = (u * Lx * .35 + v * Ly + wz * Lz) / Ln;
      const [U, V] = crownUV(x + .5, y + .5), Wz = Math.sqrt(Math.max(0, 1 - Math.min(1, U * U + V * V)));
      const glo = gloF(U, V, Wz);
      let c = leafShade(x - e[0], y - e[1], glo, loc, U, V);
      if (V > .15 && V < .7 && Math.abs(U) < .7 && q < .7 && vnoise(x + 7, y + 3, 3) < .12) c = 0;   // prześwit w dolnej połowie: widać w nim gałąź
      if (c) set(ox + x, oy + y, c + base); else { const wd = wood[(oy + y) * w + ox + x]; set(ox + x, oy + y, wd); }
    }
  });
  // sprzątanie: samotne piksele liści przejmują barwę sąsiadów; pojedyncze odstające z sylwetki znikają
  const isL = c => (c >= 1 && c <= 5) || (c >= 16 && c <= 25);
  for (let pass = 0; pass < 2; pass++) for (let y = 1; y < h - 1; y++) for (let x = 1; x < w - 1; x++) { const i = y * w + x, c = buf[i]; if (!isL(c)) continue;
    let same = 0, nl = 0; const cnt = {};
    for (let j = -1; j <= 1; j++) for (let k = -1; k <= 1; k++) { if (!j && !k) continue; const d = buf[i + j * w + k]; if (d === c) same++; if (isL(d)) { nl++; cnt[d] = (cnt[d] || 0) + 1; } }
    const n4 = isL(buf[i - 1]) + isL(buf[i + 1]) + isL(buf[i - w]) + isL(buf[i + w]);
    if (n4 <= 1 && nl <= 2) { buf[i] = 0; continue; }
    if (!same) { let best = c, bn = 0; for (const d in cnt) if (cnt[d] > bn) { bn = cnt[d]; best = +d; } buf[i] = best; } }
  // kwiaty (wiosna): kiście 2 px na jaśniejszych liściach
  if (o.kind === 'bloom') T.clumps.forEach((K, ci) => { const e = off[K.m];
    for (let k = 0; k < 2; k++) { const a = Math.PI * (1.05 + hash(ci, k) * .9) + (ls > 0 ? .3 : -.3), d = .25 + hash(k, ci + 9) * .45;
      const x = Math.round(ox + K.c[0] + e[0] + Math.cos(a) * K.r * d), y = Math.round(oy + K.c[1] + e[1] + Math.sin(a) * K.r * .86 * d);
      const ok = (xx, yy) => { const c = get(xx, yy); return c >= 2 && c <= 5 || c === 10 || c === 11; };
      if (!ok(x, y) || !ok(x + 1, y) || !ok(x, y + 1)) continue;
      set(x, y, 11); set(x + 1, y, 10); set(x, y + 1, 10); } });
  return buf;
}
