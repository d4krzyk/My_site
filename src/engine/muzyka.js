// sekcja muzyki (Krzyk → muzyka): zinowa wyrwa, a za nią ciemny pokój PSX: telewizor z magnetowidem, kaseta na dywanie, pilot, okno z roletami.
// Sterowanie klikiem w obiekt: kaseta wsuwa się do magnetowidu, magnetowid wysuwa kasetę, pilot zmienia klip, ekran telewizora powiększa się na cały kadr (Esc albo kolejny klik cofa).
// Bez migających cząsteczek: kurz i losowe kreski na ekranie wyrzucone, zostaje stała plama światła z okna i spokojny szum tylko na pustym ekranie.
import * as THREE from 'three';
import { RM, loop } from './core';
import { ps1, loadPSX } from './psx';
import { soundOn, setSound, volGain, tloPod } from '../lib/sound';
import { tr } from '../lib/lang';
import * as V from './vhssound';
import { crtScreen } from './crt';
import { cables, bed } from './meble';
import { makeHL } from './muhl';
import { windowView } from './okno';
import { oko } from './cursor';

// dwa układy sceny: komputer (poziomo 16:10) i telefon (pionowo: telewizor u góry, dywan z kasetą i pilotem pod nim, wariant „dwa piętra”)
const PHONE = () => matchMedia('(max-width:700px)').matches;
const LAYOUTS = {
  land: { w: 512, h: 320, pw: 960, ph: 600, fov: 46, cam: [.62, .5, 1.8], look: [.5, .3, 0], tape: [.5, .42, .6], rem: [.8, .66], remUp: [.72, .22, .92], remHold: [.62, .34, 1.2], remS: 1.9, remL: [.78, .38, .95] },
  port: { w: 288, h: 480, pw: 540, ph: 900, fov: 50, cam: [.02, .5, 1.75], look: [.02, .12, 0], tape: [-.12, .66, .3], rem: [.15, .8], remUp: [.08, .26, .95], remHold: [.02, .2, 1.25], remS: 2.3, remL: [.08, .42, 1.0] },
};
// lista filmów (public/krzyk/clips.json, tworzy ją scripts/clips.mjs przy budowie), od najnowszych, tylko te z lokalnym plikiem: [etykieta, tytuł, adres pliku]
let CLIPS = [];
const fmt = s => Math.floor(s / 60) + ':' + String(Math.floor(s % 60)).padStart(2, '0');
const rng = s => () => (s = (s * 16807) % 2147483647) / 2147483647;
const ease = x => (x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x));
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));

// kanciasty obrys wyrwy (znormalizowany 0..1): prawie cała sekcja, zin tylko przy krawędziach
function tear() {
  const r = rng(911), W = 800, H = 500, P = [], L = W * .025, T = H * .03, Rr = W * .975, Bb = H * .97;
  const edge = (ax, ay, bx, by, n, ix, iy) => { for (let i = 0; i < n; i++) { const f = i / n, d = (r() - .35) * 26 + (i % 3 === 1 ? (r() - .5) * 40 : 0); P.push([(ax + (bx - ax) * f + ix * d) / W, (ay + (by - ay) * f + iy * d) / H]); } };
  edge(L, T, Rr, T, 9, 0, 1); edge(Rr, T, Rr, Bb, 6, -1, 0); edge(Rr, Bb, L, Bb, 9, 0, -1); edge(L, Bb, L, T, 6, 1, 0);
  return P;
}
// ozdoby brzegu wyrwy (corporate grunge: raster z ksera, suche pociągnięcia czarnego pędzla, czerwony tusz) na przezroczystej warstwie nad sceną.
// Sama wyrwa to wycięcie sceny (clip-path wg `tear()`), więc dookoła widać prawdziwe tło strony w tym miejscu, a nie własny boks z tłem.
function drawEdge(c) {
  const W = c.width, H = c.height, x = c.getContext('2d'), r = rng(37);
  x.clearRect(0, 0, W, H);
  const pts = tear().map(([u, v]) => [u * W, v * H]);
  // raster z ksera przy brzegu
  for (let k = 0; k < pts.length; k++) { const a = pts[k], b = pts[(k + 1) % pts.length]; for (let j = 0; j < 40; j++) { const f = r(); x.fillStyle = `rgba(0,0,0,${.3 + r() * .4})`; x.beginPath(); x.arc(a[0] + (b[0] - a[0]) * f + (r() - .5) * 30, a[1] + (b[1] - a[1]) * f + (r() - .5) * 30, .8 + r() * 1.8, 0, 7); x.fill(); } }
  // suche pociągnięcia czarnego pędzla wzdłuż brzegu, z przerwami włosia
  for (let k = 0; k < pts.length; k++) { const a = pts[k], b = pts[(k + 1) % pts.length]; if (r() < .25) continue;
    const dx = b[0] - a[0], dy = b[1] - a[1], len = Math.hypot(dx, dy) || 1, nx = -dy / len, ny = dx / len, off = (r() - .5) * 12;
    for (let h = 0; h < 12; h++) { const hh = (h - 6) * 1.4; x.strokeStyle = `rgba(6,5,8,${.25 + r() * .55})`; x.lineWidth = .6 + r() * 1.5; x.beginPath(); const s0 = r() * .15, s1 = .7 + r() * .3;
      x.moveTo(a[0] + dx * s0 + nx * (off + hh), a[1] + dy * s0 + ny * (off + hh));
      for (let q = 1; q <= 6; q++) { const f = s0 + (s1 - s0) * q / 6; if (r() < .12) { x.stroke(); x.beginPath(); x.moveTo(a[0] + dx * f + nx * (off + hh), a[1] + dy * f + ny * (off + hh)); continue; } x.lineTo(a[0] + dx * f + nx * (off + hh + (r() - .5) * 1.5), a[1] + dy * f + ny * (off + hh + (r() - .5) * 1.5)); }
      x.stroke(); } }
  // czerwony tusz: kilka smug i kropli
  for (let k = 0; k < 5; k++) { const a = pts[(r() * pts.length) | 0]; x.strokeStyle = `rgba(176,14,26,${.55 + r() * .3})`; x.lineWidth = 3 + r() * 5; x.lineCap = 'round'; x.beginPath(); x.moveTo(a[0], a[1]); x.lineTo(a[0] + (r() - .5) * 70, a[1] + (r() - .5) * 24); x.stroke();
    for (let q = 0; q < 6; q++) { x.fillStyle = 'rgba(176,14,26,.8)'; x.beginPath(); x.arc(a[0] + (r() - .5) * 60, a[1] + (r() - .5) * 40, .8 + r() * 2.2, 0, 7); x.fill(); } }
}

// homografia: płótno 2D (ekran, wyświetlacz VFD) przyklejone do prostokąta w modelu 3D
function solve8(A, b) { const n = 8, M = A.map((r, i) => [...r, b[i]]);
  for (let c = 0; c < n; c++) { let p = c; for (let r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[p][c])) p = r; [M[c], M[p]] = [M[p], M[c]];
    for (let r = 0; r < n; r++) { if (r === c) continue; const f = M[r][c] / M[c][c]; for (let k = c; k <= n; k++) M[r][k] -= f * M[c][k]; } }
  return M.map((r, i) => r[n] / r[i]); }
