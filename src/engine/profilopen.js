// Przejścia do profili autora (linki w Release info i `open github` w terminalu). Zawalenie strony, dźwięk, Esc i nawigację robi openProject w projopen.js, tu są same sceny.
// Ta sama niska rozdzielczość co przy projektach: 320x180 albo pionowo 180 x wysokość z proporcji ekranu, dither Bayera, bitmapowa czcionka.
//   GH GitHub: pnącza jak na rycinach strony są historią repozytorium: odrastają gałęzie z commitami i zielonymi złączeniami, kamera się oddala i widać, że to pnącze oplata dookoła znak GitHuba
// Nowa scena: funkcja (przybory z `przybory`) → t => {…} rysująca klatkę oraz wpis w PROFIL (kolor pasma zawalenia, akcent: [kolor, udział bloków], czas, scena); dźwięk `p-XX` w maszglos.js.
import { FONT } from './czcionka';

const TLO = [6, 5, 9];
// wspólne przybory rysujące: bufor klatki D, kreski, koła, tekst; `vw`, `vh`: część kadru widoczna w oknie (płótno wypełnia okno z przycięciem, object-fit: cover)
function przybory(cv, W, H, pion, okno) {
  const hsh = (a, b, c = 0) => { let h = (a * 374761393 + b * 668265263 + c * 2147483647) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
  const B8 = Array.from({ length: 64 }, (_, i) => { let x = i & 7, y = i >> 3, v = 0; for (let b = 0; b < 3; b++) { v = v * 4 + [0, 2, 3, 1][((y & 1) << 1) | (x & 1)]; x >>= 1; y >>= 1; } return (v + .5) / 64; }), bay = (x, y) => B8[((y & 7) << 3) | (x & 7)];
  const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), seg = (t, a, b) => cl((t - a) / (b - a)), ease = k => k * k * (3 - 2 * k), mix = (a, b, k) => a + (b - a) * k;
  const skala = Math.max(okno[0] / W, okno[1] / H), vw = Math.min(W, okno[0] / skala), vh = Math.min(H, okno[1] / skala);
  const cx = cv.getContext('2d'), low = document.createElement('canvas'); low.width = W; low.height = H;
  const lx = low.getContext('2d'), img = lx.createImageData(W, H), D = new Uint32Array(img.data.buffer), pack = (r, g, b) => ((255 << 24) | (b << 16) | (g << 8) | r) >>> 0, tlo = pack(...TLO);
  // rampa barwy: 0 tło … 1 barwa … 1.6 biel, w 9 stopniach bez ditheru (dither na ruchomych kreskach migotał)
  const rampa = c => { const R = Array.from({ length: 9 }, (_, i) => { const k = i / 5; return pack(...c.map((v, j) => Math.round(k <= 1 ? TLO[j] + (v - TLO[j]) * k : v + (255 - v) * (k - 1) / .8))); }); return k => R[cl(Math.round(k * 5), 0, 8)]; };
  const P = { cv, W, H, pion, vw, vh, CX: W / 2, CY: H / 2, D, hsh, bay, cl, seg, ease, mix, pack, rampa, tlo, kryje: 1 };
  // P.kryje < 1: rysowanie rozpuszcza się progiem Bayera
  const ps = P.ps = (x, y, c) => { x = Math.floor(x); y = Math.floor(y); if (x >= 0 && y >= 0 && x < W && y < H && (P.kryje >= 1 || bay(x, y) < P.kryje)) D[y * W + x] = c; };
  const fill = P.fill = (x, y, w, h, c) => { x = Math.round(x); y = Math.round(y); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) ps(x + i, y + j, c); };
  P.kolo = (x, y, r, f) => { x = Math.round(x); y = Math.round(y); for (let j = -Math.ceil(r); j <= r; j++) for (let i = -Math.ceil(r); i <= r; i++) { const d = Math.hypot(i, j); if (d <= r + .3) ps(x + i, y + j, f(d / r)); } };
  P.linia = (x0, y0, x1, y1, f, w = 1) => { const n = Math.max(1, Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0)))); if (n > 900) return; for (let i = 0; i <= n; i++) { const x = Math.round(x0 + (x1 - x0) * i / n - (w - 1) / 2), y = Math.round(y0 + (y1 - y0) * i / n - (w - 1) / 2); for (let b = 0; b < w; b++) for (let a = 0; a < w; a++) ps(x + a, y + b, f(a)); } };
  const tekst = P.tekst = (s, x, y, c, k = 1) => [...s].forEach((ch, i) => { const g = FONT[ch]; if (g) for (let q = 0; q < 40; q++) if (g[q] === '1') fill(x + (i * 6 + q % 5) * k, y + (q / 5 | 0) * k, k, k, c); });
  const szer = P.szer = (s, k = 1) => s.length * 6 * k - k;
  // pisanie litera po literze od chwili a (v ms na znak) z klockiem kursora
  const pisz = P.pisz = (s, x, y, c, t, a, k = 1, v = 26) => { const n = Math.floor((t - a) / v); if (n <= 0) return; tekst(s.slice(0, n), x, y, c, k); if (n < s.length) fill(x + n * 6 * k, y, 4 * k, 7 * k, c); };
  P.srodek = (s, y, c, t, a, k) => pisz(s, Math.round(W / 2 - szer(s, k) / 2), y, c, t, a, k);
  P.pokaz = () => { lx.putImageData(img, 0, 0); cx.imageSmoothingEnabled = false; cx.drawImage(low, 0, 0, cv.width, cv.height); };
  return P;
}

