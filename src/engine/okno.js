// widok za oknem pokoju z telewizorem: domek daleko za miastem. Jedno drzewo tuż za oknem na pagórku z trawą (drzewo.js, kołysze masami korony),
// stary płot z żerdzi w perspektywie (od lewego dolnego rogu aż pod drzewo), dalej pole w pasach, mały dom sąsiada, dwa rzędy świerków i wzgórza;
// bez miasta (w nocy najwyżej bardzo daleka łuna). Górną jedną trzecią tekstury zasłaniają zwinięte rolety, więc słońce, księżyc i chmury są niżej.
// Drzewo zależy od pory roku: wiosną kwitnie, latem zielone, jesienią pomarańczowo-rude z kilkoma spadającymi liśćmi, w listopadzie gałęzie z resztkami liści, zimą gołe.
// Pora dnia z zegara gościa, pogoda z pogoda.js. Styl: płaskie, twarde pasy nieba bez ditheru, pikselowa tekstura 96×112
// przerysowywana co ok. 100 ms (bez migotania: wszystko z ziarna, ruch tylko płynny). Zwraca też barwę światła w pokoju.
import { RM } from './core';
import { initialWeather, fetchWeather } from './pogoda';
import { buildTree, renderTree, vnoise } from './drzewo';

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

// pora roku (półkula północna): łąka (trawa: ciemna, średnia, jasna, akcent), pole (dwa pasy), las (cień, środek, światło), wzgórza,
// liście drzewa (5 odcieni od cienia wewnętrznego do akcentu), rodzaj korony dla drzewo.js
const SEASON = {
  zima:     { grass: ['#4a4a3a', '#6a6650', '#8a8466', '#a09a7a'], field: ['#7a7262', '#6c6656'], forest: ['#16261e', '#24382e', '#3a5244'], hill: '#7d8ea4', kind: 'bare' },
  wiosna:   { grass: ['#2c5424', '#467c34', '#6aa444', '#9ccc5c'], field: ['#6a9a48', '#58883c'], forest: ['#173620', '#24502e', '#3c6e40'], hill: '#7a98a8', kind: 'bloom',
              leaf: ['#1c3e20', '#2c6230', '#46883a', '#6eae48', '#a8d468'], bloom: ['#f2b8cc', '#fff0f4'] },
  lato:     { grass: ['#3e5e22', '#5e8a30', '#86aa3e', '#b4c25a'], field: ['#b0a44c', '#c4b25c'], forest: ['#142e1c', '#1f4428', '#346238'], hill: '#7894a8', kind: 'leaf',
              leaf: ['#14301c', '#1f4a24', '#2f6a2c', '#4f8f34', '#86b848'] },
  jesien:   { grass: ['#5a4a24', '#8a7430', '#b09440', '#d0b45a'], field: ['#8a7a44', '#9c8a4c'], forest: ['#1c2e22', '#2c4030', '#4a5a36'], hill: '#8a94a4', kind: 'leaf',
              leaf: ['#4a1a0e', '#7a2e12', '#b4521a', '#e07e24', '#f8b444'], alt: ['#40100e', '#6a1a12', '#9c2c16', '#c8481e', '#e8743a'], alt2: ['#4a2410', '#7a4214', '#b8701e', '#e4a030', '#fad060'] },
  listopad: { grass: ['#4a4228', '#6a6036', '#867a46', '#a09458'], field: ['#6e6650', '#625a46'], forest: ['#18281e', '#26382c', '#3c4c3a'], hill: '#8592a2', kind: 'sparse',
              leaf: ['#3a1c10', '#5e3218', '#8a4a1e', '#b06a2a', '#cc8c40'] },
};
const seasonOf = d => { const m = d.getMonth(); return m === 11 || m < 2 ? 'zima' : m < 5 ? 'wiosna' : m < 8 ? 'lato' : m === 10 ? 'listopad' : 'jesien'; };
const WXSKY = { deszcz: ['#4a5262', '#121520'], burza: ['#2a2e3a', '#07080e'], snieg: ['#9ea4b4', '#2a2c3c'], mgla: ['#a0a8b0', '#262a34'] };   // [dzień, noc]
const BARK = ['#1e140c', '#33241a', '#4e3826', '#6e523a'];   // kora: cień, ciemna, środek, światło
const WOOD = ['#3a3026', '#6e6050', '#9a8a72'];               // stary płot: cień, drewno, jasny brzeg
const TREE = buildTree();
const TX = 66;   // pień drzewa (x); podstawa na linii pagórka
// pagórek przed oknem: łagodne wzniesienie pod drzewem
const hillTop = i => 91 + Math.round(-4 * Math.exp(-(((i - TX) / 26) ** 2)) + 1.5 * Math.sin(i * .08));
// kępki trawy na łące: rzędy coraz rzadsze, a kępki większe ku dołowi (perspektywa), stałe z ziarna
const TUFTS = (() => { const r = rng(71), T = []; let y = 88;
  while (y < H + 2) { const k = (y - 86) / 26, sp = 3.5 + k * 5, sz = k < .3 ? 1 : k < .7 ? 2 : 3; let x = -2 + r() * sp;
    while (x < W + 2) { if (r() < .6) T.push([Math.round(x), y + Math.round((r() - .5) * 2), sz, r()]); x += sp * (.8 + r() * 1.2); }
    y += Math.max(2, Math.round(2 + k * 3)); }
  return T; })();
