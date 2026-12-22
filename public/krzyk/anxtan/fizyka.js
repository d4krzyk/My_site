// Fizyka przedmiotów w dłoni: tabletki w fiolce i napój w butelce. Bez three.js, same liczby.

const rot = (q, a) => { const [x, y, z, w] = q, tx = 2 * (y * a[2] - z * a[1]), ty = 2 * (z * a[0] - x * a[2]), tz = 2 * (x * a[1] - y * a[0]); return [a[0] + w * tx + y * tz - z * ty, a[1] + w * ty + z * tx - x * tz, a[2] + w * tz + x * ty - y * tx]; };
const mul = (a, b) => [a[3] * b[0] + a[0] * b[3] + a[1] * b[2] - a[2] * b[1], a[3] * b[1] - a[0] * b[2] + a[1] * b[3] + a[2] * b[0], a[3] * b[2] + a[0] * b[1] - a[1] * b[0] + a[2] * b[3], a[3] * b[3] - a[0] * b[0] - a[1] * b[1] - a[2] * b[2]];
const nor = q => { const l = Math.hypot(q[0], q[1], q[2], q[3]) || 1; q[0] /= l; q[1] /= l; q[2] /= l; q[3] /= l; return q; };
const inv = q => [-q[0], -q[1], -q[2], q[3]], dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];

/* ---------- tabletki ----------
   Każda tabletka to sztywna bryła złożona z kulek: krążek z dziewięciu (osiem przy brzegu, jedna w środku), kapsułka z czterech w rzędzie. Zderzenia rozwiązuje przesuwanie położeń
   (position based dynamics) w małych krokach: korekta przesuwa i obraca bryłę, tarcie zatrzymuje ją w miejscu, a prędkość wynika z przebytej drogi.
   Liczone w układzie fiolki: gdy fiolka się obraca, tabletki najpierw zostają w miejscu (bezwładność), a dopiero ścianki je popychają. */
export const KRAZEK = { ks: [[0, 0, 0], ...Array.from({ length: 8 }, (_, i) => [Math.cos(i * Math.PI / 4) * .31, 0, Math.sin(i * Math.PI / 4) * .31])], r: .11, R: .42, iI: 13 };
export const KAPSULKA = { ks: [-.27, -.09, .09, .27].map(y => [0, y, 0]), r: .2, R: .47, iI: 16 };

// plan: { sciany: [[nx, ny, nz, d], ...] } (wnętrze: n·p <= d), bryly: lista KRAZEK/KAPSULKA, los: funkcja 0..1
export function fiolka(sciany, bryly, los, y0) {
  return { sciany, Q: null, B: bryly.map((k, i) => ({ k, p: [(los() - .5) * 1.4, y0 + .5 + i * .3, (los() - .5) * 1.4], q: nor([los() - .5, los() - .5, los() - .5, los() - .5]), v: [0, 0, 0], w: [0, 0, 0] })) };
}
const popchnij = (b, r, n, l) => {   // impuls położenia l wzdłuż n w punkcie r
  b.p[0] += n[0] * l; b.p[1] += n[1] * l; b.p[2] += n[2] * l; const c = cross(r, n), s = l * b.k.iI * .5, q = b.q, d = mul([c[0] * s, c[1] * s, c[2] * s, 0], q); q[0] += d[0]; q[1] += d[1]; q[2] += d[2]; q[3] += d[3]; nor(q); };
const masa = (b, r, n) => { const c = cross(r, n); return 1 + b.k.iI * dot(c, c); };
const MU = .45, G = 260;
const kulki = b => { const K = b.K || (b.K = new Float64Array(b.k.ks.length * 3)); const [x, y, z, w] = b.q, C = b.k.ks;
  // macierz obrotu raz na bryłę, bez tworzenia tablic: to najczęściej wołane miejsce
  const a = 1 - 2 * (y * y + z * z), d = 2 * (x * y - z * w), e = 2 * (x * z + y * w), f = 2 * (x * y + z * w), g = 1 - 2 * (x * x + z * z), h = 2 * (y * z - x * w), i = 2 * (x * z - y * w), j = 2 * (y * z + x * w), k = 1 - 2 * (x * x + y * y), p = b.p;
  for (let n = 0, o = 0; n < C.length; n++, o += 3) { const c = C[n], u = c[0], v = c[1], t = c[2]; K[o] = p[0] + a * u + d * v + e * t; K[o + 1] = p[1] + f * u + g * v + h * t; K[o + 2] = p[2] + i * u + j * v + k * t; } };

