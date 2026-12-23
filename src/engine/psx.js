// pole wyborów działu Krzyk: modele 3D w potoku PS1 (niska rozdzielczość, drganie wierzchołków, najbliższy piksel)
// walkman → muzyka, trzy maski → persony, kaseta miniDV (zapada się pod ziemię, potem kamera HC90E) → obraz, telefon → kontakt
import { zapas } from '../../public/krzyk/anxtan/zapas.js';
import { graj, najedz } from './krzykglos';
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { RM, loop, clamp, makeGlyph, drawGlyph } from './core';
import { drawLCD, bay, hash, T_NOISE } from './nokia';
import { initShatter } from './rozpad';
import { sharedRenderer } from './glbudget';
import { KINDS, REST, makeMask, drawMasks, follower, emotes } from './maski';
import { scenki, rysBlask } from './scenki';

const ease = k => k * k * (3 - 2 * k), easeOut = k => 1 - Math.pow(1 - k, 3);
const TAU = Math.PI * 2;

/* ---------- wspólny potok PS1 (jak na planszy) ---------- */
export function ps1(canvas, lowW, lowH, { clear = 0x000000, alpha = 0, fog = null } = {}) {
  const r = sharedRenderer(canvas);   // wspólny kontekst WebGL dla całej strony (zob. glbudget)
  r.setSize(lowW, lowH, false); r.setClearColor(clear, alpha);
  const scene = new THREE.Scene(); if (fog) scene.fog = new THREE.Fog(clear, fog[0], fog[1]);
  const cam = new THREE.PerspectiveCamera(35, lowW / lowH, .05, 60);
  const snap = new THREE.Vector2(lowW / 2.5, lowH / 2.5), half = new THREE.Vector2(lowW / 2, lowH / 2);   // half: drżenie wierzchołków co piksel (maski)
  const mat = o => { const m = new THREE.MeshLambertMaterial(o); m.onBeforeCompile = sh => { sh.uniforms.uSnap = { value: snap };
    sh.vertexShader = 'uniform vec2 uSnap;\n' + sh.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n vec4 sp=gl_Position; sp.xy=floor(sp.xy/sp.w*uSnap)/uSnap*sp.w; gl_Position=sp;'); }; return m; };
  // zapas: kopia pikseli na wypadek uśpienia karty (zob. zapas.js), inaczej modele wracają czarne
  const tex = c => { const t = zapas(new THREE.CanvasTexture(c)); t.magFilter = THREE.NearestFilter; t.minFilter = THREE.NearestFilter; t.generateMipmaps = false; return t; };
  const resize = (w, h) => { r.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); snap.set(w / 2.5, h / 2.5); half.set(w / 2, h / 2); };
  return { r, scene, cam, mat, tex, half, resize, render: () => r.render(scene, cam) };
}

const GL = new GLTFLoader();
export function loadPSX(P, url) {
  return new Promise((res, rej) => GL.load(url, g => {
    g.scene.traverse(m => { if (!m.isMesh) return;
      const mats = (Array.isArray(m.material) ? m.material : [m.material]).map(o => { const map = o.map || null;
        if (map) { map.magFilter = THREE.NearestFilter; map.minFilter = THREE.NearestFilter; map.generateMipmaps = false; map.encoding = THREE.LinearEncoding; map.needsUpdate = true; }
        const mt = P.mat({ map, color: o.color ? o.color.clone().convertLinearToSRGB() : 0xffffff, side: THREE.DoubleSide }); mt.name = o.name || '';
        if (/white plastic/i.test(o.name || '')) { mt.polygonOffset = true; mt.polygonOffsetFactor = -2; mt.polygonOffsetUnits = -8; } return mt; });
      m.material = mats.length > 1 ? mats : mats[0]; });
    res(g.scene); }, undefined, rej));
}
// skaluje obiekt do największego wymiaru `size` i ustawia jego środek w (0,0,0)
export function fit(obj, size) {
  const g = new THREE.Group(); const b = new THREE.Box3().setFromObject(obj), d = b.getSize(new THREE.Vector3());
  const s = size / Math.max(d.x, d.y, d.z); obj.scale.setScalar(s); obj.position.sub(b.getCenter(new THREE.Vector3()).multiplyScalar(s)); g.add(obj); return g;
}
// Przejście startuje dokładnie od obrazu z kafelka: ta sama perspektywa (macierz rzutu kafelka przeliczona na okno, z jego obrotem), ta sama wielkość piksela
// i to samo rozmycie brzegów; potem rzut, piksel i maska przechodzą płynnie w ustawienia nakładki. Bez tego model w chwili kliknięcia zmieniał kształt, pikselozę i jasność.
// K: scena kafelka, pick: jego płótno, cv: płótno nakładki, dv: docelowy piksel, ring: koniec pełnego krycia maski CSS kafelka (%)
function zKafelka(P, K, pick, cv, dv, ring = 70) {
  const W = innerWidth, H = innerHeight, r = pick.getBoundingClientRect(), t = new DOMMatrix(getComputedStyle(pick.closest('[data-room]')).transform), a = Math.atan2(t.b, t.a), ca = Math.cos(a), sa = Math.sin(a);
  const w = pick.offsetWidth, h = pick.offsetHeight, cx = r.left + r.width / 2, cy = r.top + r.height / 2, d = K.cam.position.length(), HW = 3 * Math.tan(17.5 * Math.PI / 180);
  const s0 = h / H * 3 / d, p0 = new THREE.Vector3((cx - W / 2) / (H / 2) * HW, -(cy - H / 2) / (H / 2) * HW, 0);        // świat kafelka → świat nakładki (kamera w z = 3)
  K.cam.updateMatrixWorld(); const C = new THREE.Matrix4().set(w * ca / W, h * sa / W, 0, 2 * cx / W - 1, -w * sa / H, h * ca / H, 0, 1 - 2 * cy / H, 0, 0, 1, 0, 0, 0, 0, 1)
    .multiply(K.cam.projectionMatrix).multiply(K.cam.matrixWorld.clone().invert()).multiply(new THREE.Matrix4().makeTranslation(p0.x, p0.y, p0.z).scale(new THREE.Vector3(s0, s0, s0)).invert()).multiplyScalar(3 / d);
  const p1 = h / pick.height, M = new THREE.Matrix4(); let px = 0;
  return { s0, p0,
    // k: 0 = kamera kafelka, 1 = kamera nakładki; e: czas od startu (ms). Wołać tuż przed rysowaniem
    set(k, e) {
      const q = e < 130 ? Math.min(p1, dv) : e < 300 ? Math.min((p1 + dv) / 2, dv) : dv; if (q !== px) { px = q; P.resize(Math.ceil(W / px), Math.ceil(H / px)); }
      P.cam.updateProjectionMatrix(); if (k < 1) { P.cam.updateMatrixWorld(); M.multiplyMatrices(C, P.cam.matrixWorld); const o = P.cam.projectionMatrix.elements; M.elements.forEach((v, i) => { o[i] = v + (o[i] - v) * k; }); }
      const u = e / 350, g = 1 + 12 * u * u, m = u < 1 ? `radial-gradient(${w / 2 * g}px ${h / 2 * g}px at ${cx}px ${cy}px,#000 ${ring}%,transparent 100%)` : ''; cv.style.webkitMaskImage = cv.style.maskImage = m;
    } };
}
export function lights(P, rim = 0x3ff0ff, rim2 = 0xc4121d) {
  P.scene.add(new THREE.AmbientLight(0x7a7f98, .85));
  const k = new THREE.DirectionalLight(0xfff2dc, .9); k.position.set(1.5, 2, 3); P.scene.add(k);
  const a = new THREE.DirectionalLight(rim, .5); a.position.set(-3, 1, -1); P.scene.add(a);
  const b = new THREE.DirectionalLight(rim2, .45); b.position.set(3, -1, -2); P.scene.add(b);
}
// chropowata, ciemna podłoga (grudki, rysy) jako tekstura
function grime(w, h, base, v, seed = 1) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d', { willReadFrequently: true }), id = x.createImageData(w, h); let s = seed;
  const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < w * h; i++) { const n = (r() - .5) * v + (r() < .03 ? 40 : 0); id.data[i * 4] = base[0] + n; id.data[i * 4 + 1] = base[1] + n; id.data[i * 4 + 2] = base[2] + n; id.data[i * 4 + 3] = 255; }
  x.putImageData(id, 0, 0); return c;
}

