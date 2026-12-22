// Maska Anxtan: połamana porcelana, trzy oderwane kawałki (czoło, skroń, lewa szczęka) wokół całej reszty twarzy. Jedna skorupa, bez warstwy za maską.
// Sama geometria i ruch (liczby, bez three.js), wspólne dla ekranu wyboru (src/engine/maski.js) i komory (komora.html).
// Trójkąt = 3 × [x, y, z, u, v]; skin = tekstura persony, wall = przełom porcelany.
const S = Math.sin, C = Math.cos;
export const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, k) => a + (b - a) * k;
export const ap = (k, dt) => 1 - Math.exp(-k * dt);                             // dochodzenie do celu niezależne od liczby klatek
export const ez = (a, b, x) => { x = cl((x - a) / (b - a)); return x * x * (3 - 2 * x); };
export const hs = (a, b = 0) => { const s = S(a * 127.1 + b * 311.7) * 43758.5453; return s - Math.floor(s); };
export const G2 = (x, y, cx, cy, sx, sy) => Math.exp(-(((x - cx) / sx) ** 2) - (((y - cy) / sy) ** 2)), P2 = (x, y, cx, cy, sx, sy) => G2(x, y, cx, cy, sx, sy) + G2(x, y, -cx, cy, sx, sy);
export const UV = (x, y) => [cl((64 + x * 75) / 128, .012, .988), cl(1 - (83.5 - 64.8 * y) / 160, .012, .988)];   // płaski rzut tekstury: oczy w (±.29, .24), usta w (0, -.56)
export const quad = (o, a, b, c, d, flip) => flip ? o.push([a, b, d], [b, c, d]) : o.push([a, b, c], [a, c, d]);

const AX = [-1, -.9, -.77, -.64, -.52, -.4, -.29, -.19, -.1, 0, .1, .19, .29, .4, .52, .64, .77, .9, 1];
const AY = [1.04, .95, .84, .72, .61, .51, .42, .33, .24, .15, .06, -.04, -.14, -.24, -.34, -.43, -.5, -.565, -.63, -.71, -.81, -.92, -1.02];
const AW = [[1.04, .17], [.95, .42], [.84, .6], [.72, .69], [.61, .75], [.42, .79], [.24, .785], [.06, .745], [-.04, .74], [-.14, .70], [-.34, .585], [-.5, .49], [-.71, .385], [-.92, .26], [-1.02, .17]];   // półszerokość twarzy na wysokości y
const wid = y => { for (let i = 1; i < AW.length; i++) if (y >= AW[i][0]) { const a = AW[i - 1], b = AW[i]; return b[1] + (a[1] - b[1]) * (y - b[0]) / (a[0] - b[0]); } return AW[AW.length - 1][1]; };
// kawałki na siatce twarzy: . = cała reszta, A = czoło, B = skroń, G = lewa szczęka
const MAP = ['..........AAAABBBB', '..........AAAABBBB', '..........AABBBBBB', '..........AABBBBBB', '..........AAAABBBB', '..............BBBB', '..............BBBB', '..............BBBB', '..............BBBB', '..............BBBB', '..............BBBB', '................BB',
  '..................', '..................', '..................', 'GG................', 'GG................', 'GGGGG.............', 'GGGGG.............', 'GGG...............', 'GGG...............', 'GGGGG.............'];
