// filtr kineskopu CRT dla filmu z lokalnego pliku (telewizor w sekcji muzyki): własna implementacja w duchu wieloprzebiegowych shaderów CRT z RetroArch
// (układ przebiegów jak w presetach typu „guest advanced”: sygnał, poświata luminoforu, linearyzacja, glow, bloom, kineskop, rozjazd kolorów), bez kopiowania ich kodu.
// Przebiegi (wszystkie przez wspólny renderer z glbudget, bez nowego kontekstu WebGL):
//  1. sygnał NTSC + poświata (720×240, ping-pong): obraz koduje się jak sygnał kompozytowy (Y + I·cos φ + Q·sin φ, podnośna 4 próbki na okres,
//     faza odwraca się co linię i co klatkę) z szumem w.cz., a potem dekoduje filtrami: luma przez filtr wycinający podnośną (miększa), chroma przez
//     demodulację i szeroki dolnoprzepustowy (kolor rozlewa się na boki); przy drobnych wzorach luma przecieka w kolor (tęczowe smugi), kolor w lumę
//     (pełzające kropki). Wynik w świetle liniowym (gamma 2,4); do tego poświata luminoforu: to, co świeciło w poprzedniej klatce, gaśnie powoli (R najdłużej);
//     Po dekodowaniu kolor idzie przez tablicę LUT (public/krzyk/crt-lut.png, robi ją scripts/crt-lut.py): barwy luminoforów Trinitron z bielą D93;
//  2–3. glow: rozmycie gaussa w poziomie i w pionie (400×300); 4–5. bloom: szersze rozmycie (200×150);
//  6. kineskop (na płótno): wiązka liniami jako gauss puchnący z jasnością osobno dla R, G, B z zachowaną energią, glow podnosi ciemne linie, maska
//     szczelinowa (triady przesunięte cegiełką, każdy luminofor świeci tylko swoją składową, przepalone rozlewają się na sąsiednie), bloom po masce,
//     rozjazd kolorów (R i B przesunięte względem G w poziomie i pionie), wypukłe szkło, ciemne rogi, ziarno szumu, migotanie i sunące pasmo.
// Kratkę luminoforów widać po powiększeniu telewizora (ekran na wprost): płótno ma wtedy rozdzielczość równą rozmiarowi ekranu w pikselach urządzenia
// (inaczej przeglądarka rozmywa maskę przy skalowaniu); w pokoju ekran stoi w perspektywie i przeskalowana kratka dawała szerokie pasy (mora),
// więc tam płótno ma pół rozdzielczości, a maska jest uśredniona. Bufory pośrednie są 8-bitowe i trzymają pierwiastek ze światła liniowego (mniej pasm w cieniach).
// Działa tylko dla plików z tej samej domeny (z ramki YouTube nie da się wziąć pikseli).
import * as THREE from 'three';
import { sharedRenderer, sharedGL } from './glbudget';

export const CRT = { lut: 1, ntsc: 1, noise: .26, bloom: .5, glow: .12, afterglow: 1 };   // ustawienia (szum i bloom jak w presecie autora)
const NW = 720, NL = 240, GW = 400, GH = 300, BW = 200, BH = 150;

const VERT = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }';
const HASH = 'float hash(vec3 p) { p = fract(p * vec3(.1031, .1030, .0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y) * p.z); }';

