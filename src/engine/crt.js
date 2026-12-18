// filtr kineskopu CRT dla filmu z lokalnego pliku (telewizor w sekcji muzyki), wzorowany na symulacjach CRT (CRT-Royale, Lottes), a nie na nakładce RGB.
// Wszystko liczy się w świetle liniowym (gamma kineskopu 2,4 na wejściu, 2,2 na wyjściu):
//  1. wiązka: obraz idzie liniami (scanlines); każda linia to gauss w pionie, którego szerokość rośnie z jasnością osobno dla R, G i B, a energia jest zachowana
//     (ciemne linie są cienkie i między nimi widać czerń, jasne puchną i zlewają się); w poziomie wiązka lekko rozmywa sąsiednie piksele filmu;
//  2. maska szczelinowa (slot mask jak w telewizorach): triady pionowych szczelin R, G, B, sąsiednie triady przesunięte o pół komórki (cegiełka),
//     cienkie poziome przerwy; każdy luminofor świeci tylko swoją składową (kolor „wsiąka” w luminofory, poza nimi prawie czerń), a jasność wraca
//     wzmocnieniem jak w prawdziwym kineskopie; przepalone składowe rozlewają się na sąsiednie luminofory (jasne miejsca bieleją);
//  3. szkło: poświata (halacja) światła rozproszonego w szkle wokół jasnych miejsc, lekka wypukłość, ciemniejsze rogi i zaokrąglone brzegi;
//  4. rozjazd kolorów (zbieżność), migotanie klatek i wolno sunące pasmo jaśniejszego obrazu.
// Kratkę luminoforów widać po powiększeniu telewizora (ekran na wprost): płótno ma wtedy rozdzielczość równą rozmiarowi ekranu na stronie w pikselach urządzenia (maska musi trafiać w piksele, inaczej przeglądarka ją rozmywa
// przy skalowaniu i wychodzi kolorowa mgiełka); w pokoju ekran stoi w perspektywie i przeskalowana kratka dawała szerokie pasy (mora), więc tam płótno ma pół rozdzielczości, maska jest uśredniona, a zostają linie wiązki, poświata i reszta; subpiksel ma 1–4 px urządzenia (ok. 150 triad na szerokość ekranu, żeby kratka luminoforów była widoczna jak na zbliżeniach kineskopu).
// Rysuje wspólny renderer (`sharedRenderer`), bez nowego kontekstu WebGL. Działa tylko dla plików z tej samej domeny (z ramki YouTube nie da się wziąć pikseli).
import * as THREE from 'three';
import { sharedRenderer } from './glbudget';

