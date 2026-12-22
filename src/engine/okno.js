// widok za oknem pokoju z telewizorem: domek daleko za miastem. Jedno drzewo tuż za oknem na pagórku z trawą (drzewo.js, kołysze masami korony),
// dwa płotki z żerdzi w perspektywie (prawy w głąb, lewy w poprzek do ścieżki), między nimi ścieżka do drzwi domu sąsiada, pole w pasach, dwa rzędy świerków i wzgórza;
// bez miasta (w nocy najwyżej bardzo daleka łuna). Górną jedną trzecią tekstury zasłaniają zwinięte rolety, więc słońce, gwiazdy i chmury są niżej.
// Drzewo zależy od pory roku: wiosną kwitnie, latem zielone, jesienią pomarańczowo-rude z kilkoma spadającymi liśćmi, w listopadzie gałęzie z resztkami liści, zimą gołe.
// Pora dnia z zegara gościa, pogoda z pogoda.js. Styl: płaskie, twarde pasy nieba bez ditheru, pikselowa tekstura 96×112
// przerysowywana co ok. 100 ms (bez migotania: wszystko z ziarna, ruch tylko płynny). Zwraca też barwę światła w pokoju.
import { RM } from './core';
import { initialWeather, fetchWeather } from './pogoda';
import { buildTree, renderTree, vnoise } from './drzewo';

// perspektywa jak z pokoju: kamera stoi nisko (poniżej parapetu) i na lewo od okna, więc horyzont leży nisko w oknie (dużo nieba,
// ziemia mocno skrócona: niska wysokość oka FH), a linie biegnące w głąb zbiegają się w punkcie zbiegu VPX na lewo od okna
const W = 96, H = 112, HOR = 88, FH = 22, VPX = -20;   // rozmiar tekstury, linia horyzontu, wysokość oka (px przy Z = 1), punkt zbiegu
const hex = h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)];
const mix = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k);
const css = c => `rgb(${c[0] | 0},${c[1] | 0},${c[2] | 0})`;
const num = c => ((c[0] | 0) << 16) | ((c[1] | 0) << 8) | (c[2] | 0);
const rng = s => () => (s = (s * 16807) % 2147483647) / 2147483647;