const F_NTSC = `
precision highp float;
uniform sampler2D vid, prev, lut; uniform float vA, fr, ntsc, noise, ag, useLut;
varying vec2 vUv;
${HASH}
const mat3 YIQ = mat3(.299, .596, .211, .587, -.274, -.523, .114, -.322, .312);
const mat3 RGB = mat3(1., 1., 1., .956, -.272, -1.106, .621, -.647, 1.703);
vec3 src(vec2 p) {                                    // ekran 4:3 wypełniony filmem, boki panoramicznego obrazu przycięte
  vec2 q = p; float sA = 4. / 3.;
  if (vA > sA) q.x = (p.x - .5) * sA / vA + .5; else q.y = (p.y - .5) * vA / sA + .5;
  if (q.x < 0. || q.x > 1. || q.y < 0. || q.y > 1.) return vec3(0.);
  return texture2D(vid, vec2(q.x, 1. - q.y)).rgb;
}
vec3 grade(vec3 c) {                                  // tablica koloru 32×32×32 (pasek 1024×32): barwy luminoforów kineskopu, interpolacja między kafelkami niebieskiego
  c = clamp(c, 0., 1.); float b = c.b * 31., b0 = floor(b), b1 = min(b0 + 1., 31.);
  vec2 p = vec2((c.r * 31. + .5) / 1024., (c.g * 31. + .5) / 32.);
  return mix(texture2D(lut, vec2(p.x + b0 / 32., p.y)).rgb, texture2D(lut, vec2(p.x + b1 / 32., p.y)).rgb, b - b0);
}
float phase(float i, float ln) { return i * 1.5707963 + ln * 3.1415927 + fr * 3.1415927; }
float sig(float i, float ln) {                        // próbka sygnału kompozytowego
  vec3 c = YIQ * src(vec2((i + .5) / ${NW}., (ln + .5) / ${NL}.)); float ph = phase(i, ln);
  return c.x + c.y * cos(ph) + c.z * sin(ph) + (hash(vec3(i, ln, fr)) - .5) * noise * .12;
}
void main() {
  float i = floor(vUv.x * ${NW}.), ln = floor(vUv.y * ${NL}.);
  vec3 rgb;
  if (ntsc < .5) rgb = src(vUv) + (hash(vec3(i, ln, fr)) - .5) * noise * .08;
  else {
    float Y = 0., I = 0., Q = 0., ws = 0.;
    for (int k = -8; k <= 8; k++) {
      float fk = float(k), s = sig(i + fk, ln), ph = phase(i + fk, ln), w = exp(-fk * fk / 18.);
      I += s * 2. * cos(ph) * w; Q += s * 2. * sin(ph) * w; ws += w;
      if (k >= -2 && k <= 2) Y += s * (abs(fk) > 1.5 ? .125 : .25);   // filtr wycinający podnośną (suma po pełnym okresie)
    }
    rgb = RGB * vec3(Y, I / ws, Q / ws);
  }
  if (useLut > .5) rgb = grade(rgb);
  vec3 lin = pow(clamp(rgb, 0., 1.), vec3(2.4));
  vec3 pv = texture2D(prev, vUv).rgb; lin = max(lin, pv * pv * vec3(.34, .27, .22) * ag);   // poświata luminoforu
  gl_FragColor = vec4(sqrt(lin), 1.);
}`;

const F_BLUR = `
precision highp float;
uniform sampler2D src; uniform vec2 dir; uniform float sg;
varying vec2 vUv;
void main() {
  vec3 a = vec3(0.); float ws = 0.;
  for (int k = -7; k <= 7; k++) { float fk = float(k), w = exp(-fk * fk / (2. * sg * sg)); vec3 c = texture2D(src, vUv + dir * fk).rgb; a += c * c * w; ws += w; }
  gl_FragColor = vec4(sqrt(a / ws), 1.);
}`;

