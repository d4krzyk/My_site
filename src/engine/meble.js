// meble i drobiazgi w pokoju z telewizorem (muzyka.js): kable z listwą zasilającą i łóżko z drewnianą ramą pod oknem.
// Wszystko statyczne (nic się nie rusza), materiały z ps1() (przyciąganie wierzchołków jak reszta pokoju), jedna scena, bez nowego kontekstu WebGL.
import * as THREE from 'three';

const V = (x, y, z) => new THREE.Vector3(x, y, z);
const rng = s => () => (s = (s * 16807) % 2147483647) / 2147483647;

// ---------- kable ----------
// Kabel to łańcuch: odcinek zwisający z urządzenia (krzywa Béziera: wychodzi prostopadle z obudowy, opada i kładzie się stycznie na podłodze),
// odcinek leżący na podłodze (krzywa przez punkty na wysokości promienia, więc dotyka podłogi i nie wchodzi pod nią) i odcinek do wtyczki.
// Punkty zaczepienia zmierzone na modelach: tył kineskopu telewizora jest płaski w z = -0,39 (x od -0,15 do 0,15, y od 0,2 do 0,42),
// tył magnetowidu w z = -0,231 (y 0–0,132); podłoga y = 0, ściana z tyłu z = -1,7.
const bez = (a, b, c, d, n) => { const out = []; for (let i = 0; i <= n; i++) { const t = i / n, u = 1 - t;
  out.push(V(0, 0, 0).addScaledVector(a, u * u * u).addScaledVector(b, 3 * u * u * t).addScaledVector(c, 3 * u * t * t).addScaledVector(d, t * t * t)); } return out; };
// start / end: { p: punkt wyjścia z obudowy, d: kierunek, w którym kabel z niej wychodzi, k: długość „sztywnego” wyjścia }; floor: punkty [x, z] na podłodze
function cablePts(r, start, floor, end) {
  const F = floor.map(([x, z]) => V(x, r, z)), dir = (a, b) => b.clone().sub(a).normalize();
  const pts = [];
  const push = arr => arr.forEach(p => { if (!pts.length || pts[pts.length - 1].distanceTo(p) > 1e-4) pts.push(p); });
  const t0 = dir(F[0], F[1] || F[0]);
  const h0 = start.p.y - r, k0 = start.k ?? Math.max(.04, h0 * .45);
  push(bez(start.p, start.p.clone().addScaledVector(start.d, k0), F[0].clone().addScaledVector(t0, -Math.max(.04, h0 * .6)), F[0], 10));
  if (F.length > 1) { const c = new THREE.CatmullRomCurve3(F, false, 'centripetal'), n = Math.max(4, Math.round(c.getLength() / .04)); push(c.getPoints(n)); }
  const L = F[F.length - 1], t1 = dir(F[F.length - 2] || F[0], L), h1 = end.p.y - r, k1 = end.k ?? Math.max(.04, h1 * .45);
  push(bez(L, L.clone().addScaledVector(t1, Math.max(.04, h1 * .6)), end.p.clone().addScaledVector(end.d, k1), end.p, 10));
  return pts;
}

