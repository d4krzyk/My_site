// pole wyborów Krzyka: gdy trwa animacja jednej opcji, pozostałe kafelki pękają falą od wybranej opcji na trójkąty w stylu PS1 i spalają się
// czerwonym, pikselowym ogniem od krawędzi (jak spalenie kart w bramie, tylko w krwi zamiast cyjanu), a po powrocie do pola wyborów składają się z powrotem.
// Czyste 2D (bez WebGL, więc bez nowego kontekstu): w chwili rozpadu kafelek jest zrzucany na teksturę (tektura płyty, płótno z modelem, podpisy),
// dzielony na trójkąty z drgniętej siatki, a każdy trójkąt to bryła 3D: obrót wokół własnej osi, krótki ruch w głąb i trochę na boki, rzut perspektywiczny,
// wierzchołki przyciągnięte do siatki pikseli, mapowanie afiniczne tekstury (jak PS1), płaskie cieniowanie z normalnej, tył trójkąta to zwęglona tektura.
// Ogień: czoło spalania wchodzi od brzegów trójkąta w głąb (pasy: biel/żółć przy materiale, pomarańcz, czerwień, krwista czerń zwęglenia, za nią nic),
// z krawędzi ulatuje czerwony żar; przezroczystość przechodzi przez próg Bayera. Stan trójkąta jest funkcją czasu, więc składanie to ta sama animacja wstecz.
import { RM, BAYER } from './core';

const FPS = 18, PX = 2, FOC = 760, CELL = 60, WAVE = 1700, BURNV = 520, BACK = .75;
const FIRE = ['#fff1c1', '#ffb347', '#ff5a1a', '#c2202a', '#5a0d10', '#1e0606'];   // od czoła spalania na zewnątrz: biel/żółć → pomarańcz → czerwień → krew → węgiel
const ease = k => 1 - Math.pow(1 - k, 3);
const hh = (a, b) => { const v = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return v - Math.floor(v); };
const plates = new Map();
function plateImg(url) {
  if (!plates.has(url)) { const im = new Image(); im.decoding = 'async'; im.src = url; plates.set(url, im); }
  return plates.get(url);
}

