// Wiatr na ulicy i gazety (ulica.html). Jedna funkcja wiatru w czasie: korzystają z niej gazety, para z włazu, kable i dźwięk (ulicaglos.js).
// Gazeta to siatka 7×5 cząstek z więzami (papier się nie rozciąga, ale zgina, najłatwiej na środkowym złożeniu). Każda cząstka dostaje opór powietrza zależny od kąta
// papieru do wiatru, stąd trzepotanie i koziołkowanie, i zderza się z ziemią, krawężnikiem, ścianami i przeszkodami. Krok stały 25 kl./s (trzy podkroki), bez tworzenia obiektów w pętli.
const TAU = Math.PI * 2, c01 = v => (v < 0 ? 0 : v > 1 ? 1 : v), ss = v => { v = c01(v); return v * v * (3 - 2 * v); };
const los = (a, b = 0) => { let h = (a * 374761393 + b * 668265263) | 0; h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };

// ---- wiatr: spokojne tło i nieregularne podmuchy co 7–16 s; wieje na ukos ulicy, z głębi po lewej ku nam w prawo
export const KIER = [.72, .694];                                                  // kierunek (x, z)
const CO = 11.5, PIERWSZY = 3.2;
export const podmuch = k => ({ t: PIERWSZY + k * CO + (k ? los(k, 1) * 4.5 : 0), w: 1 + los(k, 2) * .5, tr: 1.7 + los(k, 3) * 1.8, op: 2 + los(k, 4) * 1.4, v: 4.2 + los(k, 5) * 1.7 });   // początek, narastanie, trwanie, opadanie, prędkość (m/s)
const PO = new Map(), P = k => { let p = PO.get(k); if (!p) { if (PO.size > 64) PO.clear(); PO.set(k, p = podmuch(k)); } return p; };
export function wiatr(t) {                                                        // m/s
  let u = .55 + .22 * Math.sin(t * .53) + .16 * Math.sin(t * 1.31 + 2);
  const k0 = Math.floor((t - PIERWSZY) / CO);
  for (let k = Math.max(0, k0 - 1); k <= k0; k++) { const p = P(k), a = t - p.t; if (a <= 0) continue; const e = ss(a / p.w) * (1 - ss((a - p.w - p.tr) / p.op)); u += e * p.v * (1 + .16 * Math.sin(t * 5.1 + k) + .1 * Math.sin(t * 8.7)); }
  return u;
}