/* ---------- pole wyborów ---------- */
// kafelek kontaktu ma dwa układy: komputer = niski, szeroki pasek z leżącym telefonem (obrót o 90°, odchylony do tyłu jak położony na stole),
// przejścia grają próbki zmiksowane pod swoje czasy: na wolnym urządzeniu gubią klatki, zamiast zwalniać i rozjeżdżać się z dźwiękiem
const ZEGAR = 500;
// telefon (≤700 px) = kafelek jak pozostałe, kwadratowy, z telefonem stojącym pionowo; przejście kontaktu startuje z tego, co stoi w kafelku
const phonePort = () => matchMedia('(max-width:700px)').matches;
const phoneLay = () => phonePort() ? { cw: 176, ch: 176, camZ: 2.05, tilt: 0, rz: 0 } : { cw: 210, ch: 90, camZ: 1.05, tilt: -.42, rz: Math.PI / 2 };
export function initRooms(root, { assets, go }) {
  const stop = [];
  const items = [...root.querySelectorAll('[data-room]')], room = { busy: false };
  // pozostałe kafelki pękają falą od wybranego na trójkąty PS1, które zanikają przez kanał alfa, i wracają po powrocie do pola wyborów (rozpad.js); przy ograniczeniu animacji tylko przygaszenie w CSS
  const shat = initShatter(root, items); stop.push(() => shat.stop());
  const setRoomBusy = v => { room.busy = v; root.classList.toggle('rooms-busy', v); items.forEach(b => { if (v) b.setAttribute('aria-disabled', 'true'); else { b.removeAttribute('aria-disabled'); } }); shat.busy(v); if (!v) items.forEach(b => b.classList.remove('chosen')); };
  if (typeof window !== 'undefined' && window.__krzykTest) window.__krzykTest.rooms = (v, kind) => {    // hak testowy: blokada pola bez animacji przejścia
    if (v && kind) items.forEach(b => b.classList.toggle('chosen', b.dataset.room === kind)); setRoomBusy(v); return shat.phase; };
  items.forEach(btn => {
    const kind = btn.dataset.room, cv = btn.querySelector('canvas');
    const L0 = kind === 'phone' ? phoneLay() : null, P = ps1(cv, L0 ? L0.cw : 176, L0 ? L0.ch : 176);     // telefon: niski pasek (komputer) albo kwadratowy kafelek (telefon)
    lights(P);
    // zajętość jest wspólna dla wszystkich kart: dopóki trwa animacja jednej, pozostałe są zablokowane i przygaszone (inaczej animacje nakładają się na siebie)
    const st = { hot: false, h: 0, t0: 0, now: 0, get busy() { return room.busy; }, set busy(v) { setRoomBusy(v); } };
    btn.addEventListener('pointerenter', e => { st.hot = true; if (!room.busy && e.pointerType !== 'touch') najedz(kind); }); btn.addEventListener('pointerleave', () => { st.hot = false; });
    btn.addEventListener('focus', () => { st.hot = true; if (!room.busy && btn.matches(':focus-visible')) najedz(kind); }); btn.addEventListener('blur', () => { st.hot = false; });
    let tick = () => {}, draw = P.render, click = () => go(kind);
    btn.addEventListener('click', () => { if (room.busy) return; btn.classList.add('chosen'); click(); if (!room.busy) btn.classList.remove('chosen'); });

    if (kind === 'walkman') {
      loadPSX(P, assets.walkman).then(m => { const o = fit(m, 1.1); o.rotation.set(-.15, .5, .1); P.scene.add(o);
        P.cam.position.set(0, .15, 2.3); P.cam.lookAt(0, 0, 0);
        const phones = []; o.traverse(c => { if (c.isMesh && /^headphone|^headJack/i.test(c.material.name || '')) phones.push(c); });
        // klik: słuchawki zeskakują z walkmana i zakładają się na ekran (nakładka na cały ekran), potem sekcja muzyki
        // słuchawki znikają z kafelka dopiero w tej samej klatce, w której narysowała je nakładka (model wczytuje się chwilę)
        click = () => { if (RM) return go(kind); st.busy = true;
          headphonesOn(assets, P, cv, o, () => go(kind, true), () => { phones.forEach(c => { c.visible = true; }); st.busy = false; }, () => { phones.forEach(c => { c.visible = false; }); draw(); }); };
        tick = (t) => { o.rotation.y = .5 + Math.sin(t / 1600) * (.3 + .25 * st.h);
          o.position.y = Math.sin(t / 900) * .03 + .06 * st.h; o.rotation.z = .1 + Math.sin(t / 2100) * .05; };
      }).catch(() => {});
    }
    if (kind === 'heads') {
      // trzy maski obok siebie, te same modele i ruch co na ekranie wyboru: patrzą na kursor, co jakiś czas jedna robi swoją emotkę
      const XS = [-.62, -.01, .64], ms = KINDS.map((k, i) => { const m = makeMask(P, k); m.grp.scale.setScalar(.265 * m.size); m.grp.position.x = XS[i]; m.zk = .5; return m; }), F = follower(), E = emotes(ms), hk = [0, 0, 0];
      P.cam.position.set(0, .05, 2.9); P.cam.lookAt(0, 0, 0);
      tick = (t, d) => { const dt = Math.min(.1, d / 1000), r = cv.getBoundingClientRect(); F.tick(dt); E.tick(dt, F.idle, () => st.hot || room.busy);
        ms.forEach((m, i) => { hk[i] += ((st.hot ? 1 : .35) - hk[i]) * .2; m.upd(dt, t / 1000, F.at(r.left + r.width * (.5 + XS[i] * .55), r.top + r.height / 2, r.width / 3), { em: E.em[i], hot: hk[i] }); }); };
      draw = () => drawMasks(P, ms);
      // klik: maski wylatują z karty, krążą w kręgu i otwierają heksagonalny portal, za którym jest sekcja person
      click = () => { if (RM) return go(kind); st.busy = true;
        personaPortal(P, cv, ms, () => go(kind, true), () => { ms.forEach(m => { m.visible = true; }); st.busy = false; }, () => { ms.forEach(m => { m.visible = false; }); draw(); }); };
    }
    if (kind === 'minidv') {
      const fc = grime(96, 96, [14, 12, 11], 18, 5), fx = fc.getContext('2d'), fd = fx.getImageData(0, 0, 96, 96);
      for (let yy = 0; yy < 96; yy++) for (let xx = 0; xx < 96; xx++) { const d = Math.hypot((xx - 48) / 48, (yy - 48) / 40); fd.data[(yy * 96 + xx) * 4 + 3] = 255 * Math.max(0, Math.min(1, (1.05 - d) * 2.2)); }
      fx.putImageData(fd, 0, 0);
      const ground = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 2.2, 6, 4), P.mat({ map: P.tex(fc), transparent: true, alphaTest: .02 })); ground.rotation.x = -Math.PI / 2; P.scene.add(ground);
      const hole = new THREE.Mesh(new THREE.CircleGeometry(.42, 10), P.mat({ color: 0x000000 })); hole.rotation.x = -Math.PI / 2; hole.position.y = .003; hole.scale.setScalar(.001); P.scene.add(hole);
      const crumbs = []; const cg = new THREE.BoxGeometry(.03, .03, .03);
      for (let i = 0; i < 40; i++) { const m = new THREE.Mesh(cg, P.mat({ color: i % 3 ? 0x2a2420 : 0x5a5048 })); m.visible = false; P.scene.add(m); crumbs.push({ m, v: new THREE.Vector3(), t: 0 }); }
      // wszystko poniżej poziomu podłoża jest odcinane: kaseta naprawdę znika w otworze, zamiast przenikać przez teksturę
      P.r.localClippingEnabled = true; const under = [new THREE.Plane(new THREE.Vector3(0, 1, 0), 0)];
      crumbs.forEach(c => { c.m.material.clippingPlanes = under; });
      loadPSX(P, assets.minidv).then(m => { const o = fit(m, 1.05), tp = new THREE.Group(); tp.add(o); P.scene.add(tp);
        o.traverse(n => { if (n.isMesh) (Array.isArray(n.material) ? n.material : [n.material]).forEach(mt => { mt.clippingPlanes = under; }); });
        const lift = -new THREE.Box3().setFromObject(o).min.y; o.position.y += lift;
        P.cam.position.set(0, .62, 2.25); P.cam.lookAt(0, .32, 0);
        let sink = false;
        // koniec zapadania liczy zegar, a nie pętla kafelka: ta stoi, gdy gość odjedzie przewijaniem, i pole wyborów zostawało wtedy zablokowane
        const kamera = () => { if (!cv.isConnected) return; sink = false; hc90e(assets, () => go(kind), () => { st.busy = false; tp.position.set(0, 0, 0); tp.rotation.set(0, 0, 0); }); };
        const p0 = [0, 0]; click = () => { st.busy = true; sink = true; if (!RM) graj('kaseta'); st.t0 = performance.now(); p0[0] = tp.position.y; p0[1] = tp.rotation.z; setTimeout(kamera, RM ? 1 : 1500); };   // p0: skąd rusza (kaseta unosi się i kołysze), żeby nie przeskoczyła
        tick = (t) => {
          if (!sink) { tp.rotation.set(0, Math.sin(t / 1700) * (.35 + .25 * st.h), Math.sin(t / 2300) * .04); tp.position.set(0, Math.sin(t / 900) * .02 + .05 * st.h, 0); hole.scale.setScalar(.001); return; }
          const e = performance.now() - st.t0, k = clamp(e / (RM ? 1 : 1500), 0, 1), dn = k < .18 ? k / .18 * .05 : .05 + Math.pow((k - .18) / .82, 1.7) * 1.1;
          const sh = (1 - k) * .03 * Math.sin(e / 23) + (Math.random() - .5) * .015 * (1 - k * .6);
          const z0 = Math.max(0, 1 - e / 270); tp.position.set(sh * Math.min(1, e / 150), p0[0] * z0 - dn, 0); tp.rotation.z = p0[1] * z0 + Math.sin(e / 70) * .12 * (1 - k * .5) + k * .2;
          hole.scale.setScalar(Math.min(1, k * 2.2) * .9 + .05);
          if (!RM && k < .85) for (let n = 0; n < 2; n++) { const c = crumbs.find(c => !c.m.visible); if (!c) break;
            c.m.visible = true; c.m.position.set((Math.random() - .5) * .7, .02, (Math.random() - .5) * .2); c.v.set((Math.random() - .5) * .02, .015 + Math.random() * .025, (Math.random() - .2) * .012); c.t = 0; }
        };
        const base = tick; tick = t => { base(t); crumbs.forEach(c => { if (!c.m.visible) return; c.t++; c.m.position.add(c.v); c.v.y -= .0025; c.m.rotation.x += .3; if (c.m.position.y < -.05 || c.t > 40) c.m.visible = false; }); };
      }).catch(() => {});
    }
    if (kind === 'phone') {
      loadPSX(P, assets.phone).then(m => {
        // w pliku ekran patrzy w +Y, a telefon leży wzdłuż X górą (słuchawka, antena) ku −X: najpierw ekran do kamery, potem góra do góry
        m.rotation.set(Math.PI / 2, 0, -Math.PI / 2, 'ZYX');
        const o = fit(m, 1.1); P.scene.add(o); let lay = phoneLay(); const setCam = () => { lay = phoneLay(); P.resize(lay.cw, lay.ch); P.cam.position.set(0, 0, lay.camZ); P.cam.lookAt(0, 0, 0); draw(); }; setCam();
        matchMedia('(max-width:700px)').addEventListener('change', setCam);
        let ring = 0;
        // klik: telefon dzwoni, wylatuje z karty, kamera najeżdża na ekranik; krzyk na LCD, zielony szum przenosi do kontaktu
        // nakładka startuje od razu; telefon w karcie chowa się dopiero po pierwszej narysowanej klatce nakładki (bez przerwy, w której go nie widać)
        click = () => { if (RM) return go(kind); st.busy = true; ring = 0;
          phoneCall(assets, P, cv, o, () => go(kind, true), () => { cv.style.visibility = ''; st.busy = false; }, () => { cv.style.visibility = 'hidden'; }); };
        // leży na boku: ekran do widza, słuchawka w lewo; przy najechaniu drga jak wibrujący telefon
        tick = (t) => { const r = ring ? Math.sin((t - st.t0) / 18) * .12 : 0, buzz = st.hot ? Math.sin(t / 40) * .035 : 0;
          o.rotation.set(lay.tilt + Math.sin(t / 2000) * (lay.rz ? .04 : .06), Math.sin(t / 1700) * (lay.rz ? .16 : (.45 + .35 * st.h)) + r, lay.rz + buzz + r * .5);
          o.position.set(st.hot ? Math.sin(t / 33) * .006 : 0, Math.sin(t / 1000) * .012, 0); };
      }).catch(() => {});
    }
    // kafelek, który pęka albo się składa, stoi (jego odłamki to zrzut z chwili pęknięcia); po powrocie ruch idzie dalej od tego samego miejsca
    let last = 0, off = 0;
    loop(cv, RM ? 4 : 20, (t, d) => { const el = t - last; last = t; if (shat.frozen(btn)) { off += el; return; } st.now = t - off; st.h += ((st.hot ? 1 : 0) - st.h) * (RM ? 1 : .25); tick(st.now, d); draw(); });
  });
  return () => stop.forEach(f => f());
}