// ułożenie na starcie zapisane w pliku (fiolka stojąca), żeby nie liczyć go przy każdym wejściu; bryły po siedem liczb: położenie i obrót
export const uloz = (F, U) => { if (U.length !== F.B.length * 7) return false; F.B.forEach((b, i) => { b.p = U.slice(i * 7, i * 7 + 3); b.q = nor(U.slice(i * 7 + 3, i * 7 + 7)); }); return true; };

// g: kierunek grawitacji w układzie fiolki, Q: obrót fiolki w świecie (albo null), dt: krok w sekundach
export function krokFiolki(F, g, Q, dt) {
  // słabe urządzenie: gdy krok trwa za długo, liczy się w mniejszej liczbie części (4 zamiast 7), a gdy jest zapas, wraca
  const T0 = performance.now(), N = F.wolno ? 4 : 7, h = dt / N, B = F.B; if (!(h > 0)) return; let rs = null;
  if (Q) { if (F.Q) { const d = mul(inv(Q), F.Q); if (d[3] < 0) for (let i = 0; i < 4; i++) d[i] = -d[i]; const a = 2 * Math.acos(Math.min(1, d[3])), s = Math.hypot(d[0], d[1], d[2]); if (a > 1e-5 && a < 1.2) { const k = Math.sin(a / N / 2) / s; rs = [d[0] * k, d[1] * k, d[2] * k, Math.cos(a / N / 2)]; } } F.Q = [...Q]; }
  for (let it = 0; it < N; it++) {
    for (const b of B) {
      b.p0 = [...b.p]; b.q0 = [...b.q];                                                  // miejsce względem fiolki przed jej obrotem (tarcie o ścianki)
      if (rs) { b.p = rot(rs, b.p); b.q = nor(mul(rs, b.q)); b.v = rot(rs, b.v); b.w = rot(rs, b.w); }
      b.p1 = [...b.p]; b.q1 = [...b.q]; const tl = 1 - .6 * h;
      for (let i = 0; i < 3; i++) { b.v[i] = (b.v[i] + g[i] * G * h) * tl; b.w[i] *= 1 - 2.5 * h; b.p[i] += b.v[i] * h; }
      const d = mul([b.w[0] * h / 2, b.w[1] * h / 2, b.w[2] * h / 2, 0], b.q); for (let i = 0; i < 4; i++) b.q[i] += d[i]; nor(b.q);
    }
    for (let k = 0; k < 3; k++) {
      for (const b of B) { if (!k) b.g = 0; kulki(b); }
      for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) {
        const a = B[i], b = B[j], D = a.k.R + b.k.R; if ((a.p[0] - b.p[0]) ** 2 + (a.p[1] - b.p[1]) ** 2 + (a.p[2] - b.p[2]) ** 2 > D * D) continue; const rr = a.k.r + b.k.r;
        { const d = [b.p[0] - a.p[0], b.p[1] - a.p[1], b.p[2] - a.p[2]];   // bryły wbite w siebie (środki za blisko): kulki klinowałyby się z obu stron, więc rozsuwają się wprost wzdłuż osi pierwszej
          if (dot(d, d) < (rr * .95) ** 2) { const n = rot(a.q, a.k === KRAZEK ? [0, 1, 0] : [1, 0, 0]), z = dot(d, n) < 0 ? -.03 : .03; for (let c = 0; c < 3; c++) { a.p[c] -= n[c] * z; b.p[c] += n[c] * z; } a.g = b.g = 1; kulki(a); kulki(b); continue; } }
        const zas = (b.k.R + a.k.r) ** 2;
        for (let si = 0; si < a.k.ks.length; si++) { if ((a.K[si * 3] - b.p[0]) ** 2 + (a.K[si * 3 + 1] - b.p[1]) ** 2 + (a.K[si * 3 + 2] - b.p[2]) ** 2 > zas) continue; for (let ui = 0; ui < b.k.ks.length; ui++) {
          const o = si * 3, w = ui * 3, X = b.K[w] - a.K[o], Y = b.K[w + 1] - a.K[o + 1], Z = b.K[w + 2] - a.K[o + 2], l2 = X * X + Y * Y + Z * Z; if (l2 >= rr * rr || l2 < 1e-10) continue;
          const l = Math.sqrt(l2), n = [X / l, Y / l, Z / l], s = a.k.ks[si], u = b.k.ks[ui], ra = rot(a.q, s), rb = rot(b.q, u); a.g = Math.max(a.g, rr - l); b.g = Math.max(b.g, rr - l); const m = masa(a, ra, n) + masa(b, rb, n), L = Math.min(rr - l, .1) / m; popchnij(a, ra, n, -L); popchnij(b, rb, n, L);
          const pa = rot(a.q1, s), pb = rot(b.q1, u), na = rot(a.q, s), nb = rot(b.q, u), t = [0, 1, 2].map(c => (b.p[c] + nb[c] - b.p1[c] - pb[c]) - (a.p[c] + na[c] - a.p1[c] - pa[c])), z = dot(t, n); for (let c = 0; c < 3; c++) t[c] -= z * n[c];
          const T = Math.hypot(...t); if (T > 1e-7) { const e = t.map(v => v / T), mt = masa(a, na, e) + masa(b, nb, e), f = Math.min(T / mt, MU * L); popchnij(a, na, e, f); popchnij(b, nb, e, -f); }
          kulki(a); kulki(b);
        } } }
      for (const b of B) for (const W of F.sciany) { if (b.p[0] * W[0] + b.p[1] * W[1] + b.p[2] * W[2] + b.k.R <= W[3]) continue; for (let si = 0; si < b.k.ks.length; si++) {   // daleko od ścianki: nic do sprawdzania
        const j = si * 3, o = b.K[j] * W[0] + b.K[j + 1] * W[1] + b.K[j + 2] * W[2] + b.k.r - W[3]; if (o <= 0) continue;
        const s = b.k.ks[si], r = rot(b.q, s), L = o / masa(b, r, W); popchnij(b, r, W, -L);
        const p = rot(b.q0, s), c = rot(b.q, s), t = [0, 1, 2].map(i => b.p[i] + c[i] - b.p0[i] - p[i]), z = t[0] * W[0] + t[1] * W[1] + t[2] * W[2]; for (let i = 0; i < 3; i++) t[i] -= z * W[i];
        const T = Math.hypot(...t); if (T > 1e-7) { const e = t.map(v => v / T); popchnij(b, c, e, -Math.min(T / masa(b, c, e), MU * L)); }
        kulki(b);
      } }
    }
    for (const b of B) { const d = mul(b.q, inv(b.q1)), z = d[3] < 0 ? -2 / h : 2 / h; for (let i = 0; i < 3; i++) { b.v[i] = (b.p[i] - b.p1[i]) / h; b.w[i] = d[i] * z; }
      const V = Math.hypot(...b.v), O = Math.hypot(...b.w); if (V > 36) for (let i = 0; i < 3; i++) b.v[i] *= 36 / V; if (O > 50) for (let i = 0; i < 3; i++) b.w[i] *= 50 / O;
      // spoczynek: powolna tabletka zostaje dokładnie tam, gdzie leży (bez drgania)
      if (V < 1.6 && O < 3 && b.g < .025) { b.p = [...b.p1]; b.q = [...b.q1]; for (let i = 0; i < 3; i++) { b.v[i] *= .5; b.w[i] *= .5; } } }
  }
  if (Q) { F.ms = (F.ms ?? 4) * .9 + (performance.now() - T0) * .1; if (F.ms > 8) F.wolno = true; else if (F.ms < 3) F.wolno = false; }
}
// największe wejście w ściankę i w sąsiada (test)
export function przenikanie(F) { let s = 0, t = 0; const K = F.B.map(b => b.k.ks.map(c => { const r = rot(b.q, c); return [r[0] + b.p[0], r[1] + b.p[1], r[2] + b.p[2]]; }));
  F.B.forEach((b, i) => { K[i].forEach(c => { for (const W of F.sciany) s = Math.max(s, dot(c, W) + b.k.r - W[3]); for (let j = i + 1; j < F.B.length; j++) for (const d of K[j]) t = Math.max(t, b.k.r + F.B[j].k.r - Math.hypot(c[0] - d[0], c[1] - d[1], c[2] - d[2])); }); }); return { sciana: s, sasiad: t, ruch: Math.max(...F.B.map(b => Math.hypot(...b.v))) }; }

