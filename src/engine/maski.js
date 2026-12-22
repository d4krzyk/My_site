// Maski person (Anxtan, Nugis, Stoir): model, światło, ruch za kursorem i emotki. Używa ich ekran wyboru, kafelek „persony” i portal (psx.js).
// Każda maska ma własną scenę ze światłami (Stoir w emotce steruje swoim reflektorem), a na płótno trafiają jedna po drugiej (drawMasks), wciąż jednym kontekstem WebGL.
//   Anxtan: połamana porcelana, trzy oderwane kawałki; kuli się przed kursorem; emotka „panika” (kawałki krążą). Geometria i ruch: public/krzyk/anxtan/maska.js.
//   Nugis: miękki jester z rogami na sprężynach; przekrzywia głowę i podskakuje na szybki ruch myszką; emotka „sprężyna”.
//   Scenki całej trójki na ekranie wyboru (scenki.js) podają każdej masce pozę `act`: obrót, drżenie, kawałki, rogi; do tego reflektor, oczy i odlatujący kawałek.
//   Stoir: kamienna katedra, ostra broda; ustawia się na kursor jednym szarpnięciem jak manekin; emotka „spod brwi” (głowa opada i patrzy groźnie spod czoła).
import * as THREE from 'three';
import { RM } from './core';
import { cl, mix, ap, ez, hs, anxParts, anxMotion, ANX_EM, HOV } from '../../public/krzyk/anxtan/maska.js';
import { nugGeo, stoGeo } from './maskigeo';

const S = Math.sin, C = Math.cos, PI = Math.PI, rnd = (a, b) => a + Math.random() * (b - a);
export const KINDS = ['haunt', 'sleaze', 'sacral'], SEED = { haunt: 11, sleaze: 18, sacral: 25 };
const SIZE = { haunt: 1, sleaze: .9, sacral: .96 };   // Nugis ma szerokie rogi, więc jest trochę mniejsza

