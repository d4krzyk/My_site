// Geometria masek Nugis i Stoir (liczby, bez three.js). Trójkąt = 3 × [x, y, z, u, v]. Maska Anxtan: public/krzyk/anxtan/maska.js (wspólna z komorą).
import { cl, G2, P2, UV, quad } from '../../public/krzyk/anxtan/maska.js';
const PI = Math.PI;

/* ---------- Nugis: miękki jester; głowa, dwa rogi czapki i perły na ich końcach ---------- */
function nugHead() {
  const X = [-1, -.93, -.8, -.65, -.5, -.36, -.24, -.12, 0, .12, .24, .36, .5, .65, .8, .93, 1], Y = [1.02, .96, .85, .7, .55, .4, .28, .15, .02, -.1, -.22, -.35, -.48, -.6, -.72, -.84, -.94, -1.0];
  const W = y => .82 * Math.pow(Math.max(.02, 1 - Math.pow(Math.abs(y + .02) / 1.06, 2.5)), .5) + .035 * G2(0, y, 0, -.2, 1, .25);
  const V = Y.map(y => X.map(u => { const x = u * W(y), e = Math.sqrt(Math.max(0, 1 - u * u * .97)); let z = .70 * e * (.55 + .45 * Math.sqrt(Math.max(0, 1 - (y * .93) ** 2)));
    z += .10 * P2(x, y, .45, -.18, .2, .17) + .15 * G2(x, y, 0, -.12, .11, .11) + .04 * G2(x, y, 0, .1, .08, .2) - .05 * G2(x, y, .29, .24, .13, .13) + .045 * G2(x, y, -.29, .2, .17, .08);   // policzki, nos, oko-gwiazda, mrugnięcie
    z += .05 * G2(x, y, 0, -.72, .2, .07) + .08 * G2(x, y, 0, -.86, .16, .1) - .05 * G2(x, y, 0, -.56, .32, .1);                          // warga, broda, uśmiech
    return [x, y + .03 * P2(x, y, .42, -.4, .15, .12), z, ...UV(x, y)]; }));
  const t = []; for (let r = 0; r < Y.length - 1; r++) for (let c = 0; c < X.length - 1; c++) quad(t, V[r][c], V[r + 1][c], V[r + 1][c + 1], V[r][c + 1], c < 8);
  const rim = [...V.map(r => r[0]), ...V[V.length - 1].slice(1), ...V.map(r => r[X.length - 1]).reverse().slice(1), ...V[0].slice(1, -1).reverse()], k = v => [v[0] * .9, v[1] * .93, v[2] - .18, v[3], v[4]];
  rim.forEach((a, i) => { const b = rim[(i + 1) % rim.length]; quad(t, a, k(a), k(b), b); });
  return t;
}
function tube(pts, R, M) {
  const o = [], n = pts.length, rs = pts.map((p, i) => { const a = pts[Math.max(0, i - 1)], b = pts[Math.min(n - 1, i + 1)]; let t = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], l = Math.hypot(...t); t = t.map(v => v / l);
    let s = Math.abs(t[2]) > .9 ? [1, 0, 0] : [t[1], -t[0], 0]; l = Math.hypot(...s); s = s.map(v => v / l); const q = [t[1] * s[2] - t[2] * s[1], t[2] * s[0] - t[0] * s[2], t[0] * s[1] - t[1] * s[0]], r = R(i / (n - 1));
    return [...Array(M)].map((_, j) => { const w = j / M * PI * 2, c = Math.cos(w) * r, d = Math.sin(w) * r; return [p[0] + s[0] * c + q[0] * d, p[1] + s[1] * c + q[1] * d, p[2] + s[2] * c + q[2] * d, j / M, i / 3]; }); });
  for (let i = 0; i < n - 1; i++) for (let j = 0; j < M; j++) quad(o, rs[i][j], rs[i][(j + 1) % M], rs[i + 1][(j + 1) % M], rs[i + 1][j]);
  [0, n - 1].forEach(i => { for (let j = 1; j < M - 1; j++) o.push([rs[i][0], rs[i][j], rs[i][j + 1]]); });
  return o;
}
function horn(sg, K) {   // róg czapki: krzywa Catmulla-Roma przez punkty K, promień maleje ku końcowi
  const n = 11, M = 9, pt = t => { const k = Math.min(K.length - 2, Math.floor(t * (K.length - 1))), f = t * (K.length - 1) - k, p = i => K[cl(i, 0, K.length - 1)];
    return [0, 1, 2].map(j => { const a = p(k - 1)[j], b = p(k)[j], c = p(k + 1)[j], d = p(k + 2)[j]; return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f * f * f); }); };
  const pts = [...Array(n)].map((_, i) => pt(i / (n - 1))).map(p => [p[0] * sg, p[1], p[2]]), t = tube(pts, u => .33 * (1 - u) ** .75 + .055, M);
  t.forEach(q => q.forEach(v => { const u = v[4] * 3 / (n - 1); v[3] = .5 + sg * (.16 + .2 * u) + .05 * Math.sin(v[3] * 6.28); v[4] = .97 - .22 * u; }));   // v tekstury = położenie wzdłuż rogu (czyta je wyginanie)
  const e = pts[n - 1]; return { t, tip: [e[0], e[1] - .10, e[2]] };
}
let _n = null, _s = null;
export function nugGeo() {
  if (_n) return _n; const K = [[.20, .55, .10], [.42, .98, .14], [.78, 1.28, .16], [1.12, 1.16, .18], [1.27, .80, .2], [1.20, .52, .22]];
  const a = horn(1, K), b = horn(-1, K.map(([x, y, z], i) => [x * (i > 2 ? .97 : 1), y - (i > 2 ? .05 : 0), z]));
  return _n = { head: nugHead(), h1: a.t, h2: b.t, b1: { p: a.tip, s: .14, c: 0xd3f1fc }, b2: { p: b.tip, s: .14, c: 0xf8d2e8 } };
}