// homografia czworokąta src na czworokąt dst: u = (a x + b y + c) / (g x + h y + 1), v = (d x + e y + f) / (g x + h y + 1)
function homog(src, dst) { const A = [], b = [];
  for (let i = 0; i < 4; i++) { const [x, y] = src[i], [u, v] = dst[i]; A.push([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.push(u); A.push([0, 0, 0, x, y, 1, -v * x, -v * y]); b.push(v); }
  return solve8(A, b); }
const hApply = ([a, b, c, d, e, f, g, h], [x, y]) => { const w = g * x + h * y + 1; return [(a * x + b * y + c) / w, (d * x + e * y + f) / w]; };
const rectQ = (w, h) => [[0, 0], [w, 0], [w, h], [0, h]];
function quadT(w, h, q) { const [a, bb, c, d, e, f, g, hh] = homog(rectQ(w, h), q); return `matrix3d(${a},${d},0,${g},${bb},${e},0,${hh},0,0,1,0,${c},${f},0,1)`; }
// otoczka wypukła punktów 2D (łańcuch monotoniczny)
function hull(pts) { if (pts.length < 3) return pts; const p = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]), cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]), lo = [], up = [];
  for (const q of p) { while (lo.length > 1 && cr(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
  for (let i = p.length - 1; i >= 0; i--) { const q = p[i]; while (up.length > 1 && cr(up[up.length - 2], up[up.length - 1], q) <= 0) up.pop(); up.push(q); }
  lo.pop(); up.pop(); return lo.concat(up); }

// wyświetlacz VFD magnetowidu jak prawdziwy: cyfry i litery z 7 segmentów (turkusowo-zielone, z poświatą), pod nimi przygaszone wszystkie segmenty
// (duch „8”), po lewej ikony ▶ i ❚❚ (też z duchem); płótno 160×40, piksele ostre
const SEG = { 0: 'abcdef', 1: 'bc', 2: 'abdeg', 3: 'abcdg', 4: 'bcfg', 5: 'acdfg', 6: 'acdefg', 7: 'abc', 8: 'abcdefg', 9: 'abcdfg',
  A: 'abcefg', O: 'abcdef', C: 'adef', c: 'deg', d: 'bcdeg', E: 'adefg', h: 'cefg', H: 'bcefg', J: 'bcde', L: 'def', o: 'cdeg', P: 'abefg', r: 'eg', t: 'defg', Y: 'bcdfg', '-': 'g', ' ': '' };
const VFD_ON = '#5cffd8', VFD_GH = 'rgba(80,255,215,.09)', VFD_BG = '#03100f';
function vfdDraw(x, txt, icons, colon) {
  x.setTransform(1, 0, 0, 1, 0, 0); x.globalCompositeOperation = 'source-over'; x.shadowBlur = 0; x.fillStyle = VFD_BG; x.fillRect(0, 0, 160, 40);
  const seg = (cx, cy, s) => { const R = { a: [3, 0, 8, 3], b: [11, 2, 3, 10], c: [11, 15, 3, 10], d: [3, 24, 8, 3], e: [0, 15, 3, 10], f: [0, 2, 3, 10], g: [3, 12, 8, 3] }; for (const k of s) { const r = R[k]; x.fillRect(cx + r[0], cy + r[1], r[2], r[3]); } };
  const W = { ':': 7, '/': 11 }, gw = ch => W[ch] || 17, tw = [...txt].reduce((a, ch) => a + gw(ch), -3), sc = Math.min(1, 132 / Math.max(1, tw));
  // jedna warstwa: duch (wszystkie segmenty przygaszone) albo zapalone segmenty z poświatą
  const pass = lit => { x.fillStyle = lit ? VFD_ON : VFD_GH; x.shadowColor = VFD_ON; x.shadowBlur = lit ? 5 : 0;
    // ikony: ▶ (granie) i ❚❚ (pauza)
    x.setTransform(1, 0, 0, 1, 0, 0);
    // jedno pole ikon na wysokości cyfr: ▶ albo ❚❚ (duchy obu nakładają się jak w prawdziwym wyświetlaczu)
    if (!lit || icons.play) for (let i = 0; i < 10; i++) x.fillRect(4 + i, 13 + i * .7 | 0, 1, 15 - (i * 1.4 | 0));
    if (!lit || icons.pause) { x.fillRect(3, 13, 4, 15); x.fillRect(12, 13, 4, 15); }
    x.setTransform(sc, 0, 0, sc, 20 + (136 - tw * sc) / 2, 20 - 13.5 * sc); let cx = 0;
    for (const ch of txt) { if (ch === ':') { if (!lit || colon) { x.fillRect(cx + 2, 7, 3, 3); x.fillRect(cx + 2, 17, 3, 3); } }
      else if (ch === '/') { for (let i = 0; i < 9; i++) x.fillRect(cx + 1 + i * .9 | 0, 24 - i * 2.6 | 0, 2, 3); }
      else seg(cx, 0, lit ? (SEG[ch] || '') : SEG[8]);
      cx += gw(ch); } };
  pass(false); pass(true); pass(true); x.setTransform(1, 0, 0, 1, 0, 0); x.shadowBlur = 0;   // drugi przebieg zapalonych: jaśniejszy rdzeń nad poświatą
}
const quad = (l, t, r, b, z) => [[l, t], [r, t], [r, b], [l, b]].map(([a, c]) => new THREE.Vector3(a, c, z));
function mkOv(w, h) { const el = document.createElement('div'); el.className = 'mu-ov'; el.style.width = w + 'px'; el.style.height = h + 'px'; const c = document.createElement('canvas'); c.width = w; c.height = h; el.appendChild(c); return { el, c, x: c.getContext('2d') }; }
// usuwa z siatki fragment leżący za progiem z (u magnetowidu to wbudowana, leżąca kaseta)
function stripFront(root, zMin) { root.traverse(m => { if (!m.isMesh) return; const G = m.geometry, P = G.attributes.position, I = G.index ? Array.from(G.index.array) : Array.from({ length: P.count }, (_, i) => i), out = [];
  for (let f = 0; f < I.length; f += 3) { const z = (P.getZ(I[f]) + P.getZ(I[f + 1]) + P.getZ(I[f + 2])) / 3; if (z < zMin) out.push(I[f], I[f + 1], I[f + 2]); } G.setIndex(out); }); }

export function initMuzyka(host, A) {
  host.setAttribute('role', 'group'); host.setAttribute('aria-label', 'Pokój z telewizorem. Kliknij kasetę, magnetowid, pilot, ekran albo włącznik telewizora.');
  const view = document.createElement('div'); view.className = 'mu-view'; view.style.clipPath = 'polygon(' + tear().map(([u, v]) => (u * 100).toFixed(2) + '% ' + (v * 100).toFixed(2) + '%').join(',') + ')';   // wyrwa = wycięcie sceny
  const room = document.createElement('canvas'); room.className = 'mu-room';
  const ovTv = mkOv(192, 144), ovVfd = mkOv(160, 40);
  // film (element <video>) leży pod płótnem ekranu (które rysuje na nim prążki i napisy), w tej samej nakładce przyklejonej do modelu; ładuje się dopiero po kliknięciu kasety
  const ytWrap = document.createElement('div'); ytWrap.className = 'mu-yt'; ovTv.el.insertBefore(ytWrap, ovTv.c);
  // cały obraz ekranu (film, szum „BRAK SYGNAŁU”, niebieski ekran, BŁĄD TAŚMY, gaśnięcie) idzie przez filtr kineskopu (crt.js) na jednym płótnie;
  // płótno 2D ekranu (ovTv.c) jest już tylko źródłem obrazu dla filtra i nie leży na stronie (bez podwójnego obrazu)
  const crtCv = document.createElement('canvas'); crtCv.className = 'mu-crt'; crtCv.setAttribute('aria-hidden', 'true'); ovTv.el.replaceChild(crtCv, ovTv.c);
  const crt = crtScreen(crtCv);
  const paper = document.createElement('canvas'); paper.className = 'mu-edge'; paper.width = LAYOUTS[PHONE() ? 'port' : 'land'].pw; paper.height = LAYOUTS[PHONE() ? 'port' : 'land'].ph; paper.setAttribute('aria-hidden', 'true');
  view.append(room, ovTv.el, ovVfd.el); host.append(view, paper);
  drawEdge(paper);

  let lay = LAYOUTS[PHONE() ? 'port' : 'land'];
  const P = ps1(room, lay.w, lay.h, { clear: 0x020308, fog: [3.2, 9] }), scene = P.scene, cam = P.cam; cam.fov = lay.fov; cam.near = .05; cam.far = 50; cam.updateProjectionMatrix();
  const R = rng(5);
  const tex = (w, h, fn, rep) => { const c = document.createElement('canvas'); c.width = w; c.height = h; fn(c.getContext('2d', { willReadFrequently: true }), w, h); const t = P.tex(c); if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(rep[0], rep[1]); } return t; };
  // tekstury: dywan z plamami, okrągły dywan, tapeta w pasy z zaciekami, drewno, rolety, plama światła z okna
  const carpet = tex(64, 64, (x, w, h) => { for (let y = 0; y < h; y++) for (let i = 0; i < w; i++) { const weave = ((i >> 1) + (y >> 1)) % 2 ? 6 : -4, v = 22 + weave + (R() - .5) * 16; x.fillStyle = `rgb(${v * .78 | 0},${v * .74 | 0},${v * 1.18 | 0})`; x.fillRect(i, y, 1, 1); }
    for (let k = 0; k < 7; k++) { x.fillStyle = `rgba(0,0,0,${.15 + R() * .25})`; x.beginPath(); x.ellipse(R() * w, R() * h, 3 + R() * 10, 2 + R() * 7, R() * 3, 0, 7); x.fill(); } }, [6, 6]);
  const rug = tex(64, 64, (x, w, h) => { x.fillStyle = '#000'; x.fillRect(0, 0, w, h); for (let y = 0; y < h; y++) for (let i = 0; i < w; i++) { const d = Math.hypot(i - 32, y - 32) / 32; if (d > 1) continue; const ring = Math.floor(d * 6), v = (ring % 2 ? 44 : 28) + (R() - .5) * 12 + (((i >> 1) + (y >> 1)) % 2 ? 4 : 0), red = ring === 1 || ring === 4;
      x.fillStyle = `rgb(${(red ? v * 1.9 : v * .8) | 0},${(red ? v * .5 : v * .7) | 0},${(red ? v * .6 : v * 1.1) | 0})`; x.fillRect(i, y, 1, 1); }
    x.strokeStyle = 'rgba(180,150,90,.4)'; for (let a = 0; a < 8; a++) { x.beginPath(); x.moveTo(32, 32); x.lineTo(32 + Math.cos(a * .785) * 26, 32 + Math.sin(a * .785) * 26); x.stroke(); } });
  const wall = tex(64, 64, (x, w, h) => { for (let y = 0; y < h; y++) for (let i = 0; i < w; i++) { const v = 32 + ((i % 16) < 8 ? 3 : -2) + (R() - .5) * 8; x.fillStyle = `rgb(${v * 1.05 | 0},${v * .92 | 0},${v * .86 | 0})`; x.fillRect(i, y, 1, 1); }
    for (let k = 0; k < 9; k++) { x.fillStyle = `rgba(8,6,4,${.15 + R() * .2})`; x.fillRect(R() * w, 0, 1 + R() * 2, h * (.2 + R() * .8)); }
    for (let k = 0; k < 5; k++) { x.fillStyle = 'rgba(40,28,14,.22)'; x.beginPath(); x.arc(R() * w, R() * h, 4 + R() * 9, 0, 7); x.fill(); } x.fillStyle = 'rgba(0,0,0,.35)'; x.fillRect(0, h - 10, w, 10); }, [5, 1.4]);
  const wood = tex(32, 32, (x, w, h) => { for (let y = 0; y < h; y++) for (let i = 0; i < w; i++) { const v = 22 + Math.sin(y * .9 + Math.sin(i * .3) * 2) * 4 + (R() - .5) * 7; x.fillStyle = `rgb(${v * 1.25 | 0},${v * .85 | 0},${v * .6 | 0})`; x.fillRect(i, y, 1, 1); } });
  // widok za oknem (okno.js): wieś, drzewo, pora dnia i pogoda; tekstura przerysowuje się sama w pętli
  const okno = windowView(c => P.tex(c));
  // rolety podniesione: listwy zwinięte w pakiet u góry, niżej odsłonięta szyba
  const blindTex = tex(16, 64, (x, w, h) => { x.clearRect(0, 0, w, h); for (let y = 0; y < 21; y += 3) { x.fillStyle = '#4a423c'; x.fillRect(0, y, w, 3); x.fillStyle = '#6e655c'; x.fillRect(0, y, w, 1); x.fillStyle = '#1c1814'; x.fillRect(0, y + 2, w, 1); } x.fillStyle = '#2a2420'; x.fillRect(0, 20, w, 2); });
  // plama światła z okna: dwie szyby przedzielone szprosem (jak w widoku za oknem), brzegi o teksel ciemniejsze (miękki półcień), u góry wąski cień pakietu rolet;
  // v = 0 to dolna krawędź szyby, v = 1 górna (pod zwiniętymi roletami)
  const beamTex = tex(48, 32, (x, w, h) => { x.clearRect(0, 0, w, h); x.fillStyle = 'rgba(255,255,255,.45)'; x.fillRect(0, 0, w, h); x.fillStyle = '#fff'; x.fillRect(1, 2, w - 2, h - 3);
    x.clearRect(w / 2 - 1, 0, 2, h); x.fillStyle = 'rgba(255,255,255,.35)'; x.fillRect(w / 2 - 2, 0, 1, h); x.fillRect(w / 2 + 1, 0, 1, h);   // szpros
    x.clearRect(0, 0, w, 1); x.fillStyle = 'rgba(255,255,255,.25)'; x.fillRect(0, 1, w, 1); });   // cień pakietu rolet
  const disc = tex(32, 32, (x, w, h) => { const g = x.createRadialGradient(16, 16, 1, 16, 16, 15); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.5, 'rgba(220,235,255,.55)'); g.addColorStop(1, 'rgba(220,235,255,0)'); x.fillStyle = g; x.fillRect(0, 0, w, h); });
  const box = (w, h, d, m, x0, y0, z0) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d, 2, 2, 2), m); b.position.set(x0, y0, z0); scene.add(b); return b; };
  const addBasic = o => new THREE.MeshBasicMaterial(o);

  const FY = 0;
  // podłoga, okrągły dywan, ściany
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(8, 6, 32, 24), P.mat({ map: carpet })); floor.rotation.x = -Math.PI / 2; floor.position.set(.4, FY, -.4); scene.add(floor);
  const rugM = new THREE.Mesh(new THREE.CircleGeometry(.95, 14), P.mat({ map: rug, transparent: true, alphaTest: .05, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 })); rugM.rotation.x = -Math.PI / 2; rugM.position.set(.02, .002, .12); scene.add(rugM);
  const back = new THREE.Mesh(new THREE.PlaneGeometry(8, 2.8, 32, 10), P.mat({ map: wall })); back.position.set(.4, FY + 1.4, -1.7); scene.add(back);
  const rightW = new THREE.Mesh(new THREE.PlaneGeometry(6, 2.8, 20, 10), P.mat({ map: wall })); rightW.rotation.y = -Math.PI / 2; rightW.position.set(2.7, FY + 1.4, .6); scene.add(rightW);
  const leftW = new THREE.Mesh(new THREE.PlaneGeometry(6, 2.8, 20, 10), P.mat({ map: wall })); leftW.rotation.y = Math.PI / 2; leftW.position.set(-1.9, FY + 1.4, .6); scene.add(leftW);
  // okno z roletami po prawej (obniżone, żeby niebo nie chowało się pod brzegiem wyrwy), za nim wieś
  const WX = 1.3, WY = FY + 1.2, WW = .9, WH = 1.05;
  const cityP = new THREE.Mesh(new THREE.PlaneGeometry(WW, WH), addBasic({ map: okno.tex })); cityP.position.set(WX, WY, -1.69); scene.add(cityP);
  const frM = P.mat({ map: wood, color: 0x7a7a7a });
  box(WW + .12, .07, .07, frM, WX, WY + WH / 2 + .03, -1.66); box(WW + .12, .07, .07, frM, WX, WY - WH / 2 - .03, -1.66); box(.07, WH + .1, .07, frM, WX - WW / 2 - .03, WY, -1.66); box(.07, WH + .1, .07, frM, WX + WW / 2 + .03, WY, -1.66); box(WW + .2, .04, .14, frM, WX, WY - WH / 2 - .08, -1.62);
  const blindM = new THREE.Mesh(new THREE.PlaneGeometry(WW, WH * .97), P.mat({ map: blindTex, transparent: true, alphaTest: .1, side: THREE.DoubleSide })); blindM.position.set(WX, WY + WH * .015, -1.65); scene.add(blindM);
  // światło z okna przy podniesionych roletach: jedna plama w kształcie szyb na podłodze, rzut równoległy odsłoniętej szyby (pod pakietem listew)
  // wzdłuż kierunku światła z okna (z góry, w głąb pokoju i trochę w lewo, więc nie wchodzi na łóżko); dawne paski jak od listew żaluzji usunięte
  const LD = new THREE.Vector3(-.26, -.8, 1), GT = WY + WH / 2 - WH * .97 * 22 / 64, GB = WY - WH / 2;   // GT: dolny brzeg pakietu rolet
  const onFloor = (x0, y0) => [x0 - LD.x / LD.y * y0, FY + .004, -1.69 - LD.z / LD.y * y0];
  const beamG = new THREE.BufferGeometry();
  beamG.setAttribute('position', new THREE.Float32BufferAttribute([...onFloor(WX - WW / 2, GB), ...onFloor(WX + WW / 2, GB), ...onFloor(WX + WW / 2, GT), ...onFloor(WX - WW / 2, GT)], 3));
  beamG.setAttribute('uv', new THREE.Float32BufferAttribute([0, 0, 1, 0, 1, 1, 0, 1], 2)); beamG.setIndex([0, 2, 1, 0, 3, 2]);   // rzut równoległy: odwzorowanie afiniczne, bez zniekształceń
  const fS = new THREE.Mesh(beamG, addBasic({ map: beamTex, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: .1, color: 0xffa868, side: THREE.DoubleSide })); fS.renderOrder = 2; scene.add(fS);   // po dywanie (oba przezroczyste), żeby plama kładła się też na nim
  // kable z listwą zasilającą za telewizorem i łóżko pod oknem (meble.js); łóżka nie ma w pionowym układzie telefonu
  cables({ P, scene }); const bedG = bed({ P, scene, x0: WX + WW / 2 - .15 });

  // światło: otoczenie i światło z okna w barwie pory dnia i pogody (okno.js; noc jak dawniej: bardzo słabe, ciepłe), poświata ekranu
  const ambL = new THREE.AmbientLight(0x2a3158, 1.25); scene.add(ambL);
  const cityL = new THREE.DirectionalLight(0xff9a60, .22); cityL.position.set(2, 1.2, -2); scene.add(cityL);
  const blueL = new THREE.DirectionalLight(0x5a78ff, .3); blueL.position.set(-2, 1.5, 2); scene.add(blueL);
  const winL = new THREE.PointLight(0xffa060, .5, 3.6, 1.5); winL.position.set(WX, WY, -1.2); scene.add(winL);
  const glowL = new THREE.PointLight(0x9fcfff, .5, 3.4, 1.5); glowL.position.set(0, .42, .5); scene.add(glowL);
  const remL = new THREE.PointLight(0x9fb4ff, 1.5, 1.3, 1.4); remL.position.set(.78, .38, .95); scene.add(remL);
  const scrGlow = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 1.2), addBasic({ map: disc, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: .25, color: 0x6f9fff })); scrGlow.position.set(0, .42, .45); scene.add(scrGlow);

  const camBase = new THREE.Vector3(), lookBase = new THREE.Vector3(), camZ = new THREE.Vector3(), lookZ = new THREE.Vector3(0, .425, .229);
  const tvC = quad(-.271, .538, .271, .049, .229), vfC = quad(.07, .112, .21, .077, .233);
  const pin = (el, obj, corners) => { const cw = room.clientWidth, ch = room.clientHeight; if (!cw) return; obj.updateWorldMatrix(true, false); cam.updateMatrixWorld();
    const q = corners.map(v => { const p = v.clone().applyMatrix4(obj.matrixWorld).project(cam); return [(p.x + 1) / 2 * cw, (1 - p.y) / 2 * ch]; }); el.style.transform = quadT(el.offsetWidth, el.offsetHeight, q); el.style.visibility = 'visible'; return q; };

  // ---- odtwarzacz: tylko lokalne pliki ze strony (public/krzyk/klipy/<id>.mp4, pole „f” w clips.json); filmów bez pliku telewizor nie pokazuje (decyzja autora)
  let yt = null, ytState = -1, ytErr = false, ytAt = 0, shown = false, vidAt = 0;
  let hiss = null; const stopHiss = () => { if (hiss) hiss.stop(); hiss = null; };   // szum śledzenia z niebieskiego ekranu (dźwięk: vhssound)
  const clipN = () => Math.max(1, CLIPS.length);
  // zasilanie telewizora (przycisk na dolnej ramce obudowy): wyłączony kineskop jest ciemny, bez szumu i bez dźwięku pustego ekranu; film pauzuje
  // i rusza po włączeniu (pwWas). Stan pamiętany w przeglądarce, domyślnie włączony. pwAt: chwila przełączenia (gaśnięcie do kropki, rozgrzewanie)
  let power = false, pwAt = -1e9, pwWas = false;   // przy każdym wejściu telewizor jest wyłączony, żeby sam nie szumiał
  // głośność filmu (przyciski z głośnikiem na pilocie): 0–10 kresek, pamiętana w przeglądarce; przy wyłączonym dźwięku strony film i tak jest wyciszony
  let vol = 8, volAt = -1e9; try { const q = parseInt(localStorage.getItem('krzyk-tv-vol'), 10); if (q >= 0 && q <= 10) vol = q; } catch (e) {}
  let podK = 1, podT = 1, podId = 0; const bezTla = tloPod(v => { podT = v; clearInterval(podId); podId = setInterval(() => { podK += Math.sign(podT - podK) * Math.min(.11, Math.abs(podT - podK)); if (podK === podT) clearInterval(podId); applyMute(); }, 50); });   // film schodzi płynnie pod inny dźwięk (np. karty)
  const applyMute = () => { if (!yt) return; try { yt.el.volume = vol / 10 * Math.min(1, volGain()) * podK; soundOn() ? yt.unMute() : yt.mute(); } catch (e) {} };
  const setVol = dv => { if (dv > 0 && !soundOn()) setSound(true); else vol = Math.max(0, Math.min(10, vol + dv));   // „głośniej” przy wyłączonym dźwięku najpierw go włącza
    try { localStorage.setItem('krzyk-tv-vol', String(vol)); } catch (e) {} volAt = performance.now(); applyMute(); };
  // pasek głośności jak w starych telewizorach: napis i rząd kresek pośrodku dołu ekranu, gaśnie po ok. 2 s (rysowany na OSD, więc przechodzi przez filtr kineskopu)
  const volBar = g => { const ts = performance.now() - volAt; if (ts > 2300) return false; g.save(); g.globalAlpha = Math.min(1, (2300 - ts) / 400);
    g.font = '16px VT323, monospace'; g.textAlign = 'center'; g.textBaseline = 'top'; g.shadowColor = '#000'; g.shadowBlur = 3; g.fillStyle = '#fff';
    const on = soundOn(); g.fillText(on ? tr('GŁOŚNOŚĆ', 'VOLUME') : tr('DŹWIĘK WYŁ.', 'SOUND OFF'), 96, 92);
    for (let i = 0; i < 10; i++) { g.fillStyle = on && i < vol ? (i < 7 ? '#38ff5c' : i < 9 ? '#ffd23a' : '#ff5a6a') : 'rgba(255,255,255,.25)'; g.fillRect(47 + i * 10, 112, 7, 10); }
    g.restore(); return true; };
  // film ładuje się już przy wsuwaniu kasety, ale rusza dopiero po jej wsunięciu i rozruchu, gdy stan zmieni się na „play” (startClip); wcześniej na telefonie muzyka grała w trakcie wsuwania
  const startClip = () => { if (!yt || ytErr) return; if (!power) { pwWas = true; return; } try { applyMute(); yt.playVideo(); } catch (e) {} };
  const mkLocal = () => { const v = document.createElement('video'); v.playsInline = true; v.setAttribute('playsinline', ''); v.preload = 'auto'; v.disablePictureInPicture = true; ytWrap.appendChild(v);
    const st = n => { ytState = n; };
    const p = { el: v,   // sam <video> jest niewidoczny pod spodem, obraz rysuje filtr CRT (crtCv)
      playVideo() { const r = v.play(); if (r && r.catch) r.catch(() => { if (!v.muted) { v.muted = true; v.play().catch(() => {}); } }); },   // przeglądarka nie pozwoliła grać z dźwiękiem: gra wyciszony
      pauseVideo() { v.pause(); }, seekTo(t) { v.currentTime = t; }, getCurrentTime() { return v.currentTime; }, getDuration() { return v.duration; }, mute() { v.muted = true; }, unMute() { v.muted = false; },
      cue(src) { v.src = src; v.load(); }, destroy() { v.pause(); v.removeAttribute('src'); v.load(); v.remove(); } };
    v.addEventListener('playing', () => st(1)); v.addEventListener('pause', () => { if (!v.ended) st(2); }); v.addEventListener('waiting', () => st(3));
    v.addEventListener('ended', () => { ytState = 0; jump(1); }); v.addEventListener('error', () => { if (v.getAttribute('src')) { ytErr = true; stopHiss(); V.tapeError(); } });
    return p; };
  const playClip = i => { const c = CLIPS[i]; if (!c) return; ytErr = false; ytState = -1; ytAt = performance.now(); shown = false;
    yt = yt || mkLocal(); yt.cue(c[2]); applyMute(); if (state === 'play') startClip(); };
  const stopClip = () => { try { if (yt && yt.pauseVideo) yt.pauseVideo(); } catch (e) {} ytState = -1; };
  const onSnd = () => { applyMute(); if (!soundOn()) stopHiss(); }; addEventListener('krzyk-sound', onSnd); addEventListener('krzyk-vol', applyMute);
  fetch(A.clips).then(r => r.json()).then(d => { CLIPS = (d.clips || []).filter(c => c.f).map((c, i) => ['KLIP ' + String(i + 1).padStart(2, '0'), c.title.replace(/^krzyk\s*[-–]\s*/i, '').toUpperCase(), new URL(c.f, new URL(A.clips, location.href)).href]); }).catch(() => {});
  V.setBase(new URL('snd/', new URL(A.clips, location.href)).href);   // próbki dźwięków magnetowidu (public/krzyk/snd), wczytują się dopiero przy włączonym dźwięku

  let alive = true;
  const off = () => { alive = false; bezTla(); clearInterval(podId); okno.stop(); stopHiss(); V.noSignal(false); try { crt.dispose(); } catch (e) {} removeEventListener('krzyk-sound', onSnd); removeEventListener('krzyk-vol', applyMute); try { if (yt) yt.destroy(); } catch (e) {} try { mq.removeEventListener('change', onMq); } catch (e) {} removeEventListener('keydown', onKey); room.removeEventListener('click', onClick); room.removeEventListener('pointermove', onMove); try { P.r.dispose(); } catch (e) {} };
  const onKey = e => { if (e.key === 'Escape') { zin = false; zrem = false; } };
  let zin = false, zrem = false, zr = 0;   // zin: powiększony telewizor, zrem: powiększony pilot (z przyciskami)
  const tv = new THREE.Group(), vcr = new THREE.Group(), cas = new THREE.Group(), rem = new THREE.Group();
  // włącznik na dolnej ramce telewizora, po prawej pod ekranem: mała, ciemna bryła z diodą (zielona: włączony, czerwona: czuwanie);
  // niewidoczna, większa strefa trafienia (na telefonie jeszcze większa, pod palec)
  const pwBtn = new THREE.Group(), pwLed = new THREE.MeshBasicMaterial({ color: 0x38ff5c });
  const pwHit = new THREE.Mesh(new THREE.BoxGeometry(.11, .06, .05), new THREE.MeshBasicMaterial()); pwHit.visible = false;
  let state = 'idle', st0 = 0, tNow = 0, clip = 0, r0 = -1, zoom = 0, bootMs = 700, inSnd = false;   // bootMs: rozruch po wsunięciu kasety trwa dłużej (ładowanie taśmy w próbce), po zmianie utworu krócej
  let restRy = .6; const restP = new THREE.Vector3(), lift = new THREE.Vector3(-.108, .2, .62), front = new THREE.Vector3(-.108, .076, .3), inside = new THREE.Vector3(-.108, .076, .02);
  const remRest = new THREE.Vector3(), remUp = new THREE.Vector3(), tvAim = new THREE.Vector3(0, .42, .2); let qRest = null;
  const placeTape = k => { const p = new THREE.Vector3(); let ry = 0;
    if (k < .4) { const u = ease(k / .4); p.lerpVectors(restP, lift, u); p.y += Math.sin(u * Math.PI) * .05; ry = restRy * (1 - u); }
    else if (k < .7) { p.lerpVectors(lift, front, ease((k - .4) / .3)); }
    else { p.lerpVectors(front, inside, ease((k - .7) / .3)); }
    cas.position.copy(p); cas.rotation.set(0, ry, 0); };
  const resetCas = () => { cas.visible = true; placeTape(0); };
  const insert = () => { if (state !== 'idle') return; if (!power) setPower(true); if (RM) { state = 'play'; cas.visible = false; st0 = tNow; playClip(clip); return; } playClip(clip); state = 'in'; inSnd = false; st0 = tNow; };
  const eject = () => { if (state === 'idle' || state === 'out') return; stopClip(); stopHiss(); if (state === 'in') { resetCas(); state = 'idle'; return; } if (RM) { state = 'idle'; resetCas(); return; } V.ejectSeq(); state = 'out'; st0 = tNow; cas.visible = true; placeTape(1); };
  // przyciski pilota: poprzedni / następny utwór, pauza i wznowienie, od początku (działają, gdy kaseta jest w magnetowidzie; „play” przy pustym magnetowidzie wsuwa kasetę)
  const rbbC = new THREE.Vector3(), remHold = new THREE.Vector3(), qHold = new THREE.Quaternion().multiplyQuaternions(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), .2 + Math.PI), new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(1, 0, 0), -Math.PI / 2 + .785));   // czubek w górę, odchylony do tyłu o 45° tak, że przyciski patrzą na widza (ekran ku kamerze i w górę), lekko obrócony
  let osdLabel = 'PLAY ▶';
  const jump = d => { if (state !== 'play' && state !== 'boot') return;
    // poprzedni utwór milknie od razu, ekran wraca do niebieskiego, a nowy dostaje własny rozruch (szum śledzenia aż do startu, potem OSD) jak przy pierwszym wsunięciu kasety
    stopClip(); stopHiss(); shown = false; ytWrap.style.visibility = 'hidden'; osdLabel = d > 0 ? '▶▶ NEXT' : '◀◀ PREV';
    clip = (clip + d + clipN()) % clipN(); playClip(clip); V.switchNoise(); bootMs = 700; state = 'boot'; st0 = tNow; };
  const togglePause = () => { if (state === 'idle') { insert(); return; } if (state !== 'play' || !yt) return; V.pauseClick(); try { if (ytState === 2) yt.playVideo(); else if (ytState === 1) yt.pauseVideo(); } catch (e) {} };
  const restart = () => { if (state !== 'play' || !yt) return; V.pauseClick(); try { yt.seekTo(0, true); yt.playVideo(); } catch (e) {} vidAt = performance.now(); };
  const setPower = on => { if (on === power) return; power = on; pwAt = tNow;
    if (!on) { V.pauseClick(); stopHiss(); V.noSignal(false); if (yt && ytState === 1) { pwWas = true; try { yt.pauseVideo(); } catch (e) {} } }
    else { V.switchNoise(); if (state === 'play' && !shown && !ytErr) hiss = V.trackingHiss(); if (pwWas && (state === 'play')) { pwWas = false; startClip(); } pwWas = false; } };
  // dioda w okienku na czubku pilota: po kliknięciu przycisku dwa krótkie czerwone błyski i wygaszenie; w spoczynku zostaje ciemne okienko
  let ledAt = -1e9; const rLed = new THREE.MeshBasicMaterial({ color: 0xff2a1e }), rGlow = new THREE.MeshBasicMaterial({ color: 0, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false }), rLedG = new THREE.Group(); rLedG.visible = false;
  const ledLum = a => a < 0 ? 0 : RM ? (a < 350 ? 1 : 0) : a < 110 ? 1 : a < 170 ? .25 : a < 300 ? 1 : a < 380 ? .55 : a < 460 ? .25 : 0;
  const press = name => { V.remoteClick(); ledAt = tNow; if (!power && name !== 'voldn' && name !== 'volup') { setPower(true); return; }   /* pilot przy wyłączonym telewizorze najpierw go włącza */ const pd = pads.find(q => q.name === name); if (pd) pd.t = tNow; if (name === 'prev') jump(-1); else if (name === 'next') jump(1); else if (name === 'pause') togglePause(); else if (name === 'again') restart(); else if (name === 'voldn') setVol(-1); else if (name === 'volup') setVol(1); };
  const pads = [];
  const ray = new THREE.Raycaster(), mv = new THREE.Vector2();
  const pick = e => { const rc = room.getBoundingClientRect(); mv.set(((e.clientX - rc.left) / rc.width) * 2 - 1, -((e.clientY - rc.top) / rc.height) * 2 + 1); ray.setFromCamera(mv, cam);
    const hit = o => ray.intersectObject(o, true).length > 0;
    if (state === 'idle' && cas.visible && hit(cas)) return 'tape'; if (hit(rem)) return 'remote'; if (pwHit.parent && hit(pwHit)) return 'power'; if (hit(vcr)) return 'vcr'; if (hit(tv)) return 'tv'; return ''; };
  const pickPad = e => { const rc = room.getBoundingClientRect(); mv.set(((e.clientX - rc.left) / rc.width) * 2 - 1, -((e.clientY - rc.top) / rc.height) * 2 + 1); ray.setFromCamera(mv, cam);
    const h = ray.intersectObjects(pads.map(q => q.h), false)[0]; return h ? pads.find(q => q.h === h.object).name : ''; };
  const onClick = e => {
    if (zrem && zr > .5) { const b = pickPad(e); if (b) press(b); else zrem = false; return; }          // w powiększeniu pilota: klik w przycisk albo poza pilotem (cofa)
    if (zin && zoom > .4) { zin = false; return; }
    const h = pick(e); if (h === 'tape') insert(); else if (h === 'power') setPower(!power); else if (h === 'vcr') eject(); else if (h === 'remote') { zrem = true; zin = false; if (RM) zr = 1; } else if (h === 'tv') { zin = true; zrem = false; if (RM) zoom = 1; } };
  let hov = '', hT = 0, hR = 0, hP = 0, HL = null;   // podświetlenie przedmiotu pod kursorem (muhl.js)
  // kursor strony: oko nad tym, co klikalne (przedmioty, przyciski pilota, powiększony telewizor), poza tym klucz; nigdy kursor systemowy.
  // Myszka może stać, a przedmiot odlecieć, więc pętla sprawdza to samo miejsce co 0,2 s (mvE, mvT).
  let mvE = null, mvT = 0;
  const onMove = e => { hov = zrem || zin ? '' : pick(e); mvE = e.pointerType === 'touch' ? null : e; oko(room, zrem ? zr > .5 && !!pickPad(e) : zin || !!hov); };
  room.addEventListener('click', onClick); room.addEventListener('pointermove', onMove); room.addEventListener('pointerleave', () => { hov = ''; mvE = null; }); addEventListener('keydown', onKey);
  // tylko dla testów (tests/, window.__krzykTest ustawia skrypt testu): położenie kasety na ekranie, żeby test kliknął ją jak gość
  if (window.__krzykTest) window.__krzykTest.tape = () => { const p = new THREE.Box3().setFromObject(cas).getCenter(new THREE.Vector3()).project(cam), rc = room.getBoundingClientRect();
    return { x: rc.left + (p.x + 1) / 2 * rc.width, y: rc.top + (1 - p.y) / 2 * rc.height, ready: cas.children.length > 0 && cas.visible, state }; };
  // tak samo położenie pilota (name 'remote') albo jego przycisku na ekranie, głośność filmu i stan pilota (zr: 1 = w powiększeniu)
  if (window.__krzykTest) window.__krzykTest.obj = name => { const pd = pads.find(q => q.name === name), o = name === 'power' ? pwBtn : pd ? pd.m : rem; rem.updateMatrixWorld(true); tv.updateMatrixWorld(true);
    const p = new THREE.Box3().setFromObject(o).getCenter(new THREE.Vector3()).project(cam), rc = room.getBoundingClientRect();
    return { x: rc.left + (p.x + 1) / 2 * rc.width, y: rc.top + (1 - p.y) / 2 * rc.height, zr, vol, muted: yt ? yt.el.muted : null, v: yt ? yt.el.volume : null, power, noise: V.noSignalOn(),
      lum: (() => { const d = sx.getImageData(0, 0, 192, 144).data; let a = 0; for (let i = 0; i < d.length; i += 4) a += d[i] + d[i + 1] + d[i + 2]; return a / (d.length / 4) / 3; })() }; };   // lum: średnia jasność obrazu ekranu (0–255)

  // układ zależny od ekranu: rozmiar płótna, kamera, położenie kasety i pilota, zoom ekranu dopasowany do szerokości, zin w odpowiednich proporcjach
  const applyLayout = () => { lay = LAYOUTS[PHONE() ? 'port' : 'land']; bedG.visible = fS.visible = lay === LAYOUTS.land; pwHit.scale.setScalar(lay === LAYOUTS.port ? 1.6 : 1);
    P.resize(lay.w, lay.h); cam.fov = lay.fov; cam.updateProjectionMatrix();
    camBase.set(...lay.cam); lookBase.set(...lay.look); restP.set(lay.tape[0], FY + .017, lay.tape[1]); restRy = lay.tape[2];
    remRest.set(lay.rem[0], FY + .016, lay.rem[1]); remUp.set(...lay.remUp); remHold.set(...lay.remHold); remL.position.set(...lay.remL);
    const tn = Math.tan(lay.fov * Math.PI / 360), asp = lay.w / lay.h, d = Math.max(.82, .54 / (.8 * 2 * tn * asp), .4 / (.92 * tn));   // cały ekran 4:3 mieści się i na szerokość, i na wysokość
    camZ.set(0, .425, .229 + d);
    if (paper.width !== lay.pw || paper.height !== lay.ph) { paper.width = lay.pw; paper.height = lay.ph; drawEdge(paper); }
    if (state === 'idle' && cas.children.length) placeTape(0); if (rem.children.length && r0 < 0) rem.position.copy(remRest); };
  applyLayout(); cam.position.copy(camBase); cam.lookAt(lookBase);
  const mq = matchMedia('(max-width:700px)'), onMq = () => applyLayout(); mq.addEventListener('change', onMq);
  // wyświetlacz VFD: w klatce ustawia się tylko treść (vfd), rysuje ją vfdFlush po ustawieniu modeli (płótno przerysowuje się tylko przy zmianie
  // albo gdy coś go zasłania): bez kasety godzina z zegara gościa z migającym dwukropkiem, w trakcie filmu „ile/na ile”, pauza ❚❚, LOAd, EJEct, Ch nn, Err
  let vTxt = '', vIco = {}, vCol = true, vKey = '', vCutWas = false;
  const vfd = (s, ico = {}, col = true) => { vTxt = s; vIco = ico; vCol = col; };
  const clock = () => { const d = new Date(), h = d.getHours(); return [(h < 10 ? ' ' : '') + h + ':' + String(d.getMinutes()).padStart(2, '0'), RM || d.getSeconds() % 2 === 0]; };
  const playTime = () => { const c = yt && yt.getCurrentTime ? yt.getCurrentTime() || 0 : 0, du = yt && yt.getDuration ? yt.getDuration() : NaN; return fmt(c) + (du > 0 && isFinite(du) ? '/' + fmt(du) : ''); };
  // kaseta i pilot przed magnetowidem zasłaniają wyświetlacz: część bryły przed płaszczyzną VFD (prostopadłościan z obwiedni modelu, przycięty płaszczyzną)
  // rzutowana na ekran, przeliczona homografią do układu płótna i wycięta z niego (destination-out); nakładka 2D leży nad sceną, więc sama głębia tu nie działa
  const occ = [], vP0 = new THREE.Vector3(), vN = new THREE.Vector3(), vT = new THREE.Vector3();
  const EDG = [[0, 1], [1, 3], [3, 2], [2, 0], [4, 5], [5, 7], [7, 6], [6, 4], [0, 4], [1, 5], [2, 6], [3, 7]];
  const vfdCuts = q => { const cw = room.clientWidth, ch = room.clientHeight, out = []; if (!cw || !q) return out;
    vP0.set(.14, .0945, .233).applyMatrix4(vcr.matrixWorld); vN.set(0, 0, 1).transformDirection(vcr.matrixWorld); const Hs = homog(q, rectQ(160, 40));
    const scr = p => { vT.copy(p).project(cam); return hApply(Hs, [(vT.x + 1) / 2 * cw, (1 - vT.y) / 2 * ch]); };
    for (const { g, b } of occ) { if (!g.visible) continue; g.updateMatrixWorld(true);
      const C = [0, 1, 2, 3, 4, 5, 6, 7].map(i => new THREE.Vector3(i & 1 ? b.max.x : b.min.x, i & 2 ? b.max.y : b.min.y, i & 4 ? b.max.z : b.min.z).applyMatrix4(g.matrixWorld)), D = C.map(p => vT.subVectors(p, vP0).dot(vN));
      if (D.every(d => d <= 0)) continue; const pts = [];
      C.forEach((p, i) => { if (D[i] > 0) pts.push(scr(p)); });
      for (const [i, j] of EDG) if ((D[i] > 0) !== (D[j] > 0)) pts.push(scr(C[i].clone().lerp(C[j], D[i] / (D[i] - D[j]))));
      const hp = hull(pts); if (hp.length < 3) continue; const us = hp.map(p => p[0]), vs = hp.map(p => p[1]);
      if (Math.max(...us) > 0 && Math.min(...us) < 160 && Math.max(...vs) > 0 && Math.min(...vs) < 40) out.push(hp); }
    return out; };
  let vQ = null;
  const vfdFlush = () => { const cuts = vfdCuts(vQ), key = vTxt + '|' + !!vIco.play + !!vIco.pause + vCol;
    if (key === vKey && !cuts.length && !vCutWas) return; vKey = key; vCutWas = cuts.length > 0;
    const vx = ovVfd.x; vfdDraw(vx, vTxt, vIco, vCol);
    if (cuts.length) { vx.globalCompositeOperation = 'destination-out'; vx.fillStyle = '#000'; for (const hp of cuts) { vx.beginPath(); hp.forEach(([u, v], i) => i ? vx.lineTo(u, v) : vx.moveTo(u, v)); vx.closePath(); vx.fill(); } vx.globalCompositeOperation = 'source-over'; } };
  // tylko dla testów: logiczna treść wyświetlacza (np. „21:47”, „▶1:23/3:45”, „II 1:23/3:45”) i to, czy coś go teraz zasłania
  if (window.__krzykTest) window.__krzykTest.vfd = () => ({ text: (vIco.pause ? 'II ' : vIco.play ? '▶' : '') + vTxt.trim(), cut: vCutWas });
  // napis, który się nie mieści w szerokości w, przesuwa się bokiem (po krótkim postoju na początku), żeby dało się go przeczytać w całości
  const ticker = (txt, x, y, w, ts, g = sx) => { const tw = g.measureText(txt).width; if (tw <= w) { g.fillText(txt, x, y); return; }
    g.save(); g.beginPath(); g.rect(x - 1, y - 3, w + 2, 22); g.clip(); const gap = 24, off = Math.max(0, ts - 900) * .045 % (tw + gap); g.fillText(txt, x - off, y); g.fillText(txt, x - off + tw + gap, y); g.restore(); };
  // niebieski ekran magnetowidu z pasmem śledzenia (szumowa wstęga wędrująca w górę) i opcjonalnym OSD „PLAY ▶”
  const blueScreen = (e, osd) => { sx.fillStyle = '#1428c8'; sx.fillRect(0, 0, 192, 144);
    const g = sx.createLinearGradient(0, 0, 0, 144); g.addColorStop(0, 'rgba(255,255,255,.07)'); g.addColorStop(1, 'rgba(0,0,0,.18)'); sx.fillStyle = g; sx.fillRect(0, 0, 192, 144);
    const by = 150 - ((e / 11) % 190); for (let y = 0; y < 16; y++) { const yy = Math.round(by + y); if (yy < 0 || yy >= 144) continue; const k = Math.sin(y / 16 * Math.PI); sx.fillStyle = `rgba(255,255,255,${(.12 + .5 * Math.random()) * k})`; sx.fillRect(0, yy, 192, 1); }
    // bez własnych linii obrazu: linie dokłada filtr kineskopu (crt.js), a podwójne dudniły ze sobą
    const vg = sx.createRadialGradient(96, 72, 50, 96, 72, 120); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,.4)'); sx.fillStyle = vg; sx.fillRect(0, 0, 192, 144);
    if (osd) { sx.font = '16px VT323, monospace'; sx.textAlign = 'left'; sx.textBaseline = 'top'; sx.shadowColor = '#000'; sx.shadowBlur = 3; sx.fillStyle = '#fff'; sx.fillText(Math.floor(e / 500) % 2 ? osdLabel : osdLabel.replace(/[▶◀]/g, ''), 8, 6); sx.shadowBlur = 0; } };
  const sx = ovTv.x, img = sx.createImageData(192, 144);
  // OSD w trakcie filmu rysuje się na osobnym, przezroczystym płótnie, które filtr kineskopu (crt.js) nakłada na film przed efektami,
  // więc napisy są częścią obrazu (szkło, poświata, rozjazd kolorów, kratka), a nie warstwą wklejoną nad nim
  const osdC = document.createElement('canvas'); osdC.width = 192; osdC.height = 144; const ox = osdC.getContext('2d');
  const pwC = document.createElement('canvas'); pwC.width = 192; pwC.height = 144; const pwX = pwC.getContext('2d');   // kopia obrazu do gaśnięcia i rozgrzewania kineskopu

  Promise.all([loadPSX(P, A.tv), loadPSX(P, A.vcr), loadPSX(P, A.tape), loadPSX(P, A.remote)]).then(([tvM, vcrM, tapeM, remM]) => {
    if (!alive) return;
    stripFront(vcrM, .28);
    tv.add(tvM); tv.position.y = .132; scene.add(tv);
    { const bm = new THREE.Mesh(new THREE.BoxGeometry(.044, .019, .008, 1, 1, 1), P.mat({ color: 0x3a3c44 })); bm.position.set(.215, .024, .249); pwBtn.add(bm);
      const led = new THREE.Mesh(new THREE.BoxGeometry(.009, .009, .004), pwLed); led.position.set(.172, .024, .25); tv.add(pwBtn, led);
      pwHit.position.set(.2, .03, .25); tv.add(pwHit); } vcr.add(vcrM); scene.add(vcr);
    cas.add(tapeM); const tb = new THREE.Box3().setFromObject(tapeM), ts = .2 / (tb.max.x - tb.min.x); tapeM.scale.setScalar(ts); tapeM.position.sub(tb.getCenter(new THREE.Vector3()).multiplyScalar(ts)); scene.add(cas); resetCas();
    const rb = new THREE.Box3().setFromObject(remM), rs = .17 / (rb.max.y - rb.min.y); remM.scale.setScalar(rs); remM.position.sub(rb.getCenter(new THREE.Vector3()).multiplyScalar(rs));
    const ri = new THREE.Group(); ri.add(remM); ri.rotation.set(Math.PI / 2, 0, 0); rem.add(ri); rem.position.copy(remRest); rem.rotation.set(0, Math.PI + .55, 0); qRest = rem.quaternion.clone();
    // przyciski na pilocie (prawdziwe bryły, klikane promieniem): poprzedni, następny, pauza/wznów, od początku; ikony rysowane w niskiej rozdzielczości
    const sp = rem.position.clone(), sq = rem.quaternion.clone(); rem.position.set(0, 0, 0); rem.quaternion.identity(); rem.updateMatrixWorld(true);   // obwiednia w układzie pilota
    const rbb = new THREE.Box3().setFromObject(ri); rbbC.copy(rbb.getCenter(new THREE.Vector3())); rem.position.copy(sp); rem.quaternion.copy(sq); rem.updateMatrixWorld(true);
    // przyciski jak gumowe nasadki z tekstury pilota (szaroniebieska guma oświetlona jak reszta modelu); świeci tylko ikona i cienki, przygaszony rant
    const icon = (kind, col) => { const c = document.createElement('canvas'); c.width = c.height = 32; const x = c.getContext('2d', { willReadFrequently: true }); x.fillStyle = '#000'; x.fillRect(0, 0, 32, 32);
      x.strokeStyle = col; x.globalAlpha = .3; x.lineWidth = 1; x.beginPath(); x.arc(16, 16, 13, 0, 7); x.stroke(); x.globalAlpha = 1;   // przygaszony rant
      x.setTransform(0, 1, -1, 0, 32, 0);   // UV denka walca są obrócone o 90° względem pilota stojącego czubkiem w górę: rysujemy w układzie ekranu
      x.fillStyle = '#fff';
      const tri = (xa, xb, y0, y1) => { x.beginPath(); x.moveTo(xa, (y0 + y1) / 2); x.lineTo(xb, y0); x.lineTo(xb, y1); x.closePath(); x.fill(); };      // trójkąt z wierzchołkiem w xa
      if (kind === 'prev') { x.fillRect(8, 9, 4, 14); tri(13, 25, 9, 23); }                                            // |◀
      else if (kind === 'next') { x.fillRect(20, 9, 4, 14); tri(19, 7, 9, 23); }                                       // ▶|
      else if (kind === 'pause') { x.fillStyle = col; tri(17, 6, 9, 23); x.fillRect(20, 10, 3, 12); x.fillRect(25, 10, 3, 12); }   // ▶ + ❚❚ w całości w kolorze przycisku, trójkąt nie dotyka kresek
      else if (kind === 'again') { x.fillStyle = col; x.fillRect(10, 10, 12, 12); }                                    // ■ od początku
      else { const cx = 15, cy = 16; x.fillStyle = x.strokeStyle = col; x.fillRect(cx - 9, cy - 3, 4, 6);                // głośnik: jedna fala ciszej, trzy głośniej
        x.beginPath(); x.moveTo(cx - 5, cy - 3); x.lineTo(cx, cy - 8); x.lineTo(cx, cy + 8); x.lineTo(cx - 5, cy + 3); x.closePath(); x.fill();
        x.lineWidth = 2; for (let i = 0; i < (kind === 'voldn' ? 1 : 3); i++) { x.beginPath(); x.arc(cx + 1, cy, 4 + i * 3.5, -.9, .9); x.stroke(); } }
      return P.tex(c); };
    const cap = (() => { const c = document.createElement('canvas'); c.width = c.height = 32; const x = c.getContext('2d', { willReadFrequently: true }); x.fillStyle = '#1e2029'; x.fillRect(0, 0, 32, 32);   // guma: jaśniejsza w środku
      const g = x.createRadialGradient(14.4, 12.8, 2, 16, 16, 17.6); g.addColorStop(0, '#4a4f5e'); g.addColorStop(.7, '#353946'); g.addColorStop(1, '#23252f');
      x.fillStyle = g; x.beginPath(); x.arc(16, 16, 14.5, 0, 7); x.fill(); return P.tex(c); })();
    const mkPad = (name, kind, col, px, pz) => { const side = P.mat({ color: 0x2a2d38 }), top = P.mat({ map: cap, emissive: 0xffffff, emissiveMap: icon(kind, col), emissiveIntensity: 1 })   // ikony świecą własnym kolorem, niezależnie od ciemnego oświetlenia pokoju
      , m = new THREE.Mesh(new THREE.CylinderGeometry(.0084, .0097, .0045, 16), [side, top, side]);   // nasadka lekko zwężona ku górze
      m.position.set(px, rbb.max.y + .0022, pz); rem.add(m);
      const h = new THREE.Mesh(new THREE.CylinderGeometry(.0112, .0112, .012, 10), new THREE.MeshBasicMaterial()); h.visible = false; h.position.copy(m.position); rem.add(h);   // niewidoczna, większa strefa trafienia (palec na telefonie)
      pads.push({ name, m, h, y: m.position.y, t: -1e9 }); };
    // na ekranie (pilot stoi czubkiem do góry, ekran ku kamerze): górny rząd poprzedni i następny, środkowy pauza i od początku, niżej (z odstępem) ciszej i głośniej
    mkPad('prev', 'prev', '#3ff0ff', .0112, .062); mkPad('next', 'next', '#3ff0ff', -.0112, .062); mkPad('pause', 'pause', '#38ff5c', .0112, .038); mkPad('again', 'again', '#ff5a6a', -.0112, .038);
    mkPad('voldn', 'voldn', '#d77bff', .0112, .008); mkPad('volup', 'volup', '#d77bff', -.0112, .008);
    { const gc = document.createElement('canvas'); gc.width = gc.height = 16; const x = gc.getContext('2d', { willReadFrequently: true }), g = x.createRadialGradient(8, 8, 1, 8, 8, 8); g.addColorStop(0, '#fff'); g.addColorStop(.4, '#666'); g.addColorStop(1, '#000'); x.fillStyle = g; x.fillRect(0, 0, 16, 16); rGlow.map = P.tex(gc);
      const pl = (w, h, mt, y) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), mt); m.rotation.x = -Math.PI / 2; m.position.set(0, rbb.max.y + y, .0812); rLedG.add(m); return m; };
      pl(.0137, .0046, rLed, .0006); pl(.046, .03, rGlow, .001).renderOrder = 3; }
    // obwiednie kasety i pilota w ich własnym układzie (do wycinania zasłoniętej części wyświetlacza VFD)
    const localBox = (g, o) => { const p = g.position.clone(), q = g.quaternion.clone(), s = g.scale.clone(); g.position.set(0, 0, 0); g.quaternion.identity(); g.scale.set(1, 1, 1); g.updateMatrixWorld(true);
      const b = new THREE.Box3().setFromObject(o); g.position.copy(p); g.quaternion.copy(q); g.scale.copy(s); g.updateMatrixWorld(true); return b; };
    occ.push({ g: cas, b: localBox(cas, tapeM) }, { g: rem, b: localBox(rem, ri) });
    HL = makeHL({ scene, lay, disc, still: RM }); HL.add('tape', cas); HL.add('remote', ri); HL.add('power', pwBtn);   // obrys pilota bez przycisków
    rem.add(rLedG); scene.add(rem);   // dioda świeci tylko po kliknięciu (stała czerwona kostka na czubku usunięta na prośbę autora)
    const aimQ = () => { const o = new THREE.Object3D(); o.position.copy(remUp); o.lookAt(tvAim); return o.quaternion; };

    loop(host, RM ? 6 : 25, (t, dt) => {
      if (!alive || !host.isConnected) return; tNow = t; if (mvE && t - mvT > 200) { mvT = t; onMove(mvE); } const e = t - st0; let scr = .25, crtSrc = null;
      // powiększenie ekranu: kamera najeżdża, aż ekran wypełni kadr; Esc albo kolejny klik cofa
      zoom += ((zin ? 1 : 0) - zoom) * (1 - Math.exp(-dt / 190)); if (Math.abs((zin ? 1 : 0) - zoom) < .002) zoom = zin ? 1 : 0;
      zr += ((zrem ? 1 : 0) - zr) * (1 - Math.exp(-dt / 190)); if (Math.abs((zrem ? 1 : 0) - zr) < .002) zr = zrem ? 1 : 0;
      const ez = ease(zoom), er = ease(zr); cam.position.lerpVectors(camBase, camZ, ez); const lk = new THREE.Vector3().lerpVectors(lookBase, lookZ, ez);
      // pilot po kliknięciu leci z dywanu przed telewizor, staje czubkiem do góry i ukośnie ku kamerze (większy, żeby dało się trafić w przyciski); klik poza nim odsyła go na dywan
      cam.up.set(0, 1, 0); rem.position.lerpVectors(remRest, remHold, er); rem.position.y += Math.sin(er * Math.PI) * .07; rem.quaternion.copy(qRest).slerp(qHold, er); rem.scale.setScalar(1 + (lay.remS - 1) * er);
      if (er > .02) { rem.position.y += Math.sin(t / 650) * .011 * er; rem.rotateY(Math.sin(t / 1300) * .05 * er); }   // lewituje: delikatne unoszenie i kołysanie
      cam.lookAt(lk);
      for (const q of pads) q.m.position.y = q.y - (tNow - q.t < 150 ? .0022 : 0);   // wciśnięty przycisk
      if (state === 'in') { const k = clamp(e / 2000, 0, 1); placeTape(k); if (k >= .7 && !inSnd) { inSnd = true; V.tapeIn(); }   // dźwięk wsunięcia rusza, gdy kaseta dotyka klapki; zatrzask w próbce wypada przy końcu ruchu
        if (k >= 1) { cas.visible = false; bootMs = 1400; state = 'boot'; st0 = t; } }
      if (state === 'boot' && t - st0 > bootMs) { state = 'play'; st0 = t; osdLabel = 'PLAY ▶'; V.playStart(); stopHiss(); if (power) hiss = V.trackingHiss(); startClip(); }
      if (state === 'out') { const k = clamp((e - V.EJ) / 2000, 0, 1); placeTape(1 - k); if (k >= 1) { state = 'idle'; resetCas(); } }   // kaseta czeka w środku, aż w dźwięku wysuwania silnik ją wypchnie (V.EJ)
      // dźwięki tła pilnowane co klatkę (gdy pokój wyjedzie z okna, pętla nie woła keep i szum cichnie): syk śledzenia i szum pustego ekranu
      if (hiss) hiss.keep(); V.noSignal(power && (state === 'idle' || (state === 'in' && e <= 1750) || (state === 'out' && e >= 520) || (state === 'play' && ytErr)));
      const ex = state === 'out' ? e : 1e9; let fb = false;   // fb: ekran pokazuje film (pasek głośności idzie wtedy przez OSD i filtr)
      if (state === 'out' && ex < 520) { const kq = ex / 520; sx.fillStyle = '#000'; sx.fillRect(0, 0, 192, 144); sx.fillStyle = '#fff';
        if (kq < .5) { const h = Math.max(2, 144 * (1 - kq / .5)); sx.fillRect(0, 72 - h / 2, 192, h); } else { const w = Math.max(2, 192 * (1 - (kq - .5) / .5)); sx.fillRect(96 - w / 2, 71, w, 2); } scr = .1; vfd('EJEct'); }
      else if (state === 'in' && e > 1750) { blueScreen(e, false); vfd('LOAd'); scr = .8; }                     // taśma się wciąga: ekran robi się niebieski jak w magnetowidzie
      else if (state === 'idle' || state === 'in' || state === 'out') {
        // pusty ekran: spokojny szum (tylko tu)
        for (let i = 0; i < img.data.length; i += 4) { const v = Math.random() * 150; img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255; } sx.putImageData(img, 0, 0);
        sx.fillStyle = 'rgba(0,0,0,.5)'; sx.fillRect(0, 0, 192, 144); sx.font = '16px VT323, monospace'; sx.textBaseline = 'middle'; sx.textAlign = 'center'; sx.fillStyle = '#fff'; sx.fillText('BRAK SYGNAŁU', 96, 72);
        if (state === 'in' && e > 1400) vfd('LOAd'); else if (state === 'out' && e < V.EJ + 700) vfd('EJEct'); else { const [ct, cl] = clock(); vfd(ct, {}, cl); } scr = .45; }   // kaseta dotyka klapki: LOAd; po wysunięciu wraca godzina
      else if (state === 'boot') { blueScreen(e, true); scr = 1.0; vfd(bootMs > 1000 ? 'LOAd' : 'Ch' + String(clip + 1).padStart(2, '0')); }   // rozruch po wsunięciu: LOAd, po zmianie utworu numer kanału
      else {
        const c0 = CLIPS[clip] || ['KLIP', '', null], vid = !ytErr && (ytState === 1 || ytState === 2 || (ytState === 3 && shown)) && !!c0[2], title = c0[1].length > 22 ? c0[1].slice(0, 21) + '…' : c0[1];
        if (vid !== shown) { shown = vid; vidAt = performance.now(); ytWrap.style.visibility = vid ? 'visible' : 'hidden'; if (vid) { stopHiss(); V.trackLock(); } }
        const ts = performance.now() - vidAt;
        if (ytErr) { for (let i = 0; i < img.data.length; i += 4) { const v = Math.random() * 150; img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255; } sx.putImageData(img, 0, 0);
          sx.fillStyle = 'rgba(0,0,0,.5)'; sx.fillRect(0, 0, 192, 144); sx.font = '16px VT323, monospace'; sx.textBaseline = 'middle'; sx.textAlign = 'center'; sx.fillStyle = '#fff'; sx.fillText('BŁĄD TAŚMY', 96, 72); vfd('Err'); scr = .45; }
        else if (!vid) { blueScreen(e, true); vfd(playTime(), { play: true }); scr = 1.0; }                                                   // taśma jeszcze się nie rozpędziła: niebieski ekran z pasmem śledzenia
        else {
          sx.clearRect(0, 0, 192, 144); fb = true;                                                                                      // film widać spod płótna (na nim nic nie leży)
          // OSD na płótnie osdC; wchodzi w filtr razem z filmem
          ox.clearRect(0, 0, 192, 144); let osdOn = false;
          if (ytState === 2) { osdOn = true; ox.save(); ox.font = '16px VT323, monospace'; ox.textAlign = 'left'; ox.textBaseline = 'top'; ox.shadowColor = '#000'; ox.shadowBlur = 3; ox.fillStyle = '#fff'; ox.fillText('PAUSE', 8, 6); ox.fillRect(48, 8, 3, 11); ox.fillRect(54, 8, 3, 11); ox.restore(); }
          // OSD jak w magnetowidzie: tylko przez kilka sekund po starcie taśmy, potem znika (w telewizji napisy nie wiszą cały czas)
          ox.font = '16px VT323, monospace'; const line = c0[0] + (c0[1] ? ' · ' + c0[1] : ''), tw = ox.measureText(line).width, dur = tw > 176 ? 900 + (tw + 24) / 45 * 1000 + 700 : 4200;   // długi tytuł przesuwa się bokiem w całości, a OSD trwa tyle, by go przeczytać
          if (ts < dur && ytState !== 2) { osdOn = true; const oa = Math.min(1, (dur - ts) / 700); ox.save(); ox.globalAlpha = oa; ox.font = '16px VT323, monospace'; ox.textAlign = 'left'; ox.textBaseline = 'top'; ox.shadowColor = '#000'; ox.shadowBlur = 3;
            ox.fillStyle = '#fff'; ox.fillText('PLAY ▶', 8, 6); if (!(performance.now() - volAt < 2300)) ticker(line, 8, 124, 176, ts, ox); ox.restore(); }
          if (volBar(ox)) osdOn = true;
          if (yt) crtSrc = [yt.el, osdOn ? osdC : null];   // film razem z OSD
          vfd(playTime(), ytState === 2 ? { pause: true } : { play: true }); scr = 1.1; } }
      if (!fb) volBar(sx);
      // zasilanie: wyłączony kineskop gaśnie (obraz zwija się w poziomą kreskę, potem w kropkę, która powoli stygnie), potem ekran jest czarny;
      // po włączeniu krótkie rozgrzewanie: kreska rozwija się w obraz, który wyłania się z ciemności z lekkim rozjaśnieniem
      { const pe = RM ? 1e9 : tNow - pwAt;
        if (!power || pe < 700) { if (fb && yt && pe < (power ? 700 : 450)) { const v = yt.el, vw = v.videoWidth, vh = v.videoHeight; sx.fillStyle = '#000'; sx.fillRect(0, 0, 192, 144);   // film na płótno ekranu (16:9 przycięty do 4:3)
            if (vw && vh) { const sw = Math.min(vw, vh * 4 / 3); try { sx.drawImage(v, (vw - sw) / 2, 0, sw, vh, 0, 0, 192, 144); } catch (er) {} } } crtSrc = null; }
        if (!power) { const k = pe / 450;
          if (k < 1) { pwX.clearRect(0, 0, 192, 144); pwX.drawImage(ovTv.c, 0, 0); sx.fillStyle = '#000'; sx.fillRect(0, 0, 192, 144);
            if (k < .55) { const h = Math.max(2, 144 * (1 - k / .55) ** 2); sx.drawImage(pwC, 0, 0, 192, 144, 0, 72 - h / 2, 192, h); sx.fillStyle = `rgba(255,255,255,${.25 + .65 * k / .55})`; sx.fillRect(0, 72 - h / 2, 192, h); }
            else { const w = Math.max(2, 192 * (1 - (k - .55) / .45) ** 2); sx.fillStyle = '#fff'; sx.fillRect(96 - w / 2, 71, w, 2); } scr *= .4 * (1 - k); }
          else { const gl = sx.createRadialGradient(80, 50, 6, 96, 72, 130); gl.addColorStop(0, '#171b1d'); gl.addColorStop(1, '#050607'); sx.fillStyle = gl; sx.fillRect(0, 0, 192, 144); const q = (pe - 450) / 700;   // zgaszone szkło: ciemnoszare, z lekkim odbiciem
            if (q < 1) { sx.fillStyle = `rgba(230,240,255,${(1 - q) * .9})`; sx.fillRect(95, 71, 2, 2); } scr = 0; } }
        else if (pe < 700) { const k = pe / 700;
          if (k < .18) { const w = Math.max(2, 192 * k / .18); sx.fillStyle = '#000'; sx.fillRect(0, 0, 192, 144); sx.fillStyle = '#fff'; sx.fillRect(96 - w / 2, 71, w, 2); scr *= .3; }
          else { const q = (k - .18) / .82, h = 144 * Math.min(1, q * 3); pwX.clearRect(0, 0, 192, 144); pwX.drawImage(ovTv.c, 0, 0); sx.fillStyle = '#000'; sx.fillRect(0, 0, 192, 144);
            sx.drawImage(pwC, 0, 72 - h / 2, 192, h, 0, 72 - h / 2, 192, h); sx.fillStyle = `rgba(0,0,0,${.75 * (1 - q)})`; sx.fillRect(0, 0, 192, 144);
            sx.fillStyle = `rgba(255,255,255,${.22 * Math.sin(q * Math.PI)})`; sx.fillRect(0, 72 - h / 2, 192, h); scr *= q; } } }
      pwLed.color.setHex(power ? 0x38ff5c : 0xff3a30); { const l = ledLum(t - ledAt); rLedG.visible = l > 0; rLed.color.setRGB(.25 + .75 * l, .16 * l, .1 * l); rGlow.color.setRGB(.8 * l, .1 * l, .06 * l); }
      // filtr kineskopu (szkło, linie, kratka, poświata, rogi, migotanie): film z OSD albo płótno 2D ekranu (szum, niebieski ekran, BŁĄD TAŚMY, gaśnięcie)
      pin(ovTv.el, tv, tvC); { const bb = ovTv.el.getBoundingClientRect(), d = devicePixelRatio || 1, fl = zoom >= 1, cv = crtCv;
        // po przybliżeniu płótno filtra leży płasko nad ekranem (poza nakładką 3D, piksel w piksel z ekranem urządzenia): w nakładce przeglądarka
        // przeskalowywała je i kratka luminoforów się przebarwiała; w pokoju wraca do nakładki
        if (fl !== (cv.parentNode === view)) { (fl ? view : ovTv.el).appendChild(cv); cv.classList.toggle('mu-crt-flat', fl); if (!fl) cv.style.left = cv.style.top = ''; }
        if (fl) { const vb = view.getBoundingClientRect(); cv.style.left = Math.round(bb.left * d) / d - vb.left + 'px'; cv.style.top = Math.round(bb.top * d) / d - vb.top + 'px'; }
        if (!crtSrc || !crt.draw(crtSrc[0], t, bb.width * d, zoom, crtSrc[1], bb.height * d)) crt.draw(ovTv.c, t, bb.width * d, zoom, null, bb.height * d); }
      glowL.intensity = scr; scrGlow.material.opacity = .12 + scr * .14;
      const Lw = okno.tick(t); ambL.color.setHex(Lw.amb); ambL.intensity = Lw.ambI; cityL.color.setHex(Lw.key); cityL.intensity = Lw.keyI; winL.color.setHex(Lw.win); blueL.intensity = Lw.blue;
      fS.material.color.setHex(Lw.beam); fS.material.opacity = Lw.beamO * .75; winL.intensity = Lw.winI;   // stałe światło, bez pulsowania
      if (r0 >= 0) { const re = t - r0, up = re < 400 ? re / 400 : re < 750 ? 1 : 1 - (re - 750) / 450, u = clamp(up, 0, 1), eu = u * u * (3 - 2 * u);
        rem.position.lerpVectors(remRest, remUp, eu); rem.quaternion.copy(qRest).slerp(aimQ(), eu);
        if (re > 480 && state === 'play' && !rem.userData.sw) { rem.userData.sw = 1; clip = (clip + 1) % clipN(); playClip(clip); stopHiss(); V.switchNoise(); bootMs = 700; state = 'boot'; st0 = t; }
        if (re > 1200) { r0 = -1; rem.userData.sw = 0; rem.position.copy(remRest); rem.quaternion.copy(qRest); } }
      // podświetlenie kasety i pilota (gość ma wiedzieć, że coś robią): po najechaniu biały obrys z poświatą; na dotyku bez najechania rzadki puls
      // (raz na 6 s, kaseta i pilot na zmianę), a przy ograniczeniu animacji stały, słaby obrys; gaśnie, gdy przedmiot jest w ruchu albo w powiększeniu
      if (HL) { const okT = state === 'idle' && cas.visible, okR = r0 < 0 && zr < .01 && !zrem && !zin;
        let gT = hov === 'tape' ? 1 : 0, gR = hov === 'remote' ? 1 : 0, gP = hov === 'power' ? 1 : 0;
        if (matchMedia('(pointer:coarse)').matches) { const pu = o => { const x = ((t + o) % 6000) / 1400; return x < 1 ? Math.sin(x * Math.PI) * .8 : 0; }; gT = RM ? .4 : pu(0); gR = RM ? .4 : pu(3000); }
        hT += (gT - hT) * (1 - Math.exp(-dt / 70)); hR += (gR - hR) * (1 - Math.exp(-dt / 70)); hP += (gP - hP) * (1 - Math.exp(-dt / 70));
        HL.update({ tape: okT ? hT : 0, remote: okR ? hR : 0, power: !zin && !zrem ? hP : 0 }, { tape: okT, remote: okR }, t, FY, lay); }
      P.render(); vQ = pin(ovVfd.el, vcr, vfC); vfdFlush();
    });
  }).catch(() => {});
  return off;
}
