// pole wyborów Krzyka: gdy trwa animacja jednej opcji, pozostałe kafelki rozłamują się w mrok na trójkąty w stylu PS1, a po powrocie do pola wyborów składają się z powrotem.
// Czyste 2D (bez WebGL, więc bez nowego kontekstu): w chwili rozpadu kafelek jest zrzucany na teksturę (tektura płyty, płótno z modelem, podpisy),
// dzielony na trójkąty z drgniętej siatki, a każdy trójkąt to bryła 3D: obrót wokół własnej osi, ruch w głąb i w dół, rzut perspektywiczny,
// wierzchołki przyciągnięte do siatki pikseli, mapowanie afiniczne tekstury (jak PS1), płaskie cieniowanie z normalnej, tył trójkąta to goła tektura.
// Mrok: przyciemnianie z czasem i głębią, a przezroczystość na końcu przechodzi przez próg Bayera (pył i gaśnięcie ditherem, bez półprzezroczystości).
// Stan trójkąta jest funkcją czasu (bez całkowania), więc składanie to ta sama animacja puszczona wstecz.
// Warianty (parametr adresu ?rozpad=a|b|c): a = tłuczone szkło, spada w dół; b = fala pęknięć od wybranej opcji, odłamki odlatują w głąb (domyślny);
// c = rozsypka w pył. ?rozpad=0 zostawia dawne przygaszenie.
import { RM, BAYER } from './core';

const FPS = 18, PX = 2, FOC = 760;
const VAR = {
  a: { T: 1.35, back: 1.0, cell: 46 },
  b: { T: 1.5, back: .9, cell: 42 },
  c: { T: 1.6, back: 1.1, cell: 30 },
};
const ease = k => 1 - Math.pow(1 - k, 3);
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
function shards(tile, v, cfg) {
  const { w, h } = tile.tex, nx = Math.max(3, Math.round(w / cfg.cell)), ny = Math.max(3, Math.round(h / cfg.cell));
  const P = [];
  for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) {
    const ex = i === 0 || i === nx, ey = j === 0 || j === ny;
    P.push([(i + (ex ? 0 : (Math.random() - .5) * .7)) / nx * w, (j + (ey ? 0 : (Math.random() - .5) * .7)) / ny * h]);
  }
  const id = (i, j) => j * (nx + 1) + i, out = [], ca = Math.cos(tile.ang), sa = Math.sin(tile.ang);
  const rot = (px, py) => [px * ca - py * sa, px * sa + py * ca];
  for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
    const a = P[id(i, j)], b = P[id(i + 1, j)], c = P[id(i + 1, j + 1)], d = P[id(i, j + 1)];
    (Math.random() < .5 ? [[a, b, c], [a, c, d]] : [[a, b, d], [b, c, d]]).forEach(tri => {
      const gx = (tri[0][0] + tri[1][0] + tri[2][0]) / 3, gy = (tri[0][1] + tri[1][1] + tri[2][1]) / 3;
      const [cx, cy] = rot(gx - w / 2, gy - h / 2);                                  // środek w układzie kafelka (z jego obrotem), względem środka
      const off = tri.map(p => { const [ox, oy] = rot(p[0] - gx, p[1] - gy); return [ox, oy, 0]; });
      const uv = tri.map(p => [p[0] / w * tile.tex.tw, p[1] / h * tile.tex.th]);
      // oś obrotu: głównie pozioma albo pionowa (trójkąt przewraca się na boki), trochę w płaszczyźnie
      let ax = [Math.random() - .5, Math.random() - .5, (Math.random() - .5) * .5]; const al = Math.hypot(...ax) || 1; ax = ax.map(q => q / al);
      const r = () => Math.random();
      const s = { cx, cy, off, uv, ax, yn: gy / h, xn: gx / w, rnd: r() };
      if (v === 'a') {          // szkło: odpada, spada z przyspieszeniem, przewraca się
        s.d = (1 - s.yn) * .28 + r() * .14; s.vx = (r() - .5) * 90 + cx * .25; s.vy = -r() * 70; s.vz = 120 + r() * 260; s.g = 1500 + r() * 500; s.w = (5 + r() * 6) * (r() < .5 ? -1 : 1);
      } else if (v === 'b') {   // fala: opóźnienie liczone później z odległości od wybranej opcji
        s.vz = 420 + r() * 620; s.g = 240 + r() * 200; s.w = (3 + r() * 5) * (r() < .5 ? -1 : 1); s.sp = 180 + r() * 320;
      } else {                  // pył: odłamki dryfują, kurczą się i sypią pikselami
        s.d = s.yn * .35 + r() * .45; s.vx = (r() - .5) * 50; s.vy = 20 + r() * 40; s.vz = 60 + r() * 120; s.g = 90; s.w = (1.5 + r() * 2.5) * (r() < .5 ? -1 : 1);
        s.dust = Array.from({ length: 4 }, () => { const k1 = r(), k2 = r() * (1 - k1); return { k1, k2, d: r() * .55, vx: (r() - .5) * 70, vy: -10 - r() * 40, g: 120 + r() * 160, life: .45 + r() * .5 }; });
      }
      out.push(s);
    });
  }
  return out;
}