// zrzut wyglądu kafelka (bez obrotu) na płótno w rozdzielczości nakładki: płyta, model z jego maską, podpisy
function capture(btn) {
  const w = btn.offsetWidth, h = btn.offsetHeight, tw = Math.max(2, Math.round(w / PX)), th = Math.max(2, Math.round(h / PX));
  const c = document.createElement('canvas'); c.width = tw; c.height = th; const x = c.getContext('2d'); x.imageSmoothingEnabled = false;
  x.scale(tw / w, th / h);
  const m = /url\(["']?([^"')]+)["']?\)/.exec(getComputedStyle(btn).backgroundImage || ''), im = m && plateImg(m[1]);
  if (im && im.complete && im.naturalWidth) x.drawImage(im, 0, 0, w, h); else { x.fillStyle = '#2a2018'; x.fillRect(0, 0, w, h); }
  const cv = btn.querySelector('canvas');
  if (cv && cv.width && cv.offsetWidth) {
    const t = document.createElement('canvas'); t.width = cv.offsetWidth; t.height = cv.offsetHeight; const tx = t.getContext('2d');
    tx.imageSmoothingEnabled = false; tx.drawImage(cv, 0, 0, t.width, t.height);
    const phone = btn.classList.contains('k-pick-phone') && cv.offsetWidth > cv.offsetHeight * 1.3, r = Math.min(t.width, t.height) / 2;
    tx.globalCompositeOperation = 'destination-in';
    tx.save(); tx.translate(t.width / 2, t.height / 2); if (phone) tx.scale(t.width / t.height, 1);   // maska jak w CSS: radial-gradient(closest-side, #000 70–75%, przezroczysty)
    const g = tx.createRadialGradient(0, 0, 0, 0, 0, r); g.addColorStop(phone ? .75 : .7, '#000'); g.addColorStop(1, 'rgba(0,0,0,0)');
    tx.fillStyle = g; tx.fillRect(-t.width, -t.height, t.width * 2, t.height * 2); tx.restore();
    x.drawImage(t, cv.offsetLeft, cv.offsetTop, cv.offsetWidth, cv.offsetHeight);
  }
  btn.querySelectorAll('.k-pick-t,.k-pick-s').forEach(s => {
    const cs = getComputedStyle(s); if (cs.display === 'none' || !s.offsetWidth) return;
    x.save(); x.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`; x.fillStyle = cs.color; x.textBaseline = 'middle';
    x.shadowColor = '#000'; x.shadowBlur = 5;
    const lh = parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.2, words = (s.textContent || '').trim().split(/\s+/), lines = [];
    let ln = ''; words.forEach(wd => { const n = ln ? ln + ' ' + wd : wd; if (ln && x.measureText(n).width > s.offsetWidth + 1) { lines.push(ln); ln = wd; } else ln = n; }); if (ln) lines.push(ln);
    const al = cs.textAlign === 'right' || cs.textAlign === 'end' ? 'right' : cs.textAlign === 'left' || cs.textAlign === 'start' && !s.closest('.k-trio') ? 'left' : 'center';
    x.textAlign = al; const ax = al === 'right' ? s.offsetLeft + s.offsetWidth : al === 'left' ? s.offsetLeft : s.offsetLeft + s.offsetWidth / 2;
    const y0 = s.offsetTop + s.offsetHeight / 2 - (lines.length - 1) * lh / 2;
    lines.forEach((l, i) => x.fillText(l, ax, y0 + i * lh)); x.restore();
  });
  return { c, w, h, tw, th, px: x.getImageData(0, 0, tw, th).data };          // piksele tekstury: barwa pyłu w wariancie c
}

// rozkład kafelka na trójkąty: drgnięta siatka, każdy czworokąt cięty losową przekątną
function shards(tile) {
  const { w, h } = tile.tex, nx = Math.max(3, Math.round(w / CELL)), ny = Math.max(3, Math.round(h / CELL));
  const P = [];
  for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) {
    const ex = i === 0 || i === nx, ey = j === 0 || j === ny;
    P.push([(i + (ex ? 0 : (Math.random() - .5) * .7)) / nx * w, (j + (ey ? 0 : (Math.random() - .5) * .7)) / ny * h]);
  }
  const id = (i, j) => j * (nx + 1) + i, out = [], ca = Math.cos(tile.ang), sa = Math.sin(tile.ang);
  const rot = (px, py) => [px * ca - py * sa, px * sa + py * ca], r = () => Math.random();
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
    const a = P[id(i, j)], b = P[id(i + 1, j)], c = P[id(i + 1, j + 1)], d = P[id(i, j + 1)];
    (r() < .5 ? [[a, b, c], [a, c, d]] : [[a, b, d], [b, c, d]]).forEach(tri => {
      const gx = (tri[0][0] + tri[1][0] + tri[2][0]) / 3, gy = (tri[0][1] + tri[1][1] + tri[2][1]) / 3;
      const [cx, cy] = rot(gx - w / 2, gy - h / 2);                                  // środek w układzie kafelka (z jego obrotem), względem środka
      const off = tri.map(p => { const [ox, oy] = rot(p[0] - gx, p[1] - gy); return [ox, oy, 0]; });
      const uv = tri.map(p => [p[0] / w * tile.tex.tw, p[1] / h * tile.tex.th]);
      let ax = [r() - .5, r() - .5, (r() - .5) * .5]; const al = Math.hypot(...ax) || 1; ax = ax.map(q => q / al);
      // krótki lot: kilkadziesiąt pikseli od miejsca pęknięcia, w głąb (maleje ku środkowi kafelka), lekko w dół; wszystko spala się, zanim doleci dalej
      out.push({ cx, cy, off, uv, ax, rnd: r(), sp: 22 + r() * 30, vz: 140 + r() * 150, g: 40 + r() * 50, w: (2 + r() * 2.5) * (r() < .5 ? -1 : 1),
        sparks: Array.from({ length: 3 }, () => ({ at: r(), e: Math.floor(r() * 3), k: r(), vx: (r() - .5) * 40, vy: -(30 + r() * 50), life: .35 + r() * .45, ph: r() * 6 })) });
    });
  }
  return out;
}

// obrót wektora wokół osi (Rodrigues)
function rotv(p, a, th) {
  const c = Math.cos(th), s = Math.sin(th), d = (a[0] * p[0] + a[1] * p[1] + a[2] * p[2]) * (1 - c);
  return [p[0] * c + (a[1] * p[2] - a[2] * p[1]) * s + a[0] * d, p[1] * c + (a[2] * p[0] - a[0] * p[2]) * s + a[1] * d, p[2] * c + (a[0] * p[1] - a[1] * p[0]) * s + a[2] * d];
}

// czasy zapłonu tekseli: ogień wchodzi od krawędzi odłamka (pęknięcia) w głąb, chwilę po oderwaniu, z poszarpanym czołem (szum w blokach 3×3 i drobny)
const FIRE_AGE = [.04, .09, .17, .28, .4, .52], GONE = .52;
const FIRE_RGB = ['#fff1c1', '#ffc24a', '#ff3a1a', '#c2202a', '#6a0e12', '#240707'].map(h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)));
function burnField(tile) {
  const { tw, th } = tile.tex, tb = new Float32Array(tw * th).fill(1e9), seed = Math.random() * 100;
  const nz = (xx, yy) => { const gx = xx / 3, gy = yy / 3, ix = Math.floor(gx), iy = Math.floor(gy), fx = gx - ix, fy = gy - iy, h = (a, b) => hh(a + seed, b - seed);
    return (h(ix, iy) * (1 - fx) + h(ix + 1, iy) * fx) * (1 - fy) + (h(ix, iy + 1) * (1 - fx) + h(ix + 1, iy + 1) * fx) * fy; };
  tile.sh.forEach(s => {
    const [[ax, ay], [bx, by], [cx, cy]] = s.uv, E = [[ax, ay, bx, by], [bx, by, cx, cy], [cx, cy, ax, ay]].map(([x0, y0, x1, y1]) => { const l = Math.hypot(x1 - x0, y1 - y0) || 1; return [x0, y0, (x1 - x0) / l, (y1 - y0) / l]; });
    const sg = Math.sign((bx - ax) * (cy - ay) - (by - ay) * (cx - ax)) || 1; let mx = 0, mnv = 1e9;
    for (let yy = Math.max(0, Math.floor(Math.min(ay, by, cy))); yy <= Math.min(th - 1, Math.ceil(Math.max(ay, by, cy))); yy++)
      for (let xx = Math.max(0, Math.floor(Math.min(ax, bx, cx))); xx <= Math.min(tw - 1, Math.ceil(Math.max(ax, bx, cx))); xx++) {
        const px = xx + .5, py = yy + .5; let dm = 1e9, inside = true;
        for (const [x0, y0, ux, uy] of E) { const dd = ((px - x0) * uy - (py - y0) * ux) * -sg; if (dd < -.01) { inside = false; break; } dm = Math.min(dm, dd); }
        if (!inside) continue;
        // czoło ognia idzie przez kafelek od wybranej opcji (wolniej niż fala pęknięć), szczeliny zajmują się nieco wcześniej niż środek odłamka
        const wx = tile.dx + (xx / tw - .5) * tile.tex.w * tile.ca - (yy / th - .5) * tile.tex.h * tile.sa, wy = tile.dy + (xx / tw - .5) * tile.tex.w * tile.sa + (yy / th - .5) * tile.tex.h * tile.ca;
        const v = .14 + Math.min(480, Math.hypot(wx - tile.ix, wy - tile.iy) - tile.mn) / BURNV + Math.min(dm, 5) * .035 + nz(xx, yy) * .2 + hh(xx * 7 + seed, yy * 3) * .04, i = yy * tw + xx;
        if (v < tb[i]) tb[i] = v; if (v > mx) mx = v; if (v < mnv) mnv = v;
      }
    if (mnv < 1e8) s.d = Math.max(s.d, mnv + .05);                                // odłamek odrywa się, gdy ogień dojdzie do jego krawędzi: szczelina otwiera się już w żarze
    s.end = Math.max(s.d + .3, mx + GONE);
  });
  for (let pass = 0; pass < 2; pass++) for (let i = 0; i < tb.length; i++) if (tb[i] > 1e8) {   // teksele na samym brzegu siatki biorą czas od sąsiada
    const n = [i - 1, i + 1, i - tw, i + tw].find(k => k >= 0 && k < tb.length && tb[k] < 1e8); if (n != null) tb[i] = tb[n]; }
  tile.tb = tb;
  const c = document.createElement('canvas'); c.width = tw; c.height = th; tile.dyn = c; tile.dctx = c.getContext('2d'); tile.img = tile.dctx.createImageData(tw, th);
}

export function initShatter(root, items) {
  if (RM) return { busy() {}, stop() {}, phase: 'idle' };
  const nav = items[0] && items[0].closest('.k-choose');
  let ov = null, x = null, W = 0, H = 0, raf = 0, tiles = [], phase = 'idle', t0 = 0, last = 0, pending = false, inView = true, chosen = null, T = 1.6;
  const io = nav && new IntersectionObserver(es => { inView = es[0].isIntersecting && es[0].intersectionRatio > .2; if (inView && pending && phase === 'gone') assemble(); }, { threshold: [0, .2, .4] });
  if (io) io.observe(nav);

  const ensure = () => {
    if (!ov) { ov = document.createElement('canvas'); ov.className = 'k-shard-ov'; ov.setAttribute('aria-hidden', 'true'); document.body.appendChild(ov); x = ov.getContext('2d', { willReadFrequently: true }); }
    W = Math.ceil(innerWidth / PX); H = Math.ceil(innerHeight / PX);
    if (ov.width !== W || ov.height !== H) { ov.width = W; ov.height = H; }
    ov.style.width = W * PX + 'px'; ov.style.height = H * PX + 'px';       // piksele kwadratowe: rozmiar CSS = płótno × piksel
  };
  const drop = () => { cancelAnimationFrame(raf); raf = 0; if (ov) { ov.remove(); ov = null; x = null; } };

  const build = list => {
    const cr = chosen && chosen.getBoundingClientRect(), ic = cr ? [cr.left + cr.width / 2 + scrollX, cr.top + cr.height / 2 + scrollY] : null;
    T = .2;
    tiles = list.map(btn => {
      const r = btn.getBoundingClientRect(), tr = getComputedStyle(btn).transform, mm = /matrix\(([^)]+)\)/.exec(tr || ''), mv = mm ? mm[1].split(',').map(Number) : [1, 0];
      const tile = { btn, ang: Math.atan2(mv[1], mv[0]), dx: r.left + r.width / 2 + scrollX, dy: r.top + r.height / 2 + scrollY, tex: capture(btn) };
      tile.sh = shards(tile);
      // fala pęknięć od punktu kafelka najbliższego wybranej opcji; odłamki odsuwają się od niej
      const ix = ic ? ic[0] : tile.dx, iy = ic ? ic[1] : tile.dy - 400;
      tile.sh.forEach(s => { const px = tile.dx + s.cx, py = tile.dy + s.cy, dd = Math.hypot(px - ix, py - iy) || 1; s.dist = dd; s.ux = (px - ix) / dd; s.uy = (py - iy) / dd; });
      const mn = Math.min(...tile.sh.map(s => s.dist));
      tile.sh.forEach(s => { s.d = .12 + Math.min(.6, (s.dist - mn) / WAVE) + Math.random() * .05; });
      tile.ix = ix; tile.iy = iy; tile.mn = mn; tile.ca = Math.cos(tile.ang); tile.sa = Math.sin(tile.ang);
      burnField(tile); T = Math.max(T, ...tile.sh.map(s => s.end + .05));
      return tile;
    });
  };

  // położenie trójkąta w chwili t (s od początku rozpadu): wierzchołki w pikselach nakładki, głębia, normalna, czas od oderwania i głębokość spalenia
  const pose = (tile, s, t) => {
    const ox = tile.dx - scrollX, oy = tile.dy - scrollY, u = Math.max(0, t - s.d);
    let X = s.cx, Y = s.cy, Z = 0, th = 0;
    if (u > 0) { X += s.ux * s.sp * u + (s.rnd - .5) * 14 * u; Y += s.uy * s.sp * u * .6 + .5 * s.g * u * u; Z += s.vz * u; th = s.w * u; }
    const vs = s.off.map(o => { const p = rotv(o, s.ax, th); return [X + p[0], Y + p[1], Z + p[2]]; });
    const e1 = [vs[1][0] - vs[0][0], vs[1][1] - vs[0][1], vs[1][2] - vs[0][2]], e2 = [vs[2][0] - vs[0][0], vs[2][1] - vs[0][1], vs[2][2] - vs[0][2]];
    const nz = e1[0] * e2[1] - e1[1] * e2[0], nl = Math.hypot(e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], nz) || 1;
    // rzut: punkt zbiegu w środku kafelka (odłamki maleją ku niemu, gdy odlatują w głąb); przyciąganie do siatki pikseli
    const scr = vs.map(p => { const f = FOC / (FOC + p[2]); return [Math.round((ox + p[0] * f) / PX), Math.round((oy + p[1] * f) / PX)]; });
    return { scr, z: Z, nz: nz / nl, u };
  };

  const path = p => { x.beginPath(); x.moveTo(p[0][0], p[0][1]); x.lineTo(p[1][0], p[1][1]); x.lineTo(p[2][0], p[2][1]); x.closePath(); };
  const affine = (tex, uv, p) => {                                                // mapowanie afiniczne: trójkąt tekstury → trójkąt ekranu
    const [[u0, v0], [u1, v1], [u2, v2]] = uv, [[x0, y0], [x1, y1], [x2, y2]] = p;
    const du1 = u1 - u0, dv1 = v1 - v0, du2 = u2 - u0, dv2 = v2 - v0, det = du1 * dv2 - du2 * dv1; if (!det) return;
    const dx1 = x1 - x0, dy1 = y1 - y0, dx2 = x2 - x0, dy2 = y2 - y0;
    const a = (dx1 * dv2 - dx2 * dv1) / det, b = (dy1 * dv2 - dy2 * dv1) / det, c = (dx2 * du1 - dx1 * du2) / det, d = (dy2 * du1 - dy1 * du2) / det;
    x.save(); path(p); x.clip(); x.setTransform(a, b, c, d, x0 - a * u0 - c * v0, y0 - b * u0 - d * v0); x.drawImage(tex, 0, 0); x.restore();
  };

  // tekstura płonącego kafelka w chwili t: każdy teksel ma czas zapłonu (burnField), po nim przechodzi przez paletę ognia (FIRE_AGE) i znika
  const burnTex = (tile, t, fr) => {
    const { tw, th, px } = tile.tex, id = tile.img, d = id.data, tb = tile.tb;
    for (let i = 0, n = tw * th; i < n; i++) {
      const j = i * 4, age = t - tb[i] + (hh(i, fr) - .5) * .03;                  // lekkie migotanie ognia z klatki na klatkę
      if (age < 0) { d[j] = px[j]; d[j + 1] = px[j + 1]; d[j + 2] = px[j + 2]; d[j + 3] = px[j + 3]; continue; }
      if (age >= GONE || !px[j + 3]) { d[j + 3] = 0; continue; }
      let k = 0; while (age > FIRE_AGE[k]) k++;
      const c = FIRE_RGB[k]; d[j] = c[0]; d[j + 1] = c[1]; d[j + 2] = c[2]; d[j + 3] = 255;
    }
    tile.dctx.putImageData(id, 0, 0);
  };

  // klatka: t = czas animacji rozpadu (przy składaniu maleje do zera)
  const draw = (t) => {
    ensure(); x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, W, H); x.imageSmoothingEnabled = false;
    const all = [], fr = Math.floor(t * FPS);
    tiles.forEach(tile => { const oy = tile.dy - scrollY; if (oy < -innerHeight || oy > innerHeight * 2) return;
      burnTex(tile, t, fr);
      tile.sh.forEach(s => { if (t >= s.end) return; const q = pose(tile, s, t); q.s = s; q.tile = tile; all.push(q); }); });
    all.sort((a, b) => b.z - a.z);                                                // malarz: najdalsze najpierw
    all.forEach(q => {
      affine(q.tile.dyn, q.s.uv, q.scr);
      // płaskie cieniowanie z normalnej i mrok z głębią; tył odłamka ciemniejszy (spód tektury)
      const lit = .6 + .4 * Math.abs(q.nz), dark = q.u > 0 ? Math.min(.8, 1 - (1 - Math.min(1, q.z / 700)) * lit + (q.nz < 0 ? .3 : 0)) : 0;
      if (dark > .03) { x.save(); path(q.scr); x.clip(); x.globalCompositeOperation = 'source-atop'; x.fillStyle = `rgba(6,1,2,${dark})`; x.fill(); x.restore(); }
    });
    // żar: drobne piksele odrywają się od krawędzi płonących odłamków, unoszą się i stygną (biel → czerwień → krew)
    all.forEach(q => { const s = q.s; s.sparks.forEach(p => {
      const ts = s.d + .05 + p.at * (s.end - s.d - .3), k = t - ts; if (k <= 0 || k > p.life) return;
      const pp = pose(q.tile, s, ts).scr, a = pp[p.e], b = pp[(p.e + 1) % 3], sx = a[0] + (b[0] - a[0]) * p.k, sy = a[1] + (b[1] - a[1]) * p.k, f = k / p.life;
      x.fillStyle = FIRE[f < .2 ? 0 : f < .45 ? 2 : f < .7 ? 3 : 4]; x.globalAlpha = 1 - f * .6;
      x.fillRect(Math.round(sx + (p.vx * k + Math.sin(k * 9 + p.ph) * 3) / PX), Math.round(sy + p.vy * k / PX), 1, 1); }); });
    x.globalAlpha = 1;
    // wybrany kafelek stoi przed odłamkami: wycinamy jego obrys (z obrotem)
    if (chosen && chosen.isConnected) {
      const r = chosen.getBoundingClientRect(), w = chosen.offsetWidth / 2, h = chosen.offsetHeight / 2, cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      const mm = /matrix\(([^)]+)\)/.exec(getComputedStyle(chosen).transform || ''), mv = mm ? mm[1].split(',').map(Number) : [1, 0], an = Math.atan2(mv[1], mv[0]), ca = Math.cos(an), sa = Math.sin(an);
      x.save(); x.globalCompositeOperation = 'destination-out'; x.beginPath();
      [[-w, -h], [w, -h], [w, h], [-w, h]].forEach(([a, b], i) => { const px = (cx + a * ca - b * sa) / PX, py = (cy + a * sa + b * ca) / PX; i ? x.lineTo(px, py) : x.moveTo(px, py); });
      x.closePath(); x.fill(); x.restore();
    }
    // próg Bayera: każdy piksel jest albo pełny, albo pusty
    const id = x.getImageData(0, 0, W, H), d = id.data;
    for (let yy = 0; yy < H; yy++) { const row = (yy & 7) * 8; for (let xx = 0; xx < W; xx++) { const i = (yy * W + xx) * 4 + 3, a = d[i]; if (!a) continue;
      if (a * 1.5 / 255 >= BAYER[row + (xx & 7)]) { if (a < 255) { const k = 255 / a; d[i - 3] = Math.min(255, d[i - 3] * k); d[i - 2] = Math.min(255, d[i - 2] * k); d[i - 1] = Math.min(255, d[i - 1] * k); } d[i] = 255; } else d[i] = 0; } }
    x.putImageData(id, 0, 0);
  };

  const run = (dir, dur, end) => {
    cancelAnimationFrame(raf); t0 = performance.now(); last = 0;
    const f = now => { raf = requestAnimationFrame(f); if (now - last < 1000 / FPS - 2) return; last = now;
      const k = Math.min(1, (now - t0) / 1000 / dur), t = dir > 0 ? k * T : (1 - ease(k)) * T;
      draw(t); if (k >= 1) { cancelAnimationFrame(raf); raf = 0; end(); } };
    raf = requestAnimationFrame(f);
  };
  const hide = (b, v) => b.classList.toggle('k-gone', v);

  function shatter() {
    chosen = items.find(b => b.classList.contains('chosen')) || null;
    const list = items.filter(b => b !== chosen); pending = false;
    root.classList.add('k-shatter');
    build(list); list.forEach(b => hide(b, true)); phase = 'break';
    run(1, T, () => { phase = 'gone'; drop(); if (pending && inView) assemble(); });
  }
  function assemble() {
    if (!tiles.length) return finish();
    pending = false; phase = 'back';
    build(tiles.map(t => t.btn));                                                 // nowy zrzut: układ albo język mogły się zmienić
    run(-1, T * BACK, finish);
  }
  function finish() { tiles.forEach(t => hide(t.btn, false)); tiles = []; phase = 'idle'; drop(); root.classList.remove('k-shatter'); }

  if (window.__krzykTest) window.__krzykTest.rozpad = { get T() { return T; }, BACK, hold: () => { cancelAnimationFrame(raf); raf = 0; }, draw: t => draw(t) };   // hak do nagrań klatka po klatce
  return {
    busy(v) {
      if (v) { if (phase === 'back') { cancelAnimationFrame(raf); tiles.forEach(t => hide(t.btn, false)); } shatter(); return; }
      if (phase === 'idle') return;
      pending = true; if (phase === 'gone' && inView) assemble();
    },
    stop() { if (io) io.disconnect(); finish(); },
    get phase() { return phase; },
  };
}