/* ---------- persony: przejście jak krąg czarownic. Maski krążą, kredą rysuje się podwójny krąg z runami i pentakl,
   maski stają na wierzchołkach, zapalają się świece; potem znak zajmuje się ogniem od środka (żar → krew → węgiel),
   pękają szczeliny i wylewa się ciemność; po skoku do sekcji ciemność rozpada się na odłamki z płonącymi brzegami ---------- */
let ppBusy = false;
function personaPortal(K, pickCv, src, arrive, done, shown) {
  if (ppBusy) return; ppBusy = true;
  const ov = document.createElement('div'); ov.className = 'pp-ov'; ov.innerHTML = '<canvas class="pp-hex"></canvas><canvas class="pp-3d"></canvas>'; document.body.appendChild(ov);
  const [pc, cv] = ov.querySelectorAll('canvas'), W = Math.ceil(innerWidth / 3), H = Math.ceil(innerHeight / 3), CX = W / 2, CY = H / 2;
  const P = ps1(cv, W, H, { alpha: 0 }); P.cam.position.set(0, 0, 3); P.cam.lookAt(0, 0, 0);
  pc.width = W; pc.height = H; const x = pc.getContext('2d'); x.imageSmoothingEnabled = false;
  const ms = KINDS.map(k => makeMask(P, k));
  const HW = 3 * Math.tan(17.5 * Math.PI / 180), toW = (px, py) => [(px - CX) / (H / 2) * HW, -(py - CY) / (H / 2) * HW];
  const Z = zKafelka(P, K, pickCv, cv, 3), s0 = Z.s0, pxPerW = (H / 2) / HW;
  const START = src.map(m => [CX + (Z.p0.x + m.grp.position.x * s0) * pxPerW, CY - Z.p0.y * pxPerW]), R = Math.min(W, H) * .34, MS = Math.min(.12, R / pxPerW * .18);
  const hsh = (a, b) => { const v = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return v - Math.floor(v); };
  const B4 = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5], bt = (a, b) => (B4[(b & 3) * 4 + (a & 3)] + .5) / 16, seg = (t, a, b) => clamp((t - a) / (b - a), 0, 1);
  const px = (a, b, c) => { x.fillStyle = c; x.fillRect(Math.round(a), Math.round(b), 1, 1); };
  const CH = '#e9e2cf', CH2 = '#8f897a';
  let br = -1;                                                           // promień ognia (od środka); punkt w jego zasięgu płonie zamiast kredy
  const ink = (xx, yy, h) => { if (br >= 0) { const d = Math.hypot(xx - CX, yy - CY); if (d < br) { const age = (br - d) / R * 1000;
      return age < 110 ? '#fff1c1' : age < 280 ? '#ff7a1a' : age < 620 ? '#a8161f' : (hsh(Math.round(xx), Math.floor(performance.now() / 80)) < .1 ? '#ff5a1a' : '#3a1210'); } }
    return h < .3 ? CH2 : CH; };
  const chalk = (x0, y0, x1, y1, frac, sd) => { const n = Math.ceil(Math.hypot(x1 - x0, y1 - y0) * 2); for (let i = 0; i <= n * frac; i++) { const t = i / n, h = hsh(i + sd, sd * 3.1); if (h < .1) continue;
    const xx = x0 + (x1 - x0) * t + (hsh(i, sd) - .5) * .7, yy = y0 + (y1 - y0) * t + (hsh(sd, i) - .5) * .7, c = ink(xx, yy, h); px(xx, yy, c); if (c === '#fff1c1' || c === '#ff7a1a') px(xx, yy + 1, '#5a1206'); } };
  const circ = (rr, frac, rot, sd) => { const n = Math.ceil(TAU * rr * 2); for (let i = 0; i <= n * frac; i++) { const a = rot + i / n * TAU, h = hsh(i + sd, 7); if (h < .1) continue;
    const xx = CX + Math.cos(a) * (rr + (h - .5) * .6), yy = CY + Math.sin(a) * (rr + (h - .5) * .6); px(xx, yy, ink(xx, yy, h)); } };
  const vert = (rr, k, rot = 0) => { const a = -Math.PI / 2 + k * TAU / 5 + rot; return [CX + Math.cos(a) * rr, CY + Math.sin(a) * rr]; };
  const glyphs = Array.from({ length: 24 }, () => { let g; do g = makeGlyph(); while (g.st.length < 2); const c = document.createElement('canvas'); c.width = c.height = 7; const gx = c.getContext('2d'); gx.strokeStyle = CH; gx.lineWidth = 1; drawGlyph(g, gx, .5, .5, 6); return c; });
  const black = f => { const img = x.getImageData(0, 0, W, H), D = img.data; for (let yy = 0; yy < H; yy++) for (let xx = 0; xx < W; xx++) { const v = f(xx, yy); if (v <= 0) continue;
    if (v >= 1 || bt(xx, yy) < v) { const i = (yy * W + xx) * 4; D[i] = 2; D[i + 1] = 1; D[i + 2] = 4; D[i + 3] = 255; } } x.putImageData(img, 0, 0); };
  const cracks = Array.from({ length: 9 }, (_, k) => { const pts = []; let a = hsh(k, 9) * TAU, xx = CX, yy = CY; for (let q = 0; q < Math.hypot(W, H); q++) { a += (hsh(k, q) - .5) * .5; xx += Math.cos(a); yy += Math.sin(a); pts.push([xx, yy]); } return pts; });
  // odłamki: pierścienie trójkątów pokrywające cały ekran, od środka na zewnątrz
  const maxD = Math.hypot(W, H) / 2 + 10, RW = Math.max(18, H / 5), shards = [];
  for (let ring = 0; ring * RW < maxD; ring++) { const n = 6 + ring * 6; for (let k = 0; k < n; k++) { const a0 = k / n * TAU, a1 = (k + 1) / n * TAU, r0 = ring * RW, r1 = (ring + 1) * RW, q = [[a0, r0], [a1, r0], [a1, r1], [a0, r1]].map(([a, rr]) => [CX + Math.cos(a) * rr, CY + Math.sin(a) * rr]);
    for (const tri of [[0, 1, 2], [0, 2, 3]]) { const pts = tri.map(j => q[j]), mx = (pts[0][0] + pts[1][0] + pts[2][0]) / 3, my = (pts[0][1] + pts[1][1] + pts[2][1]) / 3;
      shards.push({ pts: pts.map(([a, b]) => [a - mx, b - my]), mx, my, del: ring * .07 + hsh(k, ring) * .12, rot: (hsh(k, ring + 7) - .5) * 3, ox: (hsh(ring, k) - .5) * 50 }); } } }
  const wrapA = d => Math.atan2(Math.sin(d), Math.cos(d)), SH = 2380;
  let goal = null, frags = null;
  // pęknięcie maski na ok. 28 kawałków (po kilka sąsiednich trójkątów siatki), każdy z własnym środkiem
  const shatter = m => { m.sc.updateMatrixWorld(true); const G = new THREE.Group(); G.position.copy(m.grp.position); G.rotation.copy(m.grp.rotation); G.scale.copy(m.grp.scale); m.sc.add(G); G.updateMatrixWorld(true);
    const inv = G.matrixWorld.clone().invert(), target = G.worldToLocal(new THREE.Vector3(0, 0, -.6)), parts = [], ml = []; m.G.traverse(q => { if (q.isMesh) ml.push(q); }); m.G.visible = false;
    const per = Math.ceil(ml.reduce((a, q) => a + q.geometry.attributes.position.count / 3, 0) / 28);
    ml.forEach(mesh => { const gm = mesh.geometry.index ? mesh.geometry.toNonIndexed() : mesh.geometry.clone(); gm.applyMatrix4(mesh.matrixWorld).applyMatrix4(inv); const pos = gm.attributes.position, nor = gm.attributes.normal, uv = gm.attributes.uv, tri = pos.count / 3;
      for (let t = 0; t < tri; t += per) { const n = Math.min(per, tri - t) * 3, o = t * 3, c = new THREE.Vector3(), bg = new THREE.BufferGeometry();
        for (let j = 0; j < n; j++) { c.x += pos.getX(o + j) / n; c.y += pos.getY(o + j) / n; c.z += pos.getZ(o + j) / n; }
        for (const [k, at, z] of [['position', pos, 3], ['normal', nor, 3], ['uv', uv, 2]]) bg.setAttribute(k, new THREE.BufferAttribute(at.array.slice(o * z, (o + n) * z), z));
        bg.translate(-c.x, -c.y, -c.z); const fm = new THREE.Mesh(bg, mesh.material); fm.position.copy(c); G.add(fm);
        parts.push({ m: fm, p0: c.clone(), del: Math.random() * 220, sw: .25 + Math.random() * .5, side: new THREE.Vector3(-c.y, c.x, 0).normalize(), r0: new THREE.Euler(),
          spin: new THREE.Vector3((Math.random() - .5) * 9, (Math.random() - .5) * 9, (Math.random() - .5) * 9) }); } });
    return { G, target, parts }; };
  // poza z kafelka (obrót głowy, kawałki, rogi, jasność): maski ruszają dokładnie z niej, bez przeskoku do „patrzy przed siebie”
  let poza = null; const wezly = m => { const l = []; m.G.traverse(n => l.push(n)); return l; };
  const zPozy = g => ms.forEach((m, i) => { const l = wezly(m); poza[i].n.forEach((q, j) => { const n = l[j]; if (!n) return; n.position.lerpVectors(q.p, n.position, g); n.quaternion.copy(q.q.clone().slerp(n.quaternion, g)); n.scale.lerpVectors(q.s, n.scale, g); }); });
  let finished = false, jumped = false, t0 = null;
  const end = () => { if (finished) return; finished = true; ov.remove(); P.r.dispose(); ppBusy = false; done(); };
  loop(cv, 30, (t, d) => { if (finished) return; if (t0 === null) { t0 = t; graj('portal'); poza = src.map(m => ({ hot: m.amb.intensity, n: wezly(m).map(n => ({ p: n.position.clone(), q: n.quaternion.clone(), s: n.scale.clone() })) })); } const first = t === t0, e = t - t0;
    x.clearRect(0, 0, W, H);
    const g = ease(seg(e, 0, 700)), toV = ease(seg(e, 1500, 1900)), burnt = seg(e, 2150, 2500), rot = e / 4000;
    // krąg: maski krążą do 1,5 s, potem każda idzie do najbliższego wolnego wierzchołka pentaklu najkrótszym łukiem
    if (e >= 1500 && !goal) { goal = []; const used = new Set(), a0 = ms.map((_, i) => 1.4 * 1.5 + i * TAU / 3 - Math.PI / 2);
      ms.forEach((_, i) => { let best = -1, bd = 9; for (let k = 0; k < 5; k++) { if (used.has(k)) continue; const d = Math.abs(wrapA(-Math.PI / 2 + k * TAU / 5 - a0[i])); if (d < bd) { bd = d; best = k; } } used.add(best); goal.push(best); }); }
    ms.forEach((m, i) => { if (e > SH) return;
      let a = 1.4 * Math.min(e, 1500) / 1000 + i * TAU / 3 - Math.PI / 2, rr = 1;
      if (goal) { const ta = -Math.PI / 2 + goal[i] * TAU / 5 + rot * .3; a += wrapA(ta - a) * toV; rr = 1 - (1 - .8 / 1.1) * toV; }
      const ex = CX + Math.cos(a) * R * 1.1 * rr, ey = CY + Math.sin(a) * R * 1.1 * rr;
      const [wx, wy] = toW(START[i][0] + (ex - START[i][0]) * g, START[i][1] + (ey - START[i][1]) * g);
      m.grp.position.set(wx, wy, 0); m.grp.scale.setScalar((.265 * s0 + (MS - .265 * s0) * g) * m.size); m.grp.rotation.set(0, Math.sin(e / 500 + i) * .2 * g, Math.sin(e / 700 + i * 2) * .06 * g); m.upd(Math.min(.1, d / 1000), e / 1000, REST, { hot: 1 }); if (g < 1) m.light((poza[i].hot / .85) + (m.amb.intensity - poza[i].hot) / .85 * g);
      const ember = burnt * (.75 + .25 * Math.sin(e / 45 + i)); m.tint(1 - ember * .55, 1 - ember * .85, 1 - ember * .92); });   // zwęglają się, żar pulsuje
    if (g < 1) zPozy(g);
    // rozpad: maska pęka na wielokąty, które wirując wpadają do środka znaku i gasną
    if (e > SH && !frags) frags = ms.map(shatter);
    if (frags) frags.forEach(F => F.parts.forEach(q => { const k = clamp((e - SH - q.del) / 520, 0, 1), kk = k * k;
      q.m.position.lerpVectors(q.p0, F.target, kk).addScaledVector(q.side, Math.sin(k * Math.PI) * q.sw);
      q.m.rotation.set(q.r0.x + q.spin.x * k, q.r0.y + q.spin.y * k, q.r0.z + q.spin.z * k); q.m.scale.setScalar(Math.max(.001, 1 - kk)); q.m.visible = k < 1; }));
    Z.set(g, e); if (e < SH + 900) drawMasks(P, ms); else P.r.clear(); if (first) shown();
    if (e < 3250) {
      br = e > 2000 ? seg(e, 2000, 2700) * R * 1.25 : -1;
      if (e > 400) { circ(R, seg(e, 400, 1000), -Math.PI / 2, 1); circ(R * .82, seg(e, 700, 1200), Math.PI / 2, 2); }
      const nr = Math.floor(24 * seg(e, 900, 1600)); for (let k = 0; k < nr; k++) { const a = rot + k * TAU / 24, rr = R * .91, gx = CX + Math.cos(a) * rr, gy = CY + Math.sin(a) * rr;
        if (br >= 0 && Math.hypot(gx - CX, gy - CY) < br) continue;          // runy spłonęły
        x.globalAlpha = .55 + .45 * hsh(k, Math.floor(e / 120)); x.drawImage(glyphs[k], Math.round(gx - 3), Math.round(gy - 3)); } x.globalAlpha = 1;
      const pf = seg(e, 1300, 1900); for (let k = 0; k < 5; k++) { const [a0, b0] = vert(R * .8, k * 2, rot * .3), [a1, b1] = vert(R * .8, k * 2 + 2, rot * .3); chalk(a0, b0, a1, b1, clamp(pf * 5 - k, 0, 1), k * 9); }
      if (e > 1700 && e < 2600) for (let k = 0; k < 5; k++) { const [vx, vy] = vert(R * .8, k, rot * .3); if (!seg(e, 1700 + k * 50, 1800 + k * 50)) continue;
        for (let yy = 0; yy < 4; yy++) { px(vx, vy + 1 + yy, '#cfc6b0'); px(vx + 1, vy + 1 + yy, '#9d9480'); }
        const fl = 1 + Math.floor(hsh(k, Math.floor(e / 70)) * 3) + (e > 2100 ? 2 : 0); for (let yy = 0; yy < fl; yy++) px(vx + (yy && hsh(k, e) > .5 ? 1 : 0), vy - yy, yy ? '#ffb347' : '#ff6a1a');
        for (let d = 0; d < 10; d++) { const a = hsh(d, k) * TAU, rr = 2 + hsh(k, d) * 4; if (hsh(d, Math.floor(e / 90) + k) < .3) px(vx + Math.cos(a) * rr, vy - 2 + Math.sin(a) * rr, '#8a0b16'); } }
      const cr = seg(e, 2450, 2950); if (cr > 0) cracks.forEach((c, k) => { const L = Math.floor(cr * c.length * (.4 + hsh(k, 3) * .6)); for (let q = 0; q < L; q++) { px(c[q][0], c[q][1], q > L - 6 ? '#ff5a1a' : '#1a0505'); if (q & 1) px(c[q][0] + 1, c[q][1], '#5a0a0a'); } });
      const fl = seg(e, 2700, 3200) * maxD * 1.3; if (fl > 0) black((xx, yy) => { const d = Math.hypot(xx - CX, yy - CY) + hsh(xx >> 2, yy >> 2) * 30; return d < fl - 10 ? 1 : d < fl + 10 ? .5 : 0; });
    } else {
      if (!jumped) { jumped = true; arrive(); }
      // czarne odłamki opadają z płonącymi brzegami, w szczelinach żar
      const k0 = seg(e, 3250, 4150), flick = Math.floor(e / 70);
      shards.forEach((sh, j) => { const f = Math.max(0, (k0 - sh.del) / .55), dy = f * f * H * 1.5; if (dy > H * 1.4) return;
        x.save(); x.translate(sh.mx + sh.ox * f, sh.my + dy); x.rotate(sh.rot * f); x.beginPath(); sh.pts.forEach(([a, b], q) => q ? x.lineTo(a, b) : x.moveTo(a, b)); x.closePath();
        x.fillStyle = '#040306'; x.fill(); x.strokeStyle = f > 0 ? (hsh(j, flick) < .5 ? '#ff6a1a' : '#c4121d') : '#2a0a08'; x.lineWidth = 1; x.stroke(); x.restore();
        if (f > 0 && hsh(j, flick + 3) < .25) px(sh.mx + sh.ox * f + (hsh(j, 1) - .5) * 6, sh.my + dy - 4 - hsh(j, flick) * 8, '#ffb347'); });
      if (e > 4200) end();
    } });
}