/* ---------- tekstury (1 lękowa / haunted, 2 wyluzowana / indie sleaze, 3 poważna / gotycka sakralna) ---------- */
function maskTex(kind, seed) {
  const W = 128, H = 160, c = document.createElement('canvas'), hi = kind === 'sacral' ? 2 : 1; c.width = W * hi; c.height = H * hi; const x = c.getContext('2d');
  let s = seed; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const base = { haunt: '#dfe4e2', sleaze: '#f4e9f0', sacral: '#e6e2e4', void: '#120607' }[kind];
  x.fillStyle = base; x.fillRect(0, 0, W, H);
  for (let i = 0; i < 1600; i++) { x.fillStyle = r() < .5 ? 'rgba(0,0,0,.08)' : 'rgba(255,255,255,.07)'; x.fillRect(Math.floor(r() * W), Math.floor(r() * H), 2, 1); }
  const hole = (f) => { x.save(); x.globalCompositeOperation = 'destination-out'; x.fillStyle = '#000'; x.beginPath(); f(); x.fill(); x.restore(); };
  const E = [42, 86], EY = 68;
  if (kind === 'haunt') {
    // porcelana z pęknięciami, szeroko otwarte, przerażone oczy, rozmazany cień spływający w dół, małe „o”
    x.strokeStyle = 'rgba(40,60,70,.55)'; x.lineWidth = 1;
    for (let k = 0; k < 7; k++) { x.beginPath(); let px = r() * W, py = r() * 50; x.moveTo(px, py); for (let n = 0; n < 6; n++) { px += (r() - .5) * 14; py += 4 + r() * 8; x.lineTo(px, py); } x.stroke(); }
    E.forEach(ex => { x.fillStyle = 'rgba(30,40,55,.55)'; x.fillRect(ex - 13, EY - 13, 26, 26);
      for (let k = 0; k < 4; k++) x.fillRect(ex - 9 + k * 6, EY + 10, 2, 14 + Math.floor(r() * 28)); });
    x.strokeStyle = '#3a4a52'; x.lineWidth = 2; x.beginPath(); x.moveTo(30, 44); x.lineTo(52, 50); x.moveTo(98, 44); x.lineTo(76, 50); x.stroke();
    E.forEach(ex => hole(() => x.ellipse(ex, EY, 9, 11, 0, 0, 7))); hole(() => x.ellipse(64, 120, 5, 7, 0, 0, 7));
  }
  if (kind === 'sleaze') {
    // błyszcząca, różowo-cyjanowa, mrugnięcie i gwiazdka zamiast oka, wielki uśmiech, brokat i naklejki (2000s)
    const g = x.createLinearGradient(0, 0, W, H); g.addColorStop(0, '#ffd2ec'); g.addColorStop(.55, '#f4e9f0'); g.addColorStop(1, '#b9f3ff'); x.fillStyle = g; x.fillRect(0, 0, W, H);
    for (let i = 0; i < 160; i++) { x.fillStyle = ['#ff3fb4', '#3ff0ff', '#fff36a', '#ffffff', '#9b5cff'][Math.floor(r() * 5)]; x.fillRect(Math.floor(r() * W), Math.floor(r() * H), 1, 1); }
    x.fillStyle = 'rgba(255,80,170,.45)'; x.fillRect(22, 88, 20, 10); x.fillRect(86, 88, 20, 10);
    x.fillStyle = '#2a0d24'; x.fillRect(34, EY, 18, 3); x.fillRect(32, EY - 2, 3, 3);                     // mrugnięcie
    hole(() => { for (let k = 0; k < 10; k++) { const a = k * Math.PI / 5 - Math.PI / 2, rr = k % 2 ? 5 : 12; x.lineTo(E[1] + Math.cos(a) * rr, EY + Math.sin(a) * rr); } x.closePath(); });
    hole(() => { x.moveTo(36, 110); x.quadraticCurveTo(64, 146, 92, 110); x.quadraticCurveTo(64, 126, 36, 110); });
    x.fillStyle = '#ff3fb4'; x.fillRect(100, 30, 8, 8); x.fillStyle = '#fff36a'; x.fillRect(102, 32, 4, 4);   // naklejka
  }
  if (kind === 'sacral') {
    // biała twarz, męski gotycki makijaż: płaskie, przydymione cienie i zmrużone oczy z ostrą, krótką kreską, ciężkie proste brwi ściągnięte w dół,
    // wąskie, proste czarne usta, dwie drobne gwiazdki; mina poważna
    x.save(); x.scale(2, 2);
    x.fillStyle = '#ebe8e6'; x.fillRect(0, 0, W, H);
    for (let i = 0; i < 900; i++) { x.fillStyle = r() < .5 ? 'rgba(0,0,0,.05)' : 'rgba(255,255,255,.06)'; x.fillRect(r() * W, r() * H, 1, .5); }
    const shade = (x0, y0, x1, y1, w, a) => { x.strokeStyle = `rgba(55,50,58,${a})`; x.lineWidth = w; x.lineCap = 'round'; x.beginPath(); x.moveTo(x0, y0); x.lineTo(x1, y1); x.stroke(); };
    E.forEach((ex, i) => { const d = i ? 1 : -1;
      x.save(); x.translate(ex, EY); x.scale(1, .7); const g = x.createRadialGradient(0, 0, 4, 0, 0, 19); g.addColorStop(0, 'rgba(20,16,22,.9)'); g.addColorStop(1, 'rgba(20,16,22,0)');
      x.fillStyle = g; x.beginPath(); x.arc(0, 0, 19, 0, 7); x.fill(); x.restore();                   // płaski, przydymiony cień wzdłuż oka
      x.fillStyle = '#0b080b'; x.beginPath();                                                           // ostra, krótka kreska
      x.moveTo(ex - d * 14, EY + 1); x.quadraticCurveTo(ex, EY - 13, ex + d * 13, EY - 2); x.lineTo(ex + d * 20, EY - 4); x.lineTo(ex + d * 13, EY + 2); x.quadraticCurveTo(ex, EY + 11, ex - d * 14, EY + 1); x.fill();
      x.beginPath(); x.moveTo(ex - d * 17, EY - 9); x.lineTo(ex + d * 16, EY - 14); x.lineTo(ex + d * 17, EY - 10); x.lineTo(ex - d * 15, EY - 5.5); x.fill();   // ciężka brew nisko nad okiem, opada do środka
    });
    shade(60, 56, 58, 88, 2, .4); shade(68, 56, 70, 88, 2, .4); shade(57, 94, 71, 94, 3, .35);           // kontur nosa
    x.fillStyle = '#0b080b'; x.beginPath(); x.moveTo(48, 119); x.lineTo(80, 119); x.lineTo(76, 124); x.lineTo(52, 124); x.closePath(); x.fill();   // wąskie, proste usta
    const star = (cx, cy, rr) => { x.beginPath(); for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4, q = k % 2 ? rr * .3 : rr; x.lineTo(cx + Math.cos(a) * q, cy + Math.sin(a) * q); } x.closePath(); x.fill(); };
    x.fillStyle = '#1a141e'; star(98, 50, 3.6); star(30, 108, 2.8);                                      // dwie drobne gwiazdki
    x.fillStyle = '#0b080b';                                                                            // pionowa kreska tylko przez jedno oko, zwężona na końcach (jak na wzorze)
    [E[1]].forEach(ex => { x.beginPath(); x.moveTo(ex - .5, EY - 34); x.quadraticCurveTo(ex + 4, EY, ex + .8, EY + 38); x.lineTo(ex - .8, EY + 38); x.quadraticCurveTo(ex - 4, EY, ex + .5, EY - 34); x.fill(); });
    E.forEach(ex => hole(() => { x.moveTo(ex - 10, EY + .5); x.quadraticCurveTo(ex, EY - 9.5, ex + 10, EY); x.quadraticCurveTo(ex, EY + 8.5, ex - 10, EY + .5); }));   // oczy otwarte, lekko przymrużone
    x.restore();
  }
  if (kind === 'void') {
    x.fillStyle = '#4a0006'; for (let k = 0; k < 9; k++) x.fillRect(10 + r() * 108, 90 + r() * 20, 2, 20 + r() * 50);
    E.forEach(ex => hole(() => { x.moveTo(ex - 14, EY + 4); x.lineTo(ex + 12, EY - 6); x.lineTo(ex + 10, EY); x.closePath(); }));
    hole(() => { x.moveTo(26, 106); for (let k = 0; k <= 12; k++) x.lineTo(26 + k * 6.3, 106 + (k % 2 ? 14 : 4) + Math.sin(k / 12 * Math.PI) * 14); x.lineTo(102, 106); x.quadraticCurveTo(64, 116, 26, 106); });
  }
  return c;
}