// ---- tekstura: strona zewnętrzna (tył | tytułowa) i wewnętrzna, 64×46 tekseli każda (1 teksel = 1,2 cm)
const TW = 64, TH = 46;
const L5 = { ' ': '000000000000000', D: '110101101101110', Z: '111001010100111', I: '111010010010111', E: '111100110100111', N: '110101101101101', K: '101101110101101', A: '010101111101101', L: '100100100100111', Y: '101101010010010', T: '111010010010010', R: '110101110101101', M: '101111111101101', P: '110101110100100', S: '011100010001110', J: '001001001101010', O: '010101101101010', W: '101101111111101', U: '101101101101111', Ł: '01000110110001000111', n: '10011101101110011001', m: '1000111011101011000110001' };   // małe n i m: szersze litery nagłówka
const L7 = { L: '1100 1100 1100 1100 1100 1100 1111', Ę: '1111 1100 1100 1110 1100 1100 1111', K: '1101 1101 1110 1100 1110 1101 1101', U: '1101 1101 1101 1101 1101 1101 0111', D: '1110 1101 1101 1101 1101 1101 1110', R: '1110 1101 1101 1110 1101 1101 1101', E: '1111 1100 1100 1110 1100 1100 1111', A: '0110 1101 1101 1111 1101 1101 1101' };
const TXT = { pl: ['DZIENNIK', 'LĘKU', 'TERmIn', 'mInĄŁ'], en: ['DAILY', 'DREAD', 'DEADLINE', 'PASSED'] };
function rysuj(x, en) {
  const T = TXT[en ? 'en' : 'pl'], INK = '#2b2723', S = '#a09882', S2 = '#aea68f';
  const box = (a, b, w, h, c) => { x.fillStyle = c; x.fillRect(a, b, w, h); };
  const sz5 = ch => L5[ch === 'Ą' ? 'A' : ch].length / 5, w5 = s => [...s].reduce((q, ch) => q + sz5(ch) + 1, -1);
  const n5 = (s, a, b, c) => { x.fillStyle = c; for (const ch of s) { const g = L5[ch === 'Ą' ? 'A' : ch], w = sz5(ch); if (ch === 'Ą') x.fillRect(a + 2, b + 5, 1, 1); for (let k = 0; k < w * 5; k++) if (g[k] === '1') x.fillRect(a + k % w, b + (k / w | 0), 1, 1); a += w + 1; } };
  const n7 = (s, a, b, c) => { x.fillStyle = c; [...s].forEach((ch, i) => L7[ch].split(' ').forEach((r, j) => { for (let k = 0; k < 4; k++) if (r[k] === '1') x.fillRect(a + i * 5 + k, b + j, 1, 1); })); };
  // szpalta: wiersze druku z urwanymi końcami akapitów, z daleka nieczytelne
  const szp = (a, b, w, n, sd) => { for (let i = 0; i < n; i++) { const e = los(i + sd, 7) < .22 ? Math.ceil(w * .55) : w; box(a, b + i * 2, e, 1, los(i, sd) < .5 ? S : S2); if (los(i, sd + 9) < .5) box(a + 1 + (los(i, sd + 3) * (w - 3) | 0), b + i * 2, 1, 1, '#b9b09b'); } };
  // zdjęcie: plama, z której patrzy twarz albo okno biurowca
  const fot = (a, b, w, h, typ) => { box(a, b, w, h, '#6d6759'); for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const u = (i + .5) / w * 2 - 1, v = (j + .5) / h * 2 - 1; let k = .55 - .25 * v;
    if (typ === 0) { const d = Math.hypot(u * 1.5, v * 1.05 + .1); k = d < .72 ? .95 : .3; if (Math.hypot((Math.abs(u) - .24) * 5, (v + .12) * 4.2) < .9) k = .05; if (Math.hypot(u * 6, (v - .36) * 4) < .85) k = .05; }
    else { k = Math.abs(u) < .55 && v > -.7 ? ((i + j) % 2 ? .25 : .75) : .5; }
    x.fillStyle = k + ((i + j) & 1 ? .08 : -.08) > .8 ? '#c9c0a8' : k > .5 ? '#8f8776' : k > .2 ? '#544e44' : '#231f1c'; x.fillRect(a + i, b + j, 1, 1); } };
  for (const o of [0, TW]) { box(o, 0, TW, TH, '#c8bea4'); for (let i = 0; i < TW * TH; i++) { const a = i % TW, b = i / TW | 0, h = los(i, 31 + o); if (h < .16) box(o + a, b, 1, 1, '#c0b598'); else if (h > .9) box(o + a, b, 1, 1, '#d0c7ae'); } }
  // strona tytułowa (prawa połowa zewnętrznej)
  n5(T[0], 32 + ((31 - w5(T[0])) >> 1), 2, INK); n7(T[1], 32 + ((31 - T[1].length * 5 + 1) >> 1), 8, INK); if (!en) box(46, 15, 1, 1, INK);
  box(34, 16, 29, 1, INK); n5(T[2], 32 + ((31 - w5(T[2])) >> 1), 18, '#6e1f19'); n5(T[3], 32 + ((31 - w5(T[3])) >> 1), 24, '#6e1f19');
  fot(34, 31, 15, 13, 0); szp(51, 31, 5, 7, 3); szp(57, 31, 6, 7, 4);
  // ostatnia strona (lewa połowa zewnętrznej): szpalty i reklama firmy z okiem w kwadracie
  box(2, 2, 27, 2, S); szp(2, 6, 8, 10, 5); szp(12, 6, 8, 10, 6); szp(22, 6, 8, 10, 8); box(2, 28, 28, 16, INK); box(3, 29, 26, 14, '#c8bea4'); box(6, 31, 10, 10, INK); box(7, 32, 8, 8, '#c8bea4'); box(8, 35, 6, 2, INK); box(9, 34, 4, 4, INK); box(10, 35, 2, 2, '#c8bea4'); box(19, 32, 8, 2, INK); box(19, 36, 8, 1, S); box(19, 38, 6, 1, S);
  // strony wewnętrzne: ogłoszenia i szpalty wokół zdjęcia
  const o = TW; box(o + 2, 2, 20, 3, INK); szp(o + 2, 7, 8, 18, 11); szp(o + 12, 7, 8, 18, 12); fot(o + 22, 7, 8, 14, 1); szp(o + 22, 23, 8, 10, 13);
  box(o + 34, 2, 27, 2, S); fot(o + 34, 6, 17, 12, 0); szp(o + 53, 6, 9, 19, 14); szp(o + 34, 20, 8, 12, 15); szp(o + 44, 20, 7, 12, 16);
  // wiek: żółte zacieki, ślad buta, szary środek na złożeniu
  const im = x.getImageData(0, 0, TW * 2, TH), d = im.data;
  for (let j = 0; j < TH; j++) for (let i = 0; i < TW * 2; i++) { const a = i % TW, q = (j * TW * 2 + i) * 4, s = i < TW ? 0 : 1; let k = 1, z = 0;
    for (const [cx, cy, r, m] of [[12, 40, 13, .24], [55, 8, 10, .2], [40, 27, 7, .14]]) { const e = Math.hypot(a - cx, (j - cy) * 1.1) + 2.4 * los(a >> 1, (j >> 1) + s * 50) - (s ? 2 : 0); if (e < r) z = Math.max(z, e > r - 1.6 ? m * 1.5 : m); }
    if (a === 31) k *= .8; if (a === 32) k *= .9; if (j === 22 || j === 23) k *= .93;                                              // złożenia
    k *= 1 - .16 * c01(1 - Math.min(a, TW - 1 - a, j, TH - 1 - j) / 3); k *= .94 + .1 * los(a >> 2, (j >> 2) + 40 * s);
    d[q] *= k * (1 - z * .35); d[q + 1] *= k * (1 - z * .6); d[q + 2] *= k * (1 - z);
    // nadgryzione brzegi i urwany róg
    const br = Math.min(a, TW - 1 - a, j, TH - 1 - j), h = los((a + j * 3) >> 1, 77); if ((br === 0 && h < .34) || (br === 1 && h < .07) || a + (TH - 1 - j) < 5 + 2 * los(a, 5)) d[q + 3] = 0; }
  x.putImageData(im, 0, 0);
}

