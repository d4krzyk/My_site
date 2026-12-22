// przejście przy otwieraniu projektu z Maszynologii (kliknięcie nazwy w Release info albo `open <projekt>` w terminalu).
// Każdy projekt ma własną animację w kolorze projektu, w niskiej rozdzielczości 320x180 (piksel x3, dither Bayera, bitmapowa czcionka), jak dema z Amigi i PS1:
//   VE Visual Echoes: sonar, echa odszyfrowują bębny · WR WikiRooms: pokój po pokoju, na końcu drzwi · RM Remuz.io: korektor LED, potem analizator na cały ekran
//   MC MusicClubApp: winyl 3D (PS1) nad szachownicą Amigi, napis wokół płyty rozświetla się jak kula disco · SD ShadowDetection: lampa okrąża siatkę i rzuca cienie
//   GJ GameInJava: karcianka 2D (Kingdoms Towers Collide): karty na dwa tory po 5 pól, starcie, cios w wieżę, z talii układa się nazwa
// Na pionowym ekranie (telefon) sceny mają osobny układ pionowy (nie obrót poziomego): siatka większa, efekty na całą wysokość.
// Po animacji strona sama przenosi na repozytorium na GitHubie, w tej samej karcie (w przyszłości: podstrona projektu).
import { RM, bth } from './core';
import { przejscie } from './maszglos';