const TEX = {}, texOf = k => { if (!TEX[k]) { const t = TEX[k] = new THREE.CanvasTexture(maskTex(k, SEED[k])); t.magFilter = t.minFilter = THREE.NearestFilter; t.generateMipmaps = false; } return TEX[k]; };

/* ---------- wspólne: materiał z drżeniem wierzchołków, geometria, scena ze światłami ---------- */
function snapMat(P, o, phong) {
  const m = phong ? new THREE.MeshPhongMaterial({ side: THREE.DoubleSide, shininess: 26, specular: 0x1c2228, ...o }) : new THREE.MeshLambertMaterial({ side: THREE.DoubleSide, ...o });
  m.onBeforeCompile = sh => { sh.uniforms.uSnap = { value: P.half };
    sh.vertexShader = 'uniform vec2 uSnap;\n' + sh.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n vec4 sp=gl_Position; sp.xy=floor(sp.xy/sp.w*uSnap+.5)/uSnap*sp.w; gl_Position=sp;'); };
  return m;
}
const geo = T => { const g = new THREE.BufferGeometry(), v = T.flat(); g.setAttribute('position', new THREE.Float32BufferAttribute(v.flatMap(q => q.slice(0, 3)), 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(v.flatMap(q => q.slice(3, 5)), 2)); g.computeVertexNormals(); return g; };
const OCZY = [[0, .10, .12], [0, .28, .33], [.05, .55, .62], [.25, .88, .94], [.62, 1, 1], [.88, 1, 1]];   // jasności oczu (skokowe): od zgaszonych do bieli z cyjanem
// miejsca oczu znajdujemy z tekstury (te same współrzędne u każdej maski); przy zamkniętym, mrugającym oku Nugis świeci sama szparka przed twarzą
function oczyZa(mesh) {
  const g = mesh.geometry, uv = g.attributes.uv, p = g.attributes.position, mrug = !!mesh.userData.mrug;
  return [42, 86].map((ex, i) => { const eu = ex / 128, ev = 1 - 68 / 160, P = [0, 0, -9];
    for (let j = 0; j < uv.count; j += 3) { const [a, b, c] = [j, j + 1, j + 2].map(n => [uv.getX(n), uv.getY(n)]), d = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1]); if (!d) continue;   // trójkąt, w którym leży środek oka
      const u = ((b[1] - c[1]) * (eu - c[0]) + (c[0] - b[0]) * (ev - c[1])) / d, v = ((c[1] - a[1]) * (eu - c[0]) + (a[0] - c[0]) * (ev - c[1])) / d, w = 1 - u - v, z = u * p.getZ(j) + v * p.getZ(j + 1) + w * p.getZ(j + 2);
      if (u >= 0 && v >= 0 && w >= 0 && z > P[2]) { P[0] = u * p.getX(j) + v * p.getX(j + 1) + w * p.getX(j + 2); P[1] = u * p.getY(j) + v * p.getY(j + 1) + w * p.getY(j + 2); P[2] = z; } }
    const szp = mrug && !i, q = new THREE.Mesh(szp ? new THREE.PlaneGeometry(.26, .05) : new THREE.CircleGeometry(.165, 8), new THREE.MeshBasicMaterial({ side: THREE.DoubleSide })); q.position.set(P[0], P[1], P[2] + (szp ? .06 : -.09)); mesh.add(q); return q; });
}
const LAMPS = [[0xfff2dc, .9, [1.5, 2, 3]], [0x3ff0ff, .5, [-3, 1, -1]], [0xc4121d, .45, [3, -1, -2]]];
function base(kind) {
  const sc = new THREE.Scene(), grp = new THREE.Group(), G = new THREE.Group(), amb = new THREE.AmbientLight(0x7a7f98, .85); grp.add(G); sc.add(grp, amb);
  const D = LAMPS.map(([c, k, p]) => { const d = new THREE.DirectionalLight(c, k); d.position.set(...p); sc.add(d); return d; }), mats = [];
  let eyes = null; const m = { kind, sc, grp, G, D, amb, mats, zk: 1, dim: 1, size: SIZE[kind],
    light(k) { k *= m.dim; amb.intensity = .85 * k; D.forEach((d, i) => { d.intensity = LAMPS[i][1] * k; d.position.set(...LAMPS[i][2]); }); },
    // scenki: przygaszenie maski (lum) i reflektor z zewnątrz (k, kierunek v); wołać po upd, bo ono ustawia zwykłe światło
    swiatlo(lum) { amb.intensity *= lum; D.forEach(d => { d.intensity *= lum; }); },   // przygaszenie w scenkach
    // cyjanowe światło za otworami oczu (tarcze za twarzą, tylko gdy k > 0); zwraca środki oczu na scenie, do poświaty
    oczy(k) { if (!eyes && k > 0 && m.twarz) eyes = oczyZa(m.twarz); if (!eyes) return []; const c = OCZY[Math.round(cl(k) * (OCZY.length - 1))];
      return eyes.map(q => { q.visible = k > 0; q.material.color.setRGB(...c); return q.getWorldPosition(new THREE.Vector3()); }); },
    tint(r, g, b) { mats.forEach(q => { if (!q.userData.c) q.userData.c = q.color.clone(); q.color.setRGB(q.userData.c.r * r, q.userData.c.g * g, q.userData.c.b * b); }); },   // zwęglanie w portalu
    get visible() { return grp.visible; }, set visible(v) { grp.visible = v; } };
  return m;
}