/* ---------- sekcja person: ekran wyboru. Trzy maski unoszą się w rzędzie na tle nieba między wymiarami (engine/niebo), pod każdą jej imię na falującej wstążce.
   Najechanie (albo pierwsze dotknięcie, albo fokus z klawiatury) budzi maskę: rusza się w swoim charakterze i wypowiada imię swoim głosem (persvoice).
   Klikalna jest tylko maska z gotową lokacją (link w znaczniku): ekran gaśnie skokami 10 kl./s jak zgaszenie palety do czerni, w ciemności przejście na podstronę.
   Układ masek robi CSS (przyciski .kp-hit); scena 3D w każdej klatce ustawia maski nad środkami przycisków, więc komputer i telefon różnią się tylko stylem. ---------- */
const TITLE_ON = { on: false, t: 0, hot: [0, 0, 0] };   // wstążki z imionami: tylko nad obudzoną maską (najechanie, fokus, pierwsze dotknięcie), gdy ekran wyboru jest w oknie (czyta initPersonaTitles)
const TALK = { k: -1, n: 0, t: 0, per: 150 };    // „mówienie": persvoice zgłasza każdą wypowiedzianą literę, maska rusza się w jej rytmie (Anxtan rozchyla kawałki, Nugis się ugina, Stoir otwiera usta)
export function setPersonaTalk(k, n) { const now = performance.now(); if (k === TALK.k && n > 1) TALK.per = clamp(now - TALK.t, 40, 260); TALK.k = k; TALK.n = n; TALK.t = now; }
const PXM = () => (innerWidth <= 700 ? 3 : 4);   // piksel sceny masek (płótno = rozmiar / PXM, rozmiar CSS = płótno × PXM: piksele kwadratowe)
// ściemnianie przed przejściem: poziomy jasności co 100 ms (10 kl./s), jak gaszenie palety w starych grach; czarna nakładka mnoży wszystkie barwy przez (1 − krycie)
const FADE = [.14, .28, .42, .55, .67, .78, .87, .94, 1];
let fading = false;
function fadeTo(href) {
  if (fading) return; fading = true;
  try { history.replaceState(null, '', '#k-persony'); } catch (e) {}           // powrót (albo odświeżenie) wraca na ekran wyboru
  dispatchEvent(new CustomEvent('krzyk-persona-wybor'));                       // niebo milknie razem z obrazem
  if (RM) { location.href = href; return; }
  graj('wybor');
  const ov = document.createElement('div'); ov.className = 'kp-fade'; ov.setAttribute('aria-hidden', 'true'); document.body.appendChild(ov);
  let k = 0; const id = setInterval(() => { ov.style.opacity = FADE[k++]; if (k >= FADE.length) { clearInterval(id); setTimeout(() => { location.href = href; }, 300); } }, 100);
}
// powrót przyciskiem „wstecz” z pamięci podręcznej przeglądarki: strona wraca z czarną nakładką, więc ją zdejmujemy
if (typeof window !== 'undefined') addEventListener('pageshow', e => { if (!e.persisted) return; document.querySelectorAll('.kp-fade').forEach(o => o.remove()); fading = false; });

