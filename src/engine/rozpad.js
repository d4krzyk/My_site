// pole wyborów Krzyka: gdy trwa animacja jednej opcji, wybrany kafelek zostaje, a od niego rozchodzi się (niewidoczna) fala, która w kolejności
// odległości rozbija pozostałe kafelki od strony wybranego na trójkąty w stylu PS1; odłamki odsuwają się powoli i niedaleko i znikają przez kanał alfa
// (od krawędzi w głąb, rozpuszczają się progiem Bayera, bez zmiany barwy); po powrocie do pola wyborów wszystko wraca tą samą animacją wstecz.
// Styl pierwszych gier PS1: 10 kl./s skokowo, piksele kwadratowe (2 px), wierzchołki przyciągnięte do pikseli, mapowanie afiniczne, płaskie cieniowanie
// z normalnej, przezroczystość w 4 skokach.
// Dopóki odłamek nie zacznie znikać, w jego miejscu widać prawdziwy kafelek: nakładka przejmuje trójkąty po jednym (kafelek dostaje w tym miejscu dziurę
// przez clip-path), więc w chwili kliknięcia nic się nie zmienia, a przy powrocie kafelek składa się w prawdziwy bez przeskoku. Czyste 2D (bez WebGL, więc bez nowego kontekstu).
import { graj } from './krzykglos';
import { RM, BAYER } from './core';