function facePos(u, y) {
  const x = u * wid(y); let z = .70 * Math.sqrt(Math.max(0, 1 - u * u * .93)) * (.40 + .60 * Math.sqrt(Math.max(0, 1 - (y * .9) ** 2)));
  z += .05 * G2(x, y, 0, .72, .34, .24) + .085 * P2(x, y, .24, .47, .17, .075) + .03 * G2(x, y, 0, .46, .1, .1);      // czoło, łuk brwiowy
  z += .045 * P2(x, y, .29, .045, .15, .045) - .17 * P2(x, y, .29, .24, .13, .12);                                    // worek pod okiem, oczodół
  z += .17 * G2(x, y, 0, -.13, .085, .11) + .10 * G2(x, y, 0, .1, .055, .2) + .05 * P2(x, y, .1, -.17, .05, .05);     // nos
  z += .085 * P2(x, y, .5, -.01, .13, .09) - .09 * P2(x, y, .4, -.38, .13, .2);                                       // kość policzkowa, zapadnięty policzek
  z += .10 * G2(x, y, 0, -.56, .2, .16) - .10 * G2(x, y, 0, -.565, .075, .075);                                       // mięsień wokół „o”
  z += .08 * G2(x, y, 0, -.9, .15, .1) - .035 * G2(x, y, 0, -.74, .18, .04);                                          // broda, bruzda
  let Y = y + .045 * P2(x, y, .17, .47, .12, .08) - .03 * P2(x, y, .45, .45, .14, .08);                               // brwi uniesione do środka
  Y -= .16 * ez(-.35, -1.02, y) + .07 * G2(x, y, 0, -.64, .12, .05);                                                  // opadnięta szczęka
  return [x, Y, z, ...UV(x, y)];
}
function build() {
  const N = AX.length, M = AY.length, V = AY.map(y => AX.map(u => facePos(u, y))), TH = .12;
  const lab = (r, c) => r < 0 || c < 0 || r >= M - 1 || c >= N - 1 ? '' : MAP[r][c];
  const bk = v => { const l = Math.hypot(v[0] * .9, v[1] * .5, v[2] + .35); return [v[0] - v[0] * .9 / l * TH, v[1] - v[1] * .5 / l * TH, v[2] - (v[2] + .35) / l * TH, v[3], v[4]]; };   // grubość skorupy
  const hole = (p, q) => { const x = (p[0] + q[0]) / 2, y = (p[1] + q[1]) / 2; return Math.hypot((Math.abs(x) - .29) / .14, (y - .24) / .2) < 1 || Math.hypot(x / .09, (y + .6) / .15) < 1; };   // w otworach oczu i ust bez przełomu
  return ['.', 'A', 'B', 'G'].map(k => { const skin = [], wall = [];
    for (let r = 0; r < M - 1; r++) for (let c = 0; c < N - 1; c++) { if (MAP[r][c] !== k) continue; const a = V[r][c], b = V[r + 1][c], d = V[r + 1][c + 1], e = V[r][c + 1];
      quad(skin, a, b, d, e, c < (N - 1) / 2); const w = (p, q) => hole(p, q) || quad(wall, p, bk(p), bk(q), q);
      const cut = n => n !== k && (n || k !== '.');                               // przełom na styku kawałków; zewnętrzny brzeg całej twarzy zostaje cienki
      if (cut(lab(r - 1, c))) w(e, a); if (cut(lab(r + 1, c))) w(b, d); if (cut(lab(r, c - 1))) w(a, b); if (cut(lab(r, c + 1))) w(d, e); }
    const o = [0, 0, 0]; skin.flat().forEach(v => o.forEach((_, i) => { o[i] += v[i] / skin.length / 3; })); return { k, c: o, skin, wall }; });   // c: środek kawałka, wokół niego się obraca
}
// luźne ustawienie kawałków, gdy maska lewituje, i rozrzucone na wodzie: [dx, dy, dz, rz, ry, rx] względem miejsca w całej masce
export const HOV = { A: [.05, .15, .07, -.16, .10, .10], B: [.11, .02, 0, -.07, .12, 0], G: [-.07, -.09, .02, .10, -.06, 0] };
export const WAT = { A: [.12, .62, -.12, -.75, .1, .1], B: [.52, .10, -.10, -.42, .1, 0], G: [-.55, -.02, .30, .55, -.1, 0] };
let _parts = null; export const anxParts = () => _parts || (_parts = build());

