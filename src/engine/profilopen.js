// Przejścia do profili autora (linki w Release info i `open github` w terminalu). Zawalenie strony, dźwięk, Esc i nawigację robi openProject w projopen.js, tu są same sceny.
// Ta sama niska rozdzielczość co przy projektach: 320x180 albo pionowo 180 x wysokość z proporcji ekranu, dither Bayera, bitmapowa czcionka.
//   GH GitHub: pnącza jak na rycinach strony są historią repozytorium: odrastają gałęzie z commitami i zielonymi złączeniami, potem oddalenie, rozsypanie i kot GitHuba w cierniowym kręgu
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
  const { W, H, pion, vw, vh, CX, CY, hsh, cl, seg, ease, mix, rampa, tlo, ps, fill, kolo, linia, pisz, srodek, szer } = P;
  const bialy = rampa([214, 208, 224]), krew = rampa([214, 28, 40]), ziel = rampa([57, 211, 83]), BL = P.pack(255, 255, 255), SZ = P.pack(122, 126, 144);

  // ——— pnącza: u biegnie wzdłuż (czas historii), v w poprzek ———
  const U = 640, sm = k => ease(cl(k)), vs = pion ? 1 : Math.min(1, vh / 168), pien = u => (Math.sin(u / 62) * 9 + Math.sin(u / 27) * 3) * vs;
  // gałęzie: od, do, odchylenie, czy krwawa; pierwsza to pień
  const GAL = [{ a: 0, b: U, l: 0, c: 0, v: pien, pn: 1 }, ...[[60, 250, -34, 0], [110, 330, 40, 1], [170, 300, -62, 1], [290, 470, -44, 0], [350, 560, 34, 1], [400, 520, 66, 0], [500, 610, -36, 1]].map(([a, b, l, c]) => ({ a, b, l, c, v: u => pien(u) + (l + Math.sin(u / 21 + l) * 3) * vs * sm((u - a) / 46) * sm((b - u) / 46) }))];
  const kol = g => (g.c ? krew : bialy);
  // commity: najpierw złączenia (koniec gałęzi na pniu), potem zwykłe, z odstępem od innych węzłów i od obcych łodyg
  const COM = GAL.slice(1).map(g => ({ g, u: g.b, m: 1 }));
  GAL.forEach((g, i) => { for (let u = g.a + (g.pn ? 24 : 58); u < g.b - (g.pn ? 0 : 44); u += 34 + hsh(i, u) * 22) {
    if (COM.some(c => Math.hypot(c.u - u, c.g.v(c.u) - g.v(u)) < 17) || GAL.some(o => o !== g && u > o.a && u < o.b && Math.abs(o.v(u) - g.v(u)) < 9)) continue;
    COM.push({ g, u, id: Math.floor(hsh(u, i, 4) * 0xfffff).toString(16).toUpperCase().padStart(5, '0') }); } });

  // Mapa zajętości w układzie kadru przed oddaleniem (oś historii bez przewijania): podpisy i zawijasy nie zachodzą na łodygi, węzły ani na siebie, jak na bocznych rycinach (nfoorn.js)
  const MA = 60, mw = pion ? W : U + 2 * MA, mh = pion ? U + 2 * MA : H, MZ = new Uint8Array(mw * mh), M = (u, v) => (pion ? [CX + v, U + MA - u] : [u + MA, CY + v]);
  const zajmij = (x, y, r) => { for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) { const a = Math.round(x) + i, b = Math.round(y) + j; if (a >= 0 && b >= 0 && a < mw && b < mh) MZ[b * mw + a] = 1; } };
  const kx = pion ? (W - vw) / 2 + 3 : 0, ky = pion ? 0 : (H - vh) / 2 + 3;                                                                   // widoczny pas w poprzek historii
  const wolne = (x, y, w, h) => { x = Math.round(x); y = Math.round(y); if (x < kx || y < ky || x + w > mw - kx || y + h > mh - ky) return false; for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) if (MZ[(y + j) * mw + x + i]) return false; return true; };
  for (const g of GAL) for (let u = g.a; u <= g.b; u++) zajmij(...M(u, g.v(u)), 2);
  for (const c of COM) zajmij(...M(c.u, c.g.v(c.u)), c.m ? 8 : 6);
  for (const c of COM) { if (c.g.pn && !c.m) continue; const s = c.m ? '+ MERGE' : c.id, w = szer(s), [x, y] = M(c.u, c.g.v(c.u)).map(Math.round), g = c.m ? -1 : c.g.l < 0 ? -1 : 1, o = c.m ? 11 : 9, h = w >> 1;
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

  // ——— kot: mieści się razem z kręgiem i podpisem w widocznej części kadru ———
  const TK = pion ? 3 : 2, podpis = TK * 7 + 7 + (pion ? 9 : 6), LS = 2 * Math.floor(Math.min(pion ? Math.min(150, vw - 26) : 120, vh - podpis - 36) / 2), LX = Math.round(CX - LS / 2), LY = Math.round(CY - (LS + podpis + 14) / 2) + 3 - (pion ? 8 : 0), R = LS / 2 + 6, SX = LX + LS / 2, SY = LY + LS / 2;
  const kot = (() => { const c = document.createElement('canvas'); c.width = c.height = LS; const x = c.getContext('2d'); x.scale(LS / 24, LS / 24); x.fill(new Path2D(KOT)); const d = x.getImageData(0, 0, LS, LS).data; return (i, j) => d[(j * LS + i) * 4 + 3] > 127; })();
  // ziarna: każde leci z przypadkowego miejsca na pnączach na swoje miejsce w znaku
  const CZ = []; for (let y = 0; y < LS; y += 2) for (let x = 0; x < LS; x += 2) if (kot(x + 1, y + 1)) { const i = CZ.length, g = GAL[hsh(i, 1) < .3 ? 0 : 1 + Math.floor(hsh(i, 2) * (GAL.length - 1))], u = mix(g.a, g.b, hsh(i, 3)); CZ.push([x, y, u, g.v(u), g.c, hsh(i, 5)]); }

  const dl = pion ? H : W, wid = pion ? vh : vw, zk = Math.min(pion ? .56 : .47, wid * .94 / U);
  return t => {
    const gl = U * Math.pow(seg(t, 200, 2750), 1.15), od = ease(seg(t, 2550, 3250)), z = mix(1, zk, od), zb = seg(t, 3150, 4150);
    const k0 = Math.max(-(dl - wid * .76) / 2, gl - dl * .66), kam = od > 0 ? mix(k0, U / 2 - dl / 2 / z, od) : Math.round(k0);                // całe piksele: pnącza nie drżą w czasie przewijania
    const E = (u, v) => (pion ? [CX + v * z, H - (u - kam) * z] : [(u - kam) * z, CY + v * z]), poza = (x, y) => x < -30 || x > W + 30 || y < -30 || y > H + 30;
    if (t < 3420) { P.kryje = 1 - seg(t, 3150, 3420);
      for (const { g, u, p, r } of LOKI) { const n = Math.floor(seg(gl, u, u + 30 + r * 2.4) * p.length); if (n < 2 || poza(...E(u, p[0][1]))) continue; let a = E(p[0][0], p[0][1]);
        for (let i = 2; i < n; i += 2) { const b = E(p[i][0], p[i][1]), w = i / p.length; linia(a[0], a[1], b[0], b[1], () => kol(g)(w < .5 ? .8 : .6), w < .28 && r > 10 && z > .7 ? 2 : 1); a = b; }
        if (n === p.length && r > 9 && z > .7) fill(a[0] - .5, a[1] - .5, 2, 2, kol(g)(.8)); }
      for (let i = GAL.length - 1; i >= 0; i--) { const g = GAL[i], sz = z > .7 ? (g.pn ? 3 : 2) : g.pn ? 2 : 1; let p = null;
        for (let u = g.a; u <= Math.min(g.b, gl); u += 3) { const q = E(u, g.v(u)); if (p && !poza(...q)) { linia(p[0], p[1], q[0], q[1], a => kol(g)(a && a === sz - 1 ? .6 : 1), sz);
            if (g.pn && u % 21 === 0 && !COM.some(c => Math.abs(c.u - u) < 9)) { const s = u % 42 ? 1 : -1, c = E(u + 3, g.v(u) + s * 5); linia(q[0], q[1], c[0], c[1], () => bialy(.8)); } } p = q; }                   // kolce na pniu
        if (gl < g.b && gl > g.a) kolo(...E(gl, g.v(gl)), 3, d => (d > .6 ? kol(g)(1.4) : BL)); }
      for (const c of COM) { const w = gl - c.u; if (w < 0) continue; const [x, y] = E(c.u, c.g.v(c.u)).map(Math.round), k = c.m ? ziel : kol(c.g); if (poza(x, y)) continue;
        if (w < 60) { const r = 5 + w * .42; for (let a = 0; a < 44; a++) if (hsh(a, c.u | 0) > w / 60) ps(x + Math.cos(a / 7) * r, y + Math.sin(a / 7) * r, k(1.2)); }       // pąk pęka: krąg rzednie na zewnątrz
        const e = Math.min(1, w / 14), r = Math.round((c.m ? 6 : 4.4) * z * (e + Math.sin(Math.min(1, w / 40) * Math.PI) * .5) * 2) / 2; if (r > 0) kolo(x, y, r, d => (d > .62 ? k(1.2) : d > .36 || z < .7 ? tlo : BL));
        const n = c.s ? Math.ceil(c.s.length * (1 - seg(t, 2400, 2550))) : 0; if (n && w > 8) pisz(c.s.slice(0, n), x + c.dx, y + c.dy, c.m ? ziel(1) : SZ, w, 8, 1, 5); }           // przed oddaleniem podpisy się cofają
      P.kryje = 1; }
    if (zb > 0) {
      for (const [x, y, u, v, c, o] of CZ) { const k = ease(seg(zb, o * .45, .55 + o * .45)), [a, b] = E(u, v), luk = Math.sin(k * Math.PI) * .35, s = k > .7 ? 2 : 1, bl = t > 4150 && Math.abs((x + y) / 2 - (t - 4150) / 4) < 9;
        fill(mix(a, LX + x, k) + luk * (CY - b), mix(b, LY + y, k) + luk * (a - CX), s, s, k > .98 ? (bl ? BL : bialy(1)) : (c ? krew : bialy)(1)); }
      // cierniowy krąg: pęd owija znak od góry i zamyka się; kolce pochylone w kierunku wzrostu
      const kr = seg(t, 4100, 4500), NK = 14; if (kr > 0) { let p = null; for (let i = 0; i <= 200 * kr; i++) { const a = i / 200 * 6.283 - 1.571, q = R + Math.sin(a * 9) * 1.4, b = [SX + Math.cos(a) * q, SY + Math.sin(a) * q]; if (p) linia(p[0], p[1], b[0], b[1], () => krew(1)); p = b; }
        for (let j = 0; j < NK; j++) { const f = (j + .5) / NK; if (kr < f + .02) continue; const a = f * 6.283 - 1.571, q = R + Math.sin(a * 9) * 1.4, w = 5 / R, h = j % 3 === 1 ? -3 : 5, sz = [a + w, q + h]; for (const o of [0, 1.6 / R]) linia(SX + Math.cos(a + o) * q, SY + Math.sin(a + o) * q, SX + Math.cos(sz[0]) * sz[1], SY + Math.sin(sz[0]) * sz[1], () => krew(1)); }
        if (kr < 1) fill(p[0] - 1, p[1] - 1, 3, 3, krew(1.5)); }
      const y = LY + LS + 13; srodek('GITHUB', y, BL, t, 4000, TK); srodek('D4KRZYK', y + TK * 7 + (pion ? 9 : 6), SZ, t, 4160, 1); }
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