const FPS = 10, PX = 2, FOC = 760, CELL = 60, WAVE = 760, BACK = .8;
const GONE = .36;                                                                  // czas zanikania teksela (alfa 1 → 0 w 4 skokach)
const RINGV = 620;                                                                 // prędkość fali od wybranego kafelka (px CSS/s)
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
  x.scale(tw / w, th / h); x.imageSmoothingEnabled = true; x.imageSmoothingQuality = 'high';   // płyta zmniejszona gładko, jak w przeglądarce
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
    x.imageSmoothingEnabled = false; x.drawImage(t, cv.offsetLeft, cv.offsetTop, cv.offsetWidth, cv.offsetHeight);
  }
  btn.querySelectorAll('.k-pick-t,.k-pick-s,.k-pick-g').forEach(s => {
    const cs = getComputedStyle(s); if (cs.display === 'none' || !s.offsetWidth) return;
    x.save(); x.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`; x.fillStyle = cs.color; x.textBaseline = 'middle';
    const sh = /^(rgba?\([^)]+\)) (-?[\d.]+)px (-?[\d.]+)px ([\d.]+)px/.exec(cs.textShadow || ''); if (sh) { x.shadowColor = sh[1]; x.shadowOffsetX = +sh[2] * tw / w; x.shadowOffsetY = +sh[3] * th / h; x.shadowBlur = +sh[4] * tw / w; }
    if ('letterSpacing' in x && cs.letterSpacing !== 'normal') x.letterSpacing = cs.letterSpacing;
    const ob = parseFloat(cs.getPropertyValue('--o')) || 0; if (ob) { const mx = s.offsetLeft + s.offsetWidth / 2, my = s.offsetTop + s.offsetHeight / 2; x.translate(mx, my); x.rotate(ob * Math.PI / 180); x.translate(-mx, -my); }   // podpis pisany na ukos
    const lh = parseFloat(cs.lineHeight) || parseFloat(cs.fontSize) * 1.2, words = (s.textContent || '').trim().split(/\s+/), lines = [];
    let ln = ''; words.forEach(wd => { const n = ln ? ln + ' ' + wd : wd; if (ln && x.measureText(n).width > s.offsetWidth + 1) { lines.push(ln); ln = wd; } else ln = n; }); if (ln) lines.push(ln);
    const al = cs.textAlign === 'right' || cs.textAlign === 'end' ? 'right' : cs.textAlign === 'left' || cs.textAlign === 'start' && !s.closest('.k-trio') ? 'left' : 'center';
    x.textAlign = al; const ax = al === 'right' ? s.offsetLeft + s.offsetWidth : al === 'left' ? s.offsetLeft : s.offsetLeft + s.offsetWidth / 2;
    const y0 = s.offsetTop + s.offsetHeight / 2 - (lines.length - 1) * lh / 2;
    lines.forEach((l, i) => x.fillText(l, ax, y0 + i * lh)); x.restore();
  });
  return { c, w, h, tw, th, px: x.getImageData(0, 0, tw, th).data };          // piksele tekstury: barwa pyłu w wariancie c
}


// prostokąt kafelka w układzie dokumentu (środek, połowy boków, obrót): przeliczenia lokalne ↔ dokument, najbliższy punkt, obwód
const MARG = 24;                                                                   // tyle poza kafelkiem sięga jego cień (drop-shadow)
function rect(btn) {
  const r = btn.getBoundingClientRect(), mm = /matrix\(([^)]+)\)/.exec(getComputedStyle(btn).transform || ''), mv = mm ? mm[1].split(',').map(Number) : [1, 0], an = Math.atan2(mv[1], mv[0]);
  const R = { cx: r.left + r.width / 2 + scrollX, cy: r.top + r.height / 2 + scrollY, hw: btn.offsetWidth / 2, hh: btn.offsetHeight / 2, ca: Math.cos(an), sa: Math.sin(an) };
  R.L = 4 * (R.hw + R.hh);
  return R;
}
const toW = (R, lx, ly) => [R.cx + lx * R.ca - ly * R.sa, R.cy + lx * R.sa + ly * R.ca];
const toL = (R, x, y) => { const dx = x - R.cx, dy = y - R.cy; return [dx * R.ca + dy * R.sa, -dx * R.sa + dy * R.ca]; };
const near = (R, x, y) => { const [lx, ly] = toL(R, x, y); return toW(R, Math.max(-R.hw, Math.min(R.hw, lx)), Math.max(-R.hh, Math.min(R.hh, ly))); };

// rozkład kafelka na trójkąty: drgnięta siatka, każdy czworokąt cięty losową przekątną; ruch powolny i krótki (zostają w obrębie kafelka)
function shards(tile) {
  const { w, h } = tile.tex, nx = Math.max(3, Math.round(w / CELL)), ny = Math.max(3, Math.round(h / CELL));
  const P = [];
  for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) {
    const ex = i === 0 || i === nx, ey = j === 0 || j === ny;
    P.push([(i + (ex ? 0 : (Math.random() - .5) * .7)) / nx * w, (j + (ey ? 0 : (Math.random() - .5) * .7)) / ny * h]);
  }
  const id = (i, j) => j * (nx + 1) + i, out = [], R = tile.R;
  const rot = (px, py) => [px * R.ca - py * R.sa, px * R.sa + py * R.ca], r = () => Math.random();
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
    const a = P[id(i, j)], b = P[id(i + 1, j)], c = P[id(i + 1, j + 1)], d = P[id(i, j + 1)];
    (r() < .5 ? [[a, b, c], [a, c, d]] : [[a, b, d], [b, c, d]]).forEach(tri => {
      const gx = (tri[0][0] + tri[1][0] + tri[2][0]) / 3, gy = (tri[0][1] + tri[1][1] + tri[2][1]) / 3;
      const [cx, cy] = rot(gx - w / 2, gy - h / 2);
      const off = tri.map(p => { const [ox, oy] = rot(p[0] - gx, p[1] - gy); return [ox, oy, 0]; });
      const uv = tri.map(p => [p[0] / w * tile.tex.tw, p[1] / h * tile.tex.th]);
      let ax = [r() - .5, r() - .5, (r() - .5) * .5]; const al = Math.hypot(...ax) || 1; ax = ax.map(q => q / al);
      // krawędzie na brzegu kafelka: znikający odłamek zabiera też kawałek cienia za nią
      const brzeg = []; for (let k = 0; k < 3; k++) { const p = tri[k], q = tri[(k + 1) % 3], n = [0, 1].map(c => { const m = c ? h : w; return p[c] === 0 && q[c] === 0 ? -1 : p[c] === m && q[c] === m ? 1 : 0; });
        if (n[0] || n[1]) brzeg.push([k, (k + 1) % 3, [p, q].map(v => [v[0] + (n[0] || (v[0] === 0 ? -1 : v[0] === w ? 1 : 0)) * MARG, v[1] + (n[1] || (v[1] === 0 ? -1 : v[1] === h ? 1 : 0)) * MARG])]); }
      out.push({ brzeg, cx, cy, off, uv, ax, sp: 10 + r() * 14, vz: 55 + r() * 70, g: 12 + r() * 22, w: (.8 + r() * 1.1) * (r() < .5 ? -1 : 1),
 });
    });
  }
  return out;
}

function rotv(p, a, th) {                                                         // obrót wektora wokół osi (Rodrigues)
  const c = Math.cos(th), s = Math.sin(th), d = (a[0] * p[0] + a[1] * p[1] + a[2] * p[2]) * (1 - c);
  return [p[0] * c + (a[1] * p[2] - a[2] * p[1]) * s + a[0] * d, p[1] * c + (a[2] * p[0] - a[0] * p[2]) * s + a[1] * d, p[2] * c + (a[0] * p[1] - a[1] * p[0]) * s + a[2] * d];
}

// czasy zanikania tekseli: przezroczystość wchodzi od krawędzi odłamka w głąb (chwilę przed oderwaniem, więc szczelina otwiera się sama), czoło poszarpane szumem w blokach 3×3
function burnField(tile) {
  const { tw, th } = tile.tex, tb = new Float32Array(tw * th).fill(1e9), seed = Math.random() * 100;
  const nz = (xx, yy) => { const gx = xx / 3, gy = yy / 3, ix = Math.floor(gx), iy = Math.floor(gy), fx = gx - ix, fy = gy - iy, h = (a, b) => hh(a + seed, b - seed);
    return (h(ix, iy) * (1 - fx) + h(ix + 1, iy) * fx) * (1 - fy) + (h(ix, iy + 1) * (1 - fx) + h(ix + 1, iy + 1) * fx) * fy; };
  tile.sh.forEach(s => {
    const [[ax, ay], [bx, by], [cx, cy]] = s.uv, E = [[ax, ay, bx, by], [bx, by, cx, cy], [cx, cy, ax, ay]].map(([x0, y0, x1, y1]) => { const l = Math.hypot(x1 - x0, y1 - y0) || 1; return [x0, y0, (x1 - x0) / l, (y1 - y0) / l]; });
    const sg = Math.sign((bx - ax) * (cy - ay) - (by - ay) * (cx - ax)) || 1; let mx = 0, mn = s.d;
    for (let yy = Math.max(0, Math.floor(Math.min(ay, by, cy))); yy <= Math.min(th - 1, Math.ceil(Math.max(ay, by, cy))); yy++)
      for (let xx = Math.max(0, Math.floor(Math.min(ax, bx, cx))); xx <= Math.min(tw - 1, Math.ceil(Math.max(ax, bx, cx))); xx++) {
        const px = xx + .5, py = yy + .5; let dm = 1e9, inside = true;
        for (const [x0, y0, ux, uy] of E) { const dd = ((px - x0) * uy - (py - y0) * ux) * -sg; if (dd < -.01) { inside = false; break; } dm = Math.min(dm, dd); }
        if (!inside) continue;
        const v = s.d - .06 + dm * .05 + nz(xx, yy) * .14 + hh(xx * 7 + seed, yy * 3) * .03, i = yy * tw + xx;
        if (v < tb[i]) tb[i] = v; if (v > mx) mx = v; if (v < mn) mn = v;
      }
    s.t0 = mn; s.end = Math.max(s.d + .25, mx + GONE);                               // t0: od tej chwili odłamek rysuje nakładka, wcześniej widać w tym miejscu prawdziwy kafelek
  });
  for (let pass = 0; pass < 2; pass++) for (let i = 0; i < tb.length; i++) if (tb[i] > 1e8) {
    const n = [i - 1, i + 1, i - tw, i + tw].find(k => k >= 0 && k < tb.length && tb[k] < 1e8); if (n != null) tb[i] = tb[n]; }
  tile.tb = tb;
  const c = document.createElement('canvas'); c.width = tw; c.height = th; tile.dyn = c; tile.dctx = c.getContext('2d'); tile.img = tile.dctx.createImageData(tw, th);
}

// kolejność: od wybranego rusza fala; kafelek pęka w chwili, gdy fala dotknie jego najbliższego punktu, i to od tego punktu
function plan(ch, tiles) {
  if (!ch) { tiles.forEach((t, i) => Object.assign(t, { tI: .3 + i * .3, P: toW(t.R, 0, -t.R.hh) })); }
  else {
    const C = ch.R, r0 = Math.min(C.hw, C.hh);
    tiles.forEach(t => { const P = near(t.R, C.cx, C.cy), d = Math.hypot(P[0] - C.cx, P[1] - C.cy) - r0;
      Object.assign(t, { tI: .1 + Math.max(0, d) / RINGV, P }); });
  }
  tiles.forEach(t => { t.tBreak = t.tI + .1; });
}

export function initShatter(root, items) {
  if (RM) return { busy() {}, stop() {}, frozen: () => false, phase: 'idle' };
  const nav = items[0] && items[0].closest('.k-choose');
  let ov = null, x = null, W = 0, H = 0, raf = 0, tiles = [], ch = null, phase = 'idle', pending = false, inView = true, chosen = null, T = 2;
  const io = nav && new IntersectionObserver(es => { const e = es[es.length - 1]; inView = e.isIntersecting && e.intersectionRatio > .2;   /* liczy się najnowszy wpis: pod obciążeniem przychodzi kilka naraz */ if (inView && pending && phase === 'gone') assemble(); }, { threshold: [0, .2, .4] });
  if (io) io.observe(nav);
  items.forEach(b => { const m = /url\(["']?([^"')]+)["']?\)/.exec(getComputedStyle(b).backgroundImage || ''); if (m) plateImg(m[1]); });   // płyty wczytane z góry: przy pierwszym kliknięciu zrzut miał zamiast tektury gładki brąz

  // na czas rozpadu kafelki stoją w pozie z chwili kliknięcia (kursor schodzi z kafelka, przejście obrotu jest w połowie)
  const hold = (b, now) => { const m = now && getComputedStyle(b).transform; b.style.transition = 'none'; b.style.transform = ''; b.style.transform = m || getComputedStyle(b).transform; };
  const free = b => { b.style.transition = ''; b.style.transform = ''; };
  const clip = (b, v) => { if (b._clip === v) return; b._clip = v; b.style.clipPath = v; };
  // dziury w prawdziwym kafelku w miejscach odłamków, które przejęła nakładka (te same, przyciągnięte do pikseli wierzchołki)
  const holes = (tile, t) => {
    const on = tile.sh.filter(s => t >= s.t0), all = on.length === tile.sh.length; hide(tile.btn, all);
    if (all || !on.length) { clip(tile.btn, ''); return; }
    const { hw, hh } = tile.R, f = v => v.toFixed(1), poly = P => { let a = 0; P.forEach((p, i) => { const q = P[(i + 1) % P.length]; a += p[0] * q[1] - q[0] * p[1]; }); if (a > 0) P = [...P].reverse(); return 'M' + P.map(p => f(p[0]) + ' ' + f(p[1])).join('L') + 'Z'; };
    let d = `M${-MARG} ${-MARG}H${f(2 * hw + MARG)}V${f(2 * hh + MARG)}H${-MARG}Z`;                        // obrys zgodnie z zegarem, dziury przeciwnie
    on.forEach(s => { const p = pose(tile, s, 0).scr.map(q => { const l = toL(tile.R, q[0] * PX + scrollX, q[1] * PX + scrollY); return [l[0] + hw, l[1] + hh]; });
      d += poly(p); s.brzeg.forEach(([a, b, [oa, ob]]) => { d += poly([p[a], p[b], ob, oa]); }); });
    clip(tile.btn, `path("${d}")`);
  };

  const ensure = () => {
    if (!ov) { ov = document.createElement('canvas'); ov.className = 'k-shard-ov'; ov.setAttribute('aria-hidden', 'true'); document.body.appendChild(ov); x = ov.getContext('2d', { willReadFrequently: true }); }
    W = Math.ceil(innerWidth / PX); H = Math.ceil(innerHeight / PX);
    if (ov.width !== W || ov.height !== H) { ov.width = W; ov.height = H; }
    ov.style.width = W * PX + 'px'; ov.style.height = H * PX + 'px';       // piksele kwadratowe: rozmiar CSS = płótno × piksel
  };
  const drop = () => { cancelAnimationFrame(raf); raf = 0; if (ov) { ov.remove(); ov = null; x = null; } };

  const build = (list, now) => {
    list.forEach(b => hold(b, now)); if (now && chosen) hold(chosen, now);
    ch = chosen ? { btn: chosen, R: rect(chosen) } : null;
    tiles = list.map(btn => ({ btn, R: rect(btn), tex: capture(btn) }));
    plan(ch, tiles);
    T = 1;
    tiles.forEach(tile => {
      tile.sh = shards(tile);
      tile.sh.forEach(s => { const wx = tile.R.cx + s.cx, wy = tile.R.cy + s.cy, dd = Math.hypot(wx - tile.P[0], wy - tile.P[1]) || 1;
        s.ux = (wx - tile.P[0]) / dd; s.uy = (wy - tile.P[1]) / dd; s.d = tile.tBreak + dd / WAVE + Math.random() * .06; });
      burnField(tile); T = Math.max(T, ...tile.sh.map(s => s.end + .1));
    });
  };

  const pose = (tile, s, t) => {
    const ox = tile.R.cx - scrollX, oy = tile.R.cy - scrollY, u = Math.max(0, t - s.d);
    let X = s.cx, Y = s.cy, Z = 0, th = 0;
    if (u > 0) { X += s.ux * s.sp * u; Y += s.uy * s.sp * u * .6 + .5 * s.g * u * u; Z += s.vz * u; th = s.w * u; }
    const vs = s.off.map(o => { const p = rotv(o, s.ax, th); return [X + p[0], Y + p[1], Z + p[2]]; });
    const e1 = [vs[1][0] - vs[0][0], vs[1][1] - vs[0][1], vs[1][2] - vs[0][2]], e2 = [vs[2][0] - vs[0][0], vs[2][1] - vs[0][1], vs[2][2] - vs[0][2]];
    const nz = e1[0] * e2[1] - e1[1] * e2[0], nl = Math.hypot(e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], nz) || 1;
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
  // tekstura kafelka w chwili t: nietknięte teksele zostają, zanikające tracą krycie w 4 skokach (barwa bez zmian), potem znikają
  const burnTex = (tile, t) => {
    const { tw, th, px } = tile.tex, d = tile.img.data, tb = tile.tb;
    for (let i = 0, n = tw * th; i < n; i++) {
      const j = i * 4, age = t - tb[i];
      d[j] = px[j]; d[j + 1] = px[j + 1]; d[j + 2] = px[j + 2];
      d[j + 3] = age < 0 ? px[j + 3] : age >= GONE ? 0 : px[j + 3] * Math.ceil(4 * (1 - age / GONE)) / 4;
    }
    tile.dctx.putImageData(tile.img, 0, 0);
  };

  // klatka: t = czas animacji (skokowo co 1/10 s)
  const draw = t => {
    t = Math.floor(t * FPS + 1e-6) / FPS;
    ensure(); x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, W, H); x.imageSmoothingEnabled = false;
    const all = [];
    tiles.forEach(tile => { const oy = tile.R.cy - scrollY; if (oy < -innerHeight || oy > innerHeight * 2) { holes(tile, t); return; }
      holes(tile, t); burnTex(tile, t);
      tile.sh.forEach(s => { if (t < s.t0 || t >= s.end) return; const q = pose(tile, s, t); q.s = s; q.tile = tile; all.push(q); }); });
    all.sort((a, b) => b.z - a.z);                                                // malarz: najdalsze najpierw
    all.forEach(q => {
      affine(q.tile.dyn, q.s.uv, q.scr);
      // płaskie cieniowanie z normalnej i mrok z głębią w 4 skokach (bez płynnych przejść)
      const lit = .6 + .4 * Math.abs(q.nz), dark = q.u > 0 ? Math.min(.75, 1 - (1 - Math.min(1, q.z / 600)) * lit + (q.nz < 0 ? .3 : 0)) : 0;
      if (dark > .05) { x.save(); path(q.scr); x.clip(); x.globalCompositeOperation = 'source-atop'; x.fillStyle = `rgba(6,1,2,${Math.round(dark * 4) / 4})`; x.fill(); x.restore(); }
    });
    // wybrany kafelek stoi przed odłamkami: wycinamy jego obrys
    if (ch && ch.btn.isConnected) {
      const C = ch.R;
      x.save(); x.globalCompositeOperation = 'destination-out'; x.beginPath();
      [[-C.hw, -C.hh], [C.hw, -C.hh], [C.hw, C.hh], [-C.hw, C.hh]].forEach(([a, b], i) => { const [X, Y] = toW(C, a, b); i ? x.lineTo((X - scrollX) / PX, (Y - scrollY) / PX) : x.moveTo((X - scrollX) / PX, (Y - scrollY) / PX); });
      x.closePath(); x.fill(); x.restore();
    }
    // próg Bayera: piksel pełny albo pusty
    const id = x.getImageData(0, 0, W, H), d = id.data;
    for (let yy = 0; yy < H; yy++) { const row = (yy & 7) * 8; for (let xx = 0; xx < W; xx++) { const i = (yy * W + xx) * 4 + 3, a = d[i]; if (!a) continue;
      d[i] = a / 255 > BAYER[row + (xx & 7)] ? 255 : 0; } }
    x.putImageData(id, 0, 0);
  };

  let t0 = 0, last = 0;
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
    build(list, true); phase = 'break'; draw(0); graj('rozpad');
    run(1, T, () => { phase = 'gone'; if (pending && inView) assemble(); else drop(); });
  }
  function assemble() {
    if (!tiles.length) return finish();
    pending = false; phase = 'back';
    build(tiles.map(t => t.btn));                                                 // nowy zrzut: układ albo język mogły się zmienić
    run(-1, T * BACK, finish); graj('powrot', T * BACK - 1.35);                       // kafelki wskakują na miejsce w 1,35 s próbki
  }
  const reset = () => { tiles.forEach(t => { hide(t.btn, false); clip(t.btn, ''); free(t.btn); }); if (ch) free(ch.btn); };
  function finish() { reset(); tiles = []; ch = null; phase = 'idle'; drop(); root.classList.remove('k-shatter'); }

  if (window.__krzykTest) window.__krzykTest.rozpad = { get T() { return T; }, BACK, FPS, hold: () => { cancelAnimationFrame(raf); raf = 0; }, draw: t => draw(t) };   // hak do nagrań klatka po klatce
  return {
    busy(v) {
      if (v) { if (phase === 'back') { cancelAnimationFrame(raf); reset(); } shatter(); return; }
      if (phase === 'idle') return;
      pending = true; if (phase === 'gone' && inView) assemble();
    },
    frozen: b => (phase === 'break' || phase === 'back') && tiles.some(t => t.btn === b),
    stop() { if (io) io.disconnect(); finish(); },
    get phase() { return phase; },
  };
}