const F_CRT = `
precision highp float;
uniform sampler2D sig, glw, blm; uniform vec2 res; uniform float t, S, L, mk, glow, bloom, noise;
varying vec2 vUv;
${HASH}
vec3 lin(sampler2D s, vec2 p) { vec3 c = texture2D(s, p).rgb; return c * c; }
vec3 row(vec2 p) {                                    // jedna linia obrazu: wiązka w poziomie jako ostry gauss po pikselach sygnału, glow podnosi ciemne miejsca
  float px = 2. / ${NW}., x = p.x / px - .5, x0 = floor(x), fx = x - x0;
  vec3 a = vec3(0.), lo = vec3(9.), hi = vec3(0.); float ws = 0.;
  for (int k = -2; k <= 3; k++) {                     // 6 próbek, waga gaussa pomniejszona o próg (ostrzej), skrajne mogą być ujemne
    float fk = float(k), d = fk - fx, w = exp2(-4.5 * d * d) - .04;
    vec3 c = lin(sig, vec2((x0 + fk + .5) * px, p.y));
    if (k >= -1 && k <= 2) { lo = min(lo, c); hi = max(hi, c); }
    a += c * w; ws += w;
  }
  vec3 c = clamp(a / ws, lo, hi);                     // bez obwódek (ringing) wokół ostrych krawędzi
  return c + lin(glw, p) * glow;
}
vec3 beam(vec3 c, float dist) {                       // profil wiązki: szerokość rośnie z jasnością (nasycone składowe węższe), całka = c
  float mx = max(max(c.r, c.g), c.b) + 1e-5;
  vec3 w = mix(vec3(.2), vec3(.48), sqrt(clamp(c, 0., 1.))) * mix(vec3(.82), vec3(1.), c / mx);
  return c * exp(-dist * dist / (w * w)) / (w * 1.7725);
}
vec3 scan(vec2 uv, float lines) {
  float ly = uv.y * lines - .5, l0 = floor(ly), f = ly - l0;
  return beam(row(vec2(uv.x, (l0 + .5) / lines)), f) + beam(row(vec2(uv.x, (l0 + 1.5) / lines)), 1. - f);
}
void main() {
  vec2 uv = vUv * 2. - 1.; uv += uv * (uv.yx * uv.yx) * vec2(.04, .055); uv = uv * .5 + .5;   // wypukłe szkło
  vec2 e = min(uv, 1. - uv); float edge = smoothstep(0., .006, e.x) * smoothstep(0., .008, e.y);
  if (edge <= 0.) { gl_FragColor = vec4(0., 0., 0., 1.); return; }
  float lines = res.y / L;
  vec2 dc = vec2(1.1 / ${NW}., .12 / lines);           // rozjazd kolorów: R i B obok G
  vec3 c = vec3(scan(uv + dc, lines).r, scan(uv, lines).g, scan(uv - dc, lines).b);
  vec2 fc = gl_FragCoord.xy; float col = floor(fc.x / S), tri = floor(col / 3.), ch = col - tri * 3.;
  float cy = mod(fc.y + mod(tri, 2.) * floor(L * .5), L), gap = cy < (L > 3.5 ? S : 0.) ? .18 : 1.;
  vec3 m = vec3(ch < .5 ? 1. : 0., ch > .5 && ch < 1.5 ? 1. : 0., ch > 1.5 ? 1. : 0.);
  vec3 mask = mix(vec3(.035), vec3(1.), m) * gap;
  float mE = (1. + 2. * .035) / 3. * (L > 3.5 ? (1. - S / L * .82) : 1.);
  mask = mix(vec3(mE), mask, mk);                      // w pokoju (ekran w perspektywie) maska uśredniona, bo przeskalowana kratka dawała mory
  vec3 o = c * mask / mE;
  float ex = max(max(o.r, o.g), o.b) - 1.; o += max(ex, 0.) * .3 * (1. - m) * gap * mk;   // przepalone luminofory rozlewają się na sąsiednie
  o += lin(blm, uv) * bloom * .32 + c * .02;            // bloom (światło rozproszone w szkle) po masce
  o *= 1.22 * (.975 + .025 * hash(vec3(floor(t / 40.), 1., 2.)));   // jasność i migotanie klatek
  o += (hash(vec3(fc, floor(t / 40.))) - .5) * noise * .035;        // ziarno
  float band = fract(t / 7000.) * 1.4 - .2; o *= 1. + .06 * exp(-pow((uv.y - band) * 9., 2.));
  vec2 v = uv * (1. - uv); o *= pow(clamp(v.x * v.y * 15., 0., 1.), .28) * edge;
  gl_FragColor = vec4(pow(max(o, 0.), vec3(1. / 2.2)), 1.);
}`;

const rt = (w, h) => new THREE.WebGLRenderTarget(w, h, { minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter, format: THREE.RGBAFormat, depthBuffer: false, stencilBuffer: false });