// palety pór: niebo [góra, środek, horyzont], zabarwienie ziemi (tint, siła tk) i światło w pokoju (otoczenie, światło z okna, poświata okna, paski na podłodze).
// Noc ma te same wartości co dawny pokój (ciepłe, słabe światło z zewnątrz).
const PAL = {
  noc:    { sky: ['#03061a', '#0c1236', '#26204a'], tint: '#070b20', tk: .8, sun: '#e8e6cc', amb: '#2a3158', ambI: 1.25, key: '#ff9a60', keyI: .22, win: '#ffa060', winI: .5, beam: '#7a88c4', beamO: .07, blue: .3 },
  swit:   { sky: ['#1c2c60', '#8a7cac', '#f2b4a0'], tint: '#7a6088', tk: .42, sun: '#fff0d0', amb: '#4a4a70', ambI: 1.35, key: '#ffc0a0', keyI: .4, win: '#ffc8b0', winI: .8, beam: '#ffd0b8', beamO: .06, blue: .22 },
  dzien:  { sky: ['#2e62b8', '#5e9ad8', '#b4d6ea'], tint: '#ffffff', tk: 0, sun: '#fff6c8', amb: '#6a7898', ambI: 1.55, key: '#fff0d8', keyI: .55, win: '#fff2e0', winI: 1.0, beam: '#fff4dc', beamO: .07, blue: .15 },
  zachod: { sky: ['#241a52', '#b2405a', '#ffa242'], tint: '#6a2a40', tk: .48, sun: '#ffd27a', amb: '#4a2c48', ambI: 1.35, key: '#ff7a40', keyI: .55, win: '#ff8048', winI: .95, beam: '#ff8a40', beamO: .1, blue: .2 },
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
  zima:     { grass: ['#4a4a3a', '#6a6650', '#8a8466', '#a09a7a'], field: ['#766a58', '#685e4e'], forest: ['#16261e', '#24382e', '#3a5244'], hill: '#7d8ea4', kind: 'bare' },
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
const WOOD = ['#3a3026', '#6e6050', '#9a8a72'];
// pole pszenicy (ozimej) na prawo od ścieżki, tylko kawałek łąki (od ścieżki do ukośnej miedzy WR, z przodu tuż nad grzbietem łąki; dalej pastwisko):
// [cień między rzędami, łan, światło na kłosach], ht: wysokość łanu (0 = płasko); wiosną rośnie zielony łan, latem złote kłosy, jesienią
// niskie ściernisko po żniwach, w listopadzie wschody nowego zasiewu (zielone rzędy na brązowej ziemi), zimą przygaszone rzędy na
// zmarzniętej ziemi (przy śniegu prześwitują spod śniegu)
const CROP = { wiosna: { c: ['#46682a', '#7aa63e', '#b2d466'], ht: .67 }, lato: { c: ['#8a6a2c', '#c8a046', '#f2d884'], ht: 1 },
  jesien: { c: ['#7e6a42', '#ae9a64', '#ccbc88'], ht: .34 }, listopad: { c: ['#4a3626', '#5e4632', '#6e9040'], ht: 0 }, zima: { c: ['#423a30', '#5a5044', '#66704a'], ht: 0 } };
const WR = () => W + 2;   // łan sięga prawej krawędzi okna
const FX0 = 38;   // lewy brzeg łanu (przy pierwszym słupku prawego płotka, z przerwą od domu)
// linia podstaw prawego płotka (stałe X = 3,33 w świecie) w kolumnie i: łan kończy się za nią, nie wchodzi na nasze podwórko przed płotkiem
const FENCEY = i => HOR + FH * (Math.max(i, 38.5) - VPX) / (36 * 3.33);
// dolny wiersz łanu (z przednią ścianą wysokości fh) w kolumnie i: tuż nad grzbietem łąki i 3 wiersze przed płotkiem (pas trawy wzdłuż płotka)
const WFRONT = (i, fh) => Math.min(HOR + 15 + fh, hillTop(i) - 1, Math.floor(FENCEY(i)) - 3);
const ROAD = { zima: '#8e8070', wiosna: '#9a8060', lato: '#b09470', jesien: '#9a7a58', listopad: '#86705a' };   // ubita ziemia ścieżki
// ścieżka na ziemi: od dołu kadru (od naszego domu) jednym łagodnym łukiem do drzwi domu sąsiada; łuk liczony na ekranie (z dołu prawie
// prosto w głąb, przy domu skręca spokojnie w lewo, bez ostrego zakrętu na ostatnich wierszach), szerokość z perspektywy (świat 0,36),
// ale przy domu nie węższa niż drzwi (ok. 2 px); PY0: wiersz cienia pod domem (ścieżka zaczyna się tuż pod nim, nie wchodzi na dom), PXD: środek drzwi
const PY0 = HOR + 3, PXD = 26.5, PXB = 30.5;
const PATHX = y => { const u = Math.max(0, Math.min(1, (y - PY0) / (H - 1 - PY0))); return PXD + (PXB - PXD) * (1 - (1 - u) ** 1.8); };
const PATHW = y => Math.max(1.1, 36 * .18 * Math.max(.5, y - HOR) / FH);   // połowa szerokości
const hash2 = (a, b) => { let h = (a * 374761393 + b * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177 | 0; return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };               // stary płot: cień, drewno, jasny brzeg
const TREE = buildTree();
const TX = 70;   // pień drzewa (x); podstawa na linii pagórka
// pagórek przed oknem: łagodne wzniesienie pod drzewem
const hillTop = i => { const r = Math.max(0, Math.min(1, (i - 28) / 12)), rs = r * r * (3 - 2 * r);   // na prawo od ścieżki grzbiet niżej (miejsce na łan pszenicy), pagórek pod drzewem łagodniejszy
  return HOR + 10 + Math.round(-3 * Math.exp(-(((i - TX) / 20) ** 2)) + 1.2 * Math.sin(i * .08) + 4 * rs); };
// kępki trawy na łące: rzędy coraz rzadsze, a kępki większe ku dołowi (perspektywa), stałe z ziarna
const TUFTS = (() => { const r = rng(71), T = []; let y = HOR + 8;
  while (y < H + 2) { const k = (y - HOR - 6) / (H - HOR - 6), sp = 3.5 + k * 5, sz = k < .3 ? 1 : k < .7 ? 2 : 3; let x = -2 + r() * sp;
    while (x < W + 2) { if (r() < .6) T.push([Math.round(x), y + Math.round((r() - .5) * 2), sz, r()]); x += sp * (.8 + r() * 1.2); }
    y += Math.max(2, Math.round(2 + k * 3)); }
  return T; })();
// spadające liście jesienią: każdy leci po własnym torze, w kółko
const FALL = (() => { const r = rng(83), L = []; for (let k = 0; k < 6; k++) L.push({ x0: 42 + r() * 40, y0: 48 + r() * 18, per: 9000 + r() * 7000, ph: r(), dr: 12 + r() * 18, c: r() < .5 ? 3 : 4 }); return L; })();
// chmury dla pogody: [dalsza warstwa, bliższa]; każda z kłębów (dx, promień) na płaskim spodzie, stałe z ziarna
const mkClouds = (seed, far, near, big) => { const r = rng(seed), mk = (n, y0, y1, w0, w1) => Array.from({ length: n }, (_, k) => {
    const w = Math.round(w0 + r() * (w1 - w0)), h = Math.max(3, Math.round(w * (.28 + r() * .08))), nb = Math.max(2, Math.round(w / 6)), B = [];
    for (let i = 0; i < nb; i++) { const f = (i + .5) / nb; B.push([Math.round(f * w), Math.max(2, h * (.55 + .45 * Math.sin(Math.PI * f)) * (.8 + r() * .35))]); }
    return { x: (k / n) * (W + 30) + r() * 18, y: Math.round(y0 + r() * (y1 - y0)), w, h, B }; });
  return [mk(far, 62, 78, 8, 16), mk(near, 44, 60, 16 * big, 28 * big)]; };
const CLOUDS = { czysto: mkClouds(5, 2, 2, 1), chmury: mkClouds(6, 4, 4, 1.1), deszcz: mkClouds(7, 5, 5, 1.35), burza: mkClouds(8, 5, 6, 1.45), snieg: mkClouds(9, 4, 5, 1.25), mgla: mkClouds(10, 1, 2, 1) };
// chmura w pikselach: suma kół ucięta płaskim spodem; kolory [cień, baza, światło]
function drawCloud(g, C, ox, oy, cols, ls) {
  const ins = (i, j) => { if (j > 0) return false; for (const [bx, br] of C.B) { const dx = i - bx, dy = j + br * .55; if (dx * dx + dy * dy <= br * br) return true; } return false; };
  const top = -Math.ceil(Math.max(...C.B.map(b => b[1])) * 1.6);
  for (let j = top; j <= 0; j++) for (let i = -8; i <= C.w + 8; i++) { if (!ins(i, j)) continue;
    let c = 1; if (!ins(i, j - 1)) c = 2; else if (j >= -Math.max(1, Math.round(C.h * .22)) || !ins(i - ls, j) && !ins(i - ls, j - 1)) c = 0;
    g.fillStyle = cols[c]; g.fillRect(ox + i, oy + j, 1, 1); } }

// płot: słupki w rzucie perspektywicznym prostej na ziemi (od lewego dolnego rogu ukośnie w głąb, aż za pień drzewa); ogniskowa 36 px, słupek 0,45 wysokości oka
// płotki: prawy biegnie od prawego dolnego rogu w głąb (stałe X, zbiega się do VPX); lewy, osobny, stoi w poprzek (stałe Z) od lewej
// krawędzi okna aż do ścieżki; słupki rozstawione w świecie, wysokość z odległości (1/Z); ścieżka przechodzi między nimi
const FENCES = (() => { const r = rng(97), pt = (X, Z, j = 1) => { const hh = 36 * .42 / Z;   // j = 0: równe słupki (płot w poprzek, żerdzie bez schodków)
    return { x: VPX + 36 * X / Z + (r() - .5) * .4, y: HOR + FH / Z, h: hh * (1 + (r() - .5) * .12 * j), lean: (r() - .5) * hh * .06 * j }; };
  const zl = 1.65, yl = HOR + FH / zl, xl = (PATHX(yl) - PATHW(yl) - 4.5 - VPX) * zl / 36;   // lewy kończy się słupkiem ok. 3–4 px przed lewym brzegiem ścieżki (ścieżka ma miejsce, nie dotyka płotu)
  return [[1, 1.3, 1.65, 2.05].map(Z => pt(3.33, Z)), [0, 1, 2, 3].map(k => pt(xl - k * .58, zl, 0))]; })();


export function windowView(mkTex) {
  const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d', { willReadFrequently: true }), tex = mkTex(c);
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
    // gwiazdy (tylko przy czystym niebie albo przejaśnieniach, rysowane najpierw, więc chmury, wzgórza i drzewo je zasłaniają); księżyca nie ma.
    // Jak na prawdziwym niebie: losowo (bez siatki), większość słabych, mało jasnych (jasność z rozkładu potęgowego), przez niebo ukośna,
    // lekko gęstsza smuga drogi mlecznej z samych słabych gwiazd; najjaśniejsze mają mały krzyżyk
    if (clear && night > .5) { const r = rng(9), on = Math.min(1, (night - .5) / .25), S0 = [74, 84, 136], S1 = [154, 166, 216], S2 = [236, 240, 255];
      for (let k = 0; k < 38; k++) { let sx = r() * W, sy = 32 + r() * (HOR - 46); const mw = k >= 30;
        if (mw) { const u = r(); sx = u * W; sy = 36 + u * (HOR - 52) * .85 + (r() - .5) * 14; }   // droga mleczna: pas od lewej góry w prawo w dół
        const m = mw ? r() * .45 : r() ** 3.2, c = m > .75 ? S2 : m > .35 ? mix(S1, S2, (m - .35) / .4) : mix(S0, S1, m / .35);
        if (m < .2 && on < 1) continue;   // o zmierzchu widać tylko jaśniejsze
        x.fillStyle = css(mix(sky[1], c, on)); px(sx, sy);
        if (m > .93) { x.fillStyle = css(mix(sky[1], c, on * .45)); px(sx - 1, sy); px(sx + 1, sy); px(sx, sy - 1); px(sx, sy + 1); } } }
    if (clear && night <= .6 && sunF > -.05 && sunF < 1.05) { const cx = 8 + sunF * 80, cy = HOR - 6 - Math.sin(Math.max(0, Math.min(1, sunF)) * Math.PI) * 24, rr = tod === 'dzien' ? 4 : 6;
      x.fillStyle = css(mix(P.sun, sky[2], .55)); for (let j = -rr - 2; j <= rr + 2; j++) for (let i = -rr - 2; i <= rr + 2; i++) { const q = i * i + j * j; if (q > rr * rr && q <= (rr + 2) * (rr + 2)) px(cx + i, cy + j); }
      x.fillStyle = css(P.sun); for (let j = -rr; j <= rr; j++) for (let i = -rr; i <= rr; i++) if (i * i + j * j <= rr * rr) px(cx + i, cy + j); }
    // bardzo daleka łuna miasta w nocy, nisko przy horyzoncie po lewej
    if (night > .3 && wx !== 'mgla') { for (let j = 0; j < 4; j++) { x.fillStyle = css(mix(sky[2], [150, 80, 60], (.28 - j * .06) * night)); px(0, HOR - 10 + j, 26 - j * 5, 1); } }
    // chmury: kłęby (koła różnej wielkości, największe pośrodku) na płaskim spodzie; jasny brzeg na wierzchu, baza, cień od spodu i po stronie
    // odwrotnej do słońca; o zachodzie i świcie spód podświetlony ciepło, w nocy ciemne, ledwo jaśniejsze od nieba. Dwie warstwy: dalsza
    // (mniejsze, niżej, bliżej barwy nieba, wolniej) i bliższa; płyną o całe piksele, więc kształt się nie zmienia
    { const CL = CLOUDS[wx] || CLOUDS.czysto, dark = wx === 'burza' ? 1 : wx === 'deszcz' ? .75 : wx === 'snieg' ? .25 : wx === 'chmury' ? .18 : wx === 'mgla' ? .3 : 0;
      const warm = tod === 'zachod' ? [255, 150, 90] : tod === 'swit' ? [255, 190, 170] : null;
      let body = mix([238, 242, 250], [118, 124, 140], dark), hi = mix([255, 255, 255], [150, 156, 170], dark), sh = mix(mix(body, sky[1], .35), [40, 44, 58], .25 + dark * .35);
      if (warm && dark < .5) { body = mix(mix(sky[0], warm, .45), body, .25 - dark * .2); hi = mix(body, [255, 236, 214], .35); sh = mix(warm, [255, 220, 160], .25); }   // podświetlone od spodu
      if (flash) { body = mix(body, [200, 208, 255], flash); hi = mix(hi, [230, 236, 255], flash); sh = mix(sh, [150, 160, 220], flash); }
      const nk = Math.min(1, night * 1.1), nb = mix(sky[1], [40, 46, 70], .15);
      for (const layer of [0, 1]) for (const C of CL[layer]) { const fade = (layer ? 0 : .35) + nk * .78, cols = [sh, body, hi].map(c => css(mix(mix(c, nb, nk * .8), sky[layer ? 1 : 2], Math.min(.85, fade * (layer ? 1 : .8)))));
        const span = W + C.w + 8, ox = Math.round(((C.x + (RM ? 0 : t * (layer ? .0011 : .0006))) % span + span) % span) - C.w - 4;
        drawCloud(x, C, ox, C.y, cols, ls); } }
    // ziemia: kolor pory roku zabarwiony porą dnia i pogodą; daleko mieszany z horyzontem (perspektywa powietrzna, mgła)
    const gv = (c, depth = 0, sn = 0) => { let v = typeof c === 'string' ? hex(c) : c; if (snowy) v = mix(v, [226, 232, 242], sn); if (wet) v = mix(v, [60, 64, 74], .22); v = mix(v, P.tint, P.tk);
      v = mix(v, sky[2], Math.min(1, depth * (.3 + fogK * .55))); if (flash) v = mix(v, [190, 200, 240], .45 * flash); return v; };
    const g = (c, depth, sn) => css(gv(c, depth, sn));
    // wzgórza: dalsze jaśniejsze i bardziej niebieskie (perspektywa powietrzna)
    x.fillStyle = g(sea.hill, 1.9, .7); for (let i = 0; i < W; i++) { const top = HOR - 12 - Math.round(3 * Math.sin(i * .05 + 2.2) + 2 * Math.sin(i * .13)); px(i, top, 1, HOR + 2 - top); }
    x.fillStyle = g(sea.hill, 1.3, .7); for (let i = 0; i < W; i++) { const top = HOR - 8 - Math.round(3 * Math.sin(i * .07 + 1) + 1.5 * Math.sin(i * .19)); px(i, top, 1, HOR + 2 - top); }
    // świerki w dwóch rzędach: piętra gałęzi (każde piętro szersze ku dołowi, ciemny spód piętra), jasny bok od słońca, czubek 1 px;
    // pod rzędem pas lasu bez prześwitów; dalszy rząd mniejszy, jaśniejszy i bardziej niebieski; przy śniegu śnieg na wierzchu pięter
    const spruce = (cx, base, h, C, Cs) => { const tiers = Math.max(2, Math.round(h / 3.2)), th = h / tiers;
      for (let j = 0; j < h; j++) { const ti = Math.min(tiers - 1, Math.floor(j / th)), f = (j - ti * th) / th, hw = Math.round(.4 + ti * 1.05 + f * 1.3), y = base - h + j;
        x.fillStyle = C[1]; px(cx - hw, y, hw * 2 + 1, 1);
        x.fillStyle = C[2]; if (ls < 0) px(cx - hw, y, Math.max(1, hw), 1); else px(cx + 1, y, Math.max(1, hw), 1);
        if (f > .67 || j === h - 1) { x.fillStyle = C[0]; px(cx - hw, y, hw * 2 + 1, 1); }
        if (Cs && f < .34 && j > 0) { x.fillStyle = Cs; px(cx - hw + (ls < 0 ? 0 : 1), y, hw * 2, 1); } } };
    for (const [row, dep, seed, hmin, hvar, step] of [[HOR, .9, 41, 5, 3, 3.5], [HOR + 2, .45, 59, 7, 5, 5]]) { const r = rng(seed), C = sea.forest.map(c => g(c, dep, .3)), Cs = snowy ? css(mix(gv('#eef2f8', dep), gv(sea.forest[2], dep, .3), .3)) : null;   // śnieg na piętrach tylko przy pogodzie „śnieg” (jak dach i komin), przygaszony dalą, bez białych kresek
      x.fillStyle = C[0]; px(0, row - 1, W, 1);
      let i = -2 + r() * 2; while (i < W + 4) { spruce(Math.round(i), row, hmin + (r() * hvar | 0), C, Cs); i += step + r() * 2.5; } }
    // pole za łąką w pasach: im bliżej, tym pasy szersze i wyraźniejsze, daleko zlewają się z horyzontem
    // wszędzie pastwisko (barwy łąki), a na prawo od ścieżki kawałek pola pszenicy z rzędami w poprzek (stałe Z w świecie: z bliska rzadsze,
    // w głąb gęstsze); cieniowanie rzędów gaśnie daleko, gdzie byłyby gęstsze niż ok. 1,5 px (bez migotania)
    { const F0 = gv(mix(hex(sea.field[0]), hex(sea.grass[1]), .55), 0, .9), F1 = gv(mix(hex(sea.field[1]), hex(sea.grass[2]), .55), 0, .9); let k = 0, Z = 16;
      const CR = CROP[sk], CS = gv(CR.c[0], 0, snowy ? .55 : .9), CB = gv(CR.c[1], 0, .9), CL = gv(CR.c[2], 0, snowy ? .7 : .9), wave = (sk === 'lato' || sk === 'wiosna') && !RM, edge = yy => yy > PY0 ? PATHX(yy) + PATHW(yy) + .5 : PXD + 1, FY0 = HOR + 2;
      while (true) { const y0 = HOR + Math.round(FH / Z), Zn = Z / 1.32, y1 = HOR + Math.round(FH / Zn); if (y0 >= H) break;
        // pasy słabsze niż kiedyś, a w każdym pasie miękka faktura (szum rozciągnięty w poziomie, grubszy bliżej), żeby pole nie było płaskimi kreskami
        const near = Math.min(1, 6 / Z), base = k % 2 ? F1 : F0, col = mix(mix(F0, F1, .5), base, near * .55), fa = Math.min(1, (Z / 16) * (.35 + fogK * .5)), ya = Math.max(HOR + 2, y0), yb = Math.max(ya + 1, y1);
        for (let yy = ya; yy < yb && yy < H; yy++) for (let i = 0; i < W; i++) { const n = vnoise(i, yy * 3, 4 + 10 * near) - .5;
          let c = mix(col, n > 0 ? mix(F0, F1, .5) : base, Math.min(1, Math.abs(n) * 1.6 * near));
          // pszenica (pikselart, jak w referencjach od autora): duży łan na prawo od ścieżki aż do prawej krawędzi okna, z przerwą od domu (lewa krawędź co najmniej
          // FX0, daleki skraj FY0 przy samym lesie, nie sięga za dom), przód działki fy tuż nad grzbietem łąki; wierzch łanu z krótkich poziomych kresek
          // w trzech tonach (z bliska dłuższe i kontrastowe, w głąb drobne i spokojne), z przodu ściana łanu (wysokość z ht) z pionowych źdźbeł
          // i kłosami na nierównej górze; z przodu pionowe kłosy, w głąb coraz drobniejsze kreski; łan kończy się 3 wiersze przed prawym płotkiem (wzdłuż płotka pas trawy), lewy brzeg przy pierwszym słupku;
          // latem i wiosną po wierzchu wolno sunie fala wiatru
          const e0 = Math.max(edge(yy) + 2, FX0), fh = Math.round(CR.ht * 3), fy = WFRONT(i, fh) - fh, inX = i + .5 > e0 && i + .5 < WR(yy);
          if (inX && yy > fy && yy <= fy + fh) { const d = yy - fy - 1, hc = hash2(i, 5);
            c = d === 0 ? (hc < .6 ? CL : mix(CB, CL, .4)) : hc < .35 ? CS : mix(CB, CS, d / fh * .8); }
          else if (inX && yy <= fy && yy >= FY0) { const q = fy - yy;
            if (q < 3 && CR.ht > .5) { const sw = wave ? Math.round(Math.sin(t * .0016 + i * .21) * .9) : 0, hc = hash2(i + sw, 13), ear = hc < .55;   // z przodu pionowe kłosy i źdźbła (jak w ref.)
              c = ear ? (q === 2 ? CL : q === 1 ? mix(CL, CB, .35) : CB) : (q === 2 ? CB : CS); }
            else { const len = q < 5 ? 2 : q < 8 ? 3 : 5, seg = Math.floor((i + (yy * 5) % 7) / len), hv = hash2(seg, yy * 3 + 1), k2 = Math.max(.3, 1 - q * .08);
              c = mix(CB, hv < .33 ? CS : hv > .66 ? CL : CB, k2); }
            c = mix(c, q < 6 ? CL : CS, q < 6 ? .12 * (1 - q / 6) * CR.ht : Math.min(.25, (q - 6) * .05));   // bliżej łan cieplej w świetle, w głąb spokojniej
            if (wave) { const wv = Math.sin(i * .19 - t * .0009 + q * .7) * Math.sin(i * .053 + t * .0004); if (wv > .5) c = mix(c, CL, (wv - .5) * 1.2 * CR.ht); }
            }   // brzeg łanu czysty (bez pasa trawy, który dawał zielone piksele między kłosami przy słupku)
          x.fillStyle = css(mix(c, sky[2], fa)); px(i, yy); }
        Z = Zn; k++; if (Z < 1) break; }
      // kłosy na dalekim skraju łanu wystają ponad pole i lekko zasłaniają podstawę lasu; na wietrze (lato, wiosna) kołyszą się o piksel
      if (CR.ht > .5) { const fa = Math.min(1, .35 + fogK * .5);
        for (let i = FX0; i < W; i++) { const sw = wave ? Math.round(Math.sin(t * .0013 + i * .17) * .9) : 0, h = hash2(i + sw, 11), th = h < .3 ? 2 : h < .75 ? 1 : 0;
          for (let j = 1; j <= th; j++) { x.fillStyle = css(mix(j === th ? CL : CB, sky[2], fa)); px(i, FY0 - j); } } } }
    // dom sąsiada (drewniany, jak w referencjach od autora): ściana z poziomych desek (ciemniejsze spoiny), narożne belki, cień pod okapem,
    // dach z gontu (jaśniejsza kalenica, okap wysunięty o 1 px), komin; ciemny bok od strony cienia; stoi na ziemi (pas cienia pod ścianą);
    // w nocy świeci okno; drzwi po lewej, do nich prowadzi ścieżka; dom stoi na prawo od płotka
    { const hx = Math.round(PXD) - 3, hb = HOR + 3, wall = gv('#a8784e', .5), roof = gv('#6a4632', .5), snowR = snowy ? gv('#e8ecf4', .5) : null, fld = gv(sea.field[0], .4, .9);
      const dk = (c, k) => css(mix(c, [0, 0, 0], k)), sideX = ls < 0 ? hx + 6 : hx, LT = gv([255, 238, 205], .5);   // światło na domu w barwie pory (bez stałej bieli)
      for (let r = 0; r < 5; r++) { x.fillStyle = r === 1 || r === 3 ? dk(wall, .2) : css(wall); px(hx, hb - 5 + r, 9, 1); x.fillStyle = r === 1 || r === 3 ? dk(wall, .48) : dk(wall, .35); px(sideX, hb - 5 + r, 3, 1); }   // deski
      x.fillStyle = dk(wall, .42); px(hx, hb - 5, 1, 5); px(hx + 8, hb - 5, 1, 5);   // narożne belki
      x.fillStyle = dk(wall, .55); px(hx, hb - 5, 9, 1);   // cień pod okapem
      x.fillStyle = css(roof); px(hx - 1, hb - 6, 11, 1); px(hx, hb - 7, 9, 1); px(hx + 1, hb - 8, 7, 1);
      { x.fillStyle = dk(roof, .25); for (let k = 0; k < 11; k += 2) px(hx - 1 + k + 1, hb - 6, 1, 1); for (let k = 1; k < 9; k += 3) px(hx + k, hb - 7, 1, 1); }   // gont
      x.fillStyle = css(mix(roof, LT, .18)); px(hx + 1, hb - 8, 7, 1);   // kalenica w świetle
      x.fillStyle = dk(roof, .45); px(ls < 0 ? hx + 7 : hx - 1, hb - 6, ls < 0 ? 3 : 2, 1);   // okap w cieniu
      if (snowR) { x.fillStyle = css(snowR); px(hx + 1, hb - 8, 7, 1); px(hx, hb - 7, 9, 1); px(hx - 1, hb - 6, 2, 1); px(hx + 9, hb - 6, 1, 1); }   // śnieg na dachu tylko przy śniegu
      // komin z cegły: 2 px, stoi na dachu (od kalenicy w górę), jaśniejsza czapka, bok w cieniu
      { const br = gv('#8a4a3a', .5); x.fillStyle = css(br); px(hx + 5, hb - 10, 2, 2); x.fillStyle = dk(br, .35); px(ls < 0 ? hx + 6 : hx + 5, hb - 10, 1, 2);
        x.fillStyle = snowR ? css(snowR) : css(mix(br, LT, .15)); px(hx + 5, hb - 11, 2, 1); }
      x.fillStyle = night > .4 && wx !== 'mgla' ? '#ffc070' : css(mix(wall, [20, 24, 40], .6)); px(hx + 5, hb - 3, 2, 2);
      if (!(night > .4 && wx !== 'mgla')) { x.fillStyle = css(mix(wall, LT, .12)); px(hx + 4, hb - 3, 1, 2); px(hx + 7, hb - 3, 1, 2); }   // rama okna
      x.fillStyle = dk(wall, .65); px(hx + 2, hb - 3, 2, 3);   // drzwi
      x.fillStyle = dk(fld, .35); px(hx - 1, hb, 11, 1); }
    // pagórek przed oknem: łąka, jasny brzeg na grzbiecie i kępki trawy (ciemny cień u nasady, jasne źdźbła, akcent na czubkach)
    const G = sea.grass.map(c => gv(c, 0, .88)), Gc = G.map(css);
    { x.fillStyle = Gc[1]; for (let i = 0; i < W; i++) px(i, hillTop(i), 1, H - hillTop(i));
      // płaty jaśniejszej i ciemniejszej trawy (gładki szum spłaszczony w poziomie, bez pojedynczych pikseli)
      const Gl = css(mix(G[1], G[2], .45)), Gd = css(mix(G[1], G[0], .4));
      for (let yy = 0; yy < H; yy++) for (let i = 0; i < W; i++) { if (yy <= hillTop(i) + 1) continue; const n = vnoise(i, yy * 2.2, 7 + (yy - HOR) * .15);
        if (n > .64) { x.fillStyle = Gl; px(i, yy); } else if (n < .3) { x.fillStyle = Gd; px(i, yy); } }
      // przejście łąki w dalszy plan: grzbiet pagórka i kilka wierszy pod nim płynnie przechodzą w barwę pola i horyzontu
      // (perspektywa powietrzna), bez jasnej kreski na grzbiecie, więc pierwszy plan nie odcina się od dalszego
      { const Fm = mix(mix(gv(sea.field[0], 0, .9), gv(sea.field[1], 0, .9), .5), G[1], .35);
        // gładko na 8 wierszach: kolor liczony w każdym pikselu (bez pasów przezroczystości, które dawały schodki wzdłuż grzbietu) i rozproszony
        // ditherem Bayera 4×4 na dwa sąsiednie poziomy, więc przejście nie ma twardej linii
        const c = mix(Fm, sky[2], .12), B4 = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
        for (let d = 0; d < 8; d++) for (let i = 0; i < W; i++) { const yy = hillTop(i) + d, a = .62 * (1 - d / 8) ** 1.4, q = a * 4, lv = Math.floor(q) + ((q % 1) > (B4[(yy & 3) * 4 + (i & 3)] + .5) / 16 ? 1 : 0);
          x.fillStyle = `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${lv / 4})`; px(i, yy, 1, 1); } }
      // cień drzewa na łące, po stronie przeciwnej słońcu
      if (night < .7) { x.fillStyle = css(mix(G[1], G[0], .6)); const sx = TX - ls * 6, sy = hillTop(TX) + 5; for (let j = -1; j <= 2; j++) { const hw = Math.round(15 * Math.sqrt(1 - (j / 3) ** 2)); px(sx - hw, sy + j, hw * 2, 1); } }
      // udeptana ścieżka od dołu kadru (od naszego domu) między płotkami, przez łąkę i pole do drzwi domu sąsiada; szerokość z perspektywy
      // (proporcjonalna do odległości od horyzontu, więc zwęża się w głąb), środek jaśniejszy (wydeptany), brzegi ciemniejsze i z trawą;
      // zimą przysypana z ciemniejszymi śladami stóp (śnieg w barwie pory, jak na łące, więc w nocy nie świeci), w deszczu ciemniejsze błoto z kałużami w barwie nieba
      { const D = gv(ROAD[sk], 0, 0), SN = gv([230, 236, 246]), ST = gv([150, 164, 192]), PD = gv([44, 34, 24]), PL = gv([255, 246, 222]), dc = (k, far) => css(mix(snowy ? mix(SN, ST, k * .7) : mix(mix(D, PD, k * .55 + (wet ? .25 : 0)), PL, Math.max(0, -k) * .5), sky[2], far * .25));
        const Gm = css(mix(G[1], G[0], .5)), pud = css(mix(sky[1], gv([255, 255, 255]), .2));   // kałuże: niebo i światło pory
        for (let yy = PY0 + 1; yy < H; yy++) { const hw = PATHW(yy), xc = PATHX(yy), far = Math.max(0, 1 - (yy - HOR - 4) / 16), pc = PATHX(yy - 1), x0 = Math.round(Math.min(xc, pc + .5) - hw), x1 = Math.max(x0, Math.round(Math.max(xc, pc - .5) + hw) - 1);   // bez przerw, też gdy ścieżka skręca
          for (let i = x0; i <= x1; i++) { const rel = (i + .5 - xc) / hw, e = Math.abs(rel);
            let k = e > .72 ? .55 : e < .3 && hw > 1.2 ? -.35 : 0; if (hash2(i, yy) < .12) k += .2;   // brzeg ciemniejszy, środek wydeptany, drobne grudki
            x.fillStyle = wet && e < .6 && hash2(i >> 1, yy >> 1) < .08 ? pud : snowy && hw > 2 && Math.abs(rel + (yy % 4 < 2 ? .25 : -.25)) < .12 && yy % 2 ? dc(.6, far) : dc(snowy ? (e > .72 ? .25 : 0) : k, far); px(i, yy, 1, 1); }
          if (!snowy && hw > 3.2) { x.fillStyle = Gm; if (hash2(yy, 1) < .5) px(x0, yy, 1, 1); if (hash2(yy, 2) < .5) px(x1, yy, 1, 1); } } }   // trawa wchodzi na brzeg
      for (const [tx, ty, sz, v] of TUFTS) { const top = hillTop(tx); if (ty < top + 2 || ty >= H || Math.abs(tx - PATHX(ty)) < PATHW(ty) + sz) continue;
        // barwy kępek z jednej rodziny na całej łące: z bliska tylko trochę mocniejszy kontrast, bez przeskoku w żółć czubków na pierwszym planie
        const far = Math.min(1, (ty - top) / 14), cB = mix(G[1], G[0], .4 + far * .2), cL = mix(G[1], G[2], .5 + far * .2), cT = mix(G[2], G[3], .2 + far * .15);
        if (snowy) { if (sz > 1 && v < .5) { x.fillStyle = css(gv('#b4c0d8', 0)); px(tx - sz, ty, sz * 2, 1); } continue; }   // w śniegu tylko płytkie zagłębienia
        // kępka w kształcie V: środkowe źdźbło najwyższe, boczne krótsze i odchylone na zewnątrz
        x.fillStyle = css(cB); px(tx - sz, ty + 1, sz * 2 + 1, 1);
        const hh = sz + 1 + (v > .6 ? 1 : 0); x.fillStyle = css(cL); px(tx, ty - hh + 1, 1, hh);
        for (const sd of [-1, 1]) { const hs = Math.max(1, hh - 1 - (sd > 0 && v < .3 ? 1 : 0)); for (let q = 0; q < hs; q++) px(tx + sd * (1 + (q * 2 >= hs ? 1 : 0) * (sz > 1 ? 1 : 0)), ty - q, 1, 1); }
        x.fillStyle = css(cT); px(tx, ty - hh + 1, 1, 1); } }
    // drzewo (drzewo.js): masy korony kołyszą się w całości o pełne piksele, mocniej przy deszczu i burzy; przy ograniczeniu animacji stoją
    { const TY = hillTop(TX) + 5, amp = RM ? 0 : wx === 'burza' ? 2.2 : wet || snowy ? 1.3 : .8, lean = RM ? 0 : wx === 'burza' ? 1 + Math.sin(t / 1300) * .8 : wet ? .3 : 0;
      const buf = renderTree(TREE, { w: W, h: H, ox: TX, oy: TY, ls, kind: sea.kind, snow: snowy && sea.kind === 'bare' || snowy && sea.kind === 'sparse', alt: !!sea.alt, sway: { amp, lean, t } });
      const col = []; (sea.leaf || []).forEach((c, i) => col[i + 1] = g(c, 0)); (sea.alt || []).forEach((c, i) => col[i + 16] = g(c, 0)); (sea.alt2 || []).forEach((c, i) => col[i + 21] = g(c, 0));
      BARK.forEach((c, i) => col[i + 6] = g(c, 0)); if (sea.bloom) { col[10] = g(sea.bloom[0], 0); col[11] = g(sea.bloom[1], 0); } col[13] = g('#f0f4fc', 0);
      for (let yy = 0; yy < H; yy++) { let i0 = 0; while (i0 < W) { const c = buf[yy * W + i0]; let i1 = i0 + 1; while (i1 < W && buf[yy * W + i1] === c) i1++; if (c) { x.fillStyle = col[c]; px(i0, yy, i1 - i0, 1); } i0 = i1; } }
      // kępki trawy przy nasadzie pnia, tylko obok kory (nigdy na niej)
      if (!snowy) { const gp = (xx, yy) => { if (!buf[yy * W + xx]) px(xx, yy, 1, 1); };
        x.fillStyle = Gc[2]; for (const [dx, dy] of [[-5, -1], [-6, -2], [5, -1], [6, -2], [6, -1]]) gp(TX + dx, TY + dy); x.fillStyle = Gc[3]; gp(TX - 6, TY - 2); } }
    // stary płot z żerdzi (po drzewie, bo stoi bliżej niż pień): dwa płotki (prawy w głąb, lewy w poprzek do ścieżki), dwie żerdzie (górna i dolna);
    // jasny wierzch żerdzi i bok słupka od słońca, ciemny spód; kępka trawy u nasady bliższych słupków, zimą czapki śniegu
    { const Cw = WOOD.map(c => css(gv(c, 0))), Sn = css(gv([238, 242, 250]));   // śnieg na płocie w barwie pory, jak na ziemi
      // żerdź jako czworokąt: górna krawędź i grubość liczone liniowo między słupkami (grubość z wysokości słupka, więc maleje płynnie
      // i monotonicznie w głąb, bez skoków 1↔2 px), w każdej kolumnie od góry: jasny wierzch, drewno, ciemny spód
      for (const FENCE of FENCES) for (const rail of [.78, .4]) for (let k = 0; k < FENCE.length - 1; k++) { const a = FENCE[k], b = FENCE[k + 1];
        const ax = a.x + a.lean * rail, bx = b.x + b.lean * rail, y0 = a.y - a.h * rail, y1 = b.y - b.h * rail, t0 = a.h * .16, t1 = b.h * .16;
        for (let X = Math.round(Math.min(ax, bx)); X <= Math.round(Math.max(ax, bx)); X++) { const q = Math.max(0, Math.min(1, (X - ax) / (bx - ax))), T = Math.max(1, Math.round(t0 + (t1 - t0) * q)), Y = Math.round(y0 + (y1 - y0) * q);
          const rows = T === 1 ? [0] : T === 2 ? [2, 0] : [2, ...Array(T - 2).fill(1), 0];
          rows.forEach((c, j) => { x.fillStyle = Cw[c]; px(X, Y + j, 1, 1); });
          if (snowy) { x.fillStyle = Sn; px(X, Y - 1, 1, 1); } } }
      for (const p of FENCES.flat()) { const w = p.h > 10 ? 3 : p.h > 5 ? 2 : 1, x0 = Math.round(p.x - w / 2), top = Math.round(p.y - p.h);
        for (let yy = top; yy <= Math.round(p.y); yy++) { const ox = Math.round(p.lean * (p.y - yy) / p.h); x.fillStyle = Cw[1]; px(x0 + ox, yy, w, 1);
          if (w > 1) { x.fillStyle = Cw[0]; px(ls < 0 ? x0 + ox + w - 1 : x0 + ox, yy, 1, 1); x.fillStyle = Cw[2]; if (w > 2) px(ls < 0 ? x0 + ox : x0 + ox + w - 1, yy, 1, 1); } }
        if (snowy) { x.fillStyle = Sn; px(x0 + Math.round(p.lean), top - 1, w, 1); }
        else if (p.h > 7 && Math.abs(p.x - TX) > 7 && (p.x < FX0 || p.y > WFRONT(Math.round(p.x), Math.round(CROP[sk].ht * 3)) + 1)) {   // kępki u nasady tylko na trawie, nie w pszenicy
          x.fillStyle = css(mix(G[1], G[2], .6)); px(x0 - 1, Math.round(p.y) - 1, 1, 2); px(x0 + w, Math.round(p.y) - 1, 1, 2); px(x0 + 1, Math.round(p.y) - 1, 1, 1); } } }
    // jesień: kilka liści (po 2 px) spada spokojnie z wiatrem (bez ograniczenia animacji)
    if (sk === 'jesien' && !RM) { const C = sea.leaf.map(c => g(c, 0)); for (const f of FALL) { const k = ((t / f.per) + f.ph) % 1, wind = wet ? 2 : 1, fx = f.x0 + k * f.dr * wind + Math.sin(k * 12 + f.ph * 6) * 2, fy = f.y0 + k * (H - f.y0 - 8);
      x.fillStyle = C[f.c]; px(fx, fy); x.fillStyle = C[f.c - 1]; px(fx + (Math.sin(k * 12 + f.ph * 6) > 0 ? 1 : -1), fy + 1); } }
    // pogoda: ukośne smugi deszczu, krople na szybie stoją i co jakiś czas jedna zjeżdża; śnieg płynie z lekkim bujaniem
    // opady i śnieg na parapecie w barwie pory (trochę jaśniej od ziemi, żeby były widoczne), bez stałej bieli, która w nocy świeciła
    { const r = rng(3), lt = (c, a) => { const v = mix(c, P.tint, P.tk * .7); return a == null ? css(v) : `rgba(${v[0] | 0},${v[1] | 0},${v[2] | 0},${a})`; };
      if (wet) { x.fillStyle = lt([210, 220, 240], .6); const sl = wx === 'burza' ? .5 : .35;
        for (let k = 0; k < (wx === 'burza' ? 60 : 40); k++) { const sx = r() * (W + 30), sp = .03 + r() * .015, sy = (r() * H + t * sp) % (H + 6) - 6, xx = sx - sy * sl; for (let q = 0; q < 4; q++) px(xx - q * sl, sy + q); }
        for (let k = 0; k < 20; k++) { const dx = r() * W | 0, slide = r() < .2 ? ((t * .004 + r() * 50) % 60) : 0, dy = (r() * H + slide) % H | 0; x.fillStyle = lt([255, 255, 255], .55); px(dx, dy); x.fillStyle = 'rgba(0,0,0,.25)'; px(dx, dy + 1);
          if (slide) { x.fillStyle = lt([200, 215, 240], .18); px(dx, dy - 5, 1, 5); } } }
      if (snowy) { for (let k = 0; k < 55; k++) { const sx = r() * W, sp = .006 + r() * .006, sy = (r() * H + t * sp) % H, xx = (sx + Math.sin(t / 1400 + k) * 2 + W) % W, big = r() < .2; x.fillStyle = r() < .3 ? lt([255, 255, 255]) : lt([216, 222, 238]); px(xx, sy, big ? 2 : 1, big ? 2 : 1); }
        x.fillStyle = lt([235, 240, 250], .55); for (let i = 0; i < W; i++) px(i, H - 2 - ((i * 7) % 3 === 0 ? 1 : 0), 1, 3); }   // śnieg na zewnętrznym parapecie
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