/* Ruch: „kuli się” (patrzy na kursor, ale się od niego odsuwa, trzęsie i ściska kawałki do siebie) i emotka „panika” (kawałki krążą w kółko i po kolei wskakują na miejsce).
   c = { yaw, pitch: kierunek na kursor, sp: prędkość kursora px/s, near: 0..1, dir: kąt na ekranie }, em = czas emotki w s albo null, st = 0..1 rozchylenie przy wypowiadanej literze */
export const ANX_EM = 3.1;
export function anxMotion(parts, still) {
  const A = parts.map(p => ({ k: p.k, c: p.c, p: [0, 0, 0], r: [0, 0, 0] })), id = { A: 0, B: 1, G: 2 }, KL = [4, 2.6, 6], lag = [[0, 0], [0, 0], [0, 0]];
  let y = 0, p = 0, x = 0, yy = 0, z = 0, sq = 0;
  const o = { pos: [0, 0, 0], rot: [0, 0, 0], parts: A, calm: 0 };
  const back = v => { v = cl(v); return 1 + 2.7 * Math.pow(v - 1, 3) + 1.7 * Math.pow(v - 1, 2); };
  o.step = (dt, t, c, em = null, st = 0, amp = 1) => {
    const k = Math.floor(t * 24), j = (a, b) => still ? 0 : (hs(k, a) - .5) * b, q = ez(.15, .9, c.near), fl = cl(c.sp / 1600), tr = (.012 + .05 * q) * amp;
    y = mix(y, c.yaw * (1 - .35 * q), ap(8, dt)); p = mix(p, c.pitch * .7 - .10 * q, ap(8, dt));
    x = mix(x, -S(c.dir) * .42 * q, ap(7, dt)); yy = mix(yy, C(c.dir) * .20 * q, ap(7, dt)); z = mix(z, -1.6 * q - .8 * fl * q, ap(6, dt)); sq = mix(sq, q, ap(9, dt));
    lag.forEach((l, i) => { l[0] = mix(l[0], y, ap(KL[i], dt)); l[1] = mix(l[1], p, ap(KL[i], dt)); });
    const on = em != null, e = on ? em : 0, out = on ? ez(0, .4, e) : 0, wh = out * (1 - ez(1.8, 2.5, e)); o.wild = wh;
    o.pos = [x + j(1, tr + .03 * wh), yy + (still ? 0 : .04 * S(t * 1.3)) + .06 * wh + j(2, tr), z]; o.rot = [p * (1 - .6 * wh) + j(3, tr * .8), y * (1 - .6 * wh) + .35 * S(e * 4.2) * wh, j(4, tr * 1.6 + .03 * wh)];
    A.forEach(q => { if (q.k === '.') { q.p = q.c; return; } const i = id[q.k], h = HOV[q.k].map(n => n * (.9 * (1 - .85 * sq) + st)), dy = (lag[i][0] - y) * .25, dp = (lag[i][1] - p) * .25;
      h[0] += dy * .42 + j(10 + i, tr * .7); h[1] += -dp * .42 + j(20 + i, tr * .7); h[4] += dy * .6; h[5] += dp * .6; let m = h;
      if (on) { const tb = 1.5 + i * .33, w = out * (e < tb ? 1 : 1 - back((e - tb) / .4)), a = [1.2, .1, 3.6][i] + e * 3.6, X = C(a) * 1.02 - q.c[0], Y = S(a) * .34 + [.75, .1, -.55][i] - q.c[1], Z = S(a + .6) * .7 + .35 - q.c[2];
        m = [mix(h[0], X, w), mix(h[1], Y, w), mix(h[2], Z, w), h[3] + w * e * 3, h[4] + w * e * 2, h[5]]; }
      q.p = [q.c[0] + m[0], q.c[1] + m[1], q.c[2] + m[2]]; q.r = [m[5], m[4], m[3]]; });
    return o; };
  return o;
}