const PROJ_COL = { VE: [63, 240, 255], WR: [124, 255, 107], RM: [255, 179, 71], MC: [255, 79, 216], SD: [180, 140, 255], GJ: [255, 210, 63] };
export const PROJECT_KEYS = { A: 'VE', B: 'WR', C: 'RM', D: 'MC', E: 'SD', F: 'GJ' };
const END = { VE: 3750, WR: 3750, RM: 3800, MC: 5850, SD: 5350, GJ: 4650 };
// układ poziomy 320x180 albo pionowy (telefon): szerokość 180, wysokość z proporcji ekranu; sceny skalują się do W i H
function scene(V, cv, W, H, portrait) {
const PR = { VE: { cmd: 'OPEN VISUAL-ECHOES', rows: ['VISUAL', 'ECHOES 2.0'], col: [63, 240, 255] }, WR: { cmd: 'OPEN WIKIROOMS', rows: ['WIKI', 'ROOMS'], offs: [1, 4], col: [124, 255, 107] },
    RM: { cmd: 'OPEN REMUZ.IO', rows: ['REMUZ.IO'], col: [255, 179, 71] }, MC: { cmd: 'OPEN MUSICCLUBAPP', rows: ['MUSIC', 'CLUB', 'APP'], col: [255, 79, 216] },
    SD: { cmd: 'OPEN SHADOWDETECTION', rows: ['SHADOW', 'DETECTION'], col: [180, 140, 255] }, GJ: { cmd: 'OPEN GAMEINJAVA', rows: ['GAME', 'IN', 'JAVA'], col: [255, 210, 63] } }[V];
  const FT = `A 0111010001100011111110001100011000110001|B 1111010001100011111010001100011000111110|C 0111010001100001000010000100001000101110|D 1111010001100011000110001100011000111110|E 1111110000100001111010000100001000011111|F 1111110000100001111010000100001000010000|G 0111010001100001011110001100011000101111|H 1000110001100011111110001100011000110001|I 0111000100001000010000100001000010001110|J 0011100010000100001000010100101001001100|K 1000110010101001100011000101001001010001|L 1000010000100001000010000100001000011111|M 1000111011101011010110001100011000110001|N 1000111001101011001110001100011000110001|O 0111010001100011000110001100011000101110|P 1111010001100011111010000100001000010000|Q 0111010001100011000110001101011001001101|R 1111010001100011111010100100101000110001|S 0111110000100000111000001000010000111110|T 1111100100001000010000100001000010000100|U 1000110001100011000110001100011000101110|V 1000110001100011000110001100010101000100|W 1000110001100011000110101101011010101010|X 1000110001010100010001010100011000110001|Y 1000110001010100010000100001000010000100|Z 1111100001000100010001000100001000011111|0 0111010001100111010111001100011000101110|1 0010001100001000010000100001000010001110|2 0111010001000010001000100010001000011111|. 0000000000000000000000000000000110001100|: 0000001100011000000000000011000110000000|- 0000000000000001111100000000000000000000|# 0101001010111110101011111010100101000000|$ 0010001111101000111000101111100010000000|% 1100011001000100010001000100110001100000|& 0110010010101000100010101100101001001101|@ 0111010001101111010110111100001000001110|< 0001000100010001000000010000010000010000|> 0100000100000100000100010001000100000000|/ 0000100010000100010001000010001000010000|= 0000000000111110000011111000000000000000|+ 0000000100001001111100100001000000000000|* 0000000100101010111010101001000000000000|~ 0000000000010001010100010000000000000000|? 0111010001000010001000100001000000000100|_ 0000000000000000000000000000000000011111`;
  const FONT = {}; FT.split('|').forEach(e => { FONT[e[0]] = e.slice(2); });
  Object.entries({ 3: '01110 10001 00001 00110 00001 10001 01110', 4: '00010 00110 01010 10010 11111 00010 00010', 5: '11111 10000 11110 00001 00001 10001 01110', 6: '01110 10000 11110 10001 10001 10001 01110', 7: '11111 00001 00010 00100 01000 01000 01000', 8: '01110 10001 10001 01110 10001 10001 01110', 9: '01110 10001 10001 01111 00001 00001 01110' }).forEach(([c, g]) => { FONT[c] = g.replaceAll(' ', '') + '00000'; });
  const SCR = '#$%&@01<>/=+*?X';
  const hsh = (a, b, c = 0) => { let h = (a * 374761393 + b * 668265263 + c * 2147483647) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
  const B4 = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5], bay = (x, y) => (B4[((y & 3) << 2) | (x & 3)] + .5) / 16;
  const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v)), seg = (t, a, b) => cl((t - a) / (b - a)), ease = k => k * k * (3 - 2 * k);
  const cx = cv.getContext('2d'), low = document.createElement('canvas'); low.width = W; low.height = H;
  const lx = low.getContext('2d'), img = lx.createImageData(W, H), D = new Uint32Array(img.data.buffer);
  const pack = (r, g, b) => (255 << 24) | (Math.min(255, b) << 16) | (Math.min(255, g) << 8) | Math.min(255, r);
  // rampa koloru projektu: 0 czerń … 1 kolor … 1.6 prawie biel
  const RAMP = Array.from({ length: 9 }, (_, i) => { const k = i / 5; const c = PR.col.map(v => k <= 1 ? v * k : v + (255 - v) * (k - 1) / .8); return pack(...c.map(Math.round)); });
  const GREY = [pack(10, 10, 14), pack(34, 36, 46), pack(64, 67, 82), pack(110, 114, 130), pack(220, 222, 230)];
  const ramp = (k, x, y) => { const f = cl(k, 0, 1.6) * 5, i = Math.floor(f); return RAMP[Math.min(8, i + (f - i > bay(x, y) ? 1 : 0))]; };
  const ps = (x, y, c) => { x |= 0; y |= 0; if (x >= 0 && y >= 0 && x < W && y < H) D[y * W + x] = c; };
  const fill = (x, y, w, h, c) => { for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) ps(x + i, y + j, c); };
  const glyph = (ch, x, y, c, s = 1, clip = null, a = 1) => { const g = FONT[ch]; if (!g) return; for (let r = 0; r < 8; r++) for (let q = 0; q < 5; q++) if (g[r * 5 + q] === '1')
    for (let j = 0; j < s; j++) for (let i = 0; i < s; i++) { const X = x + q * s + i, Y = y + r * s + j; if (clip && (Y < clip[0] || Y >= clip[1])) continue; if (a < 1 && bay(X, Y) > a) continue; ps(X, Y, c); } };
  const text = (s, x, y, c, k = 1) => [...s].forEach((ch, i) => glyph(ch, x + i * 6 * k, y, c, k));
  // siatka 10x10: komórki 14x16, znaki 5x7 w skali 2
  const N = 10, CW = portrait ? 16 : 14, CH = portrait ? 20 : 16, GX = (W - N * CW) / 2, GY = portrait ? Math.round((H - N * CH) / 2) + 8 : 18, CX = W / 2, CY = GY + N * CH / 2, SX = W / 320, SY = H / 180, RMAX = Math.hypot(W / 2, H / 2) * 1.05 + 10;
  const target = Array.from({ length: N }, (_, r) => Array.from({ length: N }, (_, q) => { const k = r - Math.floor((N - PR.rows.length) / 2), row = PR.rows[k];
    if (row !== undefined) { const off = PR.offs ? PR.offs[k] : Math.floor((N - row.length) / 2), ch = row[q - off]; if (ch && ch !== ' ') return { ch, name: true }; }
    const v = (Math.sin(q * .7 + r * .4) + Math.sin((q - r) * .5)) / 4 + .5; return { ch: null, v, name: false }; }));
  const cxy = (r, q) => [GX + q * CW + 2, GY + r * CH + 1];
  // komórka gotowa: nazwa jasno na ciemnym polu, reszta to ditherowane kafle w kolorze projektu
  function done(r, q, fl = false, k = 1) { const [x, y] = cxy(r, q), T = target[r][q];
    if (T.name) { fill(x - 2, y - 1, CW, CH, ramp(.18 * k, 0, 0)); glyph(T.ch, x, y - 1, fl ? RAMP[8] : ramp(1.15 * k, x, y), 2); }
    else for (let j = 0; j < CH - 2; j++) for (let i = 0; i < CW - 2; i++) ps(x - 1 + i, y + j, fl ? RAMP[7] : ramp((.12 + T.v * .4) * k * (1 - j / 40), x + i, y + j)); }
  // bęben: znaki przewijają się w pionie wewnątrz komórki, po zatrzymaniu odbicie o piksel
  function drum(r, q, t, stop, sp = .02, col = GREY[2]) { const [x, y] = cxy(r, q), clip = [y - 1, y - 1 + CH];
    if (t < stop) { const p = t * sp + hsh(r, q) * 9, i = Math.floor(p), f = p - i; for (const k of [0, 1]) glyph(SCR[Math.floor(hsh(r * 10 + q, i + k) * SCR.length)], x, y - 1 + Math.round((f - k) * CH), col, 2, clip); return; }
    const u = t - stop, b = u < 240 ? Math.round(Math.sin(u / 40) * Math.exp(-u / 80) * 3) : 0; const T = target[r][q];
    if (T.name) { fill(x - 2, y - 1, CW, CH, ramp(.18, 0, 0)); glyph(T.ch, x, y - 1 + b, u < 90 ? RAMP[8] : ramp(1.15, x, y), 2, clip); } else done(r, q, u < 90); }
  const all = f => { for (let r = 0; r < N; r++) for (let q = 0; q < N; q++) f(r, q, target[r][q]); };
  const frame = a => { if (a <= 0) return; const c = ramp(.55 * a, 0, 0), c2 = ramp(.22 * a, 0, 0); for (let i = -4; i < N * CW + 4; i++) { ps(GX + i, GY - 4, c); ps(GX + i, GY + N * CH + 3, c); if (i % 2 === 0) { ps(GX + i, GY - 6, c2); ps(GX + i, GY + N * CH + 5, c2); } }
    for (let j = -4; j < N * CH + 4; j++) { ps(GX - 4, GY + j, c); ps(GX + N * CW + 3, GY + j, c); if (j % 2 === 0) { ps(GX - 6, GY + j, c2); ps(GX + N * CW + 5, GY + j, c2); } } };
  const term = t => { text('GOSC@MASZYNOLOGIA:~/PROJEKTY$', 4, 3, pack(255, 58, 58)); const s = PR.cmd, n = Math.floor(seg(t, 0, 420) * s.length), tx = portrait ? 4 : 184, ty = portrait ? 14 : 3; text(s.slice(0, n), tx, ty, GREY[4]); if ((t / 250 | 0) % 2) fill(tx + n * 6, ty, 5, 7, GREY[4]); };
  // strona projektu: rozpuszcza się progiem Bayera
  const page = a => { for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (bay(x, y) < a * 1.05) D[y * W + x] = ramp(.1 + .05 * Math.sin(y / 3), x, y);
    if (a > .5) { const lines = portrait ? PR.rows : [PR.rows.join(' ')], mx = Math.max(...lines.map(l => l.length)), k = portrait ? Math.max(1, Math.min(3, Math.floor((W - 8) / (mx * 6)))) : mx > 13 ? 2 : 3, lh = 8 * k + 5, y0 = Math.round(H / 2 - lines.length * lh / 2 - (portrait ? 8 : 0));
      lines.forEach((l, i) => text(l, (W - l.length * 6 * k) / 2, y0 + i * lh, ramp(1.2, 0, 0), k)); text('> GITHUB', (W - 8 * 6) / 2, y0 + lines.length * lh + 8, GREY[3]); } };
  // Karcianka (GJ): kwadratowe karty jak w grze (cena, moc, atak, życie) i dwie wieże. Stwory narysowane od nowa: # jasno, + średnio, o ciemno
  const KW = 32, KH = 34, STWORY = V !== 'GJ' ? [] : [
    ['.....##.....', '.....##..#..', '...++++..#..', '..+####+.#..', '..#.##.#.#..', '..#.##.###..', '....##...#..', '....##......', '...#..#.....', '...#..#.....', '..##..##....', '............'],        // miecznik
    ['.....##.....', '..#..##..#..', '.#.######.#.', '#..#+##+#..#', '..########..', '##.######.##', '..#.####.#..', '.#..#..#..#.', '#..#....#..#', '...#....#...', '..#......#..', '............'],        // pająk
    ['...######...', '..########..', '.##########.', '.##oo##oo##.', '.##oo##oo##.', '.####oo####.', '..###oo###..', '...######...', '...#.##.#...', '...#.##.#...', '...######...', '............'],        // czaszka
    ['....####....', '...######...', '..##o##o##..', '..##o##o##..', '..########..', '..###oo###..', '..########..', '..########..', '..########..', '..##.##.##..', '..#..#...#..', '............'],        // duch
    ['..#..##..#..', '..##.##.##..', '..########..', '..+######+..', '...##oo##...', '...######...', '..+++##+++..', '.+++####+++.', '.++++##++++.', '.++++##++++.', '++++.##.++++', '............'],        // król w płaszczu
    ['............', '....++++....', '..++####++..', '.+###oo###+.', '+###o##o###+', '+###o##o###+', '.+###oo###+.', '..++####++..', '....++++....', '...#.#..#...', '..#..#...#..', '............'],        // oko
    ['..##........', '.##.#.......', '.#..#..#....', '.##.#.##....', '..###.#.....', '...####.....', '....###.....', '...#####....', '..#######...', '..########..', '...######.##', '.........##.'],        // wąż
    ['.#........#.', '.##......##.', '.###....###.', '..########..', '..#oo##oo#..', '..########..', '...######...', '...#o##o#...', '....####....', '...++++++...', '..++++++++..', '............'],        // demon
    ['..##....##..', '.####..####.', '############', '############', '#####++#####', '.####++####.', '.##########.', '..########..', '...######...', '....####....', '.....##.....', '............'],        // serce
    ['....####....', '...#....#...', '..#.####.#..', '..#.#oo#.#..', '..#.####.#..', '.##########.', '.#.######.#.', '##.##++##.##', '##.######.##', '...##..##...', '...##..##...', '..###..###..'] ];      // golem
  const nowa = f => { const a = new Uint32Array(KW * KH), P = (x, y, k) => { if (x >= 0 && y >= 0 && x < KW && y < KH) a[y * KW + x] = k ? ramp(k, x, y) : GREY[0]; }; f(P); return a; };
  const znak = (P, ch, x, y, k, s = 1) => { const g = FONT[ch]; if (g) for (let i = 0; i < 40; i++) if (g[i] === '1') for (let q = 0; q < s * s; q++) P(x + i % 5 * s + q % s, y + (i / 5 | 0) * s + (q / s | 0), k); };
  const rama = (P, k, tlo) => { for (let y = 0; y < KH; y++) for (let x = 0; x < KW; x++) { const b = Math.min(x, y, KW - 1 - x, KH - 1 - y), rog = (x === 0 || x === KW - 1) && (y === 0 || y === KH - 1); P(x, y, rog ? 0 : b === 0 ? k : b === 1 ? 0 : b === 2 ? k * .55 : tlo(x, y)); } };
  const REWERS = nowa(P => { rama(P, .9, () => .12); for (let y = 4; y < KH - 4; y++) for (let x = 4; x < KW - 4; x++) { const g = 16 + (y < 13 ? 5 : y > 20 ? -5 : 0) - (y % 4 < 2 ? 1 : 0); P(x, y, x < g ? .28 : x > g ? .8 : 0); } for (let i = 0; i < 3; i++) for (let q = 0; q < 4; q++) { P(6 + i * 4 + q % 2, KH - 8 + (q >> 1), .9); P(18 + i * 4 + q % 2, 6 + (q >> 1), .15); } });      // dwa królestwa zazębione jak na ikonie gry
  const STAT = ['342', '122', '795', '324', '775', '433', '543', '892', '111', '948'];                                    // cena, atak, życie
  const AWERS = STWORY.map((R, n) => { const obcy = n % 5 > 2 || n === 7, k = obcy ? .62 : 1.05; return nowa(P => { rama(P, obcy ? .5 : 1.1, (x, y) => (Math.hypot((x - 15.5) / 11, (y - 16) / 12) < 1 ? .3 : .14) * (obcy ? .8 : 1));
    R.forEach((w, y) => [...w].forEach((c, x) => { if (c === '.') return; const X = (obcy ? 11 - x : x) + 10, Y = y + 11; P(X, Y, c === '#' ? k * 1.2 : c === '+' ? k * .75 : 0); }));
    const [c, a, h] = STAT[n]; znak(P, c, 4, 4, k * 1.3); for (let i = 0; i < 4; i++) { P(24 + i, 7 - i, k); P(24 + i, 7 + i - 3 + 0, k * .7); }                                                            // cena i znak mocy
    znak(P, a, 4, KH - 11, k * 1.3); for (let i = 0; i < 4; i++) P(10 + i, KH - 6 - i, k); P(10, KH - 8, k); P(12, KH - 5, k);                                                              // atak z mieczem
    znak(P, h, KW - 9, KH - 11, k * 1.3); for (const [x, y] of [[0, 0], [2, 0], [0, 1], [1, 1], [2, 1], [1, 2]]) P(KW - 13 + x, KH - 9 + y, k); }); });                                       // życie z sercem
  const LITERY = V === 'GJ' ? [...PR.rows.join('')].map(ch => nowa(P => { rama(P, 1.2, () => .2); znak(P, ch, 11, 10, 1.45, 2); })) : [];
  // karta na ekranie: sx to zwężenie przy odwracaniu, kat obrót w locie, jas = 1 błysk, przez < 1 przezroczystość ditherem
  const karta = (T, X, Y, sx = 1, kat = 0, jas = 0, przez = 1) => { X = Math.round(X); Y = Math.round(Y); if (sx < .06) sx = .06; const c = Math.cos(kat), s = Math.sin(kat), r = kat ? 24 : 18; for (let y = -r; y < r; y++) for (let x = -r; x < r; x++) { const xx = x + .5, yy = y + .5, u = Math.floor((xx * c + yy * s) / sx + KW / 2), v = Math.floor(-xx * s + yy * c + KH / 2); if (u < 0 || v < 0 || u >= KW || v >= KH || (przez < 1 && bay(X + x, Y + y) > przez)) continue; const q = T[v * KW + u]; ps(X + x, Y + y, jas && q !== GREY[0] ? RAMP[8] : q); } };
  const rozprysk = (T, X, Y, q, dx, dy) => { for (let b = 0; b < 5; b++) for (let a = 0; a < 4; a++) { const h = hsh(a, b, 5), vx = (a - 1.5) * 34 + dx * 70 * h, vy = (b - 2) * 26 + dy * 50 * h - 24, ox = Math.round(X - 16 + a * 8 + vx * q), oy = Math.round(Y - 17 + b * 7 + vy * q + 260 * q * q); for (let y = 0; y < 7; y++) for (let x = 0; x < 8; x++) if (b * 7 + y < KH && bay(ox + x, oy + y) > q * 2.1 - .1) ps(ox + x, oy + y, q < .035 ? RAMP[8] : T[(b * 7 + y) * KW + a * 8 + x]); } };
  // wieża gracza (m < 0: nasza, jaśniejsza) i przeciwnika; wyrasta z ziemi, w oknach światło, nad nią tarcze, które ubywają po ciosie
  const wieza = (t, [x0, y0, w, h, m]) => { const a = ease(seg(t, 300, 900)); if (!a || h < 30) return; const nasza = portrait ? m > 0 : m < 0, k = nasza ? 1 : .55, cel = !nasza && t > 2880, tr = cel && t < 3130 ? ((t / 40 | 0) % 2) * 3 - 1 : 0, ww = portrait ? Math.min(120, w - 20) : 46, X = Math.round((portrait ? x0 + (w - ww) / 2 : nasza ? x0 : x0 + w - ww) + tr), dol = y0 + h, wys = Math.round((h - 16) * a), gora = dol - wys;
    const hy = 12, mur = (x, y) => { const rz = (y - gora) / 7 | 0, u = x - X + (rz % 2) * 6; return (y - gora) % 7 === 0 || u % 12 === 0; };
    for (let y = gora; y < dol; y++) for (let x = X; x < X + ww; x++) { const i = x - X, gl = y - gora < hy, wc = gl ? 0 : 4; if (i < wc || i >= ww - wc) continue; if (y - gora < 6 && (i / (ww / 7) | 0) % 2) continue;      // blanki szersze od trzonu
      const kra = i === wc || i === ww - wc - 1 || y === gora || (gl && y - gora === hy - 1), sw = nasza ? i / ww : 1 - i / ww; let v = kra ? .85 : mur(x, y) ? .1 : .24 + .2 * sw; if (cel && Math.hypot(i - (nasza ? ww : portrait ? ww * .35 : 0), y - (portrait ? dol : 62)) < 11 + 4 * hsh(x >> 1, y >> 1)) { ps(x, y, GREY[0]); continue; } ps(x, y, ramp(v * k, x, y)); }
    const okna = portrait ? [[.25, .5], [.5, .5], [.75, .5]] : [[.35, .3], [.65, .3], [.5, .52]]; for (const [ox, oy] of okna) { const wx = Math.round(X + ww * ox - 2), wy = Math.round(gora + (h - 16) * oy); if (wy + 9 < dol && !(cel && !portrait && oy < .4 && ox < .5)) { fill(wx - 1, wy - 1, 7, 10, GREY[0]); const g = ((t / 160 | 0) + (wx & 3)) % 5 ? 1.25 : .95; fill(wx, wy, 5, 8, ramp(g * (nasza ? 1 : .8), 0, 0)); ps(wx, wy, GREY[0]); ps(wx + 4, wy, GREY[0]); } }
    if (!portrait) { const bx = X + ww / 2 - 6; for (let y = 0; y < 18; y++) for (let x = 0; x < 13; x++) if (Math.hypot(x - 6, Math.min(0, y - 6)) < 6.5) ps(bx + x, dol - 18 + y, x % 4 === 0 || y % 6 === 0 ? ramp(.4 * k, 0, 0) : GREY[0]); }
    if (a === 1) for (let i = 0; i < 3; i++) { const sx = Math.round(X + ww / 2 - 17 + i * 12), sy = gora - 11, pada = cel && i === 2; if (pada && t > 3100) continue; for (let y = 0; y < 9; y++) for (let x = 0; x < 9; x++) { const g = y < 5 ? 4 : 8 - y; if (Math.abs(x - 4) <= g) ps(sx + x, sy + y, pada ? RAMP[8] : Math.abs(x - 4) === g || !y || x === 4 ? ramp(1.1 * k, 0, 0) : ramp(.35 * k, 0, 0)); } } };
  // Boki kadru (po lewej i prawej siatki, na telefonie nad nią i pod nią): każdy projekt ma tam własny, spokojniejszy ruch w swoim kolorze. Rysowane pod sceną, więc jej efekty przechodzą po wierzchu.
  // Pole: x, y, szerokość, wysokość, m: strona (-1 pierwsza, 1 druga). Lewe i prawe pole to lustro (mx).
  const FY = GY - 6, FB = GY + N * CH + 6, POLA = portrait ? [[6, 28, W - 12, FY - 36, -1], [6, FB + 8, W - 12, H - FB - 16, 1]] : [[6, 16, GX - 18, H - 24, -1], [GX + N * CW + 12, 16, GX - 18, H - 24, 1]];
  const lab = {};                                                                        // labirynt WikiRooms: rosnące drzewo przejść, liczone raz na pole
  const labirynt = (w, h, s) => { const id = w + 'x' + h + s; if (lab[id]) return lab[id]; const vis = new Uint8Array(w * h), st = [s > 0 ? 0 : w - 1], o = []; vis[st[0]] = 1; let n = s * 7 + 11;
    while (st.length) { const c = st[st.length - 1], x = c % w, y = c / w | 0, d = [[1, 0], [-1, 0], [0, 1], [0, -1]].filter(([a, b]) => x + a >= 0 && x + a < w && y + b >= 0 && y + b < h && !vis[(y + b) * w + x + a]); if (!d.length) { st.pop(); continue; }
      const [a, b] = d[Math.floor(hsh(n++, 3) * d.length)], q = (y + b) * w + x + a; vis[q] = 1; o.push([x, y, x + a, y + b, st.length]); st.push(q); } return (lab[id] = o); };
  const BOK = {
    // oscylogram: pionowa linia (na telefonie pozioma), którą wybrzusza przechodząca fala sonaru, a za nią trzy cichnące echa
    VE(t, [x0, y0, w, h, m]) { const a = seg(t, 450, 900), n = portrait ? w : h, mid = portrait ? y0 + h / 2 : x0 + w / 2, A = (portrait ? h : w) * .42;
      for (let e = 3; e >= 0; e--) for (let i = 0; i < n * a; i++) { const px = portrait ? x0 + i : 0, py = portrait ? 0 : y0 + i, dc = portrait ? Math.hypot(px - CX, mid - CY) : Math.hypot(mid - CX, py - CY); let v = 0;
        for (const p of [650, 1250, 1850]) { const u = (t - e * 90 - p) * .1 - dc; if (u > -14) v += Math.sin(u * .42) * Math.exp(-Math.max(0, u) / 26) * Math.min(1, (u + 14) / 14); }
        v += Math.sin(i * .9 + t / 40) * .05; const s = mid - m * (e * 5 - 6) + v * A * (1 - e * .16), k = [1.05, .5, .3, .17][e]; if (portrait) { ps(px, s, ramp(k, px, s)); if (!e) ps(px, s + 1, ramp(.45, px, s)); } else { ps(s, py, ramp(k, s, py)); if (!e) ps(s + 1, py, ramp(.45, s, py)); } }
      for (let i = 0; i <= n * a; i += 12) { const L = i % 48 ? 2 : 5; for (let j = 0; j < L; j++) portrait ? ps(x0 + i, m < 0 ? y0 + j : y0 + h - 1 - j, GREY[2]) : ps(m < 0 ? x0 + j : x0 + w - 1 - j, y0 + i, GREY[2]); } },
    // plan domu bez końca: labirynt korytarzy wyrasta z boku, a po świeżo narysowanym przejściu biegnie światło
    WR(t, [x0, y0, w, h, m]) { const S = 8, lw = w / S | 0, lh = h / S | 0, o = labirynt(lw, lh, m), ox = x0 + (w - lw * S) / 2 | 0, oy = y0 + (h - lh * S) / 2 | 0, n = seg(t, 550, 3000) * o.length, c = v => v * S + S / 2;
      for (let i = 0; i < n; i++) { const [a, b, d, e] = o[i], sw = 1 - (n - i) / 14; for (let j = -1; j <= S; j++) for (let q = -1; q <= 1; q++) { const X = ox + c(a) + (d - a) * j + (e - b) * q, Y = oy + c(b) + (e - b) * j + (d - a) * q; ps(X, Y, q ? ramp(sw > 0 ? .5 + sw * .8 : .3, X, Y) : ramp(sw > 0 ? 1.3 * sw : .06, X, Y)); } }
      for (let i = 0; i < n; i++) if (hsh(i, 9, m) < .09) { const [, , d, e] = o[i], X = ox + c(d), Y = oy + c(e); fill(X - 1, Y - 1, 3, 3, ramp(.55 + .35 * Math.sin(t / 160 + i), X, Y)); } },
    // dwie kolumny głośnikowe: membrany idą w rytm (ta sama stopa co w ścieżce, 471 ms), a po uderzeniu rozchodzi się od nich obręcz
    RM(t, [x0, y0, w, h, m]) { const a = seg(t, 420, 800); if (!a) return; const bt = ((t - 471) % 471) / 471, B = t < 471 ? 0 : Math.exp(-bt * 5), n = 2, L = portrait ? w / n : w, K = portrait ? h : h / n, R = Math.min(L, K) * .4;
      for (let g = 0; g < n; g++) { const cx0 = portrait ? x0 + L * (g + .5) : x0 + w / 2, cy0 = portrait ? y0 + h / 2 : y0 + K * (g + .5), r1 = R * (g ? 1 : .8), hx = Math.floor(L / 2) - 2, hy = Math.floor(K / 2) - 2;
        for (let y = -hy; y <= hy; y++) for (let x = -hx; x <= hx; x++) { const X = cx0 + x, Y = cy0 + y, d = Math.hypot(x, y); if (bay(X | 0, Y | 0) > a) continue; let k = Math.abs(x) >= hx - .5 || Math.abs(y) >= hy - .5 ? .5 : .05;
          if (d < r1 * 1.08) { const q = d / r1; k = q > 1 ? .75 : q > .84 ? .22 : q > .34 ? .18 + .34 * (1 - q) + B * .5 * (1 - Math.abs(q - (.35 + bt * 1.1)) * 3) : .5 + B * .75 + (x < 0 && y < 0 ? .12 : 0); } else if (B > .05 && Math.abs(d - r1 * (1.05 + bt * .7)) < 1) k = .55 * B;
          if (Math.hypot(Math.abs(x) - hx + 4, Math.abs(y) - hy + 4) < 1.3) k = .8; ps(X, Y, ramp(k, X | 0, Y | 0)); } } },
    // reflektory klubu z górnych rogów: snopy z ditherem wahają się w przeciwne strony i gasną, gdy płyta zwalnia; po rozświetleniu liter wracają
    MC(t) { const on = seg(t, 300, 900) * (1 - .8 * seg(t, 2600, 3300)) + .8 * seg(t, 3700, 4500) * (1 - seg(t, 4900, 5300)); if (on <= 0) return;
      for (const m of [-1, 1]) for (let j = 0; j < 2; j++) { const lx = m < 0 ? (j ? W * .18 : -4) : (j ? W * .82 : W + 4), a = -m * (.28 + j * .2) + Math.sin(t / 620 + j * 2.1 + (m > 0 ? .9 : 0)) * .34, tx = Math.sin(a), ty = Math.cos(a);
        for (let y = 0; y < H * .96; y++) { const cx0 = lx + tx / ty * y, hw = 2 + y * .1; for (let x = Math.max(0, cx0 - hw | 0); x <= Math.min(W - 1, cx0 + hw); x++) { const k = on * .42 * (1 - Math.abs(x - cx0) / hw) * (1 - y / H * .75) * (j ? .7 : 1); if (k > bay(x, y) * .3) D[y * W + x] = ramp(k + .08, x, y); } }
        fill(lx - 3, 0, 7, 3, ramp(1.3 * on, 0, 0)); } },
    // sylwetki stojące po bokach: lampa rzuca za nimi długie cienie (są przeszkodami dla światła), a gdy je mija, wykrywacz obrysowuje je ramką
    SD(t, [x0, y0, w, h, m]) { const n = portrait ? 5 : 3; for (let i = 0; i < n; i++) { const X = portrait ? x0 + w * (i + .5) / n : x0 + w * (.5 + (i - 1) * .26 * (i % 2 ? 0 : 1)) | 0, Y = portrait ? y0 + h * (m < 0 ? .5 : .55) + (i % 2) * 8 : y0 + h * (.2 + i * .31), wy = Math.round(Math.sin(t / 700 + i * 2 + m) * 1.2);
        fill(X - 1 + wy, Y - 11, 4, 4, 1); fill(X - 2, Y - 6, 6, 8, 1); fill(X - 4, Y - 5, 2, 6, 1); fill(X + 4, Y - 5, 2, 6, 1); fill(X - 2, Y + 2, 2, 8, 1); fill(X + 2, Y + 2, 2, 8, 1); (BOK.lud ||= []).push([X, Y, m * 10 + i]); } },
    // żarówki automatu biegną w górę ramion maszyny, po prawej dźwignia; przy jackpocie wszystkie migają, a po bokach sypią się i piętrzą monety
    GJ(t, p) { wieza(t, p); },
  };
  const boki = t => { if (V === 'SD') BOK.lud = null; POLA.forEach((p, i) => { if (V !== 'MC' || !i) BOK[V](t, p); }); };
  const P = {
    // sonar: pikselowe, ditherowane pierścienie echa; komórka zatrzymuje się, gdy przejdzie przez nią pierwsza fala
    VE(t) { const pings = [650, 1250, 1850], sp = .1;
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const d = Math.hypot(x - CX, (y - CY) * 1.1); let I = 0; for (const p of pings) { const R = (t - p) * sp; if (R > 0 && R < RMAX) I = Math.max(I, (1 - Math.abs(d - R) / 9) * (1 - R / RMAX)); }
        if (I > 0) D[y * W + x] = ramp(I * .55, x, y); }
      frame(seg(t, 400, 600)); all((r, q) => { if (t < 420) return; const [x, y] = cxy(r, q), d = Math.hypot(x + 5 - CX, (y + 7 - CY) * 1.1); let near = 0;
        for (const p of pings) near = Math.max(near, 1 - Math.abs((t - p) * sp - d) / 10); drum(r, q, t, 650 + d / sp, .018, near > 0 ? ramp(.4 + near * .9, x, y) : GREY[1]); });
      if (t > 2250 && t < 3000) { const e = seg(t, 2250, 3000); for (const s of [-1, 1]) for (let k = 1; k <= 3; k++) all((r, q, T) => { if (!T.name) return; const [x, y] = cxy(r, q); glyph(T.ch, x + s * k * e * 14, y - 1, ramp(.9 - k * .2, x, y), 2, null, (1 - e) * (1 - k * .22)); }); }
      const ex = seg(t, 2900, 3500); if (ex > 0) for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const d = Math.hypot(x - CX, (y - CY) * 1.1), R = ex * RMAX * 1.4; if (d < R) D[y * W + x] = ramp(.1 + .35 * (Math.floor((R - d) / 8) % 2), x, y); }
      if (t > 3300) page(seg(t, 3300, 3700)); },
    // pokoje: ściany kreślone piksel po pikselu, podłoga w kratkę, na końcu drzwi i snop światła
    WR(t) { frame(seg(t, 400, 600)); const rooms = [[0, 3, 3, 4], [0, 0, 4, 3], [4, 0, 3, 3], [3, 3, 4, 4], [7, 0, 3, 5], [7, 5, 3, 2], [5, 7, 5, 3], [0, 7, 5, 3]];
      rooms.forEach(([rx, ry, rw, rh], i) => { const t0 = 650 + i * 220;
        for (let r = ry; r < ry + rh; r++) for (let q = rx; q < rx + rw; q++) { if (t < 420) continue; if (t > t0 + 150) { const [x, y] = cxy(r, q); for (let j = 0; j < CH; j++) for (let k = 0; k < CW; k++) if (((x + k >> 2) + (y + j >> 2)) % 2) ps(x - 2 + k, y - 1 + j, ramp(.07, 0, 0)); }
          drum(r, q, t, t0 + 150 + (q - rx) * 30, .02, t > t0 ? ramp(.45, 0, 0) : GREY[1]); }
        const k = seg(t, t0, t0 + 160); if (k > 0) { const X0 = GX + rx * CW, Y0 = GY + ry * CH, w = rw * CW - 1, h = rh * CH - 1, per = 2 * (w + h), n = per * k;
          for (let p = 0; p < n; p++) { const [x, y] = p < w ? [X0 + p, Y0] : p < w + h ? [X0 + w, Y0 + p - w] : p < 2 * w + h ? [X0 + w - (p - w - h), Y0 + h] : [X0, Y0 + h - (p - 2 * w - h)]; ps(x, y, ramp(k < 1 ? 1.3 : .7, x, y)); } } });
      const o = ease(seg(t, 2650, 3150)); if (o > 0) { const dw = 30, dh = 52, dx = CX - dw / 2, dy = CY - dh / 2 + 6;
        for (let y = dy - 3; y < dy + dh; y++) for (let x = dx - 3; x < dx + dw + 3; x++) ps(x, y, ramp(.25, x, y));
        for (let y = dy; y < dy + dh; y++) for (let x = dx; x < dx + dw; x++) { const open = Math.abs(x - CX) < o * dw / 2; ps(x, y, open ? RAMP[7] : ramp(.45 + ((x - dx) % 6 === 0 ? -.15 : 0), x, y)); }
        for (let y = dy + dh; y < H; y++) { const sp = (y - dy - dh) * (.4 + o); for (let x = CX - o * dw / 2 - sp; x < CX + o * dw / 2 + sp; x++) { const f = 1 - (y - dy - dh) / 70; if (bay(x, y) < f * o) ps(x, y, ramp(1.1, x, y)); } } }
      const z = seg(t, 3100, 3450); if (z > 0) for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (Math.abs(x - CX) < z * W * .56 * (1 - bay(x, y) * .3) && Math.abs(y - CY) < z * H * .67) D[y * W + x] = ramp(1.2, x, y);
      if (t > 3350) page(seg(t, 3350, 3700)); },
    // korektor: kolumny LED skaczą w rytm i po kolei blokują się w nazwę; potem analizator rozchodzi się od siatki na cały ekran i rośnie do pełna
    RM(t) { frame(seg(t, 400, 600)); const sp = seg(t, 2500, 3500);
      const nb = 40, bw = W / nb; if (sp > 0) for (let i = 0; i < nb; i++) { const xc = i * bw, dc = Math.abs(xc + bw / 2 - CX) / CX, on = cl(sp * 2.2 - dc * 1.2); if (on <= 0) continue;
        const lvl = cl(Math.abs(Math.sin(t / 130 + i * .7)) * .55 + sp * .9) * (H - 16) * on; for (let y = H - 2; y > H - 2 - lvl; y -= 3) for (let x = xc + 1; x < xc + bw - 1; x++) ps(x, y, ramp(.25 + (H - y) / H * 1.0, x, y)); }
      all((r, q) => { if (t < 420) return; const lock = 1000 + q * 120, [x, y] = cxy(r, q);
        if (t >= lock) { fill(x - 2, y - 1, CW, CH, GREY[0]); return drum(r, q, t, lock); }
        const lvl = Math.abs(Math.sin(t / 150 + q * .9)) * N; fill(x - 2, y - 1, CW, CH, GREY[0]);
        if (N - 1 - r < lvl) { const k = 1 - r / N; for (let j = 0; j < CH - 3; j += 3) fill(x - 1, y + j, CW - 2, 2, ramp(.35 + k * .9, x, y + j)); }
        else glyph(SCR[Math.floor(hsh(r * 10 + q, t / 45 | 0) * SCR.length)], x, y - 1, GREY[1], 2); });
      frame(seg(t, 400, 600)); if (t > 3400) page(seg(t, 3400, 3800)); },
    // płyta winylowa 3D (płaskie cieniowanie jak na PlayStation) nad szachownicą Amigi: wiruje i tańczy, powoli zwalnia;
    // napis biegnie wokół płyty, rozsypane litery zjeżdżają się na miejsce i rozświetlają po kolei jak kula disco; na końcu najazd
    MC(t) { const spin = 420, stop = 3300, sk = seg(t, spin, stop), th = Math.PI * 2 * 5 * (1 - (1 - sk) ** 2), live = 1 - ease(seg(t, 2400, stop));
      const tilt = .9 + Math.sin(t / 520) * .18 * live - .5 * ease(seg(t, 2600, 3600)), wob = Math.sin(t / 380) * .14 * live;
      const zoom = 1 + Math.pow(seg(t, 4700, 5600), 2.2) * 9, R = (portrait ? 78 : 66) * zoom, HZ = CY - 2;
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        if (y < HZ) { const b = Math.floor((y + t / 60) / 8) % 5; D[y * W + x] = ramp(.04 + b * .025, x, y); continue; }
        const z = 50 / (y - HZ + .5), u = (x - CX) * z / 34, v = z * 1.45 + t / 900, fog = cl(1 - z / 14);
        D[y * W + x] = ((Math.floor(u) + Math.floor(v)) & 1) ? ramp(.42 * fog, x, y) : ramp(.05 * fog, x, y); }
      boki(t); const join = ease(seg(t, 2800, 3700)), TXT = 'MUSIC*CLUB*APP*MUSIC*CLUB*APP*', n = TXT.length, CIRC = n * 6;
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const sx = (x - CX) / R, sy0 = (y - CY + 8) / R, ct = Math.cos(tilt) || .01, sy = (sy0 - sx * wob) / ct;
        const per = 1 + sy * Math.sin(tilt) * .25, u = sx / per, v = sy / per, rr = Math.hypot(u, v); if (rr > 1) continue;
        const a = ((Math.atan2(v, u) - th) % (2 * Math.PI) + 4 * Math.PI) % (2 * Math.PI);
        if (rr < .3) { D[y * W + x] = rr < .035 ? GREY[0] : ramp(rr > .26 ? .3 : .75 - rr + (Math.floor(rr * 30) % 3 ? 0 : .12), x, y); continue; }
        // pierścień z napisem (r .58–.82): wiersz glifu z promienia, kolumna z kąta
        if (rr > .58 && rr < .82) { const gy = Math.floor((.82 - rr) / .24 * 8), sPos = a / (2 * Math.PI) * CIRC; let on = false, lit = 0;
          for (let i = 0; i < n; i++) { const c0 = i * 6 + (1 - join) * (hsh(i, 5) - .5) * 40; let gx = Math.floor(sPos - c0); if (gx < -CIRC / 2) gx += CIRC; if (gx < 0 || gx >= 5) continue;
            const ch = TXT[i] === '*' ? '*' : join > hsh(i, 2) * .8 + .15 ? TXT[i] : SCR[Math.floor(hsh(i, t / 90 | 0) * SCR.length)], g = FONT[ch], dy = Math.round((1 - join) * (hsh(i, 8) - .5) * 6);
            if (g && gy - dy >= 0 && gy - dy < 8 && g[(gy - dy) * 5 + gx] === '1') { on = true; lit = cl((t - 3700 - (i % 15) * 70) / 120); } }
          if (on) { D[y * W + x] = lit > 0 ? (hsh(x, y, t / 80 | 0) < .12 * lit ? pack(255, 255, 255) : ramp(.7 + lit * .8, x, y)) : ramp(.35 + join * .2, x, y); continue; } }
        const groove = (Math.floor(rr * 46) % 2) * .05, spec = Math.max(0, Math.cos((Math.atan2(v, u) - .8) * 2)) ** 8 * .5;
        D[y * W + x] = spec > .08 ? ramp(spec * 1.2, x, y) : rr > .97 ? GREY[2] : pack(14 + groove * 300, 12 + groove * 200, 20 + groove * 300); }
      // kula disco: po rozświetleniu po tle krążą jasne plamki
      const dl = seg(t, 3900, 4300); if (dl > 0) for (let k = 0; k < 26; k++) { const a = hsh(k, 1) * 6.28 + t / 1100 * (k % 2 ? 1 : -1), rr = 60 + hsh(k, 2) * 120, X = CX + Math.cos(a) * rr * 1.4 * SX, Y = CY + Math.sin(a) * rr * .6 * SY;
        if (Math.hypot((X - CX) / R, (Y - CY) / R) < 1) continue; fill(X - 1, Y, 3, 1, ramp(1.2 * dl, 0, 0)); fill(X, Y - 1, 1, 3, ramp(1.2 * dl, 0, 0)); }
      if (t > 5400) page(seg(t, 5400, 5800)); term(t); },
    // cienie: lampa powoli okrąża siatkę zgodnie z ruchem wskazówek zegara; każdy znak rzuca długi pikselowy cień, a komórki, nad którymi
    // przejdzie światło, odszyfrowują się; po pełnym okrążeniu lampa schodzi na środek, rozświetla się i zalewa ekran (przejście)
    SD(t) { const orb = seg(t, 500, 3700), a = -Math.PI / 2 + orb * Math.PI * 2, mid = ease(seg(t, 3800, 4400)), fl = seg(t, 4400, 5000);
      const rxo = portrait ? W * .62 : W * .4, ryo = portrait ? H * .6 : H * .66,   // orbita poza ramką siatki (u góry i u dołu nawet poza ekranem); do środka lampa schodzi dopiero na końcu
        Lx = CX + Math.cos(a) * rxo * (1 - mid), Ly = CY + Math.sin(a) * ryo * (1 - mid), occ = new Uint8Array(W * H); D.fill(0);
      all((r, q, T) => { if (t < 420) return; const [x, y] = cxy(r, q), ca = Math.atan2(y + 7 - CY, x + 5 - CX); let da = ((ca - (-Math.PI / 2)) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI);
        T.lk = T.lk || (t > 500 && (orb * 2 * Math.PI > da + .25 || orb >= 1) ? t : 0);
        if (T.lk) { if (T.name) glyph(T.ch, x, y - 1, 1, 2); else if (T.v > .62) fill(x + 2, y + 3, 6, 8, 1); } else glyph(SCR[Math.floor(hsh(r * 10 + q, t / 50 | 0) * SCR.length)], x, y - 1, 1, 2); });
      if (t > 300) boki(t); for (let i = 0; i < W * H; i++) occ[i] = D[i] ? 1 : 0;
      const I0 = 1 + mid * .4 + fl * 2, RAD = Math.max(200, Math.hypot(W, H) * .55) + fl * 300;
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * W + x, dx = Lx - x, dy = Ly - y, d = Math.hypot(dx, dy) || 1; let I = I0 * Math.max(0, 1 - d / RAD);
        if (!occ[i] && I > 0 && fl < .6) { const n = Math.min(90, d | 0); for (let s = 3; s < n; s += 2) { const X = x + dx * s / d | 0, Y = y + dy * s / d | 0; if (occ[Y * W + X]) { I *= .16 + fl; break; } } }
        D[i] = occ[i] ? ramp(.45 + I * 1.1, x, y) : ramp(I * .55, x, y); }
      all((r, q, T) => { if (T.lk && t - T.lk < 90 && T.name) { const [x, y] = cxy(r, q); glyph(T.ch, x, y - 1, RAMP[8], 2); } });
      if (BOK.lud && fl < .5) for (const [X, Y, id] of BOK.lud) { const d = Math.hypot(Lx - X, Ly - Y), k = cl(1.6 - d / 46) * (1 - mid); if (k <= .15) continue; const r = 15 - Math.round(3 * Math.min(1, k)), c = ramp(.5 + k * .8, 0, 0); for (const a of [-1, 1]) for (const b of [-1, 1]) { for (let i = 0; i < 5; i++) { ps(X + 1 + a * (r - 4 - i + 4), Y + b * r, c); ps(X + 1 + a * r, Y + b * (r - i), c); } } if (k > .7) text('SHADOW', X - 17, Y - r - 9, c); }
      const ls = 2 + Math.round(mid * 2 + fl * 6); fill(Lx - ls, Ly - ls, ls * 2 + 1, ls * 2 + 1, RAMP[8]); fill(Lx - ls - 3, Ly, ls * 2 + 7, 1, RAMP[6]); fill(Lx, Ly - ls - 3, 1, ls * 2 + 7, RAMP[6]);
      frame(seg(t, 400, 600)); term(t); if (t > 4900) page(seg(t, 4900, 5300)); if (t < 400) target.forEach(r => r.forEach(T => T.lk = 0)); },
    GJ(t) {
      const L = portrait ? 48 : 40, D0 = portrait ? 38 : 36, KX = CX, KY = portrait ? CY : 82, TX = portrait ? W - 24 : CX, TY = portrait ? CY : H - 24;      // odstęp torów i pól, środek planszy, talia
      const pole = (l, p) => portrait ? [KX + (l - .5) * L, KY - (p - 2) * D0] : [KX + (p - 2) * D0, KY + (l - .5) * L], dx = portrait ? 0 : 1, dy = portrait ? -1 : 0, wrog = (l, p) => p > 2 || (p === 2 && l === 1);
      const plansza = seg(t, 350, 650) * (1 - seg(t, 3000, 3250));
      if (plansza > 0) for (let l = 0; l < 2; l++) for (let p = 0; p < 5; p++) { if (seg(t, 350 + p * 50, 450 + p * 50) < 1) continue; const [x, y] = pole(l, p), c = ramp(.42 * plansza, 0, 0); for (let i = -16; i < 16; i++) if (i & 2) { ps(x + i, y - 17, c); ps(x + i, y + 16, c); ps(x - 16, y + i, c); ps(x + 15, y + i, c); } }
      // talia: ubywa kart, gdy się rozdają, i rośnie, gdy wracają
      const talia = Math.round(6 - 4 * seg(t, 620, 1475) + 4 * seg(t, 3080, 3250) - 6 * seg(t, 3300, 3850)); if (t > 480) for (let i = 0; i < talia; i++) karta(REWERS, TX, TY + 2 - i * 2, 1, 0);
      const cios = (a, b) => { const u = seg(t, a, b); return u <= 0 || u >= 1 ? 0 : u < .4 ? -Math.sin(u / .4 * Math.PI) * .18 : Math.sin((u - .4) / .6 * Math.PI) * .62; };      // zamach w tył, skok na sąsiednie pole i powrót
      const PAD = { 3: 2050, 7: 2520, 4: 2760 };                                                          // kiedy karta (tor · 5 + pole) rozpada się w starciu
      if (t < 3280) for (const g of [0, 1]) for (let l = 0; l < 2; l++) for (let p = 0; p < 5; p++) { const n = l * 5 + p, k = p * 2 + l, st = 620 + k * 95, u = seg(t, st, st + 260); if (u <= 0) continue;
        const szarza = n === 2 ? seg(t, 2620, 2880) : 0, ruch = (n === 2 && t < 2300) || n === 7 || n === 6 || szarza > 0; if (ruch !== !!g) continue;                     // walczące karty na wierzchu
        let [x, y] = pole(l, p); const e = ease(u), f = seg(t, st + 230, st + 410), kat = (1 - e) * (k % 2 ? 1.5 : -1.5); x = TX + (x - TX) * e; y = TY + (y - TY) * e - Math.sin(u * Math.PI) * 14;
        const m = n === 2 ? cios(1930, 2250) : n === 7 ? -cios(2180, 2460) : n === 6 ? cios(2400, 2680) : 0; x += dx * m * D0; y += dy * m * D0;
        if (szarza > 0) { const z = szarza * szarza * (portrait ? 2.6 : 3) * D0; for (let i = 3; i > 0; i--) if (szarza < 1) karta(AWERS[n], x + dx * (z - i * 9), y + dy * (z - i * 9), 1, 0, 0, .55 - i * .13); x += dx * z; y += dy * z; if (t > 2880) { const o = seg(t, 2880, 3060); x -= dx * o * 14; y -= dy * o * 14; } }
        const pad = PAD[n]; if (pad && t > pad) { const q = (t - pad) / 1000; if (q < .5) rozprysk(AWERS[n], x, y, q, dx, dy); continue; }
        const zbior = ease(seg(t, 3000 + k * 12, 3180 + k * 12)); x += (TX - x) * zbior; y += (TY - y) * zbior; const f2 = f * (1 - seg(t, 2990, 3090));
        const bol = n === 6 && t > 2300 && t < 2380 ? 1 : 0, mig = bol && t < 2335 ? 1 : 0; karta(f2 > .5 ? AWERS[n] : REWERS, x + (bol ? (t / 30 & 1) * 3 - 1 : 0), y, Math.abs(Math.cos(f2 * Math.PI)), kat + zbior * (k % 2 ? 1.2 : -1.2), mig); }
      // cięcia i obrażenia
      for (const [a, l, p, s] of [[2050, 0, 3, '-5'], [2300, 1, 1, '-2'], [2520, 1, 2, '-4'], [2760, 0, 4, '-9']]) { const u = seg(t, a, a + 420); if (u <= 0 || u >= 1) continue; const [x, y] = pole(l, p);
        if (u < .3) for (let i = -20; i <= 20; i++) { const w = Math.round((1 - Math.abs(i) / 21) * 3); if (i < -20 + u / .22 * 40) for (let j = 0; j < w; j++) ps(x + i, y - i * .8 + j, RAMP[8]); }
        if (u > .12) { const tx = Math.round(x - 12), ty = Math.round(y - 7 - u * 18); for (const [a, b] of [[-2, 0], [2, 0], [0, -2], [0, 2], [1, 1], [-1, -1]]) text(s, tx + a, ty + b, GREY[0], 2); text(s, tx, ty, u < .75 ? RAMP[8] : RAMP[5], 2); } }
      // cios w wieżę: kamienie i błysk
      if (t > 2880 && t < 3500) { const u = (t - 2880) / 1000, [bx, by] = portrait ? [KX - L / 2, POLA[0][1] + POLA[0][3] - 6] : [POLA[1][0] + 14, KY - L / 2]; for (let k = 0; k < 34; k++) { const a = hsh(k, 3) * 6.28, v = 30 + hsh(k, 4) * 90, r = 1 + (hsh(k, 5) * 3 | 0); fill(bx + Math.cos(a) * v * u, by + Math.sin(a) * v * u + u * u * 190, r, r, k % 3 ? RAMP[4] : RAMP[7]); }
        if (u < .1) for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (bay(x, y) < (.1 - u) * 5 - Math.hypot(x - bx, y - by) / 260) D[y * W + x] = RAMP[7]; }
      // nazwa: dziesięć liter to dziesięć kart rozdanych w trzech rzędach
      if (t > 3300) { let i = 0; PR.rows.forEach((w, r) => [...w].forEach((ch, q) => { const st = 3300 + i * 55, u = seg(t, st, st + 230), n = i++; if (u <= 0) return; const e = ease(u), X = CX + (q - (w.length - 1) / 2) * 38, Y = CY - (portrait ? 0 : 8) + (r - 1) * 42, f = seg(t, st + 200, st + 370);
        karta(f > .5 ? LITERY[n] : REWERS, TX + (X - TX) * e, TY + (Y - TY) * e - Math.sin(u * Math.PI) * 12, Math.abs(Math.cos(f * Math.PI)), (1 - e) * (n % 2 ? 1.4 : -1.4), f > .5 && f < .95 ? 1 : 0); })); }
      if (t > 4230) page(seg(t, 4230, 4580)); },
  };
  return (t, rv = 1) => { D.fill(GREY[0]); if (V !== 'MC' && V !== 'SD') { boki(t); term(t); } P[V](t);
    if (rv < 1) for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (bay(x, y) > rv * 1.05) D[y * W + x] = GREY[0];    // wyłanianie z ciemności progiem Bayera
    lx.putImageData(img, 0, 0); cx.imageSmoothingEnabled = false; cx.drawImage(low, 0, 0, cv.width, cv.height); };
}