export function initPersonaStage(cv, parts, { say = () => {} } = {}) {
  const host = cv.parentElement;
  const dims = () => [Math.max(40, Math.ceil(host.clientWidth / PXM())), Math.max(40, Math.ceil(host.clientHeight / PXM()))];
  let [W, H] = dims();
  const place = () => { const px = PXM(); cv.style.width = W * px + 'px'; cv.style.height = H * px + 'px'; };
  // kamera daleko, wąski kąt (prawie ortograficznie): maski przy krawędziach nie wyginają się od perspektywy
  const CAMD = 7.5, FOV = 14; const P = ps1(cv, W, H);
  P.cam.fov = FOV; P.cam.aspect = W / H; P.cam.updateProjectionMatrix(); P.cam.position.set(0, 0, CAMD); P.cam.lookAt(0, 0, 0); place();
  const ms = KINDS.map(k => makeMask(P, k)), F = follower(), SC = scenki();
  // scenki (engine/scenki): co trzecia emotka, tylko gdy nikt nie najechał na maskę, a ekran wyboru w większości widać
  const E = emotes(ms, () => !hot.some(v => v) && !fading && widac(.6) && SC.losuj(bezruch()));
  const ro = new ResizeObserver(() => { const [w, h] = dims(); if (w === W && h === H) return; W = w; H = h; P.resize(W, H); place(); swiezo = true; }); ro.observe(host);
  const widac = k => { const r = host.getBoundingClientRect(); return Math.min(r.bottom, innerHeight) - Math.max(r.top, 0) > Math.min(r.height, innerHeight) * k; };
  // ruch gościa: od niego liczy się bezruch, a scenkę „Wpatrzone” przerywa cokolwiek (drgnięcia myszki do 3 px się nie liczą); laska: chwila po starcie z podglądu, gdy ruch jeszcze nie przerywa
  let swiezo = true, ruchT = performance.now(), px0 = null, laska = 0; const bezruch = () => (performance.now() - ruchT) / 1000;
  const ruch = e => { const now = performance.now(); if (e.type === 'pointermove') { if (!px0) { px0 = [e.clientX, e.clientY]; return; } if (Math.hypot(e.clientX - px0[0], e.clientY - px0[1]) <= 3) return; px0 = [e.clientX, e.clientY]; }
    ruchT = now; if (e.type === 'scroll' && !widac(.3)) { SC.stop(); return; } if (SC.id === 4 && now >= laska) SC.stop(); };
  const halfH = CAMD * Math.tan(FOV / 2 * Math.PI / 180);
  const hot = TITLE_ON.hot, cur = parts.map(() => ({ h: 0, dim: 1 })), armed = parts.map(() => 0);
  let lastType = 'mouse', lastHot = -1;
  const wake = i => { SC.stop(); hot[i] = 1; say(i); };
  const offs = [() => SC.koniec()];
  if (!RM) ['pointermove', 'pointerdown', 'touchmove', 'wheel', 'keydown', 'scroll'].forEach(n => { addEventListener(n, ruch, { passive: true, capture: true }); offs.push(() => removeEventListener(n, ruch, { capture: true })); });
  parts.forEach((el, i) => {
    const b = el.querySelector('.kp-hit'); if (!b) return;
    const on = (ev, f) => { b.addEventListener(ev, f); offs.push(() => b.removeEventListener(ev, f)); };
    on('pointerdown', e => { lastType = e.pointerType; SC.stop(); });
    on('pointerenter', e => { if (e.pointerType !== 'touch' && !(SC.id === 4 && performance.now() < laska)) wake(i); });
    on('pointerleave', e => { if (e.pointerType !== 'touch') hot[i] = 0; });
    on('focus', () => { if (lastType !== 'touch') wake(i); }); on('blur', () => { hot[i] = 0; armed[i] = 0; });
    on('click', e => {
      e.preventDefault();
      // dotyk: pierwsze dotknięcie budzi maskę (ruch i głos), dopiero drugie wybiera; dotknięcie innej maski rozbraja poprzednią
      if (lastType === 'touch' && (!armed[i] || performance.now() - armed[i] > 4000)) { parts.forEach((_, q) => { armed[q] = 0; hot[q] = 0; }); armed[i] = performance.now(); wake(i); return; }
      lastType = 'mouse';
      const href = b.getAttribute('href'); if (href && b.getAttribute('aria-disabled') !== 'true') { SC.stop(); fadeTo(href); }   // maski bez lokacji: bez reakcji na kliknięcie
    });
  }, ZEGAR);
  const frame = (t, d) => {
    const dt = Math.min(.1, d / 1000), hr = host.getBoundingClientRect(), px = PXM(), cw = W * px, ch = H * px, halfW = halfH * W / H, now = performance.now();
    TITLE_ON.on = hr.bottom > innerHeight * .3 && hr.top < innerHeight * .7; if (!TITLE_ON.on) TITLE_ON.t = now;
    const any = hot.some(v => v), hk = hot.findIndex(v => v);
    if (hk !== lastHot) { lastHot = hk; dispatchEvent(new CustomEvent('krzyk-persona-hot', { detail: hk })); }   // niebo (engine/niebo) bierze barwę obudzonej persony
    if (!TITLE_ON.on || any || fading) SC.stop();
    F.tick(dt); if (!SC.gra) E.tick(dt, F.idle, i => hot[i] || fading);
    const byla = SC.gra, stala = SC.stoi && !swiezo; swiezo = false;
    // położenia masek dla scenki, w jednostkach maski (y w górę)
    const R = byla ? parts.map(el => el.querySelector('.kp-hit').getBoundingClientRect()) : null, U = byla ? R[0].height * .8 / ch * 2 * halfH / 1.95 : 1;
    const L = byla ? { p: R.map(r => [((r.left + r.width / 2 - hr.left) / cw * 2 - 1) * halfW / U, -((r.top + r.height * .46 - hr.top) / ch * 2 - 1) * halfH / U]), hw: halfW / U, hh: halfH / U } : null;
    if (L) L.kol = Math.abs(L.p[2][1] - L.p[0][1]) > Math.abs(L.p[2][0] - L.p[0][0]);
    const sc = byla ? SC.tick(dt, L) : null; if (byla && !SC.gra) E.cisza(); if (stala && SC.stoi) return;          // „Wpatrzone” po znieruchomieniu: na płótnie zostaje ostatnia klatka, nic nie rysujemy
    parts.forEach((el, i) => {
      const m = ms[i], b = el.querySelector('.kp-hit'); if (!b) return; const r = b.getBoundingClientRect();
      if (armed[i] && now - armed[i] > 4000) { armed[i] = 0; hot[i] = 0; }                                     // dotyk: po chwili maska zasypia
      const cx = r.left + r.width / 2, cy = r.top + r.height * .46, hx = (cx - hr.left) / cw * 2 - 1, hy = (cy - hr.top) / ch * 2 - 1;
      const c = cur[i]; c.h += ((hot[i] ? 1 : 0) - c.h) * .2; c.dim += ((any && !hot[i] ? .7 : 1) - c.dim) * .15;   // obudzona jaśnieje, pozostałe przygasają
      const a = sc ? sc.p[i] : null, s = r.height * .8 / ch * 2 * halfH / 1.95 * (1 + .06 * c.h) * m.size * (a ? a.s : 1);
      m.zk = CAMD / 13.6 / s; m.dim = c.dim;                                                                      // cofanie się w głąb: ta sama perspektywa niezależnie od wielkości maski
      const talk = TALK.k === i && now - TALK.t < Math.max(170, TALK.per) ? { n: TALK.n, k: (now - TALK.t) / TALK.per } : null;
      m.upd(dt, t / 1000, F.at(cx, cy, r.width), { em: E.em[i], say: talk || (a && a.say), hot: a ? Math.max(c.h, a.hot) : c.h, act: a });
      const k = 1 - m.G.position.z * s / CAMD; m.grp.position.set((hx * halfW + (a ? a.x * U : 0)) * k, (-hy * halfH + (a ? a.y * U : 0)) * k, 0); m.grp.scale.setScalar(s);
      if (a) m.swiatlo(a.lum);
    });
    if (!sc) { if (byla) { ms[0].odlot(null); ms.forEach(m => m.oczy(0)); } drawMasks(P, ms); return; }
    const u = ([x, y]) => [(x * U / halfW + 1) / 2 * W, (1 - y * U / halfH) / 2 * H], nad = ms[0].odlot(sc.odlot && { ...sc.odlot, p: sc.odlot.p.map(v => v * U) });
    ms.forEach((m, i) => { m.grp.updateMatrixWorld(true); m.eye = m.oczy(sc.p[i].oczy); });
    drawMasks(P, ms, { gora: sc.gora, nad, tlo: sc.tlo && (g => sc.tlo(g, W, H, u)) });
    // miękka cyjanowa poświata oczu na wierzchu, ditherem w pikselach sceny
    ms.forEach((m, i) => { if (sc.p[i].oczy > 0) m.eye.forEach(v => { v.project(P.cam); rysBlask(cv.getContext('2d'), W, H, (v.x + 1) / 2 * W, (1 - v.y) / 2 * H, .62 * m.grp.scale.x / halfW * W / 2, sc.p[i].oczy); }); });
  };
  let recznie = false; loop(cv, RM ? 4 : 24, (t, d) => { if (!recznie) frame(t, d); });
  // hak testowy: emotka(i), scenka(i, laska w s), stop(), hold() i klatka(t, dt) do nagrań klatka po klatce, stan()
  if (typeof window !== 'undefined' && window.__krzykTest) window.__krzykTest.maski = { emotka: i => E.start(i), scenka: (i, l = 0) => { E.cisza(); laska = performance.now() + l * 1000; px0 = null; swiezo = true; return SC.start(i); }, stop: () => SC.stop(), cisza: () => { SC.stop(); E.cisza(); }, hold: (v = true) => { recznie = v; }, klatka: frame, stan: () => ({ scenka: SC.gra ? SC.stan() : null, stoi: SC.stoi, poz: ms.map(m => [m.grp.position.x, m.grp.position.y, m.grp.scale.x]), em: [...E.em], rot: ms.map(m => m.G.rotation.toArray().slice(0, 3)), z: ms.map(m => m.G.position.z * m.grp.scale.x) }) };   // hak testowy
  return () => { ro.disconnect(); offs.forEach(f => f()); dispatchEvent(new CustomEvent('krzyk-persona-hot', { detail: -1 })); };
}

