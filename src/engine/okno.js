// widok za oknem pokoju z telewizorem: domek daleko za miastem. Jedno drzewo tuż za oknem na pagórku z trawą (powoli kołysze gałęziami),
// stary płot z żerdzi w perspektywie, dalej pole, mały dom sąsiada, linia świerków i wzgórza; bez miasta (w nocy najwyżej bardzo daleka łuna).
// Drzewo zależy od pory roku: wiosną kwitnie, latem zielone, jesienią rudo-czerwone z kilkoma spadającymi liśćmi, zimą gołe, poskręcane gałęzie.
// Pora dnia z zegara gościa, pogoda z pogoda.js. Styl: płaskie, twarde pasy nieba bez ditheru, pikselowa tekstura 96×112
// przerysowywana co ok. 100 ms (bez migotania: wszystko z ziarna, ruch tylko płynny). Zwraca też barwę światła w pokoju.
import { RM } from './core';
import { initialWeather, fetchWeather } from './pogoda';

const W = 96, H = 112, HOR = 74;   // rozmiar tekstury, linia horyzontu
const hex = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const mix = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k);
const css = c => `rgb(${c[0] | 0},${c[1] | 0},${c[2] | 0})`;
const num = c => ((c[0] | 0) << 16) | ((c[1] | 0) << 8) | (c[2] | 0);
const rng = s => () => (s = (s * 16807) % 2147483647) / 2147483647;

// palety pór: niebo [góra, środek, horyzont], zabarwienie ziemi (tint, siła tk) i światło w pokoju (otoczenie, światło z okna, poświata okna, paski na podłodze).
// Noc ma te same wartości co dawny pokój (ciepłe, słabe światło z zewnątrz).
const PAL = {
  noc:    { sky: ['#03061a', '#0c1236', '#26204a'], tint: '#070b20', tk: .8, sun: '#e8e6cc', amb: '#2a3158', ambI: 1.25, key: '#ff9a60', keyI: .22, win: '#ffa060', winI: .5, beam: '#ffa868', beamO: .1, blue: .3 },
  swit:   { sky: ['#1c2c60', '#8a7cac', '#f2b4a0'], tint: '#7a6088', tk: .42, sun: '#fff0d0', amb: '#4a4a70', ambI: 1.35, key: '#ffc0a0', keyI: .4, win: '#ffc8b0', winI: .8, beam: '#ffd0b8', beamO: .14, blue: .22 },
  dzien:  { sky: ['#2e62b8', '#5e9ad8', '#b4d6ea'], tint: '#ffffff', tk: 0, sun: '#fff6c8', amb: '#6a7898', ambI: 1.55, key: '#fff0d8', keyI: .55, win: '#fff2e0', winI: 1.0, beam: '#fff4dc', beamO: .2, blue: .15 },
  zachod: { sky: ['#241a52', '#b2405a', '#ffa242'], tint: '#6a2a40', tk: .48, sun: '#ffd27a', amb: '#4a2c48', ambI: 1.35, key: '#ff7a40', keyI: .55, win: '#ff8048', winI: .95, beam: '#ff8a40', beamO: .26, blue: .2 },
};
const COLS = ['amb', 'key', 'win', 'beam', 'sun', 'tint'], NUMS = ['ambI', 'keyI', 'winI', 'beamO', 'tk', 'blue'];
const PX = Object.fromEntries(Object.entries(PAL).map(([k, p]) => [k, { ...p, sky: p.sky.map(hex), ...Object.fromEntries(COLS.map(c => [c, hex(p[c])])) }]));
const lerpPal = (a, b, k) => { const o = { sky: a.sky.map((c, i) => mix(c, b.sky[i], k)) }; for (const c of COLS) o[c] = mix(a[c], b[c], k); for (const n of NUMS) o[n] = a[n] + (b[n] - a[n]) * k; return o; };
// klatki kluczowe pory w minutach względem wschodu (sr) i zachodu (ss) słońca; między nimi barwy przechodzą płynnie
const keys = (sr, ss) => [[sr - 75, 'noc'], [sr - 12, 'swit'], [sr + 55, 'dzien'], [ss - 55, 'dzien'], [ss - 2, 'zachod'], [ss + 55, 'noc']];
const FORCE_MIN = { swit: s => s.sr - 12, dzien: s => (s.sr + s.ss) / 2, zachod: s => s.ss - 2, noc: s => (s.ss + 120) % 1440 };
function palAt(min, sr, ss) {
  const K = keys(sr, ss); if (min < K[0][0]) min += 1440;
  for (let i = 0; i < K.length; i++) { const a = K[i], b = K[i + 1] || [K[0][0] + 1440, K[0][1]];
    if (min >= a[0] && min < b[0]) { const k = (min - a[0]) / (b[0] - a[0]); return { P: lerpPal(PX[a[1]], PX[b[1]], k), tod: k < .5 ? a[1] : b[1], night: (a[1] === 'noc' ? 1 - k : 0) + (b[1] === 'noc' ? k : 0) }; } }
  return { P: PX.noc, tod: 'noc', night: 1 };
}