export function cables({ P, scene }) {
  const g = new THREE.Group(); scene.add(g);
  const add = (geo, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); g.add(o); return o; };
  const bx = (w, h, d, m, x, y, z) => add(new THREE.BoxGeometry(w, h, d), m, x, y, z);
  const tube = (pts, r, m, rs = 5) => add(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts, false, 'centripetal'), Math.round(pts.length * 1.2), r, rs), m);
  // kable ciemne, ale jaśniejsze od podłogi, żeby było je widać w półmroku
  const blackM = P.mat({ color: 0x26262c }), scartM = P.mat({ color: 0x141418 }), stripM = P.mat({ color: 0x18181b }), holeM = P.mat({ color: 0x050505 }), plugM = P.mat({ color: 0x202024 });
  const R = .0075, RS = .0125, lift = .0015;   // promień kabla zasilającego i SCART-u; kabel leży na podłodze (środek na wysokości promienia)

  // gniazda na tyłach urządzeń: małe kostki przy obudowie, z których wychodzą kable
  bx(.03, .03, .016, plugM, .1, .3, -.396);          // zasilanie telewizora (tył kineskopu)
  bx(.028, .026, .016, plugM, .24, .05, -.237);       // zasilanie magnetowidu
  bx(.05, .028, .02, scartM, -.2, .07, -.239);        // SCART magnetowidu
  bx(.05, .028, .02, scartM, -.08, .25, -.398);        // SCART telewizora

  // listwa zasilająca: czarna, na podłodze przy ścianie, z małą czerwoną diodą; dwie wtyczki (telewizor, magnetowid), trzecie gniazdo wolne
  const LX = .72, LZ = -1.58, LW = .34;
  bx(LW, .04, .08, stripM, LX, .02, LZ);
  const sock = [-.11, -.025, .06];
  sock.forEach(o => bx(.05, .004, .05, P.mat({ color: 0x2c2c30 }), LX + o, .041, LZ));   // płytki gniazd odrobinę jaśniejsze, żeby listwa była czytelna
  bx(.03, .003, .008, holeM, LX + sock[2], .0435, LZ);
  bx(.012, .008, .012, P.mat({ color: 0x300000, emissive: 0xff2020, emissiveIntensity: 1 }), LX + .14, .044, LZ + .02);   // dioda
  const plugs = sock.slice(0, 2).map(o => { bx(.042, .05, .036, plugM, LX + o, .067, LZ); return V(LX + o, .07, LZ + .018); });

  // zasilanie telewizora: z tyłu kineskopu zwisa za magnetowidem, ląduje na podłodze i biegnie łukiem do lewego gniazda listwy
  tube(cablePts(R + lift, { p: V(.1, .3, -.404), d: V(0, 0, -1), k: .1 }, [[.16, -.66], [.28, -.95], [.46, -1.24], [.6, -1.44]], { p: plugs[0], d: V(0, 0, 1), k: .05 }), R, blackM);
  // zasilanie magnetowidu: prawie od razu na podłodze, biegnie obok (z prawej, bez krzyżowania) do środkowego gniazda
  tube(cablePts(R + lift, { p: V(.24, .05, -.245), d: V(0, 0, -1), k: .03 }, [[.27, -.36], [.4, -.7], [.56, -1.08], [.67, -1.3], [.69, -1.44]], { p: plugs[1], d: V(0, 0, 1), k: .05 }), R, blackM);
  // SCART: gruby, sztywny, robi za urządzeniami łuk po podłodze i wraca w górę do telewizora
  tube(cablePts(RS + lift, { p: V(-.2, .07, -.249), d: V(0, 0, -1), k: .05 }, [[-.2, -.4], [-.17, -.5], [-.13, -.55]], { p: V(-.08, .25, -.408), d: V(0, 0, -1), k: .14 }), RS, scartM, 6);

  // gniazdko w ścianie (białe) z wtyczką listwy; kabel zwisa z wtyczki, kładzie się na podłodze i wchodzi w bok listwy
  const SX = 1.02, SY = .22;
  bx(.08, .08, .012, P.mat({ color: 0xc9c2b2 }), SX, SY, -1.694);
  bx(.04, .052, .034, plugM, SX, SY - .006, -1.671);
  tube(cablePts(R + lift, { p: V(SX, SY - .03, -1.671), d: V(0, -1, 0), k: .05 }, [[SX - .01, -1.64], [.97, -1.6], [.93, -1.58]], { p: V(LX + LW / 2, .02, LZ), d: V(1, 0, 0), k: .02 }), R, blackM);
  return g;
}