// ---- siatka i więzy
const NX = 7, NY = 5, N = NX * NY, PASMA = 12;                                       // cząstki; płyt na raz w pamięci
const WA = [], WB = [], WT = [];                                                  // pary cząstek, rodzaj: 0 brzeg oczka, 1 przekątna, 2 zgięcie, 3 zgięcie na złożeniu
const id = (i, j) => j * NX + i, para = (a, b, t) => { WA.push(a); WB.push(b); WT.push(t); };
for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) {
  if (i < NX - 1) para(id(i, j), id(i + 1, j), 0); if (j < NY - 1) para(id(i, j), id(i, j + 1), 0);
  if (i < NX - 1 && j < NY - 1) { para(id(i, j), id(i + 1, j + 1), 1); para(id(i + 1, j), id(i, j + 1), 1); }
  if (i < NX - 2) para(id(i, j), id(i + 2, j), i === 2 ? 3 : 2); if (j < NY - 2) para(id(i, j), id(i, j + 2), 2);
}
const NW = WA.length, SILA = [1, .8, .16, .05];
const TRI = []; for (let j = 0; j < NY - 1; j++) for (let i = 0; i < NX - 1; i++) { const a = id(i, j), b = id(i + 1, j), c = id(i + 1, j + 1), d = id(i, j + 1); if ((i + j) & 1) TRI.push(a, d, b, b, d, c); else TRI.push(a, d, c, a, c, b); }
const NT = TRI.length / 3, KN = 11, KT = 1.1, G = 9.8, HS = .04 / 3, KRAW = 4.6, CH = .15;    // opór w poprzek i wzdłuż papieru (1/m), grawitacja, podkrok (s), krawężnik i wysokość chodnika
const ziemia = x => (Math.abs(x) > KRAW ? CH : 0);

function arkusz(sd, typ) {                                                        // typ 0: rozkładówka 76×54 cm, 1: pojedyncza kartka 38×54 cm
  const s = { x: new Float32Array(N * 3), v: new Float32Array(N * 3), p: new Float32Array(N * 3), n: new Float32Array(N * 3), pin: new Uint8Array(N), rest: new Float32Array(NW), typ, sd, zyje: false, spi: true, cisza: 0, tint: 1, klej: null, faza: los(sd, 1) * TAU, c: [0, 0, 0], pred: 0, vy: 0, szur: 0, dot: 0, zm: false, widac: false, wiek: 0 };
  const du = (typ ? .38 : .76) / (NX - 1), dv = .54 / (NY - 1);
  for (let k = 0; k < NW; k++) { const a = WA[k], b = WB[k], dx = (b % NX - a % NX) * du, dy = ((b / NX | 0) - (a / NX | 0)) * dv; s.rest[k] = Math.hypot(dx, dy) * (WT[k] > 1 ? .985 - .05 * los(k, sd) - (WT[k] === 3 ? .05 : 0) : 1); }
  s.du = du; s.dv = dv; return s;
}
// ułożenie na ziemi: środek, obrót, zmięcie (m), róg zagięty na wierzch (0–3 albo -1), wysokość
function poloz(s, x, z, ry, zm, rog = -1, y = ziemia(x)) {
  const c = Math.cos(ry), q = Math.sin(ry), w = s.du * (NX - 1), h = s.dv * (NY - 1);
  for (let k = 0; k < N; k++) { const i = k % NX, j = k / NX | 0; let a = i * s.du - w / 2, b = j * s.dv - h / 2, g = .006 + zm * los(k, s.sd + 5) * (.35 + .65 * Math.sin((i / (NX - 1)) * 5 + s.sd) ** 2);
    if (rog >= 0) { const sa = rog & 1 ? 1 : -1, sb = rog & 2 ? 1 : -1, e = (sa * a + sb * b) - (w + h) / 2 + .2; if (e > 0) { a -= sa * e * .94; b -= sb * e * .94; g = .018 + .02 * Math.sin(e * 12); } }
    a *= 1 - zm * 1.4; b *= 1 - zm * 1.4; s.x[k * 3] = x + a * c + b * q; s.x[k * 3 + 1] = y + g; s.x[k * 3 + 2] = z - a * q + b * c; }
  s.v.fill(0); srodek(s); s.zyje = true; s.spi = true;
}
function srodek(s) { let a = 0, b = 0, c = 0; for (let k = 0; k < N * 3; k += 3) { a += s.x[k]; b += s.x[k + 1]; c += s.x[k + 2]; } s.c[0] = a / N; s.c[1] = b / N; s.c[2] = c / N; }