/* ---------- walkman → muzyka: słuchawki wylatują z karty, obracają się wokół osi nauszników (pałąk idzie do tyłu, jakby
   zakładały się na głowę), nauszniki dochodzą do brzegów ekranu, ekran gaśnie ditherem i odsłania sekcję ---------- */
let hpBusy = false;
function headphonesOn(assets, K, pickCv, pickObj, arrive, done, shown) {
  if (hpBusy) return; hpBusy = true;
  const ov = document.createElement('div'); ov.className = 'hp-ov'; ov.innerHTML = '<canvas></canvas><canvas class="hp-dim"></canvas>'; document.body.appendChild(ov);
  const [cv, dimC] = ov.querySelectorAll('canvas'), lw = Math.ceil(innerWidth / 3), lh = Math.ceil(innerHeight / 3);
  const P = ps1(cv, lw, lh, { alpha: 0 }); lights(P); P.cam.position.set(0, 0, 3); P.cam.lookAt(0, 0, 0);
  dimC.width = Math.ceil(lw / 2); dimC.height = Math.ceil(lh / 2); const dx = dimC.getContext('2d');
  let finished = false;
  const end = () => { if (finished) return; finished = true; ov.classList.add('out'); setTimeout(() => { ov.remove(); P.r.dispose(); hpBusy = false; done(); }, 380); };
  loadPSX(P, assets.walkman).then(m => {
    const o = fit(m, 1.1); o.traverse(c => { if (c.isMesh && !/^headphone|^headJack/i.test(c.material.name || '')) c.visible = false; });
    // oś obrotu: przez środki nauszników (przy zerowym obrocie, w układzie walkmana)
    o.updateMatrixWorld(true); const cups = new THREE.Box3(); o.traverse(c => { if (c.isMesh && /^headphoneOrange/i.test(c.material.name || '')) cups.expandByObject(c); });
    const pc = cups.getCenter(new THREE.Vector3()), piv = new THREE.Group(); piv.position.copy(pc); o.add(piv);
    [...o.children].forEach(c => { if (c !== piv) piv.attach(c); });
    const T = new THREE.Group(); T.add(o); o.position.sub(pc); T.position.copy(pc); P.scene.add(T);   // T obraca się wokół osi nauszników
    // start dokładnie tam, gdzie słuchawki były w karcie: pozycja na ekranie i skala z rozmiaru płótna karty
    const Z = zKafelka(P, K, pickCv, cv, 3), s0 = Z.s0, s1 = 2.6 * Math.min(1, innerWidth / innerHeight); let R0 = null, start = null;
    let t0 = null;
    loop(cv, 30, t => { if (finished) return; if (t0 === null) { t0 = t; graj('sluchawki'); R0 = pickObj.rotation.clone(); start = pc.clone().applyEuler(R0).add(pickObj.position).multiplyScalar(s0).add(Z.p0); } const first = t === t0, e = t - t0;
      const up = easeOut(clamp(e / 450, 0, 1)), put = ease(clamp((e - 380) / 1150, 0, 1));
      T.scale.setScalar(s0 + (s1 - s0) * put);
      T.position.set(start.x * (1 - put), start.y * (1 - put) + up * .5 * s0 * (1 - put) - .06 * put, put * 1.7);
      T.rotation.set(R0.x * (1 - put), R0.y * (1 - put), R0.z * (1 - put));
      piv.rotation.x = 1.3 * ease(clamp((e - 520) / 1000, 0, 1));                   // pałąk przechodzi nad głową widza (ku kamerze i w górę), nauszniki na boki
      Z.set(ease(clamp(e / 700, 0, 1)), e); P.render(); if (first) shown();
      const d = clamp((e - 1250) / 380, 0, 1); dx.clearRect(0, 0, dimC.width, dimC.height);
      if (d > 0) { const img = dx.createImageData(dimC.width, dimC.height), D = img.data; for (let yy = 0; yy < dimC.height; yy++) for (let xx = 0; xx < dimC.width; xx++) if (bthC(xx, yy) < d) D[(yy * dimC.width + xx) * 4 + 3] = 255; dx.putImageData(img, 0, 0); }
      if (e > 1680) { arrive(); end(); } }, ZEGAR);
  }).catch(() => { arrive(); end(); });
}
const BAYC = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5], bthC = (x, y) => (BAYC[(y & 3) * 4 + (x & 3)] + .5) / 16;