let busy = false;
if (typeof window !== 'undefined' && window.__krzykTest) window.__krzykTest.projekt = scene;   // pojedyncze klatki do testów i podglądu
export const projectBusy = () => busy;
const DUR = 900;      // czas zawalenia strony w ciemność (ms)
export function openProject(key, url, origin) {
  const open = () => { const w = window.open(url, '_blank'); if (w) { try { w.opener = null; } catch (e) {} } return !!w; };
  if (RM || !END[key] || busy) { if (!busy) open(); return; }
  busy = true; const cicho = przejscie(key, DUR + 180);
  const portrait = innerHeight > innerWidth, W = portrait ? 180 : 320, H = portrait ? Math.max(240, Math.min(420, Math.round(180 * innerHeight / innerWidth))) : 180;
  const ov = document.createElement('div'); ov.className = 'pj-ov'; ov.style.background = 'transparent'; ov.innerHTML = `<canvas width="${W}" height="${H}" style="visibility:hidden"></canvas>`; document.body.appendChild(ov);
  const cv = ov.firstChild, render = scene(key, cv, W, H, portrait);
  // zawalenie: od miejsca kliknięcia ciemność rozlewa się po stronie (dither), a na jej froncie pasmo zakodowanych bloków w kolorze projektu
  const PX = 3, CWc = Math.ceil(innerWidth / PX), CHc = Math.ceil(innerHeight / PX), cc = document.createElement('canvas'); cc.width = CWc; cc.height = CHc;
  cc.style.cssText = `position:absolute;left:0;top:0;width:${CWc * PX}px;height:${CHc * PX}px;image-rendering:pixelated`; ov.appendChild(cc);
  const cx2 = cc.getContext('2d'), shade = cx2.createImageData(CWc, CHc), S = shade.data, col = PROJ_COL[key], ox = (origin && origin.x != null ? origin.x : innerWidth / 2) / PX, oy = (origin && origin.y != null ? origin.y : innerHeight / 2) / PX;
  const Rmax = Math.max(Math.hypot(ox, oy), Math.hypot(CWc - ox, oy), Math.hypot(ox, CHc - oy), Math.hypot(CWc - ox, CHc - oy)), BW = 34, hh = (a, b, c) => { let h = (a * 374761393 + b * 668265263 + c * 2147483647) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
  const collapse = t => { const k = Math.min(1, t / DUR), R = k * k * (3 - 2 * k) * (Rmax + BW + 6), fr = (t / 70) | 0;
    for (let y = 0; y < CHc; y++) for (let x = 0; x < CWc; x++) { const i = (y * CWc + x) * 4, d = Math.hypot(x - ox, y - oy), dd = R - d;
      if (dd <= 0) { S[i + 3] = 0; continue; }
      if (dd >= BW) { S[i] = 5; S[i + 1] = 4; S[i + 2] = 8; S[i + 3] = 255; continue; }
      const u = dd / BW;                                                             // 0 na froncie, 1 wewnątrz
      if (u * 1.35 <= bth(x, y)) { S[i + 3] = 0; continue; }                         // front rozpuszcza stronę ditherem
      const lv = Math.round((1 - u) * 3.4 * (.4 + hh(x / 5 | 0, y / 7 | 0, fr))), lit = lv > 0 && bth(x, y) < lv / 3.6, w = hh(x / 5 | 0, y / 7 | 0, 7) < .12;
      if (lit) { S[i] = w ? 255 : col[0]; S[i + 1] = w ? 255 : col[1]; S[i + 2] = w ? 255 : col[2]; } else { S[i] = 5; S[i + 1] = 4; S[i + 2] = 8; }
      S[i + 3] = 255; }
    cx2.putImageData(shade, 0, 0); };
  let phase = 'collapse', t0 = 0, last = -1e9, done = false, raf = 0;
  const close = () => { cancelAnimationFrame(raf); removeEventListener('keydown', onKey); removeEventListener('keydown', guard, true); removeEventListener('pageshow', back); ov.classList.add('out'); setTimeout(() => { ov.remove(); busy = false; }, 380); };
  // po animacji strona sama przenosi na repozytorium, w tej samej karcie (nawigacja w tej samej karcie nie jest blokowana jak wyskakujące okno, więc nie trzeba przycisku);
  // krótka pauza na ostatniej klatce, żeby nazwa projektu zdążyła się pokazać; gdyby przejście się nie udało, po 6 s nakładka znika
  const finish = e => { if (done) return; done = true; if (e === 'pomin') cicho(.12); cancelAnimationFrame(raf); if (phase === 'scene') render(END[key]); ov.style.background = '#000'; removeEventListener('keydown', onKey);
    setTimeout(() => { location.assign(url); setTimeout(close, 6000); }, 220); };
  // powrót z GitHuba przyciskiem „wstecz” (strona z pamięci przeglądarki): nakładka nie może zostać
  const back = e => { if (e.persisted && done) close(); }; addEventListener('pageshow', back);
  // na czas animacji nakładka przejmuje klawiaturę: nic nie trafia do terminala ani do strony pod spodem (poza Esc, który pomija animację)
  if (document.activeElement && document.activeElement.blur) document.activeElement.blur();
  const guard = e => { if (e.key !== 'Escape') { e.preventDefault(); e.stopPropagation(); } }; addEventListener('keydown', guard, true);
  const onKey = e => { if (e.key === 'Escape') finish('pomin'); }; addEventListener('keydown', onKey); ov.addEventListener('click', e => { if (!e.target.closest('a')) finish('pomin'); });
  const step = now => { raf = requestAnimationFrame(step); if (!t0) t0 = now; const t = now - t0; if (t - last < 30) return; last = t;
    if (phase === 'collapse') { collapse(Math.min(t, DUR)); if (t > DUR + 180) { phase = 'scene'; t0 = now; last = -1e9; ov.style.background = '#000'; cc.remove(); cv.style.visibility = ''; render(0, 0); } return; }
    if (t >= END[key]) { finish(); return; } render(t, Math.min(1, t / 700)); };
  raf = requestAnimationFrame(step);
}