export function gazety({ THREE, en, res, fog, lights, amb, sky, bay, ctex, cam, kable }) {
  const cv = document.createElement('canvas'); cv.width = TW * 2; cv.height = TH; rysuj(cv.getContext('2d', { willReadFrequently: true }), en);
  const map = ctex(cv), grupa = new THREE.Group();
  const vs = `attribute vec3 lit; uniform vec2 res; varying vec3 vAff; varying vec3 vLit;
    void main(){ vec4 w=modelMatrix*vec4(position,1.); vec4 p=projectionMatrix*viewMatrix*w; vec2 g=res*.5; p.xy=floor(p.xy/p.w*g+.5)/g*p.w; gl_Position=p; vAff=vec3(uv*p.w,p.w); vLit=lit; }`;
  const mat = new THREE.ShaderMaterial({ uniforms: { map: { value: map }, res, ...fog }, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -300, vertexShader: vs,
    fragmentShader: `uniform sampler2D map; uniform vec3 uFogC; uniform vec2 uFog; varying vec3 vAff; varying vec3 vLit; ${bay}
      void main(){ vec2 u=clamp(vAff.xy/vAff.z,.002,.998); vec4 t=texture2D(map,vec2(gl_FrontFacing?u.x*.5:1.-u.x*.5,u.y)); if(t.a<.5) discard;
        vec3 c=t.rgb*min(vLit,vec3(1.))*2.; c=mix(c,uFogC,smoothstep(uFog.x,uFog.y,vAff.z)); gl_FragColor=vec4(floor(c*31.+bay(gl_FragCoord.xy))/31.,1.); }` });
  // cień: ta sama siatka spłaszczona na ziemię, sam dither, im wyżej papier, tym rzadszy
  const cienM = new THREE.ShaderMaterial({ uniforms: { res }, side: THREE.DoubleSide, depthWrite: false, transparent: true, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -200,
    vertexShader: `uniform vec2 res; varying float vK; void main(){ float g=abs(position.x)>4.6?.15:0.; vK=1.-(position.y-g)/1.5; vec4 p=projectionMatrix*viewMatrix*vec4(position.x,g+.004,position.z,1.); vec2 q=res*.5; p.xy=floor(p.xy/p.w*q+.5)/q*p.w; gl_Position=p; }`,
    fragmentShader: `varying float vK; ${bay} void main(){ if(bay(gl_FragCoord.xy)>=vK*.8) discard; gl_FragColor=vec4(0.,0.,0.,.62); }` });

  // światło: dla każdego arkusza trzy najmocniejsze źródła, dla każdej ścianki jej kąt; cienki papier trochę prześwituje
  const L3 = [0, 0, 0], M3 = [0, 0, 0];
  function maluj(s, P, C, o) {
    const cx = s.c[0], cy = s.c[1], cz = s.c[2]; M3[0] = M3[1] = M3[2] = 0; L3[0] = L3[1] = L3[2] = -1;
    for (let i = 0; i < lights.length; i++) { const l = lights[i], d = Math.hypot(l.p[0] - cx, l.p[1] - cy, l.p[2] - cz), m = d > l.r ? 0 : (1 - d / l.r) ** 2 * l.i; for (let q = 0; q < 3; q++) if (m > M3[q]) { for (let e = 2; e > q; e--) { M3[e] = M3[e - 1]; L3[e] = L3[e - 1]; } M3[q] = m; L3[q] = i; break; } }
    const X = s.x, ex = cam.position.x, ey = cam.position.y, ez = cam.position.z;
    for (let t = 0; t < NT; t++) { const a = TRI[t * 3] * 3, b = TRI[t * 3 + 1] * 3, c = TRI[t * 3 + 2] * 3;
      const ax = X[b] - X[a], ay = X[b + 1] - X[a + 1], az = X[b + 2] - X[a + 2], bx = X[c] - X[a], by = X[c + 1] - X[a + 1], bz = X[c + 2] - X[a + 2];
      let nx = ay * bz - az * by, ny = az * bx - ax * bz, nz = ax * by - ay * bx; const nl = Math.hypot(nx, ny, nz) || 1, mx = X[a] + (ax + bx) / 3, my = X[a + 1] + (ay + by) / 3, mz = X[a + 2] + (az + bz) / 3; nx /= nl; ny /= nl; nz /= nl;
      if (nx * (ex - mx) + ny * (ey - my) + nz * (ez - mz) < 0) { nx = -nx; ny = -ny; nz = -nz; }                       // strona, którą widać
      const up = Math.abs(ny), ao = .72 + .28 * c01(my / 2.2); let r = (amb[0] + sky[0] * up) * ao, g = (amb[1] + sky[1] * up) * ao, e = (amb[2] + sky[2] * up) * ao;
      for (let q = 0; q < 3; q++) if (L3[q] >= 0) { const l = lights[L3[q]], dx = l.p[0] - mx, dy = l.p[1] - my, dz = l.p[2] - mz, d = Math.hypot(dx, dy, dz); if (d > l.r) continue; const k = (dx * nx + dy * ny + dz * nz) / (d || 1), m = (1 - d / l.r) ** 2 * l.i * (.2 + (k > 0 ? .8 * k : -.62 * k)); r += l.c[0] * m; g += l.c[1] * m; e += l.c[2] * m; }
      const f = s.tint; r *= f; g *= f; e *= f;
      for (let k = 0; k < 3; k++) { const v = TRI[t * 3 + k] * 3, w = (o + t * 3 + k) * 3; P[w] = X[v]; P[w + 1] = X[v + 1]; P[w + 2] = X[v + 2]; C[w] = r; C[w + 1] = g; C[w + 2] = e; } }
  }
  function siatka(A) { const n = A.length * NT * 3, g = new THREE.BufferGeometry(), U = new Float32Array(n * 2);
    A.forEach((s, q) => TRI.forEach((v, k) => { const i = v % NX, j = v / NX | 0, u = i / (NX - 1); U[(q * NT * 3 + k) * 2] = s.typ ? .5 + u * .5 : u; U[(q * NT * 3 + k) * 2 + 1] = 1 - j / (NY - 1); }));
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); g.setAttribute('lit', new THREE.BufferAttribute(new Float32Array(n * 3), 3)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); return g; }

  // ---- gazety leżące: przemoczone (nieruchome, jedna siatka) i drgające (część cząstek przyklejona, róg rusza się w podmuchu)
  const mokre = [], drgaja = [], lata = [];
  const M = (x, z, ry, zm, rog, tint, typ = 0) => { const s = arkusz(mokre.length + 3, typ); poloz(s, x, z, ry, zm, rog); s.tint = tint; mokre.push(s); return s; };
  M(-3.35, -4.35, -.7, .035, 1, .62); M(5.45, -2.72, 1.2, .05, -1, .7, 1); M(-2.45, 1.5, -.4, .02, 2, .6, 1); M(1.65, -8.2, 2.2, .03, -1, .6); M(-5.95, -4.3, .35, .05, 0, .72);
  // przy krawężniku: zmięta, oparta o jego bok; pod ścianą: podjechała w górę po murze
  { const s = M(4.3, -.95, 1.45, .05, -1, .72); for (let k = 0; k < N; k++) { const e = s.x[k * 3] - 4.42; if (e > 0) { s.x[k * 3] = 4.42 + e * .22 + .01; s.x[k * 3 + 1] += Math.min(.3, e * .95); } } }
  { const s = M(-6.62, -9.7, .15, .05, -1, .85); for (let k = 0; k < N; k++) { const e = -6.72 - s.x[k * 3]; if (e > 0) { s.x[k * 3] = -6.72 - e * .25; s.x[k * 3 + 1] += e * .92; } } }
  const D = (x, z, ry, zm, tint, typ, wolne) => { const s = arkusz(40 + drgaja.length, typ); poloz(s, x, z, ry, zm); s.tint = tint; for (let k = 0; k < N; k++) s.pin[k] = wolne(k % NX, k / NX | 0) ? 0 : 1; drgaja.push(s); return s; };
  D(2.72, -.5, .5, .02, .8, 0, (i, j) => i + (NY - 1 - j) < 4 || (i > 4 && j > 2)); D(1.35, 1.0, -.35, .02, .72, 1, (i, j) => j < 2); D(-5.55, -7.2, .9, .03, .9, 0, i => i < 3);
  // latają (cztery miejsca); pierwsza leży na środku ulicy przyklejona i odkleja się przy drugim podmuchu
  for (let i = 0; i < 4; i++) { lata.push(arkusz(60 + i, i === 3 ? 1 : 0)); }
  poloz(lata[0], .35, -4.6, 2.5, .02); lata[0].tint = .92; for (let k = 0; k < N; k++) lata[0].pin[k] = k % NX > 1 ? 1 : 0; lata[0].klej = 1;
  const gM = siatka(mokre), gR = siatka([...drgaja, ...lata]), RUCH = [...drgaja, ...lata]; mokre.forEach((s, q) => { srodek(s); maluj(s, gM.attributes.position.array, gM.attributes.lit.array, q * NT * 3); });
  gR.attributes.position.setUsage(THREE.DynamicDrawUsage); gR.attributes.lit.setUsage(THREE.DynamicDrawUsage);
  for (const [g, m, o] of [[gM, mat, 2], [gR, cienM, 3], [gR, mat, 3.5]]) { const q = new THREE.Mesh(g, m); q.frustumCulled = false; q.renderOrder = o; grupa.add(q); }

  // ---- przeszkody: walce [x, z, promień, wysokość] i skrzynki [x, z, pół szer., pół dł., dół, góra, obrót]
  const WAL = [[-5, 1.2, .16, 5], [-5, -9, .16, 5], [5, -19, .16, 5], [-1.25, 1, .17, .6], [1.1, -1.35, .17, .6], [.2, -2.1, .17, .6], [4.95, -1.9, .18, .85], [5.5, -3.95, .42, .75], [-6.45, -8.25, .37, .81]];
  const SKR = [[6.2, -6.5, 1.03, 1.84, 0, 1.9, 0], [-7.2, -6.75, .3, .56, 0, 1.55, 0], [6.4, -4, .35, .35, 0, 1.15, .3], [2.62, -3.67, 1.09, .07, .5, .82, -.25], [2.62, -3.67, 1.09, .07, 1.2, 1.52, -.25]].map(b => [...b, Math.cos(b[6]), Math.sin(b[6])]);
  let wloz = 0;                                                                   // jak bardzo twarz wypycha pokrywę włazu (papier się z niej zsuwa)
  const blisko = [];
  function krok(s, U, T) {
    const X = s.x, V = s.v, Q = s.p, R = s.n, cx = s.c[0], cz = s.c[2], loty = !s.pin[0] && s.klej === null; blisko.length = 0;
    for (const o of WAL) if (Math.abs(o[0] - cx) < 1.1 && Math.abs(o[1] - cz) < 1.1) blisko.push(o); for (const o of SKR) if (Math.abs(o[0] - cx) < o[2] + 1.1 && Math.abs(o[1] - cz) < o[3] + 1.7) blisko.push(o);
    // normalne z sąsiadów
    for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) { const k = id(i, j) * 3, a = id(Math.max(0, i - 1), j) * 3, b = id(Math.min(NX - 1, i + 1), j) * 3, c = id(i, Math.max(0, j - 1)) * 3, d = id(i, Math.min(NY - 1, j + 1)) * 3;
      const ux = X[b] - X[a], uy = X[b + 1] - X[a + 1], uz = X[b + 2] - X[a + 2], vx = X[d] - X[c], vy = X[d + 1] - X[c + 1], vz = X[d + 2] - X[c + 2], nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx, l = Math.hypot(nx, ny, nz) || 1; R[k] = nx / l; R[k + 1] = ny / l; R[k + 2] = nz / l; }
    // wir: podmuch nie jest równy, znosi na boki i w górę; każdy arkusz ma własny
    const f = s.faza, bok = U * (.2 * Math.sin(T * 1.7 + f) + .14 * Math.sin(T * 3.3 + f * 2)), gora = U * (.2 + .24 * Math.sin(T * 2.3 + f * 1.7) + .12 * Math.sin(T * 5.1 + f)) * (loty ? c01(1.5 - s.c[1] / 2.6) : .4);
    const drz = loty ? 1 : 1 + .6 * Math.sin(T * 14 + f) + .45 * Math.sin(T * 8.3 + f * 3), wx0 = (KIER[0] * U - KIER[1] * bok) * drz, wz0 = (KIER[1] * U + KIER[0] * bok) * drz,   // przyklejony róg łopocze
      kr = loty && U > 2 ? 26 * Math.sin(T * 1.9 + f * 5) + 10 * (f > Math.PI ? 1 : -1) : 0, kr2 = kr * .4 * Math.sin(T * .7 + f), px = -KIER[1] * kr, pz = KIER[0] * kr,   // koziołkowanie w locie
      h = HS; // w podmuchu gazeta szybuje kilkadziesiąt centymetrów do półtora metra nad jezdnią: unosi ją prąd przy ziemi, a gdy wiatr słabnie, opada sama
    const cel = .95 + .55 * Math.sin(T * .8 + f * 3), nosi = loty ? c01((U - 1.9) / 1.8) * G * Math.max(0, Math.min(1.45, .95 + .75 * (cel - s.c[1]) - .22 * s.vy)) * h : 0; let E = 0, vy0 = 0, szur = 0, dot = 0;
    for (let m = 0; m < N; m++) { const k = m * 3; if (s.pin[m]) { V[k] = V[k + 1] = V[k + 2] = 0; Q[k] = X[k]; Q[k + 1] = X[k + 1]; Q[k + 2] = X[k + 2]; continue; }
      const gy = ziemia(X[k]), wys = X[k + 1] - gy, bl = .4 + .6 * c01(wys / .7); let rx = wx0 * bl - V[k], ry = gora * c01(wys / .5) - V[k + 1], rz = wz0 * bl - V[k + 2];
      const nx = R[k], ny = R[k + 1], nz = R[k + 2]; let rn = rx * nx + ry * ny + rz * nz; const sp = Math.hypot(rx, ry, rz);
      // środek naporu leży bliżej nawietrznego brzegu: stąd koziołkowanie i trzepot
      const naw = c01(.5 - ((X[k] - cx) * rx + (X[k + 1] - s.c[1]) * ry + (X[k + 2] - cz) * rz) / (sp + .1) * 1.5), a = 1 - Math.exp(-KN * (.55 + .9 * naw) * Math.abs(rn) * h), t = 1 - Math.exp(-KT * sp * h);
      V[k] += nx * rn * a + rx * t; V[k + 1] += ny * rn * a + ry * t - G * h + nosi; V[k + 2] += nz * rn * a + rz * t;
      if (kr) { const a = X[k] - cx, b = X[k + 1] - s.c[1], c = X[k + 2] - cz; V[k] += (kr2 * c - pz * b) * h; V[k + 1] += (pz * a - px * c) * h; V[k + 2] += (px * b - kr2 * a) * h; }
      if (wys < .06 && U > 2.2) { const q = Math.sin(T * 9 + m * .8 + f) * .5 + .5; V[k + 1] += (U - 1.6) ** 2 * (.55 + 1.5 * naw) * q * h * (loty ? 3.2 : 2.4); }   // podmuch podważa leżący papier, najpierw brzeg od strony wiatru
      if (V[k + 1] > 5) V[k + 1] = 5; Q[k] = X[k] + V[k] * h; Q[k + 1] = X[k + 1] + V[k + 1] * h; Q[k + 2] = X[k + 2] + V[k + 2] * h; }
    for (let it = 0; it < 3; it++) for (let w = 0; w < NW; w++) { const a = WA[w], b = WB[w], pa = s.pin[a], pb = s.pin[b]; if (pa && pb) continue; const i = a * 3, j = b * 3, dx = Q[j] - Q[i], dy = Q[j + 1] - Q[i + 1], dz = Q[j + 2] - Q[i + 2], d = Math.sqrt(dx * dx + dy * dy + dz * dz) || 1e-6; let e = (d - s.rest[w]) / d * SILA[WT[w]]; if (WT[w] > 1 && e > 0) continue;   // zgięcie pilnuje tylko, żeby papier nie składał się za mocno
      const ka = pa ? 0 : pb ? 1 : .5, kb = pb ? 0 : pa ? 1 : .5; Q[i] += dx * e * ka; Q[i + 1] += dy * e * ka; Q[i + 2] += dz * e * ka; Q[j] -= dx * e * kb; Q[j + 1] -= dy * e * kb; Q[j + 2] -= dz * e * kb; }
    for (let m = 0; m < N; m++) { if (s.pin[m]) continue; const k = m * 3; let x = Q[k], y = Q[k + 1], z = Q[k + 2], tarcie = 0;
      if (x < -6.9) { x = -6.9; tarcie = .3; } else if (x > 6.9) { x = 6.9; tarcie = .3; }
      for (const o of blisko) { if (o.length === 4) { const dx = x - o[0], dz = z - o[1], d = Math.hypot(dx, dz) || 1e-6, r = o[3] < .7 ? o[2] * (1.25 - y / o[3] * .9) : o[2]; if (y < o[3] && d < r) { x = o[0] + dx / d * r; z = o[1] + dz / d * r; tarcie = .25; } }
        else { const dx = x - o[0], dz = z - o[1], a = dx * o[7] - dz * o[8], b = dx * o[8] + dz * o[7], ea = o[2] - Math.abs(a), eb = o[3] - Math.abs(b); if (ea > 0 && eb > 0 && y > o[4] && y < o[5]) { const et = o[5] - y; let na = a, nb = b; tarcie = .45; if (et < eb && et < ea && et < .12) y = o[5]; else { if (eb < ea) nb = (b < 0 ? -1 : 1) * o[3]; else na = (a < 0 ? -1 : 1) * o[2]; x = o[0] + na * o[7] + nb * o[8]; z = o[1] - na * o[8] + nb * o[7]; } } } }
      // właz: rama wystaje na kilka centymetrów, a twarz unosi środek
      const dw = Math.hypot(x, z); let gr = ziemia(x) + .008; if (dw < .86) gr = .075 + wloz * .32 * c01(1 - dw / .6);
      if (y < gr) { if (gr - y > .05 && Math.abs(Math.abs(x) - KRAW) < .07 && Math.abs(X[k]) < KRAW) { x = Math.sign(x) * (KRAW - .004); if (y < .008) y = .008; } else { y = gr; dot++; tarcie = Math.max(tarcie, dw < 1.05 ? .02 : loty && U > 1.6 ? .035 : .16); } }   // bok krawężnika albo ziemia
      let vx = (x - X[k]) / h, vy = (y - X[k + 1]) / h, vz = (z - X[k + 2]) / h; if (tarcie) { const p = Math.hypot(vx, vz); szur += p; const g = p < .12 && U < 2 ? 0 : 1 - tarcie; vx *= g; vz *= g; if (vy < 0) vy = 0; x = X[k] + vx * h; z = X[k + 2] + vz * h; }
      const vm = Math.hypot(vx, vy, vz); if (vm > 11) { const g = 11 / vm; vx *= g; vy *= g; vz *= g; }
      V[k] = vx * .999; V[k + 1] = vy * .999; V[k + 2] = vz * .999; X[k] = x; X[k + 1] = y; X[k + 2] = z; E += vm; vy0 += vy; }
    s.vy = vy0 / N; s.pred = E / N; s.szur = szur / N; s.dot = dot / N;
  }

  // ---- wypuszczanie: przy podmuchu nadlatuje jedna gazeta, czasem dwie; jeśli któraś leży w kadrze, podmuch porywa ją dalej
  let ost = null, nast = 0, ile = 0;
  const kat = str => cam.rotation.y + str * Math.atan(Math.tan(cam.fov * Math.PI / 360) * cam.aspect);   // brzeg kadru: 1 lewy, -1 prawy
  function rzuc(k, q) {
    const s = lata.find(l => !l.zyje); if (!s) return; const r = i => los(k * 7 + q, 20 + i), zDali = r(1) < .5; let x, z, y;
    if (zDali) { z = -13 - r(2) * 5; x = -5.6 + r(3) * 3.6; y = 1.4 + r(4) * 1.8; }
    else { z = -5.5 + r(2) * 2.6; const d = cam.position.z - z; x = Math.max(-6.6, cam.position.x - d * Math.tan(kat(1)) - .7); y = .5 + r(4) * 1.5; }
    poloz(s, x, z, r(5) * TAU, .01); const a = r(6) * 2.4 - 1.2, b = r(7) * 1.6 - .8, c = Math.cos(a), e = Math.sin(a), c2 = Math.cos(b), e2 = Math.sin(b), g = s.x[1];
    for (let i = 0; i < N * 3; i += 3) { const dx = s.x[i] - x, dy = s.x[i + 1] - g, dz = s.x[i + 2] - z, y1 = dy * c - dz * e, z1 = dy * e + dz * c; s.x[i] = x + dx * c2 - y1 * e2; s.x[i + 1] = y + dx * e2 + y1 * c2; s.x[i + 2] = z + z1; s.v[i] = KIER[0] * 3; s.v[i + 1] = .4; s.v[i + 2] = KIER[1] * 3; }
    s.pin.fill(0); s.klej = null; s.spi = false; s.cisza = 0; s.wiek = 0; s.faza = r(8) * TAU; s.tint = .85 + .2 * r(9); srodek(s); ile++;
  }
  const poza = s => { const x = s.c[0], y = s.c[1], z = s.c[2], d = cam.position.z - z; if (z > 5.5 || (s.spi && s.wiek > 40 && (d > 14 || (x > 5.2 && z < -4)))) return true; if (d < .3) return Math.abs(x - cam.position.x) > .9; return x > cam.position.x - d * Math.tan(kat(-1)) + .75 || y > 9; };   // za prawą krawędzią kadru albo za nami
  let W = 0, swiezo = true; const dzw = { w: 0, trzepot: 0, tp: 0, szur: 0, sp: 0 };
  function tik(T, klik) {
    W = wiatr(T); let tr = 0, tx = 0, sz = 0, sx = 0;
    if (!klik) { if (nast === 0) while (podmuch(nast).t < T - 1) nast++; /* część wypada pod koniec podmuchu, więc siada na ulicy i czeka na następny */ const p = podmuch(nast); if (T > p.t + .5 + (los(nast, 11) < .45 ? p.w * .4 + p.tr : 0)) { const k = nast++; if (k === 1) lata[0].klej = lata[0].klej === 1 ? T : lata[0].klej; const w = lata.filter(s => s.zyje && s.klej !== 1).length; if (w < 2) rzuc(k, 0); if (los(k, 9) < .3 && w < 1) rzuc(k, 1); } }
    for (let q = 0; q < RUCH.length; q++) { const s = RUCH[q]; if (!s.zyje) continue; const lot = q >= drgaja.length; s.wiek += .04;
      if (s.klej > 1) { const u = (T - s.klej) / 1.6; for (let k = 0; k < N; k++) if (s.pin[k] && k % NX / NX + .1 * los(k, 3) < u) s.pin[k] = 0; if (u > 1.2) { s.klej = null; ile++; } }   // odkleja się od wolnego brzegu
      const U = wiatr(T - (s.c[0] * KIER[0] + s.c[2] * KIER[1]) / 9);                                             // podmuch idzie ulicą
      if (s.spi && U > 2.1) s.spi = false; if (s.spi) { if (lot && s.klej === null && poza(s)) s.zyje = false; continue; }
      let u = U; if (lot && s.klej === null && s.c[1] > .5 && Math.abs(s.c[0] - .6) < 1.6 && s.c[2] > -.6) u = Math.max(U, 3);   // między nami a włazem nie zawisa
      if (lot && s.klej === null && Math.hypot(s.c[0], s.c[2]) < 1.35 && s.c[1] < .5) u = Math.max(U, 2.6);              // i nie kładzie się na włazie
      for (let i = 0; i < 3; i++) { krok(s, u, T + i * HS); srodek(s); }
      s.cisza = s.pred < .06 && U < 2 ? s.cisza + 1 : 0; if (s.cisza > 12) { s.spi = true; s.v.fill(0); s.pred = 0; }
      if (lot && s.klej === null && poza(s)) { s.zyje = false; s.spi = true; s.pred = 0; }
      s.zm = true; const d = Math.hypot(s.c[0] - cam.position.x, s.c[1] - cam.position.y, s.c[2] - cam.position.z), g = Math.min(1, s.pred / 4) / (1 + d * d * .03), pan = Math.max(-1, Math.min(1, (s.c[0] - cam.position.x) / (1 + d * .55)));
      const v1 = g * (1 - s.dot * .7), v2 = Math.min(1, s.szur * 1.4) / (1 + d * d * .03); tr += v1; tx += v1 * pan; sz += v2; sx += v2 * pan; }
    dzw.w = W; dzw.trzepot = Math.min(1, tr); dzw.tp = tr > .001 ? tx / tr : 0; dzw.szur = Math.min(1, sz); dzw.sp = sz > .001 ? sx / sz : 0;
  }
  // kable: zwis przesuwa się z wiatrem
  const kb = kable && kable.attributes.position, kb0 = kb && kb.array.slice();
  const kolysz = t => { if (!kb) return; const a = kb.array; for (let i = 0; i < kb.count; i++) { const u = ((i >> 1) % 10 + (i & 1)) / 10, w = i / 20 | 0, k = 4 * u * (1 - u) * (.012 * W * W + .05 * W * Math.sin(t * (1.1 + .13 * w) + w * 2)); a[i * 3] = kb0[i * 3] + KIER[0] * k * .4; a[i * 3 + 1] = kb0[i * 3 + 1] + Math.abs(k) * .25; a[i * 3 + 2] = kb0[i * 3 + 2] + KIER[1] * k; } kb.needsUpdate = true; };
  const obraz = () => { const P = gR.attributes.position, C = gR.attributes.lit; let z = false; RUCH.forEach((s, q) => { const o = q * NT * 3; if (!s.zyje) { if (s.widac) { P.array.fill(0, o * 3, (o + NT * 3) * 3); s.widac = false; z = true; } return; } if (s.zm || !s.widac || swiezo) { maluj(s, P.array, C.array, o); s.widac = true; s.zm = false; z = true; } }); swiezo = false; if (z) { P.needsUpdate = true; C.needsUpdate = true; } };
  obraz();
  return {
    grupa, dzw, get wiatr() { return W; },
    // t: czas strony (s); klik: po kliknięciu w twarz nic nowego już nie nadlatuje; najwyżej `max` kroków na raz (zgubione klatki nie nadganiają się skokiem)
    krok(t, klik = false, bulge = 0, max = 5) { const k = Math.floor(t * 25 + 1e-6); if (ost === null) { ost = k; if (t > 0) tik(t, true); obraz(); return; } if (k <= ost) return; wloz = c01(bulge); const n = Math.min(max, k - ost); for (let i = n - 1; i >= 0; i--) tik((k - i) / 25, klik); ost = k; obraz(); kolysz(t); },
    // zmiana języka podmienia ulicę: nowa przejmuje gazety w locie
    stan: () => ({ ost, nast, ile, A: RUCH }),
    przejmij(o) { ost = o.ost; nast = o.nast; ile = o.ile; o.A.forEach((a, q) => { const s = RUCH[q]; for (const n of ['x', 'v', 'pin']) s[n].set(a[n]); for (const n of ['zyje', 'spi', 'cisza', 'tint', 'klej', 'faza', 'wiek']) s[n] = a[n]; srodek(s); s.zm = true; }); swiezo = true; obraz(); },
    rzuc: (k = 0, q = 0) => rzuc(k, q), info: () => ({ wiatr: W, ile, lata: lata.map(s => s.zyje ? { c: [...s.c], spi: s.spi, v: s.pred, klej: s.klej, dot: s.dot } : null) }), plotno: cv,
  };
}