// spadające liście jesienią: każdy leci po własnym torze, w kółko
const FALL = (() => { const r = rng(83), L = []; for (let k = 0; k < 6; k++) L.push({ x0: 42 + r() * 40, y0: 48 + r() * 18, per: 9000 + r() * 7000, ph: r(), dr: 12 + r() * 18, c: r() < .5 ? 3 : 4 }); return L; })();
// płot: słupki w rzucie perspektywicznym prostej na ziemi (od lewego dolnego rogu ukośnie w głąb, aż za pień drzewa); ogniskowa 36 px, słupek 0,45 wysokości oka
const FENCE = (() => { const r = rng(97), P = [];
  for (let k = 0; k < 7; k++) { const X = -1.45 + k * .55, Z = 1 + k * .35, hh = 36 * .45 / Z;
    P.push({ x: W / 2 + 36 * X / Z + (r() - .5) * .6, y: HOR + 36 / Z, h: hh * (.92 + r() * .16), lean: (r() - .5) * hh * .08 }); }
  return P; })();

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
  function draw(t) {
    const { P, tod, night } = palNow(), wx = F.wx || S.wx, sk = F.season || seasonOf(new Date()), sea = SEASON[sk];
    const flash = S.flash, wet = wx === 'deszcz' || wx === 'burza', clear = wx === 'czysto' || wx === 'chmury', snowy = wx === 'snieg', fogK = wx === 'mgla' ? 1 : 0;
    // strona światła: rano słońce z lewej, po południu z prawej
    const mins = new Date().getHours() * 60 + new Date().getMinutes(), sunF = F.tod ? { swit: .02, dzien: .5, zachod: .97, noc: .5 }[F.tod] : (mins - S.sr) / (S.ss - S.sr), ls = sunF < .5 ? -1 : 1;
    // niebo: barwy pory przyciemnione pogodą, płaskie pasy
    let sky = P.sky; const ws = WXSKY[wx];
    if (ws) { const g = mix(hex(ws[0]), hex(ws[1]), Math.min(1, night + (tod === 'zachod' || tod === 'swit' ? .45 : 0))); sky = sky.map((v, i) => mix(v, mix(g, [0, 0, 0], i === 0 ? .15 : 0), wx === 'mgla' ? .8 : .75)); }
    if (wx === 'chmury') sky = sky.map(v => mix(v, mix([150, 158, 172], [20, 24, 36], night), .3));
    if (flash) sky = sky.map(v => mix(v, [223, 230, 255], .7 * flash));
    // pasy liczone od SKY0 (wyżej jest tylko zwinięta roleta), żeby w widocznym kawałku nieba było całe przejście barw
    const BANDS = 7, SKY0 = 30; x.fillStyle = css(sky[0]); px(0, 0, W, SKY0);
    for (let b = 0; b < BANDS; b++) { const y = b / (BANDS - 1), col = y < .5 ? mix(sky[0], sky[1], y / .5) : mix(sky[1], sky[2], (y - .5) / .5); x.fillStyle = css(col); px(0, SKY0 + Math.round(b * (HOR - SKY0) / BANDS), W, Math.ceil((HOR - SKY0) / BANDS) + 1); }
    // gwiazdy, księżyc, słońce (tylko przy czystym niebie albo przejaśnieniach)
    if (clear && night > .5) { const r = rng(9); for (let k = 0; k < 40; k++) { const sx = r() * W | 0, sy = 32 + r() * (HOR - 48) | 0, b = r(); x.fillStyle = b > .8 ? '#ffffff' : b > .4 ? '#9aa6d8' : '#4a5488'; if (night > .7 || b > .6) px(sx, sy); } }
    if (clear) {
      if (night > .6) { const cx = 22, cy = 46, rr = 4; x.fillStyle = css(P.sun); for (let j = -rr; j <= rr; j++) for (let i = -rr; i <= rr; i++) if (i * i + j * j <= rr * rr && (i + 2) * (i + 2) + (j - 1) * (j - 1) > rr * rr - 3) px(cx + i, cy + j); }
      else if (sunF > -.05 && sunF < 1.05) { const cx = 8 + sunF * 80, cy = HOR - 6 - Math.sin(Math.max(0, Math.min(1, sunF)) * Math.PI) * 24, rr = tod === 'dzien' ? 4 : 6;
        x.fillStyle = css(mix(P.sun, sky[2], .55)); for (let j = -rr - 2; j <= rr + 2; j++) for (let i = -rr - 2; i <= rr + 2; i++) { const q = i * i + j * j; if (q > rr * rr && q <= (rr + 2) * (rr + 2)) px(cx + i, cy + j); }
        x.fillStyle = css(P.sun); for (let j = -rr; j <= rr; j++) for (let i = -rr; i <= rr; i++) if (i * i + j * j <= rr * rr) px(cx + i, cy + j); } }
    // bardzo daleka łuna miasta w nocy, nisko przy horyzoncie po lewej
    if (night > .3 && wx !== 'mgla') { for (let j = 0; j < 4; j++) { x.fillStyle = css(mix(sky[2], [150, 80, 60], (.28 - j * .06) * night)); px(0, HOR - 10 + j, 26 - j * 5, 1); } }
    // chmury pikselowe: zlepek kół, cień od spodu i jasny wierzch; wolno płyną w prawo
    { const r = rng(5), n = wx === 'czysto' ? 2 : wx === 'chmury' ? 5 : 8, over = !clear;
      const lit = over ? (night > .5 ? [22, 24, 34] : snowy ? [210, 214, 224] : [84, 90, 104]) : mix(tod === 'dzien' ? [246, 248, 252] : tod === 'zachod' ? [255, 168, 120] : tod === 'swit' ? [250, 206, 196] : [40, 46, 84], sky[1], wx === 'chmury' ? .2 : 0);
      const shd = mix(lit, over ? [0, 0, 0] : sky[0], over ? .35 : .35);
      for (let k = 0; k < n; k++) { const cw = 16 + r() * 22, cy = 36 + r() * (HOR - 58), cx = ((r() * (W + cw) + t * .0012 * (1 + k % 2)) % (W + cw * 2)) - cw, blobs = [];
        for (let q = 0; q < 4; q++) blobs.push([cx + cw * (.15 + q * .23), cy + (q === 1 || q === 2 ? -2 : 1) - r() * 2, 3 + r() * 3]);
        for (const [col, oy] of [[shd, 0], [lit, -1.6]]) { x.fillStyle = css(flash ? mix(col, [200, 208, 255], flash) : col);
          for (const [bx, by, br] of blobs) for (let j = -br; j <= br; j++) { const hw = Math.sqrt(Math.max(0, br * br - j * j)); if (j > br * .4) continue; px(Math.round(bx - hw), Math.round(by + j + oy), Math.round(hw * 2), 1); }
          if (oy === 0) px(Math.round(cx + cw * .1), Math.round(cy + 1), Math.round(cw * .8), 2); } } }
    // ziemia: kolor pory roku zabarwiony porą dnia i pogodą; daleko mieszany z horyzontem (perspektywa powietrzna, mgła)
    const gv = (c, depth = 0, sn = 0) => { let v = typeof c === 'string' ? hex(c) : c; if (snowy) v = mix(v, [226, 232, 242], sn); if (wet) v = mix(v, [60, 64, 74], .22); v = mix(v, P.tint, P.tk);
      v = mix(v, sky[2], Math.min(1, depth * (.3 + fogK * .55))); if (flash) v = mix(v, [190, 200, 240], .45 * flash); return v; };
    const g = (c, depth, sn) => css(gv(c, depth, sn));
    // wzgórza: dalsze jaśniejsze i bardziej niebieskie (perspektywa powietrzna)
    x.fillStyle = g(sea.hill, 1.9, .7); for (let i = 0; i < W; i++) { const top = HOR - 12 - Math.round(3 * Math.sin(i * .05 + 2.2) + 2 * Math.sin(i * .13)); px(i, top, 1, HOR + 2 - top); }
    x.fillStyle = g(sea.hill, 1.3, .7); for (let i = 0; i < W; i++) { const top = HOR - 8 - Math.round(3 * Math.sin(i * .07 + 1) + 1.5 * Math.sin(i * .19)); px(i, top, 1, HOR + 2 - top); }
    // świerki w dwóch rzędach: piętra gałęzi (każde piętro szersze ku dołowi, ciemny spód piętra), jasny bok od słońca, czubek 1 px;
    // pod rzędem pas lasu bez prześwitów; dalszy rząd mniejszy, jaśniejszy i bardziej niebieski; zimą śnieg na wierzchu pięter
    const spruce = (cx, base, h, C, Cs) => { const tiers = Math.max(2, Math.round(h / 3.2)), th = h / tiers;
      for (let j = 0; j < h; j++) { const ti = Math.min(tiers - 1, Math.floor(j / th)), f = (j - ti * th) / th, hw = Math.round(.4 + ti * 1.05 + f * 1.3), y = base - h + j;
        x.fillStyle = C[1]; px(cx - hw, y, hw * 2 + 1, 1);
        x.fillStyle = C[2]; if (ls < 0) px(cx - hw, y, Math.max(1, hw), 1); else px(cx + 1, y, Math.max(1, hw), 1);
        if (f > .67 || j === h - 1) { x.fillStyle = C[0]; px(cx - hw, y, hw * 2 + 1, 1); }
        if (Cs && f < .34 && j > 0) { x.fillStyle = Cs; px(cx - hw + (ls < 0 ? 0 : 1), y, hw * 2, 1); } } };
    for (const [row, dep, seed, hmin, hvar, step] of [[HOR, .9, 41, 5, 3, 3.5], [HOR + 2, .45, 59, 7, 5, 5]]) { const r = rng(seed), C = sea.forest.map(c => g(c, dep, .3)), Cs = snowy || sk === 'zima' && wx !== 'deszcz' ? g('#eef2f8', dep * .5) : null;
      x.fillStyle = C[0]; px(0, row - 1, W, 1);
      let i = -2 + r() * 2; while (i < W + 4) { spruce(Math.round(i), row, hmin + (r() * hvar | 0), C, Cs); i += step + r() * 2.5; } }
    // pole za łąką w pasach: im bliżej, tym pasy szersze i wyraźniejsze, daleko zlewają się z horyzontem
    { const F0 = gv(sea.field[0], 0, .9), F1 = gv(sea.field[1], 0, .9); let k = 0, Z = 16;
      while (true) { const y0 = HOR + 2 + Math.round(36 / Z) - 2, Zn = Z / 1.32, y1 = HOR + 2 + Math.round(36 / Zn) - 2; if (y0 >= H) break;
        const near = Math.min(1, 6 / Z), base = k % 2 ? F1 : F0, col = mix(mix(F0, F1, .5), base, near);
        x.fillStyle = css(mix(col, sky[2], Math.min(1, (Z / 16) * (.35 + fogK * .5)))); px(0, Math.max(HOR + 2, y0), W, Math.max(1, y1 - Math.max(HOR + 2, y0)));
        Z = Zn; k++; if (Z < 1) break; } }
    // dom sąsiada na polu, przed lasem: ściana z ciemnym bokiem, dach, komin; stoi na ziemi (pas cienia pod ścianą, bez prześwitu); w nocy świeci okno
    { const hx = 13, hb = HOR + 4, wall = gv('#b08a62', .5), roof = gv(sk === 'zima' || snowy ? '#e8ecf4' : '#3a4a7a', .5), fld = gv(sea.field[0], .4, .9);
      x.fillStyle = css(wall); px(hx, hb - 5, 9, 5); x.fillStyle = css(mix(wall, [0, 0, 0], .35)); px(ls < 0 ? hx + 6 : hx, hb - 5, 3, 5);
      x.fillStyle = css(roof); px(hx - 1, hb - 6, 11, 1); px(hx, hb - 7, 9, 1); px(hx + 1, hb - 8, 7, 1); x.fillStyle = css(mix(roof, [0, 0, 0], .4)); px(hx - 1, hb - 5, 11, 1); px(hx + 6, hb - 10, 1, 3);
      x.fillStyle = night > .4 && wx !== 'mgla' ? '#ffc070' : css(mix(wall, [20, 24, 40], .6)); px(hx + 2, hb - 3, 2, 2);
      x.fillStyle = css(mix(fld, [0, 0, 0], .35)); px(hx - 1, hb, 11, 1); }
    // pagórek przed oknem: łąka, jasny brzeg na grzbiecie i kępki trawy (ciemny cień u nasady, jasne źdźbła, akcent na czubkach)
    const G = sea.grass.map(c => gv(c, 0, .88)), Gc = G.map(css);
    { x.fillStyle = Gc[1]; for (let i = 0; i < W; i++) px(i, hillTop(i), 1, H - hillTop(i));
      // płaty jaśniejszej i ciemniejszej trawy (gładki szum spłaszczony w poziomie, bez pojedynczych pikseli)
      const Gl = css(mix(G[1], G[2], .45)), Gd = css(mix(G[1], G[0], .4));
      for (let yy = 0; yy < H; yy++) for (let i = 0; i < W; i++) { if (yy <= hillTop(i) + 1) continue; const n = vnoise(i, yy * 2.2, 7 + (yy - 88) * .15);
        if (n > .64) { x.fillStyle = Gl; px(i, yy); } else if (n < .3) { x.fillStyle = Gd; px(i, yy); } }
      x.fillStyle = Gc[2]; for (let i = 0; i < W; i++) px(i, hillTop(i), 1, 1);
      // cień drzewa na łące, po stronie przeciwnej słońcu
      if (night < .7) { x.fillStyle = css(mix(G[1], G[0], .6)); const sx = TX - ls * 6, sy = hillTop(TX) + 6; for (let j = -1; j <= 2; j++) { const hw = Math.round(15 * Math.sqrt(1 - (j / 3) ** 2)); px(sx - hw, sy + j, hw * 2, 1); } }
      for (const [tx, ty, sz, v] of TUFTS) { const top = hillTop(tx); if (ty < top + 2 || ty >= H) continue;
        const far = Math.min(1, (ty - top) / 14), cB = mix(G[1], G[0], .35 + far * .5), cL = mix(G[1], G[2], .4 + far * .6), cT = mix(G[2], G[3], far);
        if (snowy) { if (sz > 1 && v < .5) { x.fillStyle = css(gv('#b4c0d8', 0)); px(tx - sz, ty, sz * 2, 1); } continue; }   // w śniegu tylko płytkie zagłębienia
        // kępka w kształcie V: środkowe źdźbło najwyższe, boczne krótsze i odchylone na zewnątrz
        x.fillStyle = css(cB); px(tx - sz, ty + 1, sz * 2 + 1, 1);
        const hh = sz + 1 + (v > .6 ? 1 : 0); x.fillStyle = css(cL); px(tx, ty - hh + 1, 1, hh);
        for (const sd of [-1, 1]) { const hs = Math.max(1, hh - 1 - (sd > 0 && v < .3 ? 1 : 0)); for (let q = 0; q < hs; q++) px(tx + sd * (1 + (q * 2 >= hs ? 1 : 0) * (sz > 1 ? 1 : 0)), ty - q, 1, 1); }
        x.fillStyle = css(cT); px(tx, ty - hh + 1, 1, 1); } }
    // stary płot z żerdzi: słupki w perspektywie od lewego dolnego rogu aż pod drzewo, dwie żerdzie (górna i dolna), bez przerw;
    // jasny wierzch żerdzi i bok słupka od słońca, ciemny spód; kępka trawy u nasady bliższych słupków, zimą czapki śniegu
    { const Cw = WOOD.map(c => css(gv(c, 0))), Sn = '#eef2fa';
      for (const rail of [.78, .4]) for (let k = 0; k < FENCE.length - 1; k++) { const a = FENCE[k], b = FENCE[k + 1], th = a.h > 11 ? 2 : 1;
        const ax = a.x + a.lean * rail, bx = b.x + b.lean * rail, y0 = a.y - a.h * rail, y1 = b.y - b.h * rail;
        x.fillStyle = Cw[1]; line(ax, y0, bx, y1, 1); if (th > 1) line(ax, y0 + 1, bx, y1 + (b.h > 11 ? 1 : 0), 1);
        x.fillStyle = Cw[0]; line(ax, y0 + th, bx, y1 + (b.h > 11 ? th : 1), 1);
        if (a.h > 6) { x.fillStyle = snowy ? Sn : Cw[2]; line(ax, y0 - (snowy ? 1 : 0), bx, y1 - (snowy ? 1 : 0), 1); } }
      for (const p of FENCE) { const w = p.h > 10 ? 3 : p.h > 5 ? 2 : 1, x0 = Math.round(p.x - w / 2), top = Math.round(p.y - p.h);
        for (let yy = top; yy <= Math.round(p.y); yy++) { const ox = Math.round(p.lean * (p.y - yy) / p.h); x.fillStyle = Cw[1]; px(x0 + ox, yy, w, 1);
          if (w > 1) { x.fillStyle = Cw[0]; px(ls < 0 ? x0 + ox + w - 1 : x0 + ox, yy, 1, 1); x.fillStyle = Cw[2]; if (w > 2) px(ls < 0 ? x0 + ox : x0 + ox + w - 1, yy, 1, 1); } }
        if (snowy) { x.fillStyle = Sn; px(x0 + Math.round(p.lean), top - 1, w, 1); }
        else if (p.h > 7) { x.fillStyle = css(mix(G[1], G[2], .6)); px(x0 - 1, Math.round(p.y) - 1, 1, 2); px(x0 + w, Math.round(p.y) - 1, 1, 2); px(x0 + 1, Math.round(p.y) - 1, 1, 1); } } }
    // drzewo (drzewo.js): masy korony kołyszą się w całości o pełne piksele, mocniej przy deszczu i burzy; przy ograniczeniu animacji stoją
    { const TY = hillTop(TX) + 6, amp = RM ? 0 : wx === 'burza' ? 2.2 : wet || snowy ? 1.3 : .8, lean = RM ? 0 : wx === 'burza' ? 1 + Math.sin(t / 1300) * .8 : wet ? .3 : 0;
      const buf = renderTree(TREE, { w: W, h: H, ox: TX, oy: TY, ls, kind: sea.kind, snow: snowy && sea.kind === 'bare' || snowy && sea.kind === 'sparse', alt: !!sea.alt, sway: { amp, lean, t } });
      const col = []; (sea.leaf || []).forEach((c, i) => col[i + 1] = g(c, 0)); (sea.alt || []).forEach((c, i) => col[i + 16] = g(c, 0)); (sea.alt2 || []).forEach((c, i) => col[i + 21] = g(c, 0));
      BARK.forEach((c, i) => col[i + 6] = g(c, 0)); if (sea.bloom) { col[10] = g(sea.bloom[0], 0); col[11] = g(sea.bloom[1], 0); } col[13] = g('#f0f4fc', 0);
      for (let yy = 0; yy < H; yy++) { let i0 = 0; while (i0 < W) { const c = buf[yy * W + i0]; let i1 = i0 + 1; while (i1 < W && buf[yy * W + i1] === c) i1++; if (c) { x.fillStyle = col[c]; px(i0, yy, i1 - i0, 1); } i0 = i1; } }
      // kępka trawy przed nasadą pnia
      if (!snowy) { x.fillStyle = Gc[2]; px(TX - 4, TY - 1, 1, 1); px(TX - 2, TY - 2, 1, 2); px(TX + 3, TY - 1, 1, 1); x.fillStyle = Gc[3]; px(TX - 2, TY - 2, 1, 1); } }
    // jesień: kilka liści (po 2 px) spada spokojnie z wiatrem (bez ograniczenia animacji)
    if (sk === 'jesien' && !RM) { const C = sea.leaf.map(c => g(c, 0)); for (const f of FALL) { const k = ((t / f.per) + f.ph) % 1, wind = wet ? 2 : 1, fx = f.x0 + k * f.dr * wind + Math.sin(k * 12 + f.ph * 6) * 2, fy = f.y0 + k * (H - f.y0 - 8);
      x.fillStyle = C[f.c]; px(fx, fy); x.fillStyle = C[f.c - 1]; px(fx + (Math.sin(k * 12 + f.ph * 6) > 0 ? 1 : -1), fy + 1); } }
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
