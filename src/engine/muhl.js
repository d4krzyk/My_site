// podświetlenie klikanych przedmiotów w pokoju muzyki (kaseta, pilot) w stylu PS1: biały obrys 1–2 px, wokół niego rzadka poświata z ditherem Bayera
// i delikatna plama światła na dywanie. Obrys to „pogrubiona” kopia siatki rysowana od tyłu (rozdęta od środka obwiedni o stałą odległość),
// z tym samym przyciąganiem wierzchołków do pikseli co reszta sceny; rysuje się w tej samej scenie (bez nowego kontekstu WebGL).
import { zapas } from '../../public/krzyk/anxtan/zapas.js';
import * as THREE from 'three';

const VS = `
uniform vec3 uC; uniform float uW; uniform vec2 uSnap;
void main(){
  vec4 w = modelMatrix * vec4(position, 1.);
  vec3 d = w.xyz - uC; w.xyz += d / max(length(d), 1e-4) * uW;
  vec4 p = projectionMatrix * viewMatrix * w; p.xy = floor(p.xy / p.w * uSnap) / uSnap * p.w; gl_Position = p;
}`;
const FS = `
uniform vec3 uCol; uniform float uA;
float b2(vec2 a){ a = floor(a); return fract(dot(a, vec2(.5, a.y * .75))); }
float b4(vec2 a){ return b2(.5 * a) * .25 + b2(a); }
void main(){ if (b4(gl_FragCoord.xy) > uA) discard; gl_FragColor = vec4(uCol, 1.); }   // gęstość ditheru = siła
`;

// skaczący znacznik ▼ nad przedmiotem (pikselowa tekstura)
const CARET = ['#######', '.#####.', '..###..', '...#...'];
const caretTex = () => { const c = document.createElement('canvas'); c.width = 7; c.height = 4; const x = c.getContext('2d', { willReadFrequently: true }); x.fillStyle = '#cfeeff';
  CARET.forEach((r, j) => [...r].forEach((ch, i) => { if (ch === '#') x.fillRect(i, j, 1, 1); }));
  const t = zapas(new THREE.CanvasTexture(c)); t.magFilter = t.minFilter = THREE.NearestFilter; t.generateMipmaps = false; return t; };

export function makeHL({ scene, lay, disc, still = false }) {
  const cTex = caretTex();
  const snap = new THREE.Vector2(lay.w / 2.5, lay.h / 2.5);
  const mk = (w, col) => new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: FS, transparent: true, depthWrite: false, side: THREE.BackSide,
    uniforms: { uC: { value: new THREE.Vector3() }, uW: { value: w }, uSnap: { value: snap }, uCol: { value: new THREE.Color(col) }, uA: { value: 0 } } });
  const items = [];
  // obj: model, który podświetlamy (pilot bez przycisków)
  const add = (name, obj) => {
    const meshes = []; obj.traverse(m => { if (m.isMesh) meshes.push(m); });
    const layer = mat => ({ mat, ms: meshes.map(m => { const c = new THREE.Mesh(m.geometry, mat); c.renderOrder = 5; c.frustumCulled = false; c.visible = false; m.add(c); return c; }) });
    const halo = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: disc, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, color: 0xcfe0ff, opacity: 0 }));
    halo.rotation.x = -Math.PI / 2; halo.visible = false; scene.add(halo);
    const caret = new THREE.Sprite(new THREE.SpriteMaterial({ map: cTex, transparent: true, depthTest: false, opacity: 0 })); caret.renderOrder = 9; caret.visible = false; scene.add(caret);
    items.push({ name, obj, line: layer(mk(.005, 0xf4f8ff)), glow: layer(mk(.016, 0xbfd6ff)), halo, caret, cv: 0, ct: -1, box: new THREE.Box3(), c: new THREE.Vector3(), sz: new THREE.Vector3() });
  };
  const show = (l, v) => l.ms.forEach(m => (m.visible = v));
  // k: {nazwa: siła obrysu 0..1}, m: {nazwa: czy pokazać znacznik ▼}, t: czas [ms], floorY: poziom podłogi; l: bieżący układ (rozdzielczość przyciągania)
  // znacznik stoi nad przedmiotem, dopóki go nie podświetlono; przy podświetleniu gaśnie skokami 10 kl./s (jak w PS1), a potem tak samo wraca
  const update = (k, m, t, floorY, l) => { snap.set(l.w / 2.5, l.h / 2.5);
    for (const it of items) { const s = k[it.name] || 0, on = s > .001 && !!it.obj.parent; show(it.line, on); show(it.glow, on); it.halo.visible = on;
      const tk = Math.floor(t / 100); if (tk !== it.ct) { it.ct = tk; const g = m[it.name] && s < .3 && it.obj.parent ? 1 : 0; it.cv += Math.sign(g - it.cv) * Math.min(.25, Math.abs(g - it.cv)); }
      if (!on && it.cv <= 0) { it.caret.visible = false; continue; }
      it.box.setFromObject(it.obj); it.box.getCenter(it.c); it.box.getSize(it.sz);
      it.caret.visible = it.cv > 0; it.caret.material.opacity = it.cv; const bob = !still && Math.floor(t / 180) % 4 >= 2 ? .012 : 0;   // podskok skokami, bez płynnego ruchu
      it.caret.scale.set(.035, .02, 1); it.caret.position.set(it.c.x, it.box.max.y + .055 + bob, it.c.z); if (!on) continue;
      it.line.mat.uniforms.uC.value.copy(it.c); it.glow.mat.uniforms.uC.value.copy(it.c); it.line.mat.uniforms.uA.value = .95 * s; it.glow.mat.uniforms.uA.value = .45 * s;
      it.halo.position.set(it.c.x, floorY + .003, it.c.z); it.halo.scale.setScalar(Math.max(it.sz.x, it.sz.z) * 1.6); it.halo.material.opacity = .32 * s; } };
  return { add, update };
}
