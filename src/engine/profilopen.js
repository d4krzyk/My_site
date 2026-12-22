// Przejścia do profili autora (linki w Release info i `open github` w terminalu). Zawalenie strony, dźwięk, Esc i nawigację robi openProject w projopen.js, tu są same sceny.
// Ta sama niska rozdzielczość co przy projektach: 320x180 albo pionowo 180 x wysokość z proporcji ekranu, dither Bayera, bitmapowa czcionka.
//   GH GitHub: pnącza jak na rycinach strony są historią repozytorium: odrastają gałęzie z commitami i zielonymi złączeniami, kamera się oddala i widać, że to pnącze oplata dookoła znak GitHuba
//   LI LinkedIn: analiza profilu. Ośmiokątne oko czyta cyfrowy dokument kandydata pole po polu i pisze jak chatbot, co robi; na końcu zdjęcie wyłania się z mroku warstwami
// Nowa scena: funkcja (przybory z `przybory`) → t => {…} rysująca klatkę oraz wpis w PROFIL (kolor pasma zawalenia, akcent: [kolor, udział bloków], czas, scena); dźwięk `p-XX` w maszglos.js.
import { FONT } from './czcionka';
import { getLang } from '../lib/lang';
import { asset } from '../lib/base';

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

// Twarz autora: mapa jasności 174x224 (public/maszyn/twarz.png), na ekranie zawsze w czterech barwach z ditherem. Pobiera się dopiero przy tym przejściu.
let TWARZ = null;
export function wczytajTwarz() {
  if (!TWARZ) { TWARZ = { w: 174, h: 224, g: null }; TWARZ.jest = new Promise(ok => { const o = new Image(); o.onload = () => { const c = document.createElement('canvas'); c.width = TWARZ.w; c.height = TWARZ.h; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(o, 0, 0); const d = x.getImageData(0, 0, c.width, c.height).data; TWARZ.g = Float32Array.from({ length: c.width * c.height }, (_, i) => Math.min(1, d[i * 4] / 255 * 1.13)); ok(); }; o.onerror = () => { TWARZ = null; ok(); }; o.src = asset('/maszyn/twarz.png'); }); }
  return TWARZ;
}