/* ---------- przejście miniDV → HC90E: ciemność, kamera wjeżdża, najazd na LCD w NightShot, ekran nabiera koloru i odsłania dział ---------- */
let hcBusy = false;
function hc90e(assets, arrive, done) {
  if (hcBusy) return; hcBusy = true;
  const ov = document.createElement('div'); ov.className = 'hc-ov'; ov.innerHTML = '<canvas></canvas><span class="hc-skip dos">[ Esc ] ' + (document.documentElement.lang === 'en' ? 'skip' : 'pomiń') + '</span>'; document.body.appendChild(ov);
  // pionowy ekran (telefon): cały widok obrócony o 90°, kamera trzymana pionowo, obraz na LCD w formacie 9:16
  const portrait = innerHeight > innerWidth;
  const cv = ov.querySelector('canvas'); const P = ps1(cv, portrait ? 216 : 384, portrait ? 384 : 216, { clear: 0x000000, alpha: 1 });
  const lcdC = document.createElement('canvas'); lcdC.width = 256; lcdC.height = 144; const x = lcdC.getContext('2d', { willReadFrequently: true }); x.imageSmoothingEnabled = false;
  const LW = portrait ? 144 : 256, LH = portrait ? 256 : 144;   // logiczny układ ekranu LCD (po obrocie)
  const img = new Image(); img.src = assets.lcd;
  const tc = ms => { const s = Math.floor(ms / 1000), f = Math.floor(ms / 40) % 25; return `0:${String(Math.floor(s / 60)).padStart(2, '0')}:${String(s % 60).padStart(2, '0')}:${String(f).padStart(2, '0')}`; };
  const txt = (s, px, py, col) => { x.font = '16px "Krzyk DOS"'; x.textBaseline = 'top'; x.fillStyle = '#000'; x.fillText(s, px + 1, py + 1); x.fillStyle = col; x.fillText(s, px, py); };
  const lcd = (re, ns) => { x.setTransform(1, 0, 0, 1, 0, 0); x.fillStyle = '#000'; x.fillRect(0, 0, 256, 144);
    if (portrait) x.setTransform(0, 1, -1, 0, 256, 0);           // rysujemy pionowo; obrót kamery stawia obraz z powrotem prosto
    if (img.complete) { if (portrait) { const sw = img.naturalHeight * 9 / 16, sx = (img.naturalWidth - sw) / 2; x.drawImage(img, sx, 0, sw, img.naturalHeight, 0, 0, LW, LH); } else x.drawImage(img, 0, 0, 256, 144); }
    if (ns > 0) { const id = x.getImageData(0, 0, 256, 144), d = id.data;
      for (let i = 0; i < d.length; i += 4) { const L = (d[i] * .3 + d[i + 1] * .59 + d[i + 2] * .11) / 255, v = clamp(L * 1.8 + (Math.random() - .5) * .3, 0, 1);
        d[i] = d[i] * (1 - ns) + v * 40 * ns; d[i + 1] = d[i + 1] * (1 - ns) + (30 + v * 225) * ns; d[i + 2] = d[i + 2] * (1 - ns) + v * 80 * ns; }
      x.putImageData(id, 0, 0); }
    x.globalAlpha = Math.max(ns, .25); txt('● REC', 6, 4, Math.floor(re / 500) % 2 ? '#ff3030' : '#7a1010'); txt(tc(re), LW - 106, portrait ? 22 : 4, '#d8ffe0');
    x.globalAlpha = ns; if (Math.floor(re / 350) % 2) txt('NIGHTSHOT', 6, LH - 20, '#b6ffc8'); x.globalAlpha = 1; screenT.needsUpdate = true; };
  const screenT = P.tex(lcdC);
  let finished = false, ucisz = () => {}, t0 = null, start = 0;
  const end = () => { if (finished) return; finished = true; if (performance.now() - start < 4900) ucisz(.3);   // pominięcie (Esc, klik)
    arrive(); ov.classList.add('out'); setTimeout(() => { ov.remove(); P.r.dispose(); hcBusy = false; done(); }, 450); window.removeEventListener('keydown', key); };
  const key = e => { if (e.key === 'Escape') end(); }; window.addEventListener('keydown', key); ov.addEventListener('click', end);
  if (RM) { setTimeout(end, 50); return; }
  loadPSX(P, assets.hc90e).then(cam => {
    const g = new THREE.Group(), inner = new THREE.Group(); inner.add(cam); inner.rotation.y = Math.PI; g.add(inner); P.scene.add(g);
    // ekran LCD jako płaszczyzna w miejscu wyświetlacza modelu
    const scr = new THREE.Mesh(new THREE.PlaneGeometry(.403, .216), new THREE.MeshBasicMaterial({ map: screenT, side: THREE.DoubleSide }));
    scr.position.set(.1925, -.127, .2045); scr.rotation.y = Math.PI; inner.add(scr);
    const glow = new THREE.PointLight(0x5dff8a, 0, 1.4); P.scene.add(glow); P.scene.add(new THREE.AmbientLight(0x6a7088, .05));
    const lcdW = new THREE.Vector3(-.19, -.127, -.203), camA = new THREE.Vector3(.05, .02, 1.9), camB = new THREE.Vector3(-.19, -.127, .14), camC = new THREE.Vector3(-.19, -.127, -.03);
    const OFF = 2.15;
    if (portrait) P.cam.up.set(1, 0, 0);                               // kamera obrócona o 90°: dłuższy bok LCD idzie w pionie
    loop(cv, 24, (t) => { if (finished) return; if (t0 === null) { t0 = t; start = performance.now(); ucisz = graj('kamera'); } const e = t - t0;
      const k1 = easeOut(clamp((e - 300) / 1300, 0, 1)), r = 1 - k1;
      g.position.set(r * OFF, -r * .05, 0); g.rotation.set(0, -r * .5, r * .05);
      const k2 = ease(clamp((e - 800) / 2900, 0, 1)), k3 = ease(clamp((e - 3700) / 1300, 0, 1));
      P.cam.position.lerpVectors(camA, camB, k2); if (k3 > 0) P.cam.position.lerpVectors(camB, camC, k3); P.cam.lookAt(lcdW);
      glow.intensity = .9 * Math.min(1, k1 * 1.4); glow.position.set(-.19 + r * OFF, -.12, .1);
      lcd(e, 1 - clamp((e - 3700) / 900, 0, 1));
      P.render();
      if (e > 5000) end();
    }, ZEGAR);
  }).catch(end);
}

/* ---------- telefon → kontakt: telefon wylatuje z karty, kamera najeżdża na ekran modelu, aż LCD wypełni okno (na telefonie: szerokość);
   na ekranie „HALO? / CZY TO...?" i fala krzyku z wyciętym KRZYK; LCD rozsypuje się w zielony szum, który zalewa stronę i odsłania kontakt ---------- */