// obrót wektora wokół osi (Rodrigues)
function rotv(p, a, th) {
  const c = Math.cos(th), s = Math.sin(th), d = (a[0] * p[0] + a[1] * p[1] + a[2] * p[2]) * (1 - c);
  return [p[0] * c + (a[1] * p[2] - a[2] * p[1]) * s + a[0] * d, p[1] * c + (a[2] * p[0] - a[0] * p[2]) * s + a[1] * d, p[2] * c + (a[0] * p[1] - a[1] * p[0]) * s + a[2] * d];
}

export function initShatter(root, items) {
  const mode = (new URLSearchParams(location.search).get('rozpad') || 'b').toLowerCase();
  if (RM || mode === '0' || !VAR[mode]) return { busy() {}, stop() {} };
  const cfg = VAR[mode], nav = items[0] && items[0].closest('.k-choose');
  let ov = null, x = null, W = 0, H = 0, raf = 0, tiles = [], phase = 'idle', t0 = 0, last = 0, pending = false, inView = true, chosen = null;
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
    tiles = list.map(btn => {
      const r = btn.getBoundingClientRect(), tr = getComputedStyle(btn).transform, mm = /matrix\(([^)]+)\)/.exec(tr || ''), mv = mm ? mm[1].split(',').map(Number) : [1, 0];
      const tile = { btn, ang: Math.atan2(mv[1], mv[0]), dx: r.left + r.width / 2 + scrollX, dy: r.top + r.height / 2 + scrollY, tex: capture(btn) };
      tile.sh = shards(tile, mode, cfg);
      if (mode === 'b') {       // fala pęknięć od punktu kafelka najbliższego wybranej opcji
        const ix = ic ? ic[0] : tile.dx, iy = ic ? ic[1] : tile.dy - 400;
        tile.sh.forEach(s => { const px = tile.dx + s.cx, py = tile.dy + s.cy, dd = Math.hypot(px - ix, py - iy) || 1;
          s.dist = dd; s.ux = (px - ix) / dd; s.uy = (py - iy) / dd; });
        const mn = Math.min(...tile.sh.map(s => s.dist));
        tile.sh.forEach(s => { s.d = (s.dist - mn) / 1500 + Math.random() * .05; });
      }
      return tile;
    });
  };

  // położenie trójkąta w chwili t (s, czas od początku rozpadu); zwraca wierzchołki w pikselach nakładki, głębię i normalną
  const pose = (tile, s, t, ox, oy) => {
    const u = Math.max(0, t - s.d);
    let X = s.cx, Y = s.cy, Z = 0, th = 0, sc = 1, crack = 0;
    if (mode === 'a') { if (u > 0) { const k = u; X += s.vx * k; Y += s.vy * k + .5 * s.g * k * k; Z += s.vz * k; th = s.w * k; } else crack = Math.max(0, 1 + (t - s.d) / .12); }
    else if (mode === 'b') {
      if (t > 0 && t > s.d - .14 && u === 0) crack = (t - s.d + .14) / .14;                 // szczelina: odłamek odsuwa się o piksel od sąsiadów
      if (u > 0) { const k = u; X += s.ux * (s.sp * k + 3) ; Y += s.uy * (s.sp * k + 3) + .5 * s.g * k * k; Z += s.vz * k + 40 * k; th = s.w * k; }
      else if (crack) { X += s.ux * 2 * crack; Y += s.uy * 2 * crack; }
    } else { if (u > 0) { const k = u; X += s.vx * k; Y += s.vy * k + .5 * s.g * k * k; Z += s.vz * k; th = s.w * k; sc = Math.max(0, 1 - k / .75); } }
    if (mode === 'a' && crack > 0) { X += (s.rnd - .5) * 2 * crack; Y += crack; }
    const vs = s.off.map(o => { const p = rotv([o[0] * sc, o[1] * sc, o[2]], s.ax, th); return [X + p[0], Y + p[1], Z + p[2]]; });
    const e1 = [vs[1][0] - vs[0][0], vs[1][1] - vs[0][1], vs[1][2] - vs[0][2]], e2 = [vs[2][0] - vs[0][0], vs[2][1] - vs[0][1], vs[2][2] - vs[0][2]];
    const nz = e1[0] * e2[1] - e1[1] * e2[0], nl = Math.hypot(e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], nz) || 1;
    // rzut: punkt zbiegu w środku kafelka (odłamki maleją ku niemu, gdy odlatują w głąb); przyciąganie do siatki pikseli
    const scr = vs.map(p => { const f = FOC / (FOC + Math.max(-FOC * .8, p[2])); return [Math.round((ox + p[0] * f) / PX), Math.round((oy + p[1] * f) / PX)]; });
    return { scr, z: Z, nz: nz / nl, u, sc };
  };

  const tri = (p) => { x.beginPath(); x.moveTo(p[0][0], p[0][1]); x.lineTo(p[1][0], p[1][1]); x.lineTo(p[2][0], p[2][1]); x.closePath(); };
  const affine = (tex, uv, p) => {                                                // mapowanie afiniczne: trójkąt tekstury → trójkąt ekranu
    const [[u0, v0], [u1, v1], [u2, v2]] = uv, [[x0, y0], [x1, y1], [x2, y2]] = p;
    const du1 = u1 - u0, dv1 = v1 - v0, du2 = u2 - u0, dv2 = v2 - v0, det = du1 * dv2 - du2 * dv1; if (!det) return;
    const dx1 = x1 - x0, dy1 = y1 - y0, dx2 = x2 - x0, dy2 = y2 - y0;
    const a = (dx1 * dv2 - dx2 * dv1) / det, b = (dy1 * dv2 - dy2 * dv1) / det, c = (dx2 * du1 - dx1 * du2) / det, d = (dy2 * du1 - dy1 * du2) / det;
    x.save(); tri(p); x.clip(); x.setTransform(a, b, c, d, x0 - a * u0 - c * v0, y0 - b * u0 - d * v0); x.drawImage(tex, 0, 0); x.restore();
  };

  // klatka: t = czas animacji rozpadu (przy składaniu maleje do zera)
  const draw = (t) => {
    ensure(); x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, W, H); x.imageSmoothingEnabled = false;
    const all = [];
    tiles.forEach(tile => { const ox = tile.dx - scrollX, oy = tile.dy - scrollY;
      if (oy < -innerHeight || oy > innerHeight * 2) return;
      tile.sh.forEach(s => { const q = pose(tile, s, t, ox, oy); q.s = s; q.tile = tile; all.push(q); }); });
    all.sort((a, b) => b.z - a.z);                                                // malarz: najdalsze najpierw
    const span = cfg.T * .78;
    all.forEach(q => {
      const fog = Math.min(1, q.u / span + q.z / 5200);                           // mrok rośnie z czasem i głębią
      const fade = Math.max(0, Math.min(1, (fog - .62) / .38));
      if (fade >= 1 || q.sc <= 0) return;
      const lit = .55 + .45 * Math.abs(q.nz), dark = 1 - (1 - fog * .92) * (q.u > 0 ? lit : 1);
      x.globalAlpha = 1 - fade;
      if (q.nz < 0 && q.u > 0) { x.fillStyle = '#1a120c'; tri(q.scr); x.fill(); }   // tył odłamka: goła tektura
      else affine(q.tile.tex.c, q.s.uv, q.scr);
      if (dark > .02) { x.fillStyle = `rgba(4,2,3,${Math.min(1, dark)})`; tri(q.scr); x.fill(); }
      if (mode === 'b' && q.u === 0 && t > 0 && t > q.s.d - .14) { x.globalAlpha = 1; x.strokeStyle = 'rgba(0,0,0,.85)'; x.lineWidth = 1; tri(q.scr); x.stroke(); }
    });
    if (mode === 'c') {                                                           // pył: piksele z barwy odłamka, opadają i gasną ditherem
      all.forEach(q => { const s = q.s; s.dust.forEach(p => { const k = q.u - p.d; if (k <= 0 || k > p.life) return;
        const ox = q.tile.dx - scrollX, oy = q.tile.dy - scrollY, bx = s.cx + s.off[0][0] * (1 - p.k1 - p.k2) + s.off[1][0] * p.k1 + s.off[2][0] * p.k2,
          by = s.cy + s.off[0][1] * (1 - p.k1 - p.k2) + s.off[1][1] * p.k1 + s.off[2][1] * p.k2;
        const tx = q.tile.tex, sx = Math.min(tx.tw - 1, Math.max(0, Math.floor((s.uv[0][0] * (1 - p.k1 - p.k2) + s.uv[1][0] * p.k1 + s.uv[2][0] * p.k2)))),
          sy = Math.min(tx.th - 1, Math.max(0, Math.floor((s.uv[0][1] * (1 - p.k1 - p.k2) + s.uv[1][1] * p.k1 + s.uv[2][1] * p.k2)))), j = (sy * tx.tw + sx) * 4, g = 1 - k / p.life * .7;
        x.globalAlpha = 1 - k / p.life; x.fillStyle = `rgb(${tx.px[j] * g | 0},${tx.px[j + 1] * g | 0},${tx.px[j + 2] * g | 0})`;
        x.fillRect(Math.round((ox + bx + p.vx * k) / PX), Math.round((oy + by + p.vy * k + .5 * p.g * k * k) / PX), 1, 1); }); });
    }
    x.globalAlpha = 1;
    // wybrany kafelek stoi przed odłamkami: wycinamy jego obrys (z obrotem), żeby spadające trójkąty chowały się za nim, a nie leciały po nim
    if (chosen && chosen.isConnected) {
      const r = chosen.getBoundingClientRect(), w = chosen.offsetWidth / 2, h = chosen.offsetHeight / 2, cx = r.left + r.width / 2, cy = r.top + r.height / 2;
      const mm = /matrix\(([^)]+)\)/.exec(getComputedStyle(chosen).transform || ''), mv = mm ? mm[1].split(',').map(Number) : [1, 0], ca = Math.cos(Math.atan2(mv[1], mv[0])), sa = Math.sin(Math.atan2(mv[1], mv[0]));
      x.save(); x.globalCompositeOperation = 'destination-out'; x.beginPath();
      [[-w, -h], [w, -h], [w, h], [-w, h]].forEach(([a, b], i) => { const px = (cx + a * ca - b * sa) / PX, py = (cy + a * sa + b * ca) / PX; i ? x.lineTo(px, py) : x.moveTo(px, py); });
      x.closePath(); x.fill(); x.restore();
    }
    // próg Bayera: każdy piksel jest albo pełny, albo pusty (gaśnięcie i brzegi ditherem, jak w reszcie strony)
    const id = x.getImageData(0, 0, W, H), d = id.data;
    for (let yy = 0; yy < H; yy++) { const row = (yy & 7) * 8; for (let xx = 0; xx < W; xx++) { const i = (yy * W + xx) * 4 + 3, a = d[i]; if (!a) continue;
      if (a * 1.5 / 255 >= BAYER[row + (xx & 7)]) { if (a < 255) { const k = 255 / a; d[i - 3] = Math.min(255, d[i - 3] * k); d[i - 2] = Math.min(255, d[i - 2] * k); d[i - 1] = Math.min(255, d[i - 1] * k); } d[i] = 255; } else d[i] = 0; } }
    x.putImageData(id, 0, 0);
  };

  const run = (dir, dur, end) => {
    cancelAnimationFrame(raf); t0 = performance.now(); last = 0;
    const f = now => { raf = requestAnimationFrame(f); if (now - last < 1000 / FPS - 2) return; last = now;
      const k = Math.min(1, (now - t0) / 1000 / dur), t = dir > 0 ? k * cfg.T : (1 - ease(k)) * cfg.T;
      draw(t); if (k >= 1) { cancelAnimationFrame(raf); raf = 0; end(); } };
    raf = requestAnimationFrame(f);
  };
  const hide = (b, v) => b.classList.toggle('k-gone', v);

  function shatter() {
    chosen = items.find(b => b.classList.contains('chosen')) || null;
    const list = items.filter(b => b !== chosen); pending = false;
    root.classList.add('k-shatter');
    build(list); list.forEach(b => hide(b, true)); phase = 'break';
    run(1, cfg.T, () => { phase = 'gone'; drop(); if (pending && inView) assemble(); });
  }
  function assemble() {
    if (!tiles.length) return finish();
    pending = false; phase = 'back';
    build(tiles.map(t => t.btn));                                                 // nowy zrzut: układ albo język mogły się zmienić
    run(-1, cfg.T * cfg.back * .8, finish);
  }
  function finish() { tiles.forEach(t => hide(t.btn, false)); tiles = []; phase = 'idle'; drop(); root.classList.remove('k-shatter'); }

  if (window.__krzykTest) window.__krzykTest.rozpad = { T: cfg.T, mode, hold: () => { cancelAnimationFrame(raf); raf = 0; }, draw: t => draw(t) };   // hak do nagrań klatka po klatce
  const api = {
    busy(v) {
      if (v) { if (phase === 'back') { cancelAnimationFrame(raf); tiles.forEach(t => hide(t.btn, false)); } shatter(); return; }
      if (phase === 'idle') return;
      pending = true; if (phase === 'gone' && inView) assemble();
    },
    stop() { if (io) io.disconnect(); finish(); },
    get phase() { return phase; },
  };
  return api;
}