export function crtScreen(canvas, lutUrl) {
  const out = sharedRenderer(canvas), cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), geo = new THREE.PlaneGeometry(2, 2);
  const pass = (frag, uniforms) => { const mat = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: frag, uniforms, depthTest: false, depthWrite: false }), sc = new THREE.Scene(); sc.add(new THREE.Mesh(geo, mat)); return { sc, mat, u: uniforms }; };
  const N = [rt(NW, NL), rt(NW, NL)], gH = rt(GW, NL), gV = rt(GW, GH), bH = rt(BW, NL), bV = rt(BW, BH);
  const pN = pass(F_NTSC, { vid: { value: null }, prev: { value: null }, vA: { value: 16 / 9 }, fr: { value: 0 }, ntsc: { value: 1 }, noise: { value: .26 }, ag: { value: 1 }, lut: { value: null }, useLut: { value: 0 } });
  if (lutUrl) new THREE.TextureLoader().load(lutUrl, t => { t.flipY = false; t.minFilter = t.magFilter = THREE.LinearFilter; t.generateMipmaps = false; t.needsUpdate = true; pN.u.lut.value = t; });
  const pB = pass(F_BLUR, { src: { value: null }, dir: { value: new THREE.Vector2() }, sg: { value: 2 } });
  const pC = pass(F_CRT, { sig: { value: null }, glw: { value: gV.texture }, blm: { value: bV.texture }, res: { value: new THREE.Vector2(1, 1) }, t: { value: 0 }, S: { value: 1 }, L: { value: 3 }, mk: { value: 0 },
    glow: { value: .12 }, bloom: { value: .5 }, noise: { value: .26 } });
  let tex = null, vid = null, W = 0, k = 0;
  const run = (gl, p, target) => { gl.setRenderTarget(target); gl.render(p.sc, cam); };
  const blurTo = (gl, from, to, dx, dy, sg) => { pB.u.src.value = from.texture; pB.u.dir.value.set(dx / from.width, dy / from.height); pB.u.sg.value = sg; run(gl, pB, to); };
  return {
    // video: element <video>, t: czas w ms, px: szerokość ekranu na stronie w px urządzenia, sharp: telewizor powiększony (ekran na wprost, piksel w piksel)
    draw(video, t, px, sharp) {
      if (video !== vid) { if (tex) tex.dispose(); vid = video; tex = new THREE.Texture(video); tex.minFilter = tex.magFilter = THREE.LinearFilter; tex.generateMipmaps = false; tex.flipY = false; pN.u.vid.value = tex; }
      if (video.readyState < 2) return false;
      const w = sharp ? Math.max(192, Math.min(2048, Math.round(px))) : Math.max(192, Math.round(px * .5 / 48) * 48);   // w pokoju i w trakcie najazdu kamery: pół rozdzielczości, zmiana rozmiaru skokami
      if (w !== W) { W = w; const S = sharp ? Math.max(1, Math.min(4, Math.round(W / 450))) : 1, L = S === 1 ? 3 : S * 2 + 1, H = Math.round(W * 3 / 4 / L) * L;
        out.setSize(W, H); canvas.style.width = '192px'; canvas.style.height = '144px'; pC.u.res.value.set(W, H); pC.u.S.value = S; pC.u.L.value = L; }
      const gl = sharedGL();
      tex.needsUpdate = true;
      pN.u.vA.value = (video.videoWidth || 16) / (video.videoHeight || 9); pN.u.fr.value = Math.floor(t / 40) % 2; pN.u.ntsc.value = CRT.ntsc; pN.u.noise.value = CRT.noise; pN.u.ag.value = CRT.afterglow; pN.u.useLut.value = CRT.lut && pN.u.lut.value ? 1 : 0;
      pN.u.prev.value = N[k].texture; k ^= 1; run(gl, pN, N[k]);                                     // 1. sygnał NTSC + poświata
      blurTo(gl, N[k], gH, 1, 0, 1.6); blurTo(gl, gH, gV, 0, 1, 1.6);                                 // 2–3. glow
      blurTo(gl, gV, bH, 1, 0, 3.2); blurTo(gl, bH, bV, 0, 1, 3.2);                                   // 4–5. bloom
      gl.setRenderTarget(null);
      pC.u.sig.value = N[k].texture; pC.u.t.value = t; pC.u.mk.value = sharp ? 1 : 0; pC.u.glow.value = CRT.glow; pC.u.bloom.value = CRT.bloom; pC.u.noise.value = CRT.noise;
      out.render(pC.sc, cam); return true;                                                           // 6. kineskop na płótno
    },
    dispose() { if (tex) tex.dispose(); [...N, gH, gV, bH, bV].forEach(r => r.dispose()); [pN, pB, pC].forEach(p => p.mat.dispose()); if (pN.u.lut.value) pN.u.lut.value.dispose(); geo.dispose(); },
  };
}