/* ---------- napój ----------
   Powierzchnia to płaszczyzna, której normalna kołysze się jak wahadło wokół pionu: obracana butelka najpierw zabiera napój ze sobą, a potem on wraca z rozpędu i się uspokaja.
   Poziom wynika z objętości: próbki wnętrza butelki poniżej płaszczyzny to zawsze ta sama część wszystkich. */
export const napoj = (probki, ile) => ({ P: probki, ile, n: [0, 1, 0], v: [0, 0, 0], E: 0, Q: null, d: 0, s: new Float32Array(probki.length), h: new Uint16Array(48) });
export function krokNapoju(L, Q, M, dt) {   // Q: obrót butelki w świecie, M: jej macierz świata (kolumnami, jak w three.js)
  if (L.Q && dt > 0) { const d = mul(Q, inv(L.Q)); const z = d[3] < 0 ? -2 : 2, om = [d[0] * z / dt, d[1] * z / dt, d[2] * z / dt], W = Math.hypot(...om); if (W > 14) for (let i = 0; i < 3; i++) om[i] *= 14 / W;
    const c = cross(om, L.n), m = Math.max(1, Math.ceil(dt / .01)), h = dt / m;
    for (let k = 0; k < m; k++) for (let i = 0; i < 3; i++) { L.v[i] += (-95 * (L.n[i] - (i === 1 ? 1 : 0)) - 2.4 * L.v[i] + 7 * c[i]) * h; L.n[i] += L.v[i] * h; }
    const a = Math.hypot(L.n[0], L.n[2]); if (a > .75) { L.n[0] *= .75 / a; L.n[2] *= .75 / a; L.v[0] *= .6; L.v[2] *= .6; } L.n[1] = Math.sqrt(1 - Math.min(.5625, L.n[0] ** 2 + L.n[2] ** 2)); L.v[1] = 0;
    L.E += (Math.min(1, Math.hypot(L.v[0], L.v[2]) * .35) - L.E) * (1 - Math.exp(-dt * 5)); }
  L.Q = [...Q];
  const n = L.n, a = M[0] * n[0] + M[1] * n[1] + M[2] * n[2], b = M[4] * n[0] + M[5] * n[1] + M[6] * n[2], c = M[8] * n[0] + M[9] * n[1] + M[10] * n[2], e = M[12] * n[0] + M[13] * n[1] + M[14] * n[2];
  // poziom bez sortowania: próbki wpadają do 48 przegródek wysokości, a w tej, w której mija wymagana część, wynik jest dociągnięty liniowo
  const s = L.s, P = L.P, N = s.length, H = L.h.fill(0); let lo = 1e9, hi = -1e9; for (let i = 0; i < N; i++) { const p = P[i], v = s[i] = p[0] * a + p[1] * b + p[2] * c; if (v < lo) lo = v; if (v > hi) hi = v; }
  const k = 47.999 / (hi - lo || 1); for (let i = 0; i < N; i++) H[(s[i] - lo) * k | 0]++;
  let q = L.ile * N, i = 0; while (i < 47 && q > H[i]) q -= H[i++]; L.d = lo + (i + (H[i] ? q / H[i] : 0)) / k + e; return L;
}
// punkty wewnątrz siatki (parzystość przecięć promienia w dół), P: współrzędne trójkątów po dziewięć liczb
export function wnetrze(P, ile, los) {
  const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < P.length; i++) { lo[i % 3] = Math.min(lo[i % 3], P[i]); hi[i % 3] = Math.max(hi[i % 3], P[i]); }
  const o = []; for (let k = 0; k < ile * 12 && o.length < ile; k++) { const x = lo[0] + los() * (hi[0] - lo[0]), y = lo[1] + los() * (hi[1] - lo[1]), z = lo[2] + los() * (hi[2] - lo[2]); let c = 0;
    for (let i = 0; i < P.length; i += 9) { const ax = P[i] - x, az = P[i + 2] - z, bx = P[i + 3] - x, bz = P[i + 5] - z, cx = P[i + 6] - x, cz = P[i + 8] - z, u = bx * cz - cx * bz, v = cx * az - ax * cz, w = ax * bz - bx * az;
      if ((u < 0 || v < 0 || w < 0) && (u > 0 || v > 0 || w > 0)) continue; const s = u + v + w; if (Math.abs(s) < 1e-9) continue; if ((u * P[i + 1] + v * P[i + 4] + w * P[i + 7]) / s < y) c++; }
    if (c & 1) o.push([x, y, z]); } return o; }