function linkedin(P) {
  const { pion, bay, cl, seg, mix, pack, tlo: TLO } = P, en = getLang() === 'en', T = (a, b) => (en ? b : a), tw0 = wczytajTwarz();
  // układ 320x180 albo 180 x wysokość okna, wyśrodkowany w kadrze (płótno ma proporcje okna, zob. `min` w PROFIL)
  const W = pion ? 180 : 320, H = pion ? P.H : 180, OX = Math.floor((P.W - W) / 2), OY = Math.floor((P.H - H) / 2);
  const ps = (x, y, c) => P.ps(Math.floor(x) + OX, Math.floor(y) + OY, c), fill = (x, y, w, h, c) => P.fill(Math.round(x) + OX, Math.round(y) + OY, w, h, c), tekst = (s, x, y, c, k) => P.tekst(s, x + OX, y + OY, c, k), pisz = (s, x, y, ...r) => P.pisz(s, x + OX, y + OY, ...r);
  const BL = pack(255, 255, 255), SZ = pack(110, 114, 130), C4 = [TLO, pack(30, 52, 240), pack(146, 180, 255), BL], CI = pack(18, 28, 96), CC = pack(32, 50, 150);
  const czt = (g, x, y) => { const f = cl(g) * 3, i = Math.floor(f); return C4[Math.min(3, i + (f - i > bay(x, y) ? 1 : 0))]; };

  // polskie znaki: litera bazowa i dorysowany znak
  const PLZ = { 'Ą': ['A', [[4, 8], [3, 7]]], 'Ę': ['E', [[3, 8], [4, 8]]], 'Ć': ['C', [[2, -2], [3, -3]]], 'Ń': ['N', [[2, -2], [3, -3]]], 'Ó': ['O', [[2, -2], [3, -3]]], 'Ś': ['S', [[2, -2], [3, -3]]], 'Ź': ['Z', [[2, -2], [3, -3]]], 'Ż': ['Z', [[2, -2]]], 'Ł': ['L', [[1, 4], [2, 3], [-1, 5]]] };
  const pl = (s, x, y, c) => [...s].forEach((ch, i) => { const z = PLZ[ch]; if (ch !== ' ') tekst(z ? z[0] : ch, x + i * 6, y, c, 1); if (z) for (const [a, b] of z[1]) ps(x + i * 6 + a, y + b, c); });
  const plp = (s, x, y, c, t, a, v) => { const n = Math.floor((t - a) / v); if (n <= 0) return; pl(s.slice(0, n), x, y, c); if (n < s.length) fill(x + n * 6, y, 4, 8, c); };
  const ramka = (x, y, w, h, c) => { for (let i = 0; i < w; i++) { ps(x + i, y, c); ps(x + i, y + h - 1, c); } for (let i = 0; i < h; i++) { ps(x, y + i, c); ps(x + w - 1, y + i, c); } };
  const rogi = (x, y, w, h, c, r) => { for (let i = 0; i < r; i++) for (const [a, b] of [[i, 0], [0, i]]) { ps(x + a, y + b, c); ps(x + w - 1 - a, y + b, c); ps(x + a, y + h - 1 - b, c); ps(x + w - 1 - a, y + h - 1 - b, c); } };
  const osm = (a, b) => Math.max(Math.abs(a), Math.abs(b), (Math.abs(a) + Math.abs(b)) * .7071);   // odległość w ośmiokącie

  // ——— układ: dokument (DX, DY, DW, DH), w nim zdjęcie (FX, FY, FW, FH) i pola; oko (EX, EY, ER) i jego opis (KX, KY); na końcu duże zdjęcie (TX, TY, TWi, TH) i podpis ———
  const DX = pion ? 6 : 8, DW = pion ? W - 12 : 186, DH = pion ? 206 : H - 16, DY = pion ? H - 8 - DH : 8, FX = DX + 8, FY = DY + 24, FW = pion ? 54 : 58, FH = Math.round(FW * 224 / 174), RX = FX + FW + 9, RW = DX + DW - 8 - RX, UY = FY + 89;
  const ER = pion ? Math.min(46, Math.floor((DY - 44) / 2)) : 44, EX = pion ? W / 2 : DX + DW + (W - DX - DW) / 2, EY = pion ? ER + Math.floor((DY - 30 - 2 * ER) / 2) : 58, KX = pion ? 18 : DX + DW + 11, KY = pion ? EY + ER + 9 : 114;
  const TH = pion ? 204 : 174, TWi = Math.round(TH * 174 / 224), TX = pion ? Math.round((W - TWi) / 2) : 14, TY = pion ? Math.round((H - TH - 70) / 2) : 4, PX = pion ? 12 : TX + TWi + 16, PY = pion ? TY + TH + 16 : 70;
  const POLA = [[T('IMIĘ I NAZWISKO', 'FULL NAME'), ['DANIEL', 'KRZYKOWSKI'], 0], [T('POCHODZENIE', 'ORIGIN'), [T('POLSKA', 'POLAND')], 31], [T('STATUS', 'STATUS'), en ? ['LOOKING FOR', 'WORK'] : ['POSZUKUJE', 'PRACY'], 53]];
  // kroki: początek, czytane pole (x, y, w, h), co pisze oko. Ruch jest schematyczny, skokami co SKOK ms
  const KRO = [[500, [DX + 4, DY + 4, DW - 8, 14], T(['OTWIERAM PROFIL', 'KANDYDATA 424.'], ['OPENING PROFILE', 'OF CANDIDATE 424.'])], [1200, [RX - 3, FY - 3, RW + 5, 30], T(['CZYTAM DANE', 'OSOBOWE.'], ['READING PERSONAL', 'DATA.'])], [1840, [RX - 3, FY + 28, RW + 5, 21], T(['POCHODZENIE:', 'POLSKA.'], ['ORIGIN:', 'POLAND.'])], [2400, [RX - 3, FY + 50, RW + 5, 30], T(['KANDYDAT', 'POSZUKUJE PRACY.'], ['CANDIDATE IS', 'LOOKING FOR WORK.'])],
    [3040, [FX - 3, UY - 4, pion ? DW - 10 : 84, pion ? 44 : DY + DH - UY - 1], T(['OCENIAM', 'UMIEJĘTNOŚCI...'], ['ASSESSING', 'SKILLS...'])], [3600, pion ? [FX - 3, UY + 46, DW - 10, 40] : [FX + 87, UY - 4, DW - 100, DY + DH - UY - 1], T(['SPRAWDZAM', 'PRZESZŁOŚĆ...'], ['CHECKING', 'THE PAST...'])], [4240, [FX - 3, FY - 3, FW + 6, FH + 6], T(['ANALIZUJĘ', 'ZDJĘCIE...'], ['ANALYSING', 'THE PHOTO...'])]];
  const KON = 5280, SKOK = 80;                                                       // KON: oko się zamyka, dokument gaśnie, zdjęcie rośnie
  // zdjęcie renderuje się warstwami barw, każda schodzi z góry na dół: W1 granat (już w dokumencie), W2 błękit, W3 biel; oczy czekają w mroku i na końcu powoli wypełniają się bielą (W4)
  const W2 = [KON + 440, KON + 960], W3 = [KON + 860, KON + 1380], W4 = [KON + 1400, KON + 2150], OKO = [[63, 107], [113, 107]];
  const KAW = [1, 9, 5, 3, 11, 7, 0, 8, 4, 10, 2, 6], KCO = 66;                        // analiza zdjęcia: siatka 3x4 kawałków, następny co KCO ms
  const jasn = (u, v, oczy) => { if (!tw0 || !tw0.g) return 0; const a = Math.min(173, Math.floor(u * 174)), b = Math.min(223, Math.floor(v * 224)); let g = tw0.g[b * 174 + a];
    for (const [x, y] of OKO) { const d = Math.hypot((a - x) / 23, (b - y) / 13); if (d < 1) { const m = Math.min(1, (1 - d) * 2.5); g *= 1 - m + m * oczy * (1 + .35 * m); } } return g; };
  const wiersz = (t, [a, b], v, y, x) => { const k = seg(t, a, b) * 1.14 - v; return k > .14 || (k > 0 && k / .14 > bay(x, y)); };   // czoło warstwy rozpuszczone ditherem

  function dokument(t, n) {
    const w0 = seg(t, 80, 480), dk = 1 - seg(t, KON, KON + 320), dh = Math.round(DH * w0); if (dk <= 0) return;
    for (let y = 0; y < dh; y++) for (let x = 0; x < DW; x++) { const X = DX + x, Y = DY + y; if (bay(X, Y) < dk) ps(X, Y, x === 0 || y === 0 || x === DW - 1 || y === dh - 1 ? C4[1] : x % 12 === 6 && y % 12 === 6 ? CI : TLO); }
    if (w0 < 1 || dk < 1) return; rogi(DX - 3, DY - 3, DW + 6, DH + 6, C4[2], 7);
    const od = i => t - KRO[i][0] - 160;
    if (n >= 0) { plp(T('KANDYDAT 424', 'CANDIDATE 424'), DX + 8, DY + 7, BL, t, KRO[0][0] + 160, 24); fill(DX + 1, DY + 18, Math.min(DW - 2, Math.max(0, od(0)) / 2.2), 1, C4[1]); const b = Math.floor(seg(t, 500, KON) * 10); for (let i = 0; i < 10; i++) fill(DX + DW - 8 - (10 - i) * 5, DY + 7, 4, 7, i <= b ? C4[2] : CI); }
    POLA.forEach(([l, v, dy], i) => { const q = n > i, y = FY + dy; pl(l, RX, y, q ? C4[2] : CC); v.forEach((s, j) => { if (q) plp(s, RX, y + 10 + j * 9, BL, t, KRO[i + 1][0] + 160 + j * 100, 22); else for (let x = 0; x < s.length * 6 - 2; x++) if (x % 6 < 5) fill(RX + x, y + 13 + j * 9, 1, 2, CI); }); });
    // umiejętności: paski bez nazw; przeszłość: oś z przystankami (bez treści, żeby nic się nie zdezaktualizowało)
    const u4 = n >= 4, u5 = n >= 5, px = pion ? FX : FX + 90, py = pion ? UY + 50 : UY, m = pion ? 24 : 15; pl(T('UMIEJĘTNOŚCI', 'SKILLS'), FX, UY, u4 ? C4[2] : CC); pl(T('PRZESZŁOŚĆ', 'PAST'), px, py, u5 ? C4[2] : CC);
    for (let i = 0; i < 4; i++) { const d = Math.round([.86, .7, .93, .78][i] * m), k = u4 ? Math.min(d, Math.floor((od(4) - i * 40) / 14)) : 0; for (let x = 0; x < m; x++) fill(FX + x * (pion ? 6 : 5), UY + 12 + i * 7, pion ? 5 : 4, 4, x < k ? (i & 1 ? C4[2] : BL) : CI); }
    const L = pion ? DW - 22 : DW - 108, k = u5 ? cl(od(5) / 260) : 0, y = py + 24; fill(px, y, L, 1, CC); fill(px, y, L * k, 1, C4[2]);
    [0, .22, .45, .74, .97].forEach((f, i) => { const x = px + Math.round(L * f), z = u5 && k >= f, h = i & 1 ? 6 : -9; ramka(x - 2, y - 2, 5, 5, z ? BL : C4[1]); fill(x - 1, y - 1, 3, 3, z ? C4[1] : TLO); for (let j = 0; j < 2; j++) fill(x - 1, y + h + j * 3, [12, 9, 14, 10, 5][i] - j * 3, 2, z ? C4[2] : CI); });
  }
  function zdjecie(t, t0) {
    if (t < 480) return; const kf = Math.round(seg(t, KON, KON + 480) * 4) / 4, x0 = Math.round(mix(FX, TX, kf)), y0 = Math.round(mix(FY, TY, kf)), w = Math.round(mix(FW, TWi, kf)), h = Math.round(mix(FH, TH, kf)), ua = t - KRO[6][0] - 160, ub = t0 - KRO[6][0] - 160, kaw = Math.floor(ub / KCO);
    // w dokumencie zdjęcie odsłania się kawałek po kawałku (kolejność KAW), każdy najpierw w grubych pikselach, na razie w samym granacie; w trakcie wzrostu ramki zostaje w mroku
    const oczy = seg(t0, ...W4);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const X = x0 + x, Y = y0 + y, wk = kaw - KAW.indexOf(Math.floor(y / h * 4) * 3 + Math.floor(x / w * 3)), s = ub < 0 || wk < 0 ? 0 : kf > 0 ? (kf < 1 ? 3 : 1) : [6, 3, 1][Math.min(2, wk)]; let c = TLO;
      if (!s) { if (Math.floor(x + y * w / h) % 12 === 0) c = CI; } else { const v = y / h, war = 1 + (wiersz(t0, W2, v, Y, X) ? 1 : 0) + (wiersz(t0, W3, v, Y, X) ? 1 : 0), gx = Math.floor(x / s), gy = Math.floor(y / s); c = czt(jasn(Math.min(1, (gx + .5) * s / w), Math.min(1, (gy + .5) * s / h), oczy) * war / 3, s > 1 ? gx : X, s > 1 ? gy : Y); }
      ps(X, Y, c); }
    if (t < W3[1]) { ramka(x0 - 1, y0 - 1, w + 2, h + 2, ua >= 0 ? C4[2] : C4[1]); if (kf > 0) rogi(x0 - 4, y0 - 4, w + 8, h + 8, BL, 9); }
    if (ub >= 0 && !kf && kaw < 12) { const k = KAW[kaw], a = Math.ceil(k % 3 * w / 3), b = Math.ceil(Math.floor(k / 3) * h / 4); ramka(x0 + a, y0 + b, Math.ceil((k % 3 + 1) * w / 3) - a, Math.ceil((Math.floor(k / 3) + 1) * h / 4) - b, BL); }   // badany kawałek
  }
  function wiazka([x, y, w, h], u) {
    if (u < SKOK) return; const A = pion ? [[x, y], [x + w - 1, y]] : [[x + w - 1, y], [x + w - 1, y + h - 1]], B = pion ? [[EX - ER * .4, EY + ER - 2], [EX + ER * .4, EY + ER - 2]] : [[EX - ER + 2, EY - ER * .4], [EX - ER + 2, EY + ER * .4]];
    A.forEach(([a, b], i) => { const [p, r] = B[i], n = Math.max(1, Math.hypot(p - a, r - b)) / 3; for (let q = 0; q <= n; q++) { const Y = mix(b, r, q / n); if (!pion || Y < KY - 6 || Y > KY + 22) ps(mix(a, p, q / n), Y, C4[2]); } });
    ramka(x, y, w, h, C4[1]); rogi(x, y, w, h, BL, 5); const sk = Math.floor(u / SKOK) * 9 % Math.max(1, h - 2); if (u < 380) for (let q = 1; q < w - 1; q += 2) ps(x + q, y + 1 + sk, C4[2]);
  }
  // oko: ośmiokąt w ośmiokącie; źrenica przeskakuje w stronę pola, powieki to dwie proste płyty
  function oko(t, n, u, pole) {
    const zam = seg(t, KON, KON + 240); if (zam >= 1) return; let lx = 0, ly = 0; if (pole && !zam) { const a = pole[0] + pole[2] / 2 - EX, b = pole[1] + pole[3] / 2 - EY, d = Math.hypot(a, b) || 1; lx = Math.round(a / d * 4) * .05; ly = Math.round(b / d * 4) * .05; }
    const otw = Math.min(seg(t, 160, 480), 1 - zam) * (u < SKOK && n > 0 ? .45 : 1), s8 = Math.floor(t / 160) % 8, bok = (a, b) => Math.floor(((Math.atan2(b, a) / 6.283 + 1.0625) % 1) * 8);
    for (let y = -ER; y <= ER; y++) for (let x = -ER; x <= ER; x++) { const a = x / ER, b = y / ER, d = osm(a, b); if (d > 1) continue; let g;
      if (d > .95) g = 1; else if (d > .84) { const k = bok(a, b); g = k === s8 ? .8 : (k + (d > .895 ? 1 : 0)) & 1 ? .32 : .12; } else if (d > .8) g = .5; else if (Math.abs(b) > .8 * otw) g = Math.abs(b) < .8 * otw + 2.2 / ER ? 1 : (y & 3) === 0 ? .4 : .16;
      else { const A = a - lx, B = b - ly, q = osm(A, B); if (q < .2) g = q > .165 ? .9 : Math.abs(A + .07) < .035 && Math.abs(B + .07) < .035 ? 1 : 0; else if (q < .5) g = [.78, .5, .66, .36][Math.floor((q - .2) / .075)] + (bok(A, B) & 1 ? .1 : 0); else if (q < .54) g = 1; else g = Math.abs(A) < .012 || Math.abs(B) < .012 ? .5 : .05; }
      ps(EX + x, EY + y, czt(g, x + 64, y + 64)); }
  }
  return t0 => {
    const t = Math.floor(t0 / SKOK) * SKOK; let n = -1; while (n + 1 < KRO.length && KRO[n + 1][0] <= t) n++; const pole = n >= 0 && t < KON ? KRO[n][1] : null, u = n >= 0 ? t - KRO[n][0] : 0;
    dokument(t, n); zdjecie(t, t0); if (pole) wiazka(pole, u); oko(t, n, u, pole);
    // opis jak w oknie chatbota: bieżąca wypowiedź, a na komputerze pod nią poprzednia, przygaszona
    if (n >= 0 && t < KON + 160) { const s = KRO[n][2]; fill(KX - 7, KY, 2, 17, C4[1]); plp(s[0], KX, KY, BL, t, KRO[n][0], 15); plp(s[1], KX, KY + 10, BL, t, KRO[n][0] + s[0].length * 15, 15); if (!pion && n) KRO[n - 1][2].forEach((l, i) => pl(l, KX, KY + 28 + i * 10, CC)); }
    const a = KON + 900; pisz('LINKEDIN', PX, PY, BL, t0, a, 2, 34); pisz('DANIEL KRZYKOWSKI', PX, PY + 24, C4[2], t0, a + 300, 1, 16); pisz('D4KRZYK', PX, PY + 36, SZ, t0, a + 580, 1, 22);
  };
}

// kol: kolor pasma zawalenia strony, akcent: [kolor, udział bloków w tym kolorze], end: długość sceny w ms (ścieżka `p-XX` jest zmiksowana pod te czasy), min: najmniejszy kadr [poziomo, pionowo]; płótno ma wtedy dokładnie proporcje okna i nic nie jest przycięte
export const PROFIL = {
  GH: { kol: [232, 230, 238], akcent: [[214, 28, 40], .42], end: 5000, scena: github },
  LI: { kol: [30, 52, 240], akcent: [[255, 255, 255], .3], end: 7900, min: [[320, 180], [180, 330]], scena: linkedin },
};

// ten sam kształt co `scene` w projopen.js: zwraca render(t, rv), rv < 1 to wyłanianie z ciemności progiem Bayera
export function scenaProfilu(V, cv, W, H, pion, okno = [W, H]) {
  const P = przybory(cv, W, H, pion, okno), rysuj = PROFIL[V].scena(P);
  return (t, rv = 1) => { P.D.fill(P.tlo); rysuj(t); if (rv < 1) for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (P.bay(x, y) > rv * 1.02) P.D[y * W + x] = P.tlo; P.pokaz(); };
}