/* ---------- Stoir: kamienne płaszczyzny jak brutalistyczna katedra; połowa twarzy i jej lustrzane odbicie, ostra trójkątna broda, za twarzą szersza płyta (uskok portalu) ---------- */
export function stoGeo() {
  if (_s) return _s;
  const sk = [], face = [], plate = [], M = v => [-v[0], v[1], v[2]], uv = v => [...v, ...UV(v[0], v[1] > -.75 ? v[1] : -.75 + (v[1] + .75) * .5)];
  const put = (o, ...p) => (p.length === 3 ? [p] : [[p[0], p[1], p[2]], [p[0], p[2], p[3]]]).forEach(t => { o.push(t.map(uv)); o.push(t.map(M).reverse().map(uv)); }), f = (...p) => put(sk, ...p);
  const T0 = [0, 1, .44], T1 = [.40, 1, .42], T2 = [.66, .98, .16], B0 = [0, .44, .68], B1 = [.40, .52, .62], B2 = [.72, .52, .18]; f(T0, B0, B1, T1); f(T1, B1, B2, T2);          // czoło: płyta i ścięty bok
  const C0 = [0, .385, .76], C1 = [.42, .46, .70], C2 = [.75, .44, .20]; f(B0, C0, C1, B1); f(B1, C1, C2, B2);                                                                  // gzyms brwi
  const E0 = [.085, .375, .52], E1 = [.45, .39, .45], E2 = [.70, .38, .14]; f(C0, [0, .36, .62], E0); f(C0, E0, E1, C1); f(C1, E1, E2, C2);                                   // spód gzymsu
  const N0 = [0, .36, .62], N1 = [0, -.13, .93], N2 = [0, -.235, .62], W0 = [.165, -.175, .60], E3 = [.11, .06, .52]; f(N0, N1, E3, E0); f(N1, W0, E3); f(N1, N2, W0);     // nos: graniastosłup
  const L1 = [.47, .075, .47], L2 = [.70, .10, .15]; f(E0, E3, L1, E1); f(E1, L1, L2, E2);                                                                                      // płaszczyzna oka
  const K1 = [.50, 0, .56], K2 = [.74, .02, .17], K0 = [.19, -.07, .58]; f(E3, K0, K1, L1); f(L1, K1, K2, L2); f(E3, W0, K0);                                                // półka kości policzkowej
  const J1 = [.32, -.50, .50], J2 = [.72, -.40, .12]; f(K0, W0, [.17, -.46, .60], J1); f(K0, J1, K1); f(K1, J1, J2, K2);                                                      // policzek
  const U0 = [0, -.44, .69], U1 = [.17, -.46, .60], m0 = [0, -.55, .66], m1 = [.25, -.55, .555], l0 = [0, -.585, .655], l1 = [.25, -.585, .55], D0 = [0, -.70, .62], D1 = [.17, -.70, .56];
  f(N2, U0, U1, W0); f(U0, m0, m1, U1); f(U1, m1, J1); f(m0, l0, l1, m1); f(m1, l1, J1); f(l0, D0, D1, l1); f(l1, D1, J1);                                                   // usta
  const Q0 = [0, -.78, .71], Q1 = [.20, -.77, .60], X = [0, -1.32, .52], Z = [.47, -.77, .30]; f(D0, Q0, Q1, D1); f(Q0, X, Q1); f(D1, Q1, J1); f(J1, Q1, Z); f(J1, Z, J2); f(Q1, X, Z);   // broda: ostry trójkąt z kantem
  const zb = -.26, rim = [T0, T1, T2, B2, C2, E2, L2, K2, J2, Z, X], back = v => [v[0], v[1], zb];
  const ex = v => v === X ? [0, v[1] - .13] : v === Z ? [v[0] + .09, v[1] - .07] : v === T0 ? [0, v[1] + .10] : v === T1 ? [v[0] + .03, v[1] + .10] : v === T2 ? [.80, v[1] + .08] : [.80, v[1] - (v === J2 ? .02 : 0)];
  for (let i = 0; i < rim.length - 1; i++) { const a = rim[i], b = rim[i + 1], A = ex(a), B = ex(b); put(face, a, b, back(b), back(a));                                             // bok twarzy
    put(plate, [a[0], a[1], 0], [b[0], b[1], 0], [...B, 0], [...A, 0]); put(plate, [...A, 0], [...B, 0], [...B, zb], [...A, zb]); }                                                    // płyta za twarzą
  const low = t => (t[0][1] + t[1][1] + t[2][1]) / 3 < -.55, up = t => !low(t);
  return _s = { top: { skin: sk.filter(up), wall: face.filter(up) }, jaw: { skin: sk.filter(low), wall: face.filter(low) }, plate };
}