/* ---------- Anxtan ---------- */
function anxtan(P) {
  const m = base('haunt'), M = { skin: snapMat(P, { color: 0xc4c4c4, map: texOf('haunt'), alphaTest: .5 }), wall: snapMat(P, { color: 0x6f787c }) }; m.mats.push(M.skin, M.wall);
  const parts = anxParts(), hs3 = parts.map(p => { const h = new THREE.Group(); for (const k of ['skin', 'wall']) h.add(new THREE.Mesh(geo(p[k]).translate(-p.c[0], -p.c[1], -p.c[2]), M[k])); m.G.add(h); return h; }), mo = anxMotion(parts, RM);
  m.dur = ANX_EM; m.twarz = hs3[0].children[0];
  // kawałek czoła w locie (scenki): osobna scena z tymi samymi światłami, rysowana po wszystkich maskach, więc przelatuje nad nimi; w = 0 to miejsce w masce
  let L2 = null; const V1 = new THREE.Vector3(), Q1 = new THREE.Quaternion(), S1 = new THREE.Vector3(), E1 = new THREE.Euler();
  m.odlot = o => { const h = hs3[1], on = !!o && o.w > 0; h.visible = !on; if (!on) return null;
    if (!L2) { const sc = new THREE.Scene(), g = h.clone(), am = m.amb.clone(), D = m.D.map(d => d.clone()); sc.add(g, am, ...D); L2 = { sc, g, am, D }; }
    L2.am.intensity = m.amb.intensity; L2.D.forEach((d, i) => { d.intensity = m.D[i].intensity * 1.15; d.position.copy(m.D[i].position); });
    m.grp.updateMatrixWorld(true); h.matrixWorld.decompose(L2.g.position, L2.g.quaternion, S1); L2.g.position.lerp(V1.set(...o.p, 0), o.w); L2.g.quaternion.slerp(Q1.setFromEuler(E1.set(...o.r)), o.w); L2.g.scale.copy(S1).multiplyScalar(o.s); L2.g.visible = true; return L2.sc; };
  m.upd = (dt, t, c, { em = null, say = null, hot = 0, act = null } = {}) => { const o = mo.step(dt, t, c, em, say && say.k < .6 ? .55 : 0);
    m.G.position.set(o.pos[0], o.pos[1], o.pos[2] * m.zk); m.G.rotation.set(...o.rot); o.parts.forEach((q, i) => { hs3[i].position.set(...q.p); hs3[i].rotation.set(...q.r); });
    if (act) { const w = act.w, z = 1 - act.cisza, k = Math.floor(t * 24), j = n => (hs(k, n) - .5) * act.drzy, P = m.G.position, R = m.G.rotation, f = .04 * S(t * 1.3) * z;
      P.set(mix(P.x, 0, w) + j(1), mix(P.y, f, w) + j(2), mix(P.z, 0, w)); R.set(mix(R.x, act.rx, w) + j(3) * .8, mix(R.y, act.ry, w), mix(R.z, act.rz, w) + j(4) * 1.6);
      parts.forEach((q, i) => { const h = hs3[i]; if (q.k === '.') return; const H = HOV[q.k], l = act.cisza; h.position.set(...[0, 1, 2].map(n => mix(h.position.getComponent(n), q.c[n] + H[n] * .9, l))); h.rotation.set(mix(h.rotation.x, H[5] * .9, l), mix(h.rotation.y, H[4] * .9, l), mix(h.rotation.z, H[3] * .9, l));
        const d = act.kaw && act.kaw[q.k]; if (d) { h.position.x += d[0] + j(5 + i) * .8; h.position.y += d[1] + j(8 + i) * .8; h.position.z += d[2]; h.rotation.z += d[3]; h.rotation.y += d[4]; h.rotation.x += d[5]; } }); }
    m.light(mix(.66, 1, Math.max(hot, o.wild))); };
  return m;
}

