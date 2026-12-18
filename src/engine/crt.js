// filtr kineskopu CRT dla filmu w telewizorze (sekcja muzyki): film jest nałożony wprost, a na nim lekki efekt starego telewizora.
// Jeden przebieg przez wspólny renderer z glbudget (bez nowego kontekstu WebGL): wypukłe szkło, delikatne linie obrazu, słaba kratka luminoforów
// (tylko po powiększeniu telewizora, w pokoju przeskalowana kratka dawała mory), poświata jasnych miejsc, lekki rozjazd kolorów, ciemne rogi, ziarno i migotanie.
// Wcześniejsza wersja (sygnał NTSC, wiązka, pełna maska szczelinowa) zasłaniała film gęstymi kropkami, więc autor poprosił o prosty filtr.
import * as THREE from 'three';
import { sharedRenderer } from './glbudget';

export const CRT = { lines: .22, mask: .12, glow: .35, noise: .03 };   // siła efektów (0 = brak)

const VERT = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }';
const FRAG = `
precision highp float;
uniform sampler2D vid; uniform vec2 res; uniform float t, vA, sharp, cz, lines, mask, glow, noise;
varying vec2 vUv;
float hash(vec3 p) { p = fract(p * vec3(.1031, .1030, .0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y) * p.z); }
vec3 src(vec2 p) {                                    // ekran 4:3 wypełniony filmem, boki panoramicznego obrazu przycięte
  vec2 q = p; float sA = 4. / 3.;
  if (vA > sA) q.x = (p.x - .5) * sA / vA + .5; else q.y = (p.y - .5) * vA / sA + .5;
  return texture2D(vid, vec2(clamp(q.x, 0., 1.), 1. - clamp(q.y, 0., 1.))).rgb;
}
void main() {
  vec2 uv = vUv * 2. - 1.; uv += uv * (uv.yx * uv.yx) * vec2(.03, .04) * mix(.3, 1., cz); uv = uv * .5 + .5;   // wypukłe szkło; w pokoju słabiej (ekran stoi tam w perspektywie i wyginał się za mocno)
  vec2 e = min(uv, 1. - uv); float edge = smoothstep(0., .006, e.x) * smoothstep(0., .008, e.y);
  if (edge <= 0.) { gl_FragColor = vec4(0., 0., 0., 1.); return; }
  float dx = 1.3 / 900.;                              // przesunięcie stałe względem ekranu (nie zależy od rozdzielczości płótna)
  vec3 c = vec3(src(uv + vec2(dx, 0.)).r, src(uv).g, src(uv - vec2(dx, 0.)).b);   // lekki rozjazd kolorów
  vec3 g = vec3(0.);                                  // poświata: rozmyte jasne miejsca
  for (int i = 0; i < 8; i++) { float a = float(i) * .785398; g += src(uv + vec2(cos(a), sin(a)) * vec2(.012, .016)); }
  g /= 8.; c += max(g - .45, 0.) * glow;
  vec2 fc = gl_FragCoord.xy;
  float sl = .5 + .5 * cos(uv.y * 480. * 3.1415927);   // linie obrazu (240 linii), słabsze w jasnych miejscach
  float ls = lines * smoothstep(1.6, 2.6, res.y / 240.);   // przy małym płótnie (pokój) linie dawały pasy mory, więc gasną
  c *= 1. - ls * (1. - sl) * (1. - .5 * dot(c, vec3(.33)));
  float ch = mod(floor(fc.x / max(1., floor(res.x / 600.))), 3.);   // pionowe paski R, G, B (tylko po powiększeniu)
  vec3 m = vec3(ch < .5 ? 1. : 0., ch > .5 && ch < 1.5 ? 1. : 0., ch > 1.5 ? 1. : 0.);
  c *= mix(vec3(1.), .7 + .6 * m, mask * sharp);
  c *= 1.06 * (.985 + .015 * hash(vec3(floor(t / 40.), 1., 2.)));   // migotanie klatek
  c += (hash(vec3(fc, floor(t / 40.))) - .5) * noise;              // ziarno
  vec2 v = uv * (1. - uv); c *= pow(clamp(v.x * v.y * 18., 0., 1.), .25) * edge;   // ciemne rogi
  gl_FragColor = vec4(clamp(c, 0., 1.), 1.);
}`;

export function crtScreen(canvas) {
  const out = sharedRenderer(canvas), cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), geo = new THREE.PlaneGeometry(2, 2);
  const u = { vid: { value: null }, res: { value: new THREE.Vector2(1, 1) }, t: { value: 0 }, vA: { value: 16 / 9 }, sharp: { value: 0 }, cz: { value: 0 },
    lines: { value: CRT.lines }, mask: { value: CRT.mask }, glow: { value: CRT.glow }, noise: { value: CRT.noise } };
  const mat = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms: u, depthTest: false, depthWrite: false }), sc = new THREE.Scene();
  sc.add(new THREE.Mesh(geo, mat));
  let tex = null, vid = null, W = 0;
  return {
    // video: element <video>, t: czas w ms, px: szerokość ekranu na stronie w px urządzenia, sharp: telewizor powiększony (ekran na wprost), zoom: postęp najazdu kamery 0–1 (płynna zmiana wypukłości)
    draw(video, t, px, sharp, zoom = sharp ? 1 : 0) {
      if (video !== vid) { if (tex) tex.dispose(); vid = video; tex = new THREE.Texture(video); tex.minFilter = tex.magFilter = THREE.LinearFilter; tex.generateMipmaps = false; tex.flipY = false; u.vid.value = tex; }
      if (video.readyState < 2) return false;
      const w = sharp ? Math.max(192, Math.min(2048, Math.round(px))) : Math.max(192, Math.round(px * .5 / 48) * 48);   // w pokoju pół rozdzielczości
      if (w !== W) { W = w; const H = Math.round(W * 3 / 4); out.setSize(W, H); canvas.style.width = '192px'; canvas.style.height = '144px'; u.res.value.set(W, H); }
      tex.needsUpdate = true;
      u.t.value = t; u.vA.value = (video.videoWidth || 16) / (video.videoHeight || 9); u.sharp.value = sharp ? 1 : 0; u.cz.value = Math.max(0, Math.min(1, zoom));
      u.lines.value = CRT.lines; u.mask.value = CRT.mask; u.glow.value = CRT.glow; u.noise.value = CRT.noise;
      out.render(sc, cam); return true;
    },
    dispose() { if (tex) tex.dispose(); mat.dispose(); geo.dispose(); },
  };
}