// pora roku (półkula północna): kolory pól, lasu i liści, gęstość liści na drzewie

// pora roku (półkula północna): łąka (trawa: ciemna, średnia, jasna), pole, las, wzgórza, korona drzewa (4 odcienie od cienia do światła), kwiaty
const SEASON = {
  zima:   { grass: ['#4a4a3a', '#6a6650', '#8a8466'], field: ['#7a7262', '#6c6656'], forest: ['#1e2e2a', '#2e4238'], hill: '#7d8ea4', leaf: null },
  wiosna: { grass: ['#2e5a26', '#4a8236', '#7ab04a'], field: ['#6a9a48', '#5a8a3e'], forest: ['#1e4228', '#2e5a34'], hill: '#7a98a8', leaf: ['#244a22', '#3e7a30', '#62a040', '#9ad060'], bloom: ['#f6c8da', '#ffffff'] },
  lato:   { grass: ['#4a6a26', '#7a9a36', '#b4b04a'], field: ['#a8a44a', '#c0b05a'], forest: ['#1a3a22', '#2a5030'], hill: '#7894a8', leaf: ['#1c4224', '#2c622c', '#468632', '#76ac44'] },
  jesien: { grass: ['#6a5226', '#a8822e', '#d8b048'], field: ['#8a7a44', '#9a8448'], forest: ['#2a3a26', '#4a4a2a'], hill: '#8a94a4', leaf: ['#5a1410', '#9a2a18', '#d05424', '#f0a038'] },
};
const seasonOf = d => { const m = d.getMonth(); return m === 11 || m < 2 ? 'zima' : m < 5 ? 'wiosna' : m < 8 ? 'lato' : 'jesien'; };
const WXSKY = { deszcz: ['#4a5262', '#121520'], burza: ['#2a2e3a', '#07080e'], snieg: ['#9ea4b4', '#2a2c3c'], mgla: ['#a0a8b0', '#262a34'] };   // [dzień, noc]
const BARK = ['#24180f', '#3e2c20', '#5e4532'];   // kora: cień, środek, światło

// drzewo: stały kształt z ziarna. Gałąź to łuk (trzy odcinki z krzywizną cv), grubość maleje z poziomem; kępy liści siedzą na węzłach od poziomu 2
const TREE = (() => { const r = rng(23), B = [], TH = [7, 5, 3, 2, 1, 1];
  const grow = (par, ang, abs, len, d) => { const i = B.length; B.push({ par, ang, len, th: TH[d], d, cv: (r() - .5) * (d ? .7 : .25), ph: r() * 6.283, sp: 1 + r() * .6, clump: null });
    if (d >= 5) return; const n = d === 0 ? 3 : 2 + (r() < .4 ? 1 : 0);
    for (let k = 0; k < n; k++) { let ca = (k - (n - 1) / 2) * (.5 + r() * .25) + (r() - .5) * .25; ca -= (abs + ca) * .3; grow(i, ca, abs + ca, len * (d === 0 ? .6 : .72 + r() * .1), d + 1); } };
  grow(-1, -.04, -.04, 21, 0);
  for (const b of B) if (b.d >= 2 && b.d <= 4) { const R = [0, 0, 9.5, 8, 6.5][b.d], P = [];
    for (let j = -11; j <= 11; j++) for (let i = -11; i <= 11; i++) { const q = Math.hypot(i, j * 1.2); if (q < R + 1.5) P.push([i, j, q, r()]); }   // piksele kępy z odległością od środka i losową postrzępioną krawędzią
    b.clump = { R, P }; }
  return B; })();