/* ---------- Nugis ---------- */
function nugis(P) {
  const m = base('sleaze'), { G } = m, N = nugGeo(), sm = snapMat(P, { color: 0xc4c4c4, map: texOf('sleaze'), alphaTest: .5 }, 1); m.mats.push(sm);
  // spód brody w modelu jest otwarty (przy uniesionej głowie widać było wycięcie): od dolnego brzegu twarzy w głąb idzie zaokrąglona podbródkowa powierzchnia
  const low = Math.min(...N.head.flat().map(v => v[1])), edge = []; N.head.flat().forEach(v => { if (v[1] < low + .001 && v[2] > .05 && !edge.some(q => Math.abs(q[0] - v[0]) < .001 && Math.abs(q[2] - v[2]) < .001)) edge.push(v); }); edge.sort((a, b) => a[0] - b[0]);
  const eX = edge[edge.length - 1][0], eZ = edge[0][2], cap = [], pt = (v, k) => [v[0], v[1] - .05 * S(k * PI) * (1 - (v[0] / eX) ** 2), mix(v[2], eZ - .03, k), .5 + v[0] * .3, .15];
  for (let i = 0; i < edge.length - 1; i++) for (let k = 0; k < 6; k++) { const a = pt(edge[i], k / 6), b = pt(edge[i + 1], k / 6), c = pt(edge[i + 1], (k + 1) / 6), d = pt(edge[i], (k + 1) / 6); cap.push([a, d, c], [a, c, b]); }
  const head = new THREE.Mesh(geo(N.head.map(t => t.map(v => [v[0], v[1], v[2], v[3], Math.max(v[4], .15)])).concat(cap)), sm), H = [N.h1, N.h2].map(T => new THREE.Mesh(geo(T), sm)), BB = [N.b1, N.b2];
  const B = BB.map(b => { const g = new THREE.IcosahedronGeometry(b.s, 2), a = g.attributes.position; for (let i = 0; i < a.count; i++) g.attributes.normal.setXYZ(i, a.getX(i) / b.s, a.getY(i) / b.s, a.getZ(i) / b.s);
    const q = snapMat(P, { color: b.c, emissive: 0x18222a, shininess: 60, specular: 0xffffff }, 1); m.mats.push(q); return new THREE.Mesh(g, q); });
  G.add(head, ...H, ...B); m.twarz = head; head.userData.mrug = true;
  // gładkie cieniowanie: wspólna normalna dla wierzchołków w tym samym miejscu
  const same = g => { const a = g.attributes.position, o = {}; for (let i = 0; i < a.count; i++) { const k = [a.getX(i), a.getY(i), a.getZ(i)].map(v => Math.round(v * 1000)).join(); (o[k] = o[k] || []).push(i); } return Object.values(o); };
  const smooth = (g, gr) => { g.computeVertexNormals(); const n = g.attributes.normal; gr.forEach(l => { let x = 0, y = 0, z = 0; l.forEach(i => { x += n.getX(i); y += n.getY(i); z += n.getZ(i); }); const q = Math.hypot(x, y, z) || 1; l.forEach(i => n.setXYZ(i, x / q, y / q, z / q)); }); };
  smooth(head.geometry, same(head.geometry));
  // rogi wyginają się od nasady ku końcowi (położenie wzdłuż rogu jest zapisane w v tekstury), perła jedzie z czubkiem
  const HD = H.map(h => ({ g: h.geometry, o: h.geometry.attributes.position.array.slice(), gr: same(h.geometry) })), along = v => (.97 - v) / .22;
  const bend = (v, u, sg, a, f) => { const k = Math.pow(cl(u), 1.25), px = sg * .30, py = .62, pz = .12; let x = v[0] - px, y = v[1] - py, z = v[2] - pz, c = C(a * k), q = S(a * k); [x, y] = [x * c - y * q, x * q + y * c]; c = C(f * k); q = S(f * k); [y, z] = [y * c - z * q, y * q + z * c]; return [x + px, y + py, z + pz]; };
  const TU = BB.map((b, j) => { const h = HD[j], U = h.g.attributes.uv; let d = 9, u = 1; for (let i = 0; i < U.count; i++) { const e = Math.hypot(h.o[i * 3] - b.p[0], h.o[i * 3 + 1] - b.p[1], h.o[i * 3 + 2] - b.p[2]); if (e < d) { d = e; u = along(U.getY(i)); } } return u; });
  const horns = q => HD.forEach((h, j) => { const sg = j ? -1 : 1, A = h.g.attributes.position, U = h.g.attributes.uv; for (let i = 0; i < A.count; i++) A.setXYZ(i, ...bend([h.o[i * 3], h.o[i * 3 + 1], h.o[i * 3 + 2]], along(U.getY(i)), sg, q[j * 2], q[j * 2 + 1])); A.needsUpdate = true; smooth(h.g, h.gr);
    const p = bend(BB[j].p, TU[j], sg, q[j * 2], q[j * 2 + 1]), an = cl(q[4 + j], -.5, .5); B[j].position.set(p[0] + S(an) * .06, p[1] + (1 - C(an)) * .06, p[2]); });
  let y = 0, p = 0, ro = 0, side = 1, tq = 0, hop = 9, h1 = null, h2 = null, still = false; const q = Array(6).fill(0), w = Array(6).fill(0);
  m.dur = 3.6;
  m.upd = (dt, t, c, { em = null, say = null, hot = 0, act = null } = {}) => {
    m.light(mix(.56, .80, Math.max(hot, em != null ? 1 : 0)));
    if (RM) { if (!still) { still = true; G.position.set(0, -.12, 0); horns(q); } return; }
    let sq = 0, dy = 0; y = mix(y, c.yaw, ap(9, dt)); p = mix(p, c.pitch, ap(9, dt));
    tq -= dt; if (tq <= 0 || (c.idle > .35 && c.idle - dt <= .35)) { side = -side; tq = rnd(1.8, 3.4); }           // przekrzywia głowę raz w jedną, raz w drugą stronę
    hop += dt; if (c.sp > 1100 && hop > .75) hop = 0; if (hop < .42) dy = .40 * S(hop / .42 * PI); else if (hop < .62) sq = .14 * S((hop - .42) / .2 * PI);   // szybki ruch myszką: podskok
    ro = mix(ro, side * .34, ap(11, dt)); let Y = dy + .02 * S(t * 1.6), rx = p, ry = y, rz = ro;
    if (em != null) { const W = ez(0, .3, em) * (1 - ez(3, 3.55, em)), a = em * PI * 1.55, b = W * Math.abs(S(a)), g = Math.pow(1 - Math.abs(S(a)), 5) * W; Y += .40 * b - .12 * W; rx = rx * (1 - .6 * W) - .10 * b; ry = ry * (1 - .6 * W) + .22 * W * S(a * .5); rz += .13 * W * S(a); sq += .17 * g - .07 * b * W; }   // emotka: sprężyna
    if (say) sq += .06 * S(cl(say.k) * PI);
    let X = 0, zw = 0; if (act) { const w = act.w; Y = mix(Y, .02 * S(t * 1.6) * (1 - act.cisza), w); rx = mix(rx, act.rx, w); ry = mix(ry, act.ry, w); rz = mix(rz, act.rz, w); sq += act.sq; X = act.x; zw = act.zwis; }   // scenka; ruch w bok też rozpędza rogi
    const h = [X, Y + (act ? act.y : 0), rx, ry, rz];
    if (h1 && h2 && dt > .001) { const ac = h.map((n, i) => cl((n - 2 * h1[i] + h2[i]) / dt / dt, -60, 60) * .8), wy = cl((h[3] - h1[3]) / dt, -6, 6), cf = wy * wy * .95;                    // rogi na sprężynach, rozpędza je ruch głowy
      for (let z = 0; z < 6; z++) { const d = dt / 6; [1, -1].forEach((sg, j) => { const dz = sg * ac[1] * -.75 - ac[4] * 1.05 + ac[0] * .8 + sg * cf * 1.4 - sg * zw * 62, dx = -ac[2] * .8;
        [[j * 2, dz, 70, 6], [j * 2 + 1, dx, 70, 6], [4 + j, dz * 1.6, 110, 5]].forEach(([n, F, K, R]) => { w[n] += (F - K * q[n] - R * w[n]) * d; q[n] = cl(q[n] + w[n] * d, -1.1, 1.1); }); }); } }
    h2 = h1; h1 = h;
    G.position.set(0, Y - .12, 0); G.rotation.set(rx, ry, rz); G.scale.set(1 + sq * .6, 1 - sq, 1 + sq * .6); horns(q);
  };
  return m;
}