/* Bryła napoju z przekrojów szkła: na każdej wysokości najdalsze przecięcie poziomego promienia od osi (szkło razem z etykietami, które zatykają jego okna), odsunięte do środka o grubość
   ścianki. Zawsze zamknięta, bo cały wygląd napoju na tym stoi: tylna ściana widoczna pod powierzchnią to jego lustro, więc dziura w bryle wygląda jak pusta butelka.
   P: trójkąty szkła (po dziewięć liczb), gr: grubość, gora: wysokość korka. Zwraca wierzchołki i indeksy trójkątów. */
export function wnetrzeSzkla(P, gr, gora) {
  const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < P.length; i++) { lo[i % 3] = Math.min(lo[i % 3], P[i]); hi[i % 3] = Math.max(hi[i % 3], P[i]); }
  const cx = (lo[0] + hi[0]) / 2, cz = (lo[2] + hi[2]) / 2, D = hi[0] - lo[0] + hi[2] - lo[2];
  // przekrój na wysokości y: odcinki, a potem promień w kierunku a
  const ciecie = y => { const o = []; for (let i = 0; i < P.length; i += 9) { const q = []; for (let k = 0; k < 3; k++) { const a = i + k * 3, b = i + (k + 1) % 3 * 3, h = P[a + 1] - y, g = P[b + 1] - y; if ((h < 0) !== (g < 0)) { const t = h / (h - g); q.push(P[a] + (P[b] - P[a]) * t - cx, P[a + 2] + (P[b + 2] - P[a + 2]) * t - cz); } } if (q.length === 4) o.push(q); } return o; };
  const promien = (C, a) => { const c = Math.cos(a), s = Math.sin(a); let r = 0; for (const [x, z, X, Z] of C) { const u = c * z - s * x, w = c * Z - s * X; if ((u < 0) === (w < 0)) continue; const t = u / (u - w), d = c * (x + (X - x) * t) + s * (z + (Z - z) * t); if (d > r) r = d; } return r; };
  // kierunki: narożniki przekroju brzuśca i co 22,5° między nimi (szyjka jest okrągła)
  const e = 1e-3, brz = ciecie(lo[1] + (hi[1] - lo[1]) * .3), R = Array.from({ length: 360 }, (_, i) => { const a = (i + .5) * Math.PI / 180, r = promien(brz, a); return [Math.cos(a) * r, Math.sin(a) * r]; }), K = [];
  for (let i = 0; i < 360; i++) { const [a, b, c] = [R[(i + 357) % 360], R[i], R[(i + 3) % 360]], u = Math.atan2((b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0]), (b[0] - a[0]) * (c[0] - b[0]) + (b[1] - a[1]) * (c[1] - b[1])); if (Math.abs(u) > .3 && (!K.length || (i + .5) * Math.PI / 180 - K[K.length - 1] > .1)) K.push((i + .5) * Math.PI / 180 + .02); }
  const kat = [...K]; for (let i = 0; i < 16; i++) { const a = i * Math.PI / 8; if (K.every(b => Math.abs(Math.atan2(Math.sin(a - b), Math.cos(a - b))) > .14)) kat.push(a); } kat.sort((a, b) => a - b); const N = kat.length;
  // poziomy: wysokości wierzchołków szkła (łuki dna i ramion), bez ciasnych powtórzeń, przesunięte do środka
  const dno = lo[1] + gr, Y = [dno], W = [...new Set(Array.from({ length: P.length / 3 }, (_, i) => +P[i * 3 + 1].toFixed(2)))].sort((a, b) => a - b), dodaj = v => { if (v - Y[Y.length - 1] > gr * .6 && gora - v > gr * .6) Y.push(v); };
  W.forEach((y, i) => { if (y < (lo[1] + hi[1]) / 2) dodaj(y + gr); else { dodaj(y - gr); if (W[i + 1] - y > gr * 6) dodaj(y); } });   // drugi poziom u nasady szyjki, inaczej ramiona wystawałyby z niej klinem
  Y.push(gora);
  const V = [], I = []; Y.forEach(y => { const C = [Math.max(lo[1] + e, y - gr), y, Math.min(hi[1] - e, y + gr)].map(ciecie), pas = kat.map(a => { const r = Math.min(...C.map(c => promien(c, a) || D)); return [r * Math.cos(a), r * Math.sin(a)]; });
    const hx = Math.max(...pas.map(p => Math.abs(p[0]))), hz = Math.max(...pas.map(p => Math.abs(p[1]))); pas.forEach(([x, z]) => V.push(cx + x * (1 - gr / hx), y, cz + z * (1 - gr / hz))); });
  for (let j = 0; j + 1 < Y.length; j++) for (let i = 0; i < N; i++) { const a = j * N + i, b = j * N + (i + 1) % N; I.push(a, a + N, b, b, a + N, b + N); }
  const d = V.length / 3; V.push(cx, dno, cz, cx, gora, cz); const T = (Y.length - 1) * N; for (let i = 0; i < N; i++) { I.push(d, i, (i + 1) % N); I.push(d + 1, T + (i + 1) % N, T + i); }
  return { V, I };
}