// ---------- łóżko ----------
// Pod oknem po prawej, wezgłowiem przy ścianie: drewniana rama, biały materac i poszewka, kołdra w ciemnym, stonowanym granacie
// (w niebieskawym świetle pokoju i przy każdej porze dnia zostaje ciemnoniebieska, nie zlewa się z dywanem); na telefonie łóżka nie ma (muzyka.js chowa grupę).
export function bed({ P, scene, x0 }) {
  const g = new THREE.Group(); scene.add(g);
  const R = rng(77);
  const cv = (w, h, fn) => { const c = document.createElement('canvas'); c.width = w; c.height = h; fn(c.getContext('2d', { willReadFrequently: true }), w, h); return P.tex(c); };
  const add = (geo, m, x = 0, y = 0, z = 0) => { const o = new THREE.Mesh(geo, m); o.position.set(x, y, z); g.add(o); return o; };
  const bx = (w, h, d, m, x, y, z) => add(new THREE.BoxGeometry(w, h, d), m, x, y, z);
  const X0 = x0, X1 = X0 + .8, BW = X1 - X0, CX = (X0 + X1) / 2, ZH = -1.68, L = 1.95, CZ = ZH + L / 2, top = .36;
  const woodM = P.mat({ map: cv(16, 16, (x, w, h) => { for (let y = 0; y < h; y++) for (let i = 0; i < w; i++) { const v = 34 + Math.sin(y * 1.1 + i * .2) * 6 + (R() - .5) * 8; x.fillStyle = `rgb(${v * 1.3 | 0},${v * .85 | 0},${v * .55 | 0})`; x.fillRect(i, y, 1, 1); } }) });
  // rama: wezgłowie niższe niż parapet okna, deska w nogach, boki, nóżki
  bx(BW, .54, .06, woodM, CX, .27, ZH + .03);
  bx(BW, .16, .05, woodM, CX, .2, ZH + L + .01);
  bx(.05, .16, L, woodM, X0 + .025, .2, CZ); bx(.05, .16, L, woodM, X1 - .025, .2, CZ);
  [[X0 + .03, ZH + L], [X0 + .03, ZH + .07], [X1 - .03, ZH + L]].forEach(([x, z]) => bx(.06, .12, .06, woodM, x, .06, z));
  // materac z białym prześcieradłem
  const sheetM = P.mat({ color: 0xd8d6d0 });
  bx(BW - .03, .14, L - .07, sheetM, CX, top - .07, CZ);
  // kołdra: siatka 6×9, zwisa po lewej krawędzi i ostatnim rzędem przez brzeg materaca w nogach, fałdy jako przesunięte wierzchołki (kanciaste trójkąty)
  const qc = [30, 33, 56];   // ciemny granat
  // tekstura kołdry 160 (u: szerokość) × 80 (v: długość): w kadrze pokoju widać prawie tylko zwis z lewego boku (u od 0 do ok. 0,17, v od 0 do ok. 0,8),
  // który zajmuje ok. 35–60 × 100 pikseli renderu, więc tam teksel ≈ 1,5 piksela renderu i gwiazdka z kilku tekseli zostaje czytelną sylwetką
  // (przy tekselu ≈ pikselu renderu i ramionach po 1 px kształty się rwały)
  const QW = 160, QH = 80, base = [];
  for (let y = 0; y < 16; y++) for (let i = 0; i < 16; i++) base.push(.88 + R() * .12 - ((i + y) % 8 === 0 ? .1 : 0));   // dawny szum 16×16 (ta sama kolejność losowania)
  // gwiazdki: wzory w układzie ekranu (wiersz 0 u góry); 'o' ciemniejszy złoty koniec ramienia, 'x' złoto, '+' jasny środek
  const STAR = {
    big: ['...o...', '...x...', 'oxx+xxo', '.xx+xx.', '..xxx..', '.xx.xx.', '.o...o.'],   // pięcioramienna
    mid: ['...o...', '...x...', '..x+x..', 'ox+++xo', '..x+x..', '...x...', '...o...'],   // czteroramienny błysk z grubszym środkiem
    spark: ['.x.', 'x+x', '.x.'],
    dot: ['x'] };
  const GOLD = { o: [116, 86, 36], x: [196, 150, 60], '+': [246, 214, 128] };
  // zwis z lewego boku: [wzór, x wzdłuż kołdry (v w tekselach), y od brzegu materaca w dół zwisu (u w tekselach)]; zwis ma ok. 26 tekseli wysokości, w kadrze widać v do ok. 64
  const SIDE = [['big', 10, 8], ['spark', 20, 17], ['mid', 29, 5], ['dot', 25, 22], ['big', 42, 14], ['dot', 36, 4], ['spark', 51, 5], ['dot', 49, 22],
    ['mid', 60, 18], ['dot', 67, 8], ['spark', 72, 21]];
  // wierzch: [wzór, v, u od brzegu materaca w głąb łóżka]; teksel u jest tu ok. 3× krótszy niż v, więc piksel wzoru ma 2 teksele w u (gwiazdka nie jest rozciągnięta)
  const TOP = [['spark', 6, 9], ['spark', 14, 30], ['mid', 9, 52], ['dot', 4, 40], ['spark', 22, 12], ['big', 27, 42], ['dot', 19, 60], ['mid', 34, 20],
    ['dot', 31, 4], ['spark', 41, 56], ['big', 47, 26], ['dot', 44, 10], ['mid', 55, 50], ['spark', 58, 14], ['dot', 52, 38], ['big', 66, 36], ['dot', 64, 58], ['spark', 69, 8]];
  const UT = 25, starPx = [];   // UT: teksel u przy brzegu materaca; na zwisie ekranowe „w dół” to malejące u, na wierzchu rosnące
  const put = (P0, at) => { const h = P0.length, w = P0[0].length; P0.forEach((row, r) => [...row].forEach((ch, c) => { if (GOLD[ch]) at(r - (h >> 1), c - (w >> 1), GOLD[ch]); })); };
  SIDE.forEach(([k, sx, sy]) => put(STAR[k], (r, c, col) => starPx.push([UT - (sy + r), sx + c, col])));
  TOP.forEach(([k, sx, sy]) => put(STAR[k], (r, c, col) => { const i = UT + 4 + (sy + r) * 2; if (i < QW - 4) starPx.push([i, sx + c, col], [i + 1, sx + c, col]); }));
  const qTex = cv(QW, QH, (x, w, h) => { for (let y = 0; y < h; y++) for (let i = 0; i < w; i++) { const k = base[((y * 16 / h) | 0) * 16 + ((i * 16 / w) | 0)];
      x.fillStyle = `rgb(${qc[0] * k | 0},${qc[1] * k | 0},${qc[2] * k | 0})`; x.fillRect(i, y, 1, 1); }
    starPx.forEach(([i, y, c]) => { x.fillStyle = `rgb(${c})`; x.fillRect(i, y, 1, 1); }); });
  // lekka poświata tylko na gwiazdkach (emissiveMap), żeby w nocy nie ginęły; bez migania
  const qEm = cv(QW, QH, (x, w, h) => { x.fillStyle = '#000'; x.fillRect(0, 0, w, h); starPx.forEach(([i, y, c]) => { x.fillStyle = `rgb(${c.map(v => v * .8 | 0)})`; x.fillRect(i, y, 1, 1); }); });
  const NX = 6, NZ = 9, hang = .16, qz0 = ZH + .5, qz1 = ZH + L - .03, qg = new THREE.PlaneGeometry(1, 1, NX, NZ), pa = qg.attributes.position;
  for (let i = 0; i < pa.count; i++) { const u = pa.getX(i) + .5, v = .5 - pa.getY(i), ix = Math.round(u * NX), iz = Math.round(v * NZ);
    const x = X0 - hang + u * (BW + hang - .02), onTop = x >= X0, foot = iz === NZ, z = foot ? qz1 + .012 : qz0 + iz / (NZ - 1) * (qz1 - qz0), f = onTop ? 0 : 1 - (x - (X0 - hang)) / hang;
    let y = onTop ? top + .03 : top + .03 - (X0 - x) * 1.6;
    if (foot) y -= .1;
    else if (onTop && ix > 0 && ix < NX) y += (Math.sin(iz * 2.1 + ix * 1.3) * .5 + .5) * .035 + R() * .012;   // fałdy
    if (iz === 0 && onTop) y += .015;                                                                      // wywinięty brzeg przy poduszce
    const dz = onTop ? 0 : Math.sin(iz * 2.6) * .05 * f;                                                   // fale na zwisie
    const jz = dz + (ix === 0 ? (R() - .5) * .04 : 0);
    pa.setXYZ(i, Math.max(x, X0 - .03) - .015 * f, y, z + jz);
    if (!foot) qg.attributes.uv.setY(i, 1 - (iz + jz / (qz1 - qz0) * (NZ - 1)) / NZ); }   // wzór idzie za długością łóżka, a nie za falami zwisu (inaczej gwiazdki się ścinały)
  qg.computeVertexNormals();
  add(qg, P.mat({ map: qTex, emissiveMap: qEm, emissive: 0xffffff, emissiveIntensity: .35, side: THREE.DoubleSide }));
  // biały wywinięty pas prześcieradła nad kołdrą
  const fold = bx(BW - .04, .015, .08, sheetM, CX + .01, top + .052, qz0 - .02); fold.rotation.x = -.15;
  // poduszka: zaokrąglona bryła low poly (sfera 10×6 przerobiona na „poduszkowy” kształt: zaokrąglone narożniki, pękaty środek,
  // cieńsze brzegi i lekkie zapadnięcie na wierzchu), biała poszewka
  const pg = new THREE.SphereGeometry(1, 10, 6), pp = pg.attributes.position, PWX = .25, PWY = .075, PWZ = .15;
  for (let i = 0; i < pp.count; i++) { const nx = pp.getX(i), ny = pp.getY(i), nz = pp.getZ(i);
    const sx = Math.sign(nx) * Math.pow(Math.abs(nx), .45), sz = Math.sign(nz) * Math.pow(Math.abs(nz), .45);   // zaokrąglony prostokąt w rzucie
    const edge = Math.max(Math.abs(sx), Math.abs(sz)), thick = 1 - .55 * Math.pow(edge, 3);                     // brzegi cieńsze, środek pękaty
    let y = ny * thick; if (ny > 0) y -= .22 * Math.max(0, 1 - Math.hypot(sx - .12, sz * 1.3) / .7) * ny;       // zapadnięcie na wierzchu
    pp.setXYZ(i, sx * PWX, y * PWY, sz * PWZ); }
  pg.computeVertexNormals();
  const pil = add(pg, P.mat({ color: 0xf2f0ea }), CX - .02, top + .065, ZH + .21); pil.rotation.set(.3, .06, .03);   // oparta o wezgłowie
  return g;
}