/* ---------- Stoir ---------- */
function stoir(P) {
  const m = base('sacral'), { G } = m, O = stoGeo(), M = { skin: snapMat(P, { color: 0xc4c4c4, map: texOf('sacral'), alphaTest: .5 }), wall: snapMat(P, { color: 0xa39da4, side: THREE.FrontSide }) }; m.mats.push(M.skin, M.wall);
  // ściany patrzą na zewnątrz i są jednostronne, żeby wnętrza bryły nie było widać przez oczy
  const out = T => T.map(t => { const [a, b, c] = t, u = [0, 1, 2].map(i => b[i] - a[i]), v = [0, 1, 2].map(i => c[i] - a[i]), n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], l = Math.hypot(...n) || 1, e = [0, 1].map(i => (a[i] + b[i] + c[i]) / 3), d = Math.abs(n[2] / l) > .6 ? n[2] : n[0] * e[0] + n[1] * (e[1] + .1); return d < 0 ? [a, c, b] : t; });
  const mk = p => { const g = new THREE.Group(); g.add(new THREE.Mesh(geo(p.skin), M.skin), new THREE.Mesh(geo(out(p.wall)), M.wall)); return g; }, top = mk(O.top), jaw = mk(O.jaw); m.twarz = top.children[0]; G.add(top, jaw, new THREE.Mesh(geo(out(O.plate)), M.wall));
  // mówienie: otwierają się same usta, szew z policzkami zostaje na miejscu
  const vk = (x, y, z) => [x, y, z].map(v => Math.round(v * 500)).join(), tops = new Set(); [...O.top.skin, ...O.top.wall].flat().forEach(v => tops.add(vk(v[0], v[1], v[2])));
  // kształt twarzy: usta (mówienie), gniew g (brwi ściągnięte w V nad nosem, zmrużone oczy, kąciki ust w dół), pogarda h (jedna brew i jeden kącik ust w górę)
  const JG = [...top.children, ...jaw.children].map((q, n) => { const o = q.geometry.attributes.position.array.slice(), wt = []; for (let i = 0; i < o.length; i += 3) wt.push(n < 2 || (tops.has(vk(o[i], o[i + 1], o[i + 2])) && Math.abs(o[i]) >= .26) ? 0 : 1); return { g: q.geometry, o, wt }; });
  let jk = '0,0,0'; const ksztalt = (k, g, h) => { const id = [k, g, h].join(); if (id === jk) return; jk = id; JG.forEach(({ g: ge, o, wt }) => { const A = ge.attributes.position; wt.forEach((v, i) => { const x = o[i * 3], y = o[i * 3 + 1], z = o[i * 3 + 2], a = Math.abs(x), u = cl(a / .72); let dy = 0, dz = 0;
      if (y > .33 && y < .54 && z > .08) { dy = g * mix(-.13, .06, u) + (x > .05 ? h * .10 * S(cl(a / .6) * PI * .75) : -h * .05); dz = g * .05 * (1 - u); }
      else if (a > .4 && y > .05 && y < .12) dy = .035 * g; else if (a > .2 && a < .3 && y < -.5 && y > -.62) dy = -.055 * g * (1 - h) + (x > 0 ? .085 : -.02) * h;
      A.setXYZ(i, x, y + dy - .10 * k * v, z + dz - .03 * k * v); }); A.needsUpdate = true; ge.computeVertexNormals(); }); };
  let y = 0, p = 0, rr = 0, since = 9, wait = -1; const step = (t, f) => Math.floor(t * f + 1e-6) / f;
  // emotka „spod brwi”, bez zmian światła: głowa opada i patrzy groźnie spod czoła. Ustawienia: [czas, rx, ry, rz, y, skala, gniew, pogarda], między nimi jedno szarpnięcie.
  // Warianty do wyboru autora (m.wer): 0 samo spojrzenie, 1 krok bliżej, 2 ściągnięte brwi, 3 z góry, 4 brwi i krok bliżej
  const Z = [0, 0, 0, 0, 0, 1, 0, 0], ST = [Z, [.15, .22, 0, .05, -.03, 1, 0, 0], [.4, .5, 0, .14, -.10, 1, 0, 0]];
  const MAN = [[...ST, [2.9, ...Z.slice(1)]], [...ST, [1.3, .5, 0, .10, -.06, 1.13, 0, 0], [2.0, .48, 0, .06, 0, 1.28, 0, 0], [3.5, ...Z.slice(1)]],
    [...ST, [1.1, .46, 0, .12, -.09, 1, .5, 0], [1.6, .42, 0, .08, -.07, 1.03, 1, 0], [3.4, ...Z.slice(1)]], [...ST, [1.4, -.24, 0, -.10, .10, 1.06, .25, 1], [3.4, ...Z.slice(1)]],
    [...ST, [1.1, .47, 0, .12, -.08, 1, .5, 0], [1.6, .44, 0, .09, -.05, 1.13, 1, 0], [2.2, .42, 0, .05, 0, 1.28, 1, 0], [3.7, ...Z.slice(1)]]];
  m.wer = 0; m.dur = 4.1;
  m.upd = (dt, t, c, { em = null, say = null, hot = 0, act = null } = {}) => {
    since += dt; const d = Math.hypot(c.yaw - y, c.pitch * .7 - p); if (wait < 0 && d > .17 && since > .42) wait = .14;                                      // chwilę nie reaguje, po czym jednym szarpnięciem ustawia się na kursor
    if (wait >= 0) { wait -= dt; if (wait < 0) { y = c.yaw; p = c.pitch * .7; rr = rnd(-.07, .07); since = 0; } }
    const q = RM ? 0 : Math.exp(-since * 11) * S(since * 70) * .055;
    let rx = p + (RM ? 0 : .012 * S(step(t, 6) * .9)), ry = y + q, rz = rr + q * .6, Y = .14, lum = mix(.66, 1, hot);
    let sk = 1, gn = 0, po = 0; if (em != null) { const L = MAN[m.wer] || MAN[0]; let a = L[0], b = a; for (const q of L) { if (em < q[0]) break; a = b; b = q; }
      const k = cl((em - b[0]) / .08), s = em - b[0] - .08, o = b[0] > 0 && s > 0 ? Math.exp(-s * 11) * S(s * 70) * .055 : 0, W = 1 - ez(m.dur - .3, m.dur, em), n = i => mix(a[i], b[i], k), kr = v => Math.round(v * 4) / 4, tk = Math.floor(em * 12);
      sk = n(5); gn = kr(n(6)); po = kr(n(7)); const dr = gn > .9 ? .022 : 0; rx = mix(rx, n(1) + o * .5, W); ry = mix(ry, n(2) + o + (hs(tk, 3) - .5) * dr, W); rz = mix(rz, n(3) + o + (hs(tk, 5) - .5) * dr, W); Y += n(4) * W; lum = mix(lum, 1, .6 * W * ez(0, .1, em)); }   // przy pełnym gniewie lekko drży
    if (act) { const w = act.w, f = .012 * S(step(t, 6) * .9) * (1 - act.cisza); rx = mix(rx, act.rx + f, w); ry = mix(ry, act.ry, w); rz = mix(rz, act.rz, w); }
    G.position.set(0, Y, 0); G.rotation.set(rx, ry, rz); m.light(lum);
    G.scale.setScalar(sk); ksztalt(say ? (say.k < .55 ? 1 : .12) : 0, gn, po);
  };
  return m;
}
const MAKE = { haunt: anxtan, sleaze: nugis, sacral: stoir };
export const REST = { yaw: 0, pitch: 0, sp: 0, idle: 99, near: 0, reach: 0, dir: 0 };                    // brak kursora: patrzy przed siebie
export function makeMask(P, kind) { const m = MAKE[kind](P); m.light(.8); m.upd(0, 0, REST); return m; }
// maski jedna po drugiej na to samo płótno (każda ma swoją scenę); płótno czyścimy tu
// (scenki) gora: numer maski rysowanej jako ostatnia, tlo(ctx): rysunek 2D pod maskami, nad: scena na wierzchu (kawałek w locie)
export function drawMasks(P, ms, { gora = null, tlo = null, nad = null } = {}) { P.r.autoClear = false; P.r.blend = 'source-over'; P.r.clear(); if (tlo) tlo(P.r.domElement.getContext('2d'));
  const l = gora == null ? ms : [...ms.filter((_, i) => i !== gora), ms[gora]]; l.forEach(m => { if (m.visible) P.r.render(m.sc, P.cam); }); if (nad) P.r.render(nad, P.cam); }