// stałe pociągnięcia trawy na pagórku (ukośne kreski jak w pixel arcie)
const GRASS = (() => { const r = rng(71), G = []; for (let k = 0; k < 260; k++) G.push([r() * W, r(), r(), r()]); return G; })();
// spadające liście jesienią: każdy leci po własnym torze, w kółko
const FALL = (() => { const r = rng(83), L = []; for (let k = 0; k < 7; k++) L.push({ x0: 30 + r() * 50, y0: 20 + r() * 25, per: 9000 + r() * 7000, ph: r(), dr: 14 + r() * 22, c: r() < .5 ? 2 : 3 }); return L; })();

export function windowView(mkTex) {
  const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'), tex = mkTex(c);
  const S = { ...initialWeather(), flash: 0 }, F = {};   // F: wymuszenia z testu (pora, pogoda, pora roku, czas animacji, błysk)
  let alive = true, last = -1e9, nextFlash = 0, flashAt = -1e9, flashN = 0, L = null;
  fetchWeather().then(w => { if (alive) Object.assign(S, w); });
  if (typeof window !== 'undefined' && window.__krzykTest) {
    window.__krzykTest.pogoda = o => { Object.assign(F, o); last = -1e9; };
    window.__krzykTest.pogodaStan = () => ({ src: S.src, wx: F.wx || S.wx, sr: S.sr, ss: S.ss, tod: palNow().tod });
  }
  const palNow = () => { const d = new Date(); let min = d.getHours() * 60 + d.getMinutes() + d.getSeconds() / 60; if (F.tod) min = FORCE_MIN[F.tod](S); return palAt(((min % 1440) + 1440) % 1440, S.sr, S.ss); };

  const px = (xx, yy, w = 1, h = 1) => x.fillRect(xx | 0, yy | 0, w, h);
  const line = (x0, y0, x1, y1, th) => { const n = Math.max(1, Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)))), o = th >> 1;
    for (let i = 0; i <= n; i++) { const k = i / n; x.fillRect(Math.round(x0 + (x1 - x0) * k) - o, Math.round(y0 + (y1 - y0) * k) - o, th, th); } };
  // gałąź z cieniowaniem: środek, ciemny bok od strony cienia, jasny brzeg od światła
  const limb = (x0, y0, x1, y1, th, C, ls) => { x.fillStyle = C[1]; line(x0, y0, x1, y1, th); if (th < 2) return;
    const dx = x1 - x0, dy = y1 - y0, l = Math.hypot(dx, dy) || 1, nx = -dy / l, ny = dx / l, o = th / 2 - .5;
    x.fillStyle = C[0]; line(x0 - nx * o * ls, y0 - ny * o * ls, x1 - nx * o * ls, y1 - ny * o * ls, 1);
    if (th >= 3) { x.fillStyle = C[2]; line(x0 + nx * (o - .5) * ls, y0 + ny * (o - .5) * ls, x1 + nx * (o - .5) * ls, y1 + ny * (o - .5) * ls, 1); } };

  function draw(t) {
    const { P, tod, night } = palNow(), wx = F.wx || S.wx, sk = F.season || seasonOf(new Date()), sea = SEASON[sk], sparse = !F.season && new Date().getMonth() === 10;   // w listopadzie korona rzadsza
    const flash = S.flash, wet = wx === 'deszcz' || wx === 'burza', clear = wx === 'czysto' || wx === 'chmury', snowy = wx === 'snieg', fogK = wx === 'mgla' ? 1 : 0;
    // strona światła: rano słońce z lewej, po południu z prawej
    const mins = new Date().getHours() * 60 + new Date().getMinutes(), sunF = F.tod ? { swit: .02, dzien: .5, zachod: .97, noc: .5 }[F.tod] : (mins - S.sr) / (S.ss - S.sr), ls = sunF < .5 ? -1 : 1;
    // niebo: barwy pory przyciemnione pogodą, płaskie pasy
    let sky = P.sky; const ws = WXSKY[wx];
    if (ws) { const g = mix(hex(ws[0]), hex(ws[1]), Math.min(1, night + (tod === 'zachod' || tod === 'swit' ? .45 : 0))); sky = sky.map((v, i) => mix(v, mix(g, [0, 0, 0], i === 0 ? .15 : 0), wx === 'mgla' ? .8 : .75)); }
    if (wx === 'chmury') sky = sky.map(v => mix(v, mix([150, 158, 172], [20, 24, 36], night), .3));
    if (flash) sky = sky.map(v => mix(v, [223, 230, 255], .7 * flash));
    const BANDS = 8; for (let b = 0; b < BANDS; b++) { const y = b / (BANDS - 1), col = y < .5 ? mix(sky[0], sky[1], y / .5) : mix(sky[1], sky[2], (y - .5) / .5); x.fillStyle = css(col); px(0, Math.round(b * HOR / BANDS), W, Math.ceil(HOR / BANDS) + 1); }
    // gwiazdy, księżyc, słońce (tylko przy czystym niebie albo przejaśnieniach)
    if (clear && night > .5) { const r = rng(9); for (let k = 0; k < 40; k++) { const sx = r() * W | 0, sy = r() * (HOR - 16) | 0, b = r(); x.fillStyle = b > .8 ? '#ffffff' : b > .4 ? '#9aa6d8' : '#4a5488'; if (night > .7 || b > .6) px(sx, sy); } }
    if (clear) {
      if (night > .6) { const cx = 20, cy = 24, rr = 4; x.fillStyle = css(P.sun); for (let j = -rr; j <= rr; j++) for (let i = -rr; i <= rr; i++) if (i * i + j * j <= rr * rr && (i + 2) * (i + 2) + (j - 1) * (j - 1) > rr * rr - 3) px(cx + i, cy + j); }
      else if (sunF > -.05 && sunF < 1.05) { const cx = 8 + sunF * 80, cy = HOR - 4 - Math.sin(Math.max(0, Math.min(1, sunF)) * Math.PI) * 40, rr = tod === 'dzien' ? 4 : 6;
        x.fillStyle = css(mix(P.sun, sky[2], .55)); for (let j = -rr - 2; j <= rr + 2; j++) for (let i = -rr - 2; i <= rr + 2; i++) { const q = i * i + j * j; if (q > rr * rr && q <= (rr + 2) * (rr + 2)) px(cx + i, cy + j); }
        x.fillStyle = css(P.sun); for (let j = -rr; j <= rr; j++) for (let i = -rr; i <= rr; i++) if (i * i + j * j <= rr * rr) px(cx + i, cy + j); } }
    // bardzo daleka łuna miasta w nocy, nisko przy horyzoncie po lewej
    if (night > .3 && wx !== 'mgla') { for (let j = 0; j < 4; j++) { x.fillStyle = css(mix(sky[2], [150, 80, 60], (.28 - j * .06) * night)); px(0, HOR - 10 + j, 26 - j * 5, 1); } }
    // chmury pikselowe: zlepek kół, cień od spodu i jasny wierzch; wolno płyną w prawo
    { const r = rng(5), n = wx === 'czysto' ? 2 : wx === 'chmury' ? 5 : 8, over = !clear;
      const lit = over ? (night > .5 ? [22, 24, 34] : snowy ? [210, 214, 224] : [84, 90, 104]) : mix(tod === 'dzien' ? [246, 248, 252] : tod === 'zachod' ? [255, 168, 120] : tod === 'swit' ? [250, 206, 196] : [40, 46, 84], sky[1], wx === 'chmury' ? .2 : 0);
      const shd = mix(lit, over ? [0, 0, 0] : sky[0], over ? .35 : .35);
      for (let k = 0; k < n; k++) { const cw = 16 + r() * 22, cy = 4 + r() * (HOR - 30), cx = ((r() * (W + cw) + t * .0012 * (1 + k % 2)) % (W + cw * 2)) - cw, blobs = [];
        for (let q = 0; q < 4; q++) blobs.push([cx + cw * (.15 + q * .23), cy + (q === 1 || q === 2 ? -2 : 1) - r() * 2, 3 + r() * 3]);
        for (const [col, oy] of [[shd, 0], [lit, -1.6]]) { x.fillStyle = css(flash ? mix(col, [200, 208, 255], flash) : col);
          for (const [bx, by, br] of blobs) for (let j = -br; j <= br; j++) { const hw = Math.sqrt(Math.max(0, br * br - j * j)); if (j > br * .4) continue; px(Math.round(bx - hw), Math.round(by + j + oy), Math.round(hw * 2), 1); }
          if (oy === 0) px(Math.round(cx + cw * .1), Math.round(cy + 1), Math.round(cw * .8), 2); } } }
    // ziemia: kolor pory roku zabarwiony porą dnia i pogodą; daleko mieszany z horyzontem (perspektywa powietrzna, mgła)
    const gv = (c, depth = 0, sn = 0) => { let v = typeof c === 'string' ? hex(c) : c; if (snowy) v = mix(v, [226, 232, 242], sn); if (wet) v = mix(v, [60, 64, 74], .22); v = mix(v, P.tint, P.tk);
      v = mix(v, sky[2], Math.min(1, depth * (.3 + fogK * .55))); if (flash) v = mix(v, [190, 200, 240], .45 * flash); return v; };
    const g = (c, depth, sn) => css(gv(c, depth, sn));
    // wzgórza
    x.fillStyle = g(sea.hill, 1.4, .7); for (let i = 0; i < W; i++) { const top = HOR - 9 - Math.round(4 * Math.sin(i * .07 + 1) + 2 * Math.sin(i * .19)); px(i, top, 1, HOR + 2 - top); }
    // linia lasu: świerki w dwóch rzędach, jasny bok od światła, zimą czapy śniegu
    for (const [row, dep, seed, hs] of [[HOR - 1, .75, 41, 6], [HOR + 2, .35, 59, 9]]) { const r = rng(seed), C0 = g(sea.forest[0], dep, .25), C1 = g(sea.forest[1], dep, .35), Cs = g('#f0f4fa', dep * .5);
      let i = -3; while (i < W + 3) { const h = 4 + (r() * hs | 0), cx = i;
        for (let j = 0; j < h; j++) { const hw = Math.floor(j * .55 + (j % 3 === 2 ? .8 : 0)); x.fillStyle = C0; px(cx - hw, row - h + j, hw * 2 + 1, 1); x.fillStyle = C1; if (ls < 0) px(cx - hw, row - h + j, hw + 1, 1); else px(cx, row - h + j, hw + 1, 1);
          if (snowy && j % 3 === 0) { x.fillStyle = Cs; px(cx - hw, row - h + j, hw * 2 + 1, 1); } }
        i += 3 + (r() * 3 | 0); } }
    // pole za łąką, w pasach
    { let y = HOR + 2, k = 0, step = 1.5; while (y < H) { x.fillStyle = g(sea.field[k % 2], Math.max(0, .5 - (y - HOR) / 30), .9); px(0, y, W, Math.ceil(step)); y += Math.ceil(step); step *= 1.5; k++; } }
    // dom sąsiada daleko na polu: ściana z jasnym bokiem, ciemny dach, komin; w nocy świeci okno
    { const hx = 14, hy = HOR + 1, wall = gv('#b08a62', .5), roof = gv(sk === 'zima' || snowy ? '#e8ecf4' : '#3a4a7a', .5);
      x.fillStyle = css(wall); px(hx, hy - 5, 9, 5); x.fillStyle = css(mix(wall, [0, 0, 0], .35)); px(hx + 6, hy - 5, 3, 5);
      x.fillStyle = css(roof); px(hx - 1, hy - 6, 11, 1); px(hx, hy - 7, 9, 1); px(hx + 1, hy - 8, 7, 1); x.fillStyle = css(mix(roof, [0, 0, 0], .4)); px(hx - 1, hy - 5, 11, 1); px(hx + 6, hy - 10, 1, 3);
      x.fillStyle = night > .4 && wx !== 'mgla' ? '#ffc070' : css(mix(wall, [20, 24, 40], .6)); px(hx + 2, hy - 3, 2, 2); }
    // pagórek przed oknem: łąka z fakturą trawy (ukośne kreski w trzech odcieniach)
    const hillTop = i => 92 + Math.round(-5 * Math.exp(-(((i - 62) / 30) ** 2)) + 2 * Math.sin(i * .09));
    { const G = sea.grass.map(c => gv(c, 0, .88)); x.fillStyle = css(G[1]); for (let i = 0; i < W; i++) px(i, hillTop(i), 1, H - hillTop(i));
      x.fillStyle = css(G[2]); for (let i = 0; i < W; i++) px(i, hillTop(i), 1, 1);
      for (const [gx, a, b, cc] of GRASS) { const top = hillTop(gx | 0), yy = top + 1 + a * a * (H - top); const len = 1 + Math.round(a * 3); x.fillStyle = css(cc < .5 ? G[0] : G[2]);
        for (let q = 0; q < len; q++) px(gx + q * (b < .5 ? 1 : -1) * .5, yy - q); }
      if (snowy) { x.fillStyle = css(gv('#aab8d4', 0)); for (const [gx, a] of GRASS.slice(0, 60)) px(gx, hillTop(gx | 0) + 2 + a * 14, 3, 1); } }
    // stary płot z żerdzi w perspektywie: od lewego dolnego rogu w głąb, słupki nierówne, jasny bok i cień, zimą czapki śniegu
    { const r = rng(97), Cw = gv('#6a5038', 0), Cl = css(mix(Cw, [255, 235, 200], .25)), Cd = css(mix(Cw, [0, 0, 0], .45)), Cm = css(Cw), pts = [];
      for (let k = 0; k < 7; k++) { const f = k / 6, px0 = -2 + f * 44 + (r() - .5) * 1.5, base = H - 4 - f * 18, h = 13 - f * 8 + (r() - .5) * 1.5, lean = (r() - .5) * 1.2; pts.push([px0, base, h, lean, 2 - (f > .55 ? 1 : 0)]); }
      for (const rail of [.35, .75]) for (let k = 0; k < pts.length - 1; k++) { const a = pts[k], b = pts[k + 1]; if (k === 3 && rail > .5) continue;   // jedna żerdź odpadła
        const y0 = a[1] - a[2] * rail, y1 = b[1] - b[2] * rail; x.fillStyle = Cd; line(a[0], y0 + 1, b[0], y1 + 1, 1); x.fillStyle = Cm; line(a[0], y0, b[0], y1, 1); }
      for (const [p0, base, h, lean, w] of pts) { x.fillStyle = Cm; line(p0, base, p0 + lean, base - h, w); x.fillStyle = Cd; line(p0 + (ls < 0 ? w - 1 : 0), base, p0 + lean + (ls < 0 ? w - 1 : 0), base - h, 1);
        if (w > 1) { x.fillStyle = Cl; line(p0 + (ls < 0 ? 0 : 1), base - 1, p0 + lean + (ls < 0 ? 0 : 1), base - h, 1); }
        if (snowy || sk === 'zima' && snowy) { x.fillStyle = '#eef2fa'; px(p0 + lean, base - h - 1, w, 1); } } }
    // drzewo na pagórku: gałęzie kołyszą się powoli (mocniej przy deszczu i burzy), przy ograniczeniu animacji stoją
    const amp = RM ? 0 : wx === 'burza' ? .09 : wet || snowy ? .05 : .026, lean = RM ? 0 : wx === 'burza' ? .045 + Math.sin(t / 1300) * .035 : wet ? .018 : 0;
    const bark = BARK.map(c => g(c, 0)), pos = [];
    const bare = !sea.leaf, TX = 64, TY = hillTop(64) + 2;
    for (let i = 0; i < TREE.length; i++) { const b = TREE[i], p = b.par < 0 ? { x: TX, y: TY, a: 0 } : pos[b.par];
      if (!bare && b.d >= 5) { pos.push(p); continue; }   // z liśćmi: najcieńsze gałązki schowane w koronie
      let a = p.a + b.ang + (b.d ? (Math.sin(t / (2600 / b.sp) + b.ph) * amp + lean) * (b.d / 5) : 0), xx = p.x, yy = p.y; const th = bare ? b.th : Math.max(1, b.th);
      for (let s = 0; s < 3; s++) { const a2 = a + b.cv * (s - 1) * (bare ? 1 : .5), nx = xx + Math.sin(a2) * b.len / 3, ny = yy - Math.cos(a2) * b.len / 3; limb(xx, yy, nx, ny, Math.max(1, th - (s === 2 && th > 2 ? 1 : 0)), bark, ls);
        if (snowy && b.d >= 1 && b.d <= 3 && Math.abs(Math.sin(a2)) > .45) { x.fillStyle = '#eef2fa'; line(xx, yy - th / 2 - .5, nx, ny - th / 2 - .5, 1); }
        xx = nx; yy = ny; }
      pos.push({ x: xx, y: yy, a: a + b.cv * (bare ? 1 : .5) }); }
    // korzenie: rozszerzenie pnia u ziemi
    x.fillStyle = bark[1]; px(TX - 5, TY - 2, 10, 2); px(TX - 7, TY - 1, 3, 1); px(TX + 4, TY - 1, 3, 1); x.fillStyle = bark[0]; px(ls < 0 ? TX + 2 : TX - 5, TY - 2, 3, 2);
    // korona z kępek: najpierw cień wszystkich kępek, potem odcienie coraz jaśniejsze przesunięte ku światłu (bryła zamiast plamy)
    if (!bare) { const C = sea.leaf.map(c => g(c, 0)), dens = sparse ? .55 : 1, cl = TREE.map((b, i) => b.clump ? [b, pos[i]] : null).filter(Boolean);
      for (let lay = 0; lay < 4; lay++) { x.fillStyle = C[lay]; const sh = [0, 1, 2.4, 3.6][lay], rk = [1, .82, .58, .3][lay];
        for (const [b, p] of cl) { const { R, P: Pp } = b.clump; for (const [i, j, q, v] of Pp) { if (v > dens + .1 && lay === 0) continue;
          const rr = R * rk + (v - .5) * 2.2; const di = Math.hypot(i + ls * sh * -1, j + sh); if (di > rr) continue; if (lay === 3 && v > .35) continue; px(Math.round(p.x) + i, Math.round(p.y) + j); } } }
      if (sea.bloom) { for (const [b, p] of cl) for (const [i, j, q, v] of b.clump.P) if (v < .045 && q < b.clump.R - 1) { x.fillStyle = sea.bloom[v < .02 ? 1 : 0]; px(Math.round(p.x) + i, Math.round(p.y) + j); } } }
    // jesień: kilka liści spada spokojnie z wiatrem (bez ograniczenia animacji)
    if (sk === 'jesien' && !RM) { const C = sea.leaf.map(c => g(c, 0)); for (const f of FALL) { const k = ((t / f.per) + f.ph) % 1, wind = wet ? 2 : 1;
      x.fillStyle = C[f.c]; px(f.x0 + k * f.dr * wind + Math.sin(k * 12 + f.ph * 6) * 2, f.y0 + k * (H - f.y0 - 8)); } }
    // pogoda: ukośne smugi deszczu, krople na szybie stoją i co jakiś czas jedna zjeżdża; śnieg płynie z lekkim bujaniem
    { const r = rng(3);
      if (wet) { x.fillStyle = night > .5 ? 'rgba(150,170,220,.55)' : 'rgba(210,220,240,.6)'; const sl = wx === 'burza' ? .5 : .35;
        for (let k = 0; k < (wx === 'burza' ? 60 : 40); k++) { const sx = r() * (W + 30), sp = .03 + r() * .015, sy = (r() * H + t * sp) % (H + 6) - 6, xx = sx - sy * sl; for (let q = 0; q < 4; q++) px(xx - q * sl, sy + q); }
        for (let k = 0; k < 20; k++) { const dx = r() * W | 0, slide = r() < .2 ? ((t * .004 + r() * 50) % 60) : 0, dy = (r() * H + slide) % H | 0; x.fillStyle = night > .5 ? 'rgba(190,210,255,.5)' : 'rgba(255,255,255,.55)'; px(dx, dy); x.fillStyle = 'rgba(0,0,0,.25)'; px(dx, dy + 1);
          if (slide) { x.fillStyle = 'rgba(200,215,240,.18)'; px(dx, dy - 5, 1, 5); } } }
      if (snowy) { for (let k = 0; k < 55; k++) { const sx = r() * W, sp = .006 + r() * .006, sy = (r() * H + t * sp) % H, xx = (sx + Math.sin(t / 1400 + k) * 2 + W) % W, big = r() < .2; x.fillStyle = r() < .3 ? '#ffffff' : '#d8deee'; px(xx, sy, big ? 2 : 1, big ? 2 : 1); }
        x.fillStyle = 'rgba(235,240,250,.55)'; for (let i = 0; i < W; i++) px(i, H - 2 - ((i * 7) % 3 === 0 ? 1 : 0), 1, 3); }   // śnieg na zewnętrznym parapecie
      if (wx === 'mgla') for (let j = 0; j < H; j++) { const a = (.08 + .2 * Math.max(0, Math.sin(j * .15 + 1))) * (j < 96 ? 1 : .5); x.fillStyle = `rgba(170,178,188,${night > .5 ? a * .35 : a})`; px(0, j, W, 1); }
      if (flash > .5) { x.fillStyle = '#ffffff'; const rr = rng(11 + flashN * 7); let bx = 10 + rr() * 70, by = 0; while (by < HOR - 10) { const nx = bx + (rr() - .5) * 9, ny = by + 3 + rr() * 5; line(bx, by, nx, ny, 1); bx = nx; by = ny; } } }
    // szprosy okna
    x.fillStyle = '#140e0a'; px(W / 2 - 1, 0, 2, H);
    return P;
  }

  // światło pokoju: barwy pory, przytłumione pogodą, rozjaśnione błyskiem
  function lights(P, wx, flash) {
    const o = { amb: P.amb, ambI: P.ambI, key: P.key, keyI: P.keyI, win: P.win, winI: P.winI, beam: P.beam, beamO: P.beamO, blue: P.blue };
    if (wx === 'deszcz' || wx === 'burza') { o.beamO *= .35; o.keyI *= .5; o.ambI *= .9; o.win = mix(o.win, [154, 176, 216], .7); }
    if (wx === 'chmury') { o.beamO *= .6; o.keyI *= .75; }
    if (wx === 'snieg') { o.ambI *= 1.1; o.beam = [232, 238, 255]; o.beamO *= .7; }
    if (wx === 'mgla') o.beamO *= .5;
    if (flash) { o.amb = mix(o.amb, [200, 212, 255], flash); o.ambI += (1.9 - o.ambI) * flash; o.win = mix(o.win, [224, 232, 255], flash); o.winI += (1.5 - o.winI) * flash; o.beam = mix(o.beam, [224, 232, 255], flash); o.beamO += (.3 - o.beamO) * flash; }
    for (const k of ['amb', 'key', 'win', 'beam']) o[k] = num(o[k]);
    return o;
  }

  // co klatkę pętli pokoju: przerysowanie co ~100 ms (przy ograniczeniu animacji rzadko i bez ruchu), rzadki błysk burzy
  function tick(t) {
    const wx = F.wx || S.wx;
    if (wx === 'burza' && !RM) { if (!nextFlash) nextFlash = t + 8000 + Math.random() * 14000; if (t > nextFlash) { flashAt = t; flashN++; nextFlash = t + 20000 + Math.random() * 20000; } }
    const fe = t - flashAt, fl = F.flash ? 1 : (!RM && wx === 'burza' && fe < 260 ? (fe < 90 ? 1 : fe < 150 ? 0 : 1 - (fe - 150) / 110) : 0);
    if (fl !== S.flash) { S.flash = fl; last = -1e9; }
    if (t - last >= (RM ? 30000 : 100) || !L) { last = t; const P = draw(RM ? 0 : F.t != null ? F.t : t); tex.needsUpdate = true; L = lights(P, wx, S.flash); }
    return L;
  }
  return { tex, tick, stop() { alive = false; } };
}