const FRAG = `
precision highp float;
uniform sampler2D tex; uniform vec2 res, src; uniform float vA, t, S, L, mk;
varying vec2 vUv;
vec3 smp(vec2 p) {                                    // ekran 4:3 wypełniony filmem, boki panoramicznego obrazu przycięte (pan & scan)
  vec2 q = p; float sA = 4. / 3.;
  if (vA > sA) q.x = (p.x - .5) * sA / vA + .5; else q.y = (p.y - .5) * vA / sA + .5;
  if (q.x < 0. || q.x > 1. || q.y < 0. || q.y > 1.) return vec3(0.);
  return pow(texture2D(tex, vec2(q.x, 1. - q.y)).rgb, vec3(2.4));
}
vec3 beamRow(float x, float y) {                      // jedna linia: wiązka w poziomie z rozjazdem kolorów
  float d = 1. / src.x, cv = d * .35;
  vec3 c;
  c.r = dot(vec3(smp(vec2(x + cv - d, y)).r, smp(vec2(x + cv, y)).r, smp(vec2(x + cv + d, y)).r), vec3(.22, .56, .22));
  c.g = dot(vec3(smp(vec2(x - d, y)).g, smp(vec2(x, y)).g, smp(vec2(x + d, y)).g), vec3(.22, .56, .22));
  c.b = dot(vec3(smp(vec2(x - cv - d, y)).b, smp(vec2(x - cv, y)).b, smp(vec2(x - cv + d, y)).b), vec3(.22, .56, .22));
  return c;
}
vec3 beam(vec3 c, float dist) {                       // profil wiązki: szerokość rośnie z jasnością, całka = c (zachowana energia)
  vec3 w = mix(vec3(.2), vec3(.48), sqrt(clamp(c, 0., 1.)));
  return c * exp(-dist * dist / (w * w)) / (w * 1.7725);
}
float hash(float n) { return fract(sin(n) * 43758.5453); }
void main() {
  vec2 uv = vUv * 2. - 1.; uv += uv * (uv.yx * uv.yx) * vec2(.04, .055); uv = uv * .5 + .5;   // wypukłe szkło
  vec2 e = min(uv, 1. - uv); float edge = smoothstep(0., .006, e.x) * smoothstep(0., .008, e.y);
  if (edge <= 0.) { gl_FragColor = vec4(0., 0., 0., 1.); return; }
  float lines = res.y / L, ly = uv.y * lines - .5, l0 = floor(ly), f = ly - l0;
  vec3 c0 = beamRow(uv.x, (l0 + .5) / lines), c1 = beamRow(uv.x, (l0 + 1.5) / lines);
  vec3 c = beam(c0, f) + beam(c1, 1. - f);
  // maska szczelinowa w pikselach płótna
  vec2 fc = gl_FragCoord.xy; float col = floor(fc.x / S), tri = floor(col / 3.), ch = col - tri * 3.;
  float cy = mod(fc.y + mod(tri, 2.) * floor(L * .5), L), gap = cy < (L > 3.5 ? S : 0.) ? .18 : 1.;
  vec3 m = vec3(ch < .5 ? 1. : 0., ch > .5 && ch < 1.5 ? 1. : 0., ch > 1.5 ? 1. : 0.);
  vec3 mask = mix(vec3(.035), vec3(1.), m) * gap;
  float mE = (1. + 2. * .035) / 3. * (L > 3.5 ? (1. - S / L * .82) : 1.);
  mask = mix(vec3(mE), mask, mk);                    // w pokoju (ekran w perspektywie) maska uśredniona, bo przeskalowana kratka dawała mory
  vec3 o = c * mask / mE;
  float ex = max(max(o.r, o.g), o.b) - 1.; o += max(ex, 0.) * .3 * (1. - m) * gap * mk;   // przepalone luminofory rozlewają się na sąsiednie
  // halacja: światło rozproszone w szkle (bez maski), szeroki i węższy pierścień
  vec3 h = vec3(0.); vec2 r1 = vec2(5., 4.) / src, r2 = vec2(11., 9.) / src;
  for (int i = 0; i < 8; i++) { float a = float(i) * .7854 + .39; vec2 dv = vec2(cos(a), sin(a)); h += smp(uv + dv * r1) * .6 + smp(uv + dv * r2) * .4; }
  h *= .125;
  o += h * .16 + c * .025;
  o *= 1.22 * (.975 + .025 * hash(floor(t / 40.)));   // jasność i migotanie klatek
  float band = fract(t / 7000.) * 1.4 - .2; o *= 1. + .06 * exp(-pow((uv.y - band) * 9., 2.));
  vec2 v = uv * (1. - uv); o *= pow(clamp(v.x * v.y * 15., 0., 1.), .28) * edge;
  gl_FragColor = vec4(pow(max(o, 0.), vec3(1. / 2.2)), 1.);
}`;
const VERT = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }';

export function crtScreen(canvas) {
  const r = sharedRenderer(canvas), scene = new THREE.Scene(), cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
  let tex = null, vid = null, W = 0;
  const mat = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, depthTest: false, depthWrite: false,
    uniforms: { tex: { value: null }, res: { value: new THREE.Vector2(1, 1) }, src: { value: new THREE.Vector2(360, 270) }, vA: { value: 16 / 9 }, t: { value: 0 }, S: { value: 1 }, L: { value: 3 }, mk: { value: 0 } } });
  scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mat));
  return {
    // video: element <video>, t: czas w ms, px: szerokość ekranu na stronie w px urządzenia, sharp: telewizor powiększony (ekran na wprost, piksel w piksel)
    draw(video, t, px, sharp) {
      if (video !== vid) { if (tex) tex.dispose(); vid = video; tex = new THREE.Texture(video); tex.minFilter = tex.magFilter = THREE.LinearFilter; tex.generateMipmaps = false; tex.flipY = false; mat.uniforms.tex.value = tex; }
      if (video.readyState < 2) return false;
      const w = sharp ? Math.max(192, Math.min(2048, Math.round(px))) : Math.max(192, Math.round(px * .5 / 48) * 48);   // w pokoju i w trakcie najazdu kamery: pół rozdzielczości, zmiana rozmiaru skokami
      if (w !== W) {   // płótno piksel w piksel z ekranem, inaczej skalowanie rozmywa maskę
        W = w; const S = sharp ? Math.max(1, Math.min(4, Math.round(W / 450))) : 1, L = S === 1 ? 3 : S * 2 + 1, H = Math.round(W * 3 / 4 / L) * L;
        r.setSize(W, H); canvas.style.width = '192px'; canvas.style.height = '144px';
        mat.uniforms.res.value.set(W, H); mat.uniforms.S.value = S; mat.uniforms.L.value = L; }
      const vw = video.videoWidth || 16, vh = video.videoHeight || 9; mat.uniforms.vA.value = vw / vh;
      mat.uniforms.src.value.set(vw / vh > 4 / 3 ? vh * 4 / 3 : vw, vw / vh > 4 / 3 ? vh : vw * 3 / 4);   // widoczne piksele filmu na ekranie 4:3
      tex.needsUpdate = true; mat.uniforms.t.value = t; mat.uniforms.mk.value = sharp ? 1 : 0;
      r.render(scene, cam); return true;
    },
    dispose() { if (tex) tex.dispose(); mat.dispose(); },
  };
}