/* ---------- kursor: wspólny dla wszystkich masek na stronie ---------- */
const mo = { x: 0, y: 0, total: 0, t: -1e9, touch: false, on: false };
function listen() {
  if (mo.on) return; mo.on = true; mo.x = innerWidth / 2; mo.y = innerHeight / 2;
  const mv = (x, y, touch) => { if (mo.t > 0 && !(touch && performance.now() - mo.t > 400)) mo.total += Math.hypot(x - mo.x, y - mo.y); mo.x = x; mo.y = y; mo.touch = touch; mo.t = performance.now(); };
  const pe = e => mv(e.clientX, e.clientY, e.pointerType === 'touch'); addEventListener('pointermove', pe, { passive: true }); addEventListener('pointerdown', pe, { passive: true });
  addEventListener('touchmove', e => { const q = e.touches[0]; if (q) mv(q.clientX, q.clientY, true); }, { passive: true });   // przy przewijaniu palcem przeglądarka przerywa zdarzenia pointer
}
export function follower() {
  listen(); let last = mo.total, sp = 0;
  const f = { idle: 99, tick(dt) { sp = mix(sp, dt > 0 ? (mo.total - last) / dt : 0, ap(14, dt)); last = mo.total; f.idle = Math.min(99, (performance.now() - mo.t) / 1000); },
    // (cx, cy): środek maski w oknie, w: szerokość jej pola w px
    at(cx, cy, w) { if (RM || mo.t < 0) return REST; const k = mo.touch ? 1 - ez(1.2, 2.6, f.idle) : 1, dx = mo.x - cx, dy = mo.y - cy, ds = Math.hypot(dx, dy), F = w * 1.25;   // dotyk: po puszczeniu palca wzrok wraca do przodu
      return { yaw: cl(Math.atan(dx / F), -.58, .58) * k, pitch: cl(Math.atan(dy / F), -.40, .40) * k, sp, idle: f.idle, near: (1 - cl((ds - w * .12) / (w * .75))) * k, dir: Math.atan2(dx, dy === 0 ? 1e-3 : -dy) }; } };
  return f;
}
/* ---------- emotki: co ok. 15 s jedna persona naraz (nie ta, na którą ktoś najechał), a gdy kursor stoi 4 s, od razu ---------- */
const EVERY = 15;
// scenka (tylko ekran wyboru): co trzeci raz zamiast emotki; funkcja zwraca, czy się zaczęła (jeśli teraz nie można, gra zwykła emotka, a scenka czeka na następny raz)
export function emotes(ms, scenka = null) {
  const em = ms.map(() => null); let left = EVERY * rnd(.5, .9), last = -1, was = 0, ile = 0;
  return { em, cisza() { em.fill(null); left = EVERY * rnd(.8, 1.2); }, start(i) { em.fill(null); em[i] = 0; last = i; left = EVERY * rnd(.8, 1.2); },
    tick(dt, idle, busy) { if (RM) return; em.forEach((e, i) => { if (e != null) { em[i] = e + dt; if (em[i] >= ms[i].dur) em[i] = null; } });
      left -= dt; if (idle > 4 && was <= 4) left = Math.min(left, .4); was = idle;
      if (left < 0 && em.every(e => e == null)) { if (scenka && ++ile >= 3 && scenka()) { ile = 0; left = EVERY * rnd(.8, 1.2); return; } const l = ms.map((_, i) => i).filter(i => i !== last && !busy(i)); if (l.length) this.start(l[Math.floor(Math.random() * l.length)]); } } };
}