// znak GitHuba (Simple Icons, CC0; znak towarowy GitHub, Inc., tu jako odnośnik do profilu)
const KOT = 'M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12';

function github(P) {
  const { W, H, pion, vw, vh, CX, CY, D, hsh, cl, seg, ease, mix, rampa, tlo, ps, fill, kolo, linia, pisz, srodek, szer } = P;
  const bialy = rampa([214, 208, 224]), krew = rampa([214, 28, 40]), ziel = rampa([57, 211, 83]), BL = P.pack(255, 255, 255), SZ = P.pack(122, 126, 144);

  // ——— pnącza: jeden wielki okrąg o promieniu RO; u biegnie po nim (czas historii), v w głąb kręgu. Z bliska widać tylko jego wycinek, więc łuk jest łagodny ———
  const RO = 400, U = RO * 2 * Math.PI, OK = U / 4, POCZ = 640, A0 = (pion ? 134 : -136) / 180 * Math.PI, sm = k => ease(cl(k)), pien = u => Math.sin(u / U * 12 * Math.PI) * 9 + Math.sin(u / U * 30 * Math.PI) * 3;
  const swiat = (u, v) => { const a = A0 + u / RO, r = RO - v; return [Math.cos(a) * r, Math.sin(a) * r]; };
  // gałęzie: od, do, odchylenie, czy krwawa; pierwsza to pień. Pierwsza ćwiartka to historia z bliska, dalsze powtarzają ją w odbiciu
  const GAL = [{ a: 0, b: U, l: 0, c: 0, v: pien, pn: 1 }], WZ = [[60, 250, -34, 0], [110, 330, 40, 1], [170, 300, -62, 1], [290, 470, -44, 0], [350, 560, 34, 1], [400, 520, 66, 0], [500, 610, -36, 1]];
  for (let q = 0; q < 4; q++) for (const [a, b, l0, c] of WZ) { const l = (q & 1 ? -l0 : l0) * (pion ? .76 : 1), a1 = a + q * OK, b1 = b + q * OK; GAL.push({ a: a1, b: b1, l, c, v: u => pien(u) + (l + Math.sin(u / 21 + l) * 3) * sm((u - a1) / 46) * sm((b1 - u) / 46) }); }
  const kol = g => (g.c ? krew : bialy);
  // commity: najpierw złączenia (koniec gałęzi na pniu), potem zwykłe, z odstępem od innych węzłów i od obcych łodyg
  const COM = GAL.slice(1).map(g => ({ g, u: g.b, m: 1 }));
  GAL.forEach((g, i) => { for (let u = g.a + (g.pn ? 24 : 58); u < g.b - (g.pn ? 0 : 44); u += 34 + hsh(i, u) * 22) {
    if (COM.some(c => Math.hypot(c.u - u, c.g.v(c.u) - g.v(u)) < 17) || GAL.some(o => o !== g && u > o.a && u < o.b && Math.abs(o.v(u) - g.v(u)) < 9)) continue;
    COM.push({ g, u, id: Math.floor(hsh(u, i, 4) * 0xfffff).toString(16).toUpperCase().padStart(5, '0') }); } });

  // Mapa zajętości w układzie świata (kamera się nie obraca, więc wzajemne położenie jest stałe): podpisy i zawijasy nie zachodzą na łodygi, węzły ani na siebie, jak na bocznych rycinach (nfoorn.js)
  const MP = RO + 110, mw = MP * 2, mh = mw, MZ = new Uint8Array(mw * mh), M = (u, v) => swiat(u, v).map(k => k + MP);
  const zajmij = (x, y, r) => { for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { const a = Math.round(x) + i, b = Math.round(y) + j; if (a >= 0 && b >= 0 && a < mw && b < mh) MZ[b * mw + a] = 1; } };
  const wolne = (x, y, w, h) => { x = Math.round(x); y = Math.round(y); if (x < 0 || y < 0 || x + w > mw || y + h > mh) return false; for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) if (MZ[(y + j) * mw + x + i]) return false; return true; };
  for (const g of GAL) for (let u = g.a; u <= g.b; u++) zajmij(...M(u, g.v(u)), 2);
  for (const c of COM) zajmij(...M(c.u, c.g.v(c.u)), c.m ? 8 : 6);
  for (const c of COM) { if ((c.g.pn && !c.m) || c.u > POCZ + 60) continue; const s = c.m ? '+ MERGE' : c.id, w = szer(s), [x, y] = M(c.u, c.g.v(c.u)).map(Math.round), g = c.m ? -1 : c.g.l < 0 ? -1 : 1, o = c.m ? 11 : 9, h = w >> 1;
    const pod = [-h, g < 0 ? -o - 7 : o], nad = [-h, g < 0 ? o : -o - 7], pr = [o, -3], le = [-o - w, -3], sk = [[o - 3, -13], [o - 3, 7], [-w - o + 3, -13], [-w - o + 3, 7]];
    for (const [a, b] of pion ? (g < 0 && !c.m ? [le, pr, ...sk, pod, nad] : [pr, le, ...sk, pod, nad]) : [pod, nad, ...[-12, 12, -20, 20].flatMap(d => [[pod[0] + d, pod[1]], [nad[0] + d, nad[1]]]), pr, le]) {
      if (!wolne(x + a - 2, y + b - 2, w + 4, 11)) continue; c.s = s; c.dx = a; c.dy = b; for (let j = -1; j < 8; j++) for (let i = -1; i <= w; i++) zajmij(x + a + i, y + b + j, 0); break; } }

  // Zawijasy: otwarte haczyki, których krzywizna rośnie ku końcowi; większy zwija się mocniej i puszcza boczną gałązkę. Szukamy rozmiaru i kąta, przy których nic nie dotykają
  const haczyk = (x, y, a, zn, r) => { const L = r * 2.6, zw = cl((r - 2) / 9, .34, .95), c = 3 * Math.max(0, zw * 6.283 - .05 * L) / L ** 3, p = [[x, y, a]]; for (let s = 0; s < L; s += .7) { a += zn * (.05 + c * s * s) * .7; x += Math.cos(a) * .7; y += Math.sin(a) * .7; p.push([x, y, a]); } return p; };
  const pusto = (p, pomin) => p.every(([u, v], i) => { if (i * .7 < pomin) return true; const [x, y] = M(u, v); return wolne(x - 1.5, y - 1.5, 4, 4); });
  const LOKI = [], dodaj = (g, u, p, r) => LOKI.push({ g, u, p, r });
  GAL.forEach((g, i) => { for (let u = g.a + 14; u < g.b - 16; u += 13 + hsh(i, u, 3) * 9) {
    const v = g.v(u), kat = Math.atan2(g.v(u + 2) - v, 2), s0 = hsh(u | 0, i, 9) < .5 ? -1 : 1, r0 = 9 + hsh(u | 0, i, 2) * 10; let ok = null;
    for (const q of [1, .8, .62, .48]) { for (const s of [s0, -s0]) { for (const [da, zn] of [[.15, s], [.45, s], [.8, s], [.95, -s], [1.3, -s]]) { const r = r0 * q; if (r < 6) continue; const p = haczyk(u, v, kat + s * da, zn, r); if (pusto(p, 10 + r * .2)) { ok = [p, r, zn]; break; } } if (ok) break; } if (ok) break; }
    if (!ok) continue; const [p, r, s] = ok; dodaj(g, u, p, r);
    let q = null; if (r > 10) { const k = Math.floor(p.length * .3), b = p[k]; q = haczyk(b[0], b[1], b[2] - s * .55, -s, r * .5); if (!pusto(q, 4)) q = null; }                                       // gałązka po zewnętrznej stronie łuku
    for (const [a, b] of p) zajmij(...M(a, b), 1); if (q) { for (const [a, b] of q) zajmij(...M(a, b), 1); dodaj(g, u + 16, q, r * .5); } } });

  // ——— znak: mieści się razem z pnączem dookoła i podpisem w widocznej części kadru; leży w środku okręgu od początku, ale wyłania się z ciemności dopiero w oddaleniu ———
  const TK = pion ? 3 : 2, podpis = TK * 7 + 7 + (pion ? 9 : 6), RK = Math.floor(Math.min(pion ? vw / 2 - 14 : 72, (vh - podpis - 34) / 2)), SX = Math.round(CX), SY = Math.round(CY - (podpis + 12) / 2) - (pion ? 8 : 0), LS = 2 * (RK - 13), ZK = RK / RO, SK = 768;
  const kot = (() => { const c = document.createElement('canvas'); c.width = c.height = SK; const x = c.getContext('2d', { willReadFrequently: true }); x.scale(SK / 24, SK / 24); x.fill(new Path2D(KOT)); const d = x.getImageData(0, 0, SK, SK).data, m = new Uint8Array(SK * SK); for (let i = 0; i < m.length; i++) m[i] = d[i * 4 + 3] > 127 ? 1 : 0; return m; })();

  const T0 = 2500, T1 = 4100, TZ = 4500, lead = pion ? Math.min(70, vh * .2) : 46;                                 // oddalenie: początek, koniec; TZ: pędy spotykają się i krąg się zamyka
  const glowa = t => POCZ * Math.pow(seg(t, 200, 2750), 1.15), g0 = glowa(T0), v0 = POCZ * 1.15 * Math.pow(seg(T0, 200, 2750), .15) / 2550;
  const rosnie = t => { if (t <= T0) return glowa(t); const k = seg(t, T0, TZ), d = v0 * (TZ - T0) / (U - g0); return mix(g0, U, d * k + (1 - d) * k * k * (2 - k)); };   // bez skoku prędkości przy rozpoczęciu oddalania
  const kier = A0 + (g0 - lead) / RO;
  return t => {
    const gl = rosnie(t), k = seg(t, T0, T1), z = Math.exp(Math.log(ZK) * ease(k));
    // kadr: z bliska idzie za końcem pędu po całych pikselach; w oddaleniu brzeg okręgu odsuwa się od środka kadru, aż stanie w nim cały krąg
    let ox, oy; if (k <= 0) { const [a, b] = swiat(gl - lead, 0); ox = Math.round(CX - a); oy = Math.round(CY - b); } else { const od = RO * z - RK * ease(k), e = ease(k); ox = mix(CX, SX, e) - Math.cos(kier) * od; oy = mix(CY, SY, e) - Math.sin(kier) * od; if (k >= 1) { ox = SX; oy = SY; } }
    const E = (u, v) => { const [a, b] = swiat(u, v); return [ox + a * z, oy + b * z]; }, poza = (x, y) => x < -30 || x > W + 30 || y < -30 || y > H + 30, bl = z > .7, dr = z < .35;
    // znak pod pnączami
    const wyl = seg(t, T0 + 250, T0 + 1050);
    const pl = LS / ZK / 2 * z, x0 = Math.max(0, Math.floor(ox - pl)), x1 = Math.min(W, Math.ceil(ox + pl)), y0 = Math.max(0, Math.floor(oy - pl)), y1 = Math.min(H, Math.ceil(oy + pl)), JA = bialy(1), BI = P.pack(255, 255, 255);
    if (wyl > 0) for (let y = y0; y < y1; y++) { const j = Math.floor((y + .5 - oy + pl) / (2 * pl) * SK); if (j < 0 || j >= SK) continue; for (let x = x0; x < x1; x++) { const i = Math.floor((x + .5 - ox + pl) / (2 * pl) * SK); if (i >= 0 && i < SK && kot[j * SK + i] && P.bay(x, y) < wyl) D[y * W + x] = t > TZ && Math.abs((x - x0 + y - y0) / 2 - (t - TZ) / 3) < 9 ? BI : JA; } }
    for (const { g, u, p, r } of LOKI) { if (gl < u) continue; const [px, py] = E(u, p[0][1]); if (poza(px, py)) continue; const n = Math.floor(seg(gl, u, u + 30 + r * 2.4) * p.length), kr = dr ? 8 : bl ? 2 : 4; if (n < 2) continue; let a = E(p[0][0], p[0][1]);
      for (let i = kr; i < n; i += kr) { const b = E(p[i][0], p[i][1]), w = i / p.length; linia(a[0], a[1], b[0], b[1], () => kol(g)(w < .5 ? .8 : .6), w < .28 && r > 10 && bl ? 2 : 1); a = b; }
      if (n === p.length && r > 9 && bl) fill(a[0] - .5, a[1] - .5, 2, 2, kol(g)(.8)); }
    const du = dr ? 9 : 3;
    for (let i = GAL.length - 1; i >= 0; i--) { const g = GAL[i], sz = bl ? (g.pn ? 3 : 2) : g.pn ? 2 : 1, kon = Math.min(g.b, gl); let p = null; if (gl <= g.a) continue;
      for (let u = g.a; ; u += du) { const uu = Math.min(u, kon), q = E(uu, g.v(uu)); if (p && !poza(...q)) { linia(p[0], p[1], q[0], q[1], a => kol(g)(a && a === sz - 1 ? .6 : 1), sz);
          if (g.pn && u % (dr ? 63 : 21) === 0 && (dr || !COM.some(c => Math.abs(c.u - u) < 9))) { const s = u % (dr ? 126 : 42) ? 1 : -1, c = E(u + (dr ? 12 : 3), g.v(u) + s * (dr ? 20 : 5)); linia(q[0], q[1], c[0], c[1], () => bialy(.8)); } } p = q; if (uu >= kon) break; }   // kolce na pniu
      if (gl < g.b) kolo(...E(gl, g.v(gl)), bl ? 3 : 2, d => (d > .6 ? kol(g)(1.4) : BL)); }
    for (const c of COM) { const w = gl - c.u; if (w < 0) continue; const [x, y] = E(c.u, c.g.v(c.u)).map(Math.round), k = c.m ? ziel : kol(c.g); if (poza(x, y)) continue;
      if (bl && w < 60) { const r = 5 + w * .42; for (let a = 0; a < 44; a++) if (hsh(a, c.u | 0) > w / 60) ps(x + Math.cos(a / 7) * r, y + Math.sin(a / 7) * r, k(1.2)); }       // pąk pęka: krąg rzednie na zewnątrz
      if (dr) { if (c.m) fill(x - 1, y - 1, 3, 3, k(1)); else if (!c.g.pn) fill(x, y, 2, 2, k(1.3)); continue; }
      const e = Math.min(1, w / 14), r = Math.round((c.m ? 6 : 4.4) * z * (e + Math.sin(Math.min(1, w / 40) * Math.PI) * .5) * 2) / 2; if (r > 0) kolo(x, y, r, d => (d > .62 ? k(1.2) : d > .36 || z < .7 ? tlo : BL));
      const n = c.s ? Math.ceil(c.s.length * (1 - seg(t, T0 - 180, T0 - 30))) : 0; if (n && w > 8) pisz(c.s.slice(0, n), x + c.dx, y + c.dy, c.m ? ziel(1) : SZ, w, 8, 1, 5); }           // przed oddaleniem podpisy się cofają
    if (t > TZ && t < TZ + 260) { const [x, y] = E(0, 0), r = 3 + (t - TZ) / 16; for (let a = 0; a < 44; a++) if (hsh(a, 5) > (t - TZ) / 260) ps(x + Math.cos(a / 7) * r, y + Math.sin(a / 7) * r, BL); }   // pędy się spotkały
    const y = SY + RK + 17; srodek('GITHUB', y, BL, t, 4050, TK); srodek('D4KRZYK', y + TK * 7 + (pion ? 9 : 6), SZ, t, 4260, 1);
  };
}

// kol: kolor pasma zawalenia strony, akcent: [kolor, udział bloków w tym kolorze], end: długość sceny w ms (ścieżka `p-XX` jest zmiksowana pod te czasy)
export const PROFIL = {
  GH: { kol: [232, 230, 238], akcent: [[214, 28, 40], .42], end: 5000, scena: github },
};

// ten sam kształt co `scene` w projopen.js: zwraca render(t, rv), rv < 1 to wyłanianie z ciemności progiem Bayera
export function scenaProfilu(V, cv, W, H, pion, okno = [W, H]) {
  const P = przybory(cv, W, H, pion, okno), rysuj = PROFIL[V].scena(P);
  return (t, rv = 1) => { P.D.fill(P.tlo); rysuj(t); if (rv < 1) for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (P.bay(x, y) > rv * 1.02) P.D[y * W + x] = P.tlo; P.pokaz(); };
}