let phBusy = false;
function phoneCall(assets, K, pickCv, pickObj, arrive, done, shown) {
  if (phBusy) return; phBusy = true;
  const ov = document.createElement('div'); ov.className = 'ph-ov'; ov.innerHTML = '<canvas></canvas><canvas></canvas><span class="hc-skip dos">[ Esc ] ' + (document.documentElement.lang === 'en' ? 'skip' : 'pomiń') + '</span>'; document.body.appendChild(ov);
  const [cv, c2] = ov.querySelectorAll('canvas'), W = innerWidth, H = innerHeight;
  const dv = W < 700 ? 2 : 3, P = ps1(cv, Math.ceil(W / dv), Math.ceil(H / dv), { alpha: 0 }); lights(P); P.cam.position.set(0, 0, 3); P.cam.lookAt(0, 0, 0);
  c2.width = W; c2.height = H; const x = c2.getContext('2d');
  const tc = document.createElement('canvas'); tc.width = 168; tc.height = 96; const tx = tc.getContext('2d', { willReadFrequently: true }), T = P.tex(tc);
  const keys = new THREE.PointLight(0x9dff7a, 0, 1.2); P.scene.add(keys);
  const Z = zKafelka(P, K, pickCv, cv, dv, phonePort() ? 70 : 75), s0 = Z.s0, p0 = Z.p0.clone(), R0 = new THREE.Euler();
  let finished = false, jumped = false, shownCb = false, t0 = null, o = null, scr = null, ucisz = () => {};
  const end = () => { if (finished) return; finished = true; if (!jumped) { ucisz(.3); arrive(); } ov.remove(); P.r.dispose(); removeEventListener('keydown', key); phBusy = false; done(); };
  const key = e => { if (e.key === 'Escape') end(); }; addEventListener('keydown', key); ov.addEventListener('click', end);
  const camT = new THREE.Vector3(), camN = new THREE.Vector3(), corner = new THREE.Vector3(), camA = new THREE.Vector3(0, 0, 3);
  // prostokąt ekranu na stronie (rzut rogów płaszczyzny LCD)
  const rectOf = () => { let a = [1e9, 1e9, -1e9, -1e9]; for (const [u, v] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { corner.set(u * 1.43, v * .91, 0); scr.localToWorld(corner); corner.project(P.cam);
    const X = (corner.x + 1) / 2 * W, Y = (1 - corner.y) / 2 * H; a = [Math.min(a[0], X), Math.min(a[1], Y), Math.max(a[2], X), Math.max(a[3], Y)]; } return a; };
  loadPSX(P, assets.phone).then(m => {
    m.rotation.set(Math.PI / 2, 0, -Math.PI / 2, 'ZYX');
    // ekran w pliku: x od −2,35 do −0,53 (góra telefonu ku −X), z od −1,42 do 1,44, tuż nad przednią ścianką (y = 1)
    scr = new THREE.Mesh(new THREE.PlaneGeometry(2.86, 1.82), new THREE.MeshBasicMaterial({ map: T, transparent: true, opacity: 0 }));
    scr.position.set(-1.44, 1.015, .01); scr.rotation.set(-Math.PI / 2, Math.PI / 2, 0, 'YXZ'); m.add(scr);
    o = fit(m, 1.1); P.scene.add(o);
  }).catch(end);
  loop(cv, 30, t => { if (finished || !o) return; if (t0 === null) { t0 = t; ucisz = graj('telefon'); R0.copy(pickObj.rotation); p0.addScaledVector(pickObj.position, s0); } const e = t - t0, lt = e - 500;
    const k1 = ease(clamp(e / 1000, 0, 1)), ring = e < 900 ? Math.sin(e / 18) * .1 * (1 - e / 900) : 0;
    o.position.lerpVectors(p0, new THREE.Vector3(0, 0, 0), k1); o.scale.setScalar(s0 + (1 - s0) * k1); o.rotation.set(R0.x * (1 - k1), R0.y * (1 - k1) + ring, R0.z * (1 - k1) + ring * .5); scr.material.opacity = Math.min(1, Math.floor(e / 70) / 4);   // z leżącego na boku podnosi się do pionu
    keys.intensity = e < 1400 ? (.6 + .4 * Math.sin(e / 50)) * 1.2 * Math.min(1, e / 300) : 0; keys.position.set(o.position.x, o.position.y - .25, .5);
    // kamera: z (0,0,3) na oś ekranu, w takiej odległości, żeby LCD zmieścił się w oknie (94%)
    o.updateMatrixWorld(true); scr.getWorldPosition(camT); camN.set(0, 0, 1).applyQuaternion(scr.getWorldQuaternion(new THREE.Quaternion()));
    const sw = 2.86 * scr.getWorldScale(corner).x, sh = 1.82 * corner.y, tn = Math.tan(17.5 * Math.PI / 180), d = Math.max(sh / (2 * tn * .94), sw / (2 * tn * (W / H) * .94));
    const k2 = ease(clamp((e - 900) / 1700, 0, 1)); P.cam.position.lerpVectors(camA, camT.clone().addScaledVector(camN, d), k2); P.cam.lookAt(new THREE.Vector3().lerpVectors(new THREE.Vector3(), camT, k2));
    const st = drawLCD(tx, lt, 0, 0, 168, 96); T.needsUpdate = true;
    const sx = (Math.random() - .5) * st.shake * 6, sy = (Math.random() - .5) * st.shake * 6; cv.style.transform = c2.style.transform = `translate(${sx | 0}px,${sy | 0}px)`;
    Z.set(k1, e); P.render(); if (!shownCb) { shownCb = true; shown(); } x.clearRect(0, 0, W, H);
    // od 2 s nad modelem ostry obraz LCD w pełnej rozdzielczości, dokładnie w rzucie ekranu
    const a2 = clamp((e - 2000) / 400, 0, 1); if (a2 > 0) { const [rx, ry, rx1, ry1] = rectOf(); x.fillStyle = `rgba(4,6,10,${.55 * a2})`; x.fillRect(0, 0, W, ry); x.fillRect(0, ry1, W, H - ry1); x.fillRect(0, ry, rx, ry1 - ry); x.fillRect(rx1, ry, W - rx1, ry1 - ry);   // obudowa przygasa, uwaga na ekranie
      x.globalAlpha = a2; drawLCD(x, lt, rx, ry, rx1 - rx, ry1 - ry); x.globalAlpha = 1;
      // szum wylewa się z ekranu na całą stronę (kratka jak piksele LCD), przy pełnym zalaniu skok do kontaktu, potem szum rzednie
      const z = (lt - T_NOISE) / 1000, cs = Math.max(4, Math.round((rx1 - rx) / 84)), cx0 = (rx + rx1) / 2, cy0 = (ry + ry1) / 2, R = Math.hypot(W, H) * .7;
      if (z > 0) { const out = z > 1.25 ? (z - 1.25) / .7 : 0, f = Math.floor(t / 70);
        for (let yy = 0; yy < H; yy += cs) for (let xx = 0; xx < W; xx += cs) { const dd = Math.hypot(xx - cx0, (yy - cy0) * 1.3) / R, gx = xx / cs | 0, gy = yy / cs | 0;
          if (bay(gx, gy) > z * 1.5 - dd || bay(gx + 1, gy + 2) < out * 1.2) continue; const v = hash(gx, gy, f); x.fillStyle = v < .45 ? '#16201a' : v < .8 ? '#6f9a5e' : '#a8cc8c'; x.fillRect(xx, yy, cs - 1, cs - 1); }
        // rozpuszczanie: ten sam wzór (próg Bayera na blokach) wycina wszystko, co jest na płótnie, czyli także obraz LCD wypełniony szumem i przyciemnienie wokół niego,
        // więc sekcja kontaktu odsłania się stopniowo; wcześniej rzedły tylko dodatkowe bloki szumu, a LCD znikał w jednej klatce przy końcu
        if (out > 0) { x.globalCompositeOperation = 'destination-out'; x.fillStyle = '#000';
          for (let yy = 0; yy < H; yy += cs) for (let xx = 0; xx < W; xx += cs) if (bay((xx / cs | 0) + 1, (yy / cs | 0) + 2) < out * 1.2) x.fillRect(xx, yy, cs, cs);
          x.globalCompositeOperation = 'source-over'; }
        if (z > 1.1 && !jumped) { jumped = true; cv.style.visibility = 'hidden'; arrive(); }
        if (out >= .85) end(); } }
  }, ZEGAR);
}

/* ---------- nagłówki person: nazwa to niskorozdzielcza, miękka tekstura (mapowanie afiniczne, przyciąganie wierzchołków do pikseli) na wstążce
   z 8 wielokątów; przez wstążkę biegnie fala i skręt, a z tyłu ciągnie się smuga ruchu. Fala żyje, dopóki maska jest obudzona (najechanie);
   przy wejściu słowo wynurza się z ciemności jako pognieciona kreska i prostuje się, przy wyjściu znowu zwija się i gaśnie. ---------- */
const TITLE_COL = [[200, 240, 255], [255, 200, 235], [255, 186, 194]];   // Stoir: blady róż krwi (pasuje do bordowego nieba), dawniej żółty
export function initPersonaTitles(parts) {
  if (RM) return () => {};
  const PW = 6.4, PH = PW * 28 / 128 * 1.1, NX = 6, tri = a => 2 / Math.PI * Math.asin(Math.sin(a)), Q = ms => Math.floor(ms / 90) * 90, ss = x => { x = clamp(x, 0, 1); return x * x * (3 - 2 * x); }, L = new THREE.Vector3(-.4, .5, 1).normalize();
  const stops = [];
  parts.forEach((el, i) => {
    const name = el.dataset.name, h = el.querySelector('h3'); if (!name || !h) return;
    const cv = document.createElement('canvas'); cv.className = 'kp-title'; cv.setAttribute('aria-hidden', 'true'); const box = el.querySelector('.kp-nm'); if (box) box.appendChild(cv); else el.insertBefore(cv, h); h.classList.add('kp-gl');   // wstążka stoi pod maską
    const r = sharedRenderer(cv); r.setClearColor(0x000000, 0); r.autoClear = false;
    const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(30, 3, .1, 50); cam.position.set(0, 0, 7); cam.lookAt(0, 0, 0);
    const res = new THREE.Vector2(1, 1), tint = new THREE.Vector3(...TITLE_COL[i % 3].map(v => v / 255)), gain = { value: 0 };
    const geo = new THREE.PlaneGeometry(1, 1, NX, 1); geo.setAttribute('color', new THREE.BufferAttribute(new Float32Array(geo.attributes.position.count * 3), 3));
    const base = geo.attributes.position.array.slice();
    const mat = new THREE.ShaderMaterial({ uniforms: { map: { value: null }, tint: { value: tint }, gain, res: { value: res } }, side: THREE.DoubleSide, transparent: true, depthTest: false, depthWrite: false, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneFactor, blendSrcAlpha: THREE.OneFactor, blendDstAlpha: THREE.OneFactor,
      vertexShader: `uniform vec2 res; varying vec3 vUW; varying vec3 vCol; attribute vec3 color;
        void main(){ vec4 p = projectionMatrix * modelViewMatrix * vec4(position,1.0); vec2 n = p.xy / p.w; n = floor(n * res * .5 + .5) / (res * .5); gl_Position = vec4(n * p.w, p.z, p.w); vUW = vec3(uv * p.w, p.w); vCol = color; }`,
      fragmentShader: `uniform sampler2D map; uniform vec3 tint; uniform float gain; varying vec3 vUW; varying vec3 vCol;
        void main(){ vec2 uv = vUW.xy / vUW.z; vec4 t = texture2D(map, uv); vec3 c = min(vec3(1.0), t.rgb * t.a * tint * vCol * gain); gl_FragColor = vec4(c, max(c.r, max(c.g, c.b))); }` });   // addytywnie, alfa = jasność (premultiplied), tło strony prześwituje
    scene.add(new THREE.Mesh(geo, mat));
    const paint = () => { const c = document.createElement('canvas'); c.width = 192; c.height = 42; const x = c.getContext('2d', { willReadFrequently: true }); x.textAlign = 'center'; x.textBaseline = 'middle';
      let fs = 34; x.font = fs + 'px "Special Elite K"'; const mw = x.measureText(name).width; if (mw > 178) { fs = Math.floor(fs * 178 / mw); x.font = fs + 'px "Special Elite K"'; }   // tekstura 192×42: czytelniejsze litery niż 128×28
      x.lineJoin = 'round'; x.fillStyle = '#fff'; x.fillText(name, 96, 22); x.strokeStyle = '#fff'; x.lineWidth = 1.8; x.strokeText(name, 96, 22);
      const t = zapas(new THREE.CanvasTexture(c)); t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearFilter; t.generateMipmaps = false; mat.uniforms.map.value = t; };
    (document.fonts && document.fonts.load ? document.fonts.load('34px "Special Elite K"') : Promise.resolve()).then(paint, paint);
    // rozdzielczość: ~1/3 rozmiaru na ekranie, kamera tak, by wstążka wypełniała szerokość
    const size = () => { const w = Math.max(60, Math.round(cv.clientWidth / 2.3)), hh = Math.max(20, Math.round(cv.clientHeight / 2.3)); r.setSize(w, hh, false);   /* piksel ~2,3 px ekranu (wcześniej 3: litery zlewały się) */ res.set(w, hh); cam.aspect = w / hh;
      cam.fov = 2 * Math.atan(PW * 1.12 / cam.aspect / 2 / 7) * 180 / Math.PI; cam.updateProjectionMatrix(); };
    size(); const ro = new ResizeObserver(size); ro.observe(cv);
    const shape = (t, am) => { const pos = geo.attributes.position, col = geo.attributes.color, tt = t / 1000, k = i;
      const sp = [1.25, .95, .75][k], amp = [.8, 1.1, .9][k];                       // lękowa: nerwowa i szybka, wyluzowana: szeroka, poważna: ciężka
      for (let v = 0; v < pos.count; v++) { const X = (base[v * 3] + 0) * PW, Y = base[v * 3 + 1] * PH;
        // fala trójkątna (ostre załamania między wielokątami) zamiast sinusoidy
        const tw = tri(X * 1.9 - tt * 1.5 * sp) * 1.5 * am * amp, yy = tri(X * 2.1 - tt * 1.9 * sp) * .62 * am * amp, zz = tri(X * 1.3 - tt * 1.3 * sp + 1.6) * 1.2 * am * amp + X * .3;
        pos.setXYZ(v, X, yy + Y * Math.cos(tw), zz + Y * Math.sin(tw)); }
      geo.computeVertexNormals(); const n = geo.attributes.normal;
      for (let v = 0; v < pos.count; v++) { let nx = n.getX(v), ny = n.getY(v), nz = n.getZ(v); if (nz < 0) { nx = -nx; ny = -ny; nz = -nz; } const b = Math.min(1, .35 + Math.max(0, nx * L.x + ny * L.y + nz * L.z) * .75); col.setXYZ(v, b, b, b); }
      pos.needsUpdate = true; col.needsUpdate = true; };
    let life = 0, cleared = true;
    loop(cv, 24, (t, d) => {
      const on = TITLE_ON.on && !!TITLE_ON.hot[i]; life = clamp(life + (on ? d / 450 : -d / 600), 0, 1);   // imię wynurza się tylko nad obudzoną maską i gaśnie, gdy kursor odejdzie
      if (life <= 0.002 || !mat.uniforms.map.value) { if (!cleared) { r.clear(); cleared = true; } return; }
      cleared = false; r.clear(); const cr = 1 + 1.6 * (1 - ss(life)), g = ss(life);
      cam.position.x = Math.sin(t / 2600) * .35; cam.position.y = Math.sin(t / 3300) * .15; cam.lookAt(0, 0, 0);
      for (const [dt, a] of [[450, .06], [360, .1], [270, .16], [180, .25], [90, .42], [0, 1]]) { shape(Q(Math.max(0, t - dt)), .62 * cr); gain.value = g * a * (a < 1 ? 1.4 : .95); r.render(scene, cam); }   // ruch skokowy (~11 kl./s) i wielokrotne echo: sześć kopii w czasie, coraz słabszych
    });
    stops.push(() => { ro.disconnect(); r.dispose(); cv.remove(); h.classList.remove('kp-gl'); });
  });
  return () => stops.forEach(f => f());
}
