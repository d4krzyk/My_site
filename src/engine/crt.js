// filtr kineskopu CRT dla filmu w telewizorze (sekcja muzyki): film jest nałożony wprost, a na nim lekki efekt starego telewizora.
// Jeden przebieg przez wspólny renderer z glbudget (bez nowego kontekstu WebGL): wypukłe szkło, poświata jasnych miejsc, lekki rozjazd kolorów, ciemne rogi,
// ziarno i migotanie; po pełnym powiększeniu telewizora paski luminoforów R, G, B piksel w piksel (płótno o rozdzielczości ekranu urządzenia),
// z jasnością skompensowaną i prześwietleniem jasnych miejsc. Wcześniej paski były przeskalowane transformacją CSS (za duże, rozmyte w poświatę).
// Wcześniejsza wersja (sygnał NTSC, wiązka, pełna maska szczelinowa) zasłaniała film gęstymi kropkami, więc autor poprosił o prosty filtr.
import * as THREE from 'three';
import { sharedRenderer } from './glbudget';

export const CRT = { glow: .35, noise: .03, mask: 1, dim: .18, mode: 0, tri: 128 };   // siła efektów (0 = brak); mask: siła kratki, dim: ile świeci luminofor obcej barwy, mode: rodzaj maski, tri: triad na szerokość ekranu

const VERT = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }';
const FRAG = `
precision highp float;
uniform sampler2D vid; uniform vec2 res; uniform float t, vA, cz, glow, noise, mk, dim, mode, tri, on, comp, snap;
uniform sampler2D osd; uniform float osdOn;          // napisy OSD magnetowidu (płótno 2D 4:3), nałożone na film przed wszystkimi efektami
varying vec2 vUv;
// pasek luminoforu: podniesiony cosinus (miękki brzeg, bez mory przy skalowaniu); k: ostrość, wynik znormalizowany (średnio 1 na okres)
float bump(float p, float c, float k) { return pow(.5 + .5 * cos((p - c) * 6.2831853), k) * sqrt(1. + 3.1416 * k); }
float hash(vec3 p) { p = fract(p * vec3(.1031, .1030, .0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y) * p.z); }
vec3 src(vec2 p) {                                    // ekran 4:3 wypełniony filmem, boki panoramicznego obrazu przycięte
  vec2 q = p; float sA = 4. / 3.;
  if (vA > sA) q.x = (p.x - .5) * sA / vA + .5; else q.y = (p.y - .5) * vA / sA + .5;
  vec3 c = texture2D(vid, vec2(clamp(q.x, 0., 1.), 1. - clamp(q.y, 0., 1.))).rgb;
  // OSD w układzie całego ekranu 4:3 (bez przycięcia), wchodzi w sygnał razem z filmem: dalej idzie przez szkło, poświatę, rozjazd kolorów i kratkę
  vec4 o = texture2D(osd, clamp(p, 0., 1.)) * osdOn;
  return mix(c, o.rgb, o.a);
}
void main() {
  vec2 uv = vUv * 2. - 1.; uv += uv * (uv.yx * uv.yx) * vec2(.03, .04) * mix(.3, 1., cz); uv = uv * .5 + .5;   // wypukłe szkło; w pokoju słabiej (ekran stoi tam w perspektywie i wyginał się za mocno)
  vec2 e = min(uv, 1. - uv); float edge = smoothstep(0., .006, e.x) * smoothstep(0., .008, e.y);
  if (edge <= 0.) { gl_FragColor = vec4(0., 0., 0., 1.); return; }
  float dx = 1.3 / 900.;                              // przesunięcie stałe względem ekranu (nie zależy od rozdzielczości płótna)
  vec2 su = uv;
  if (mode > 1.5 && mk > 0.) { vec2 n = vec2(tri, tri * .75) * 1.5; su = (floor(uv * n) + .5) / n; }   // C: obraz w pikselach telewizorka (1,5 piksela na triadę)
  vec3 c = vec3(src(su + vec2(dx, 0.)).r, src(su).g, src(su - vec2(dx, 0.)).b);   // lekki rozjazd kolorów
  vec3 g = vec3(0.);                                  // poświata: rozmyte jasne miejsca
  for (int i = 0; i < 8; i++) { float a = float(i) * .785398; g += src(uv + vec2(cos(a), sin(a)) * vec2(.012, .016)); }
  g /= 8.; c += max(g - .45, 0.) * glow;
  vec2 fc = gl_FragCoord.xy;
  // kratka luminoforów w układzie samego telewizora (stała liczba triad na ekran, a nie piksele urządzenia): skaluje się razem z telewizorem
  // i gaśnie tylko wtedy, gdy na ekranie jest już za mała, żeby ją narysować bez mory (ph: ile luminoforów wypada na piksel ekranu)
  float ph = tri * 3. / on, amp = max(1. - smoothstep(.36, .56, ph), snap) * mk;   // kratka dociągnięta do pikseli (snap) nie daje mory
  if (amp > 0.) {
    vec3 m; float sl = 1.;
    vec2 mu = mix(uv, vUv, snap);                     // po przybliżeniu kratka płaska, piksel w piksel (wypukłość zmieniała jej gęstość i kratka dudniła z pikselami)
    float tx = mu.x * tri, col = floor(tx), p = fract(tx);
    // każdy luminofor świeci tym szerzej, im mocniej go pobudza jego składowa: ciemne miejsca mają wąskie, wyraźne paski, jasne zlewają się w jednolite
    // światło (biel zostaje bielą, obraz się nie przebarwia), a w nasyconym kolorze naświetlony jest jego pasek, pozostałe gasną
    float kx = mix(2.6, 1., smoothstep(.2, .3, ph) * (1. - snap * .6));   // ostrość ciemnych pasków maleje, gdy na luminofor wypada mało pikseli ekranu (ostre brzegi dawały tęczową morę)
    vec3 k = mix(vec3(kx), vec3(.1), pow(clamp(c, 0., 1.), vec3(.7)));
    m = vec3(bump(p, 1. / 6., k.r), bump(p, .5, k.g), bump(p, 5. / 6., k.b));
    if (mode < .5) {                                  // A: kratka szczelinowa (Trinitron): ciągłe pionowe paski + linie wiązki
      sl = 1. - .35 * (.5 - .5 * cos(mu.y * tri * .75 * 6.2831853));
    } else if (mode < 1.5) {                          // B: maska szczelinowa: szczeliny przesunięte cegiełką, przerwy między nimi
      float q = mu.y * tri * .75 + mod(col, 2.) * .5;
      sl = 1. - .55 * pow(.5 + .5 * cos(q * 6.2831853), 3.);
    } else {                                          // C: telewizorek niskiej rozdzielczości: obraz w dużych pikselach, każdy piksel to jedna triada
      sl = 1. - .3 * pow(.5 + .5 * cos(mu.y * tri * .75 * 6.2831853), 2.);
    }
    m = dim + (1. - dim) * m;
    vec3 o = c * m * sl * comp;                       // jasność skompensowana: średnio tyle samo światła co bez maski
    vec3 ex = max(o - 1., 0.); float sp = (ex.r + ex.g + ex.b) * .45;   // prześwietlony luminofor rozlewa się na sąsiednie
    o = min(o, 1.) + sp * (1. - m) + max(g - .35, 0.) * glow * .8;     // i naświetlenie wokół jasnych miejsc
    c = mix(c, o, amp);
  }
  c *= 1.06 * (.985 + .015 * hash(vec3(floor(t / 40.), 1., 2.)));   // migotanie klatek
  c += (hash(vec3(fc, floor(t / 40.))) - .5) * noise;              // ziarno
  vec2 v = uv * (1. - uv); c *= pow(clamp(v.x * v.y * 18., 0., 1.), .25) * edge;   // ciemne rogi
  gl_FragColor = vec4(clamp(c, 0., 1.), 1.);
}`;

export function crtScreen(canvas) {
  if (typeof window !== 'undefined' && window.__krzykTest) window.__krzykTest.crt = CRT;   // testy i zrzuty mogą przestawić ustawienia
  const out = sharedRenderer(canvas), cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), geo = new THREE.PlaneGeometry(2, 2);
  const u = { vid: { value: null }, res: { value: new THREE.Vector2(1, 1) }, t: { value: 0 }, vA: { value: 16 / 9 }, cz: { value: 0 }, mk: { value: 0 }, dim: { value: CRT.dim }, mode: { value: 0 }, tri: { value: 90 }, on: { value: 400 }, snap: { value: 0 }, comp: { value: 1 }, glow: { value: CRT.glow }, noise: { value: CRT.noise } };
  const mat = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms: u, depthTest: false, depthWrite: false }), sc = new THREE.Scene();
  sc.add(new THREE.Mesh(geo, mat));
  let tex = null, vid = null, W = 0, Hh = 0, oTex = null, oCv = null;
  u.osd = { value: null }; u.osdOn = { value: 0 };
  return {
    // video: element <video>, t: czas w ms, px: szerokość ekranu na stronie w px urządzenia, zoom: postęp najazdu kamery 0–1 (płynna zmiana wypukłości),
    // osd: przezroczyste płótno 2D 4:3 z napisami magnetowidu (albo null, gdy napisów nie ma), przechodzi przez filtr razem z filmem; pxH: wysokość ekranu w px urządzenia
    draw(video, t, px, zoom = 0, osd = null, pxH = 0) {
      if (video !== vid) { if (tex) tex.dispose(); vid = video; tex = new THREE.Texture(video); tex.minFilter = tex.magFilter = THREE.LinearFilter; tex.generateMipmaps = false; tex.flipY = false; u.vid.value = tex; }
      if (video.readyState < 2) return false;
      // płótno ma rozdzielczość ekranu na stronie (do 1280, skokami); kratka jest w układzie telewizora, więc nie zależy od pikseli urządzenia
      const w = zoom >= 1 ? Math.max(192, Math.min(2400, Math.round(px))) : Math.max(192, Math.min(1280, Math.round(px / 64) * 64));   // po pełnym przybliżeniu piksel w piksel (przeskalowanie np. 832 → 864 dawało tęczowe pasy)
      const h = zoom >= 1 && pxH ? Math.max(144, Math.min(2400, Math.round(pxH))) : Math.round(w * 3 / 4);   // po przybliżeniu też wysokość piksel w piksel (na telefonie ekran jest rozciągnięty w pionie)
      if (w !== W || h !== Hh) { W = w; Hh = h; out.setSize(W, h); u.res.value.set(W, h);
        // po przybliżeniu płótno ma rozmiar CSS ekranu i odwrotną skalę: nakładka 3D składa je wtedy w skali 1, bez przeskalowania pikseli (przeglądarka rozmywała kratkę)
        const d = devicePixelRatio || 1, sx = zoom >= 1 ? W / d / 192 : 1, sy = zoom >= 1 && pxH ? h / d / 144 : 1;
        canvas.style.width = 192 * sx + 'px'; canvas.style.height = 144 * sy + 'px'; canvas.style.transformOrigin = '0 0'; canvas.style.transform = sx === 1 && sy === 1 ? '' : `scale(${1 / sx}, ${1 / sy})`; }
      tex.needsUpdate = true;
      if (osd && osd !== oCv) { if (oTex) oTex.dispose(); oCv = osd; oTex = new THREE.CanvasTexture(osd); oTex.minFilter = oTex.magFilter = THREE.LinearFilter; oTex.generateMipmaps = false; u.osd.value = oTex; }
      if (osd) oTex.needsUpdate = true; u.osdOn.value = osd ? 1 : 0;
      u.t.value = t; u.vA.value = (video.videoWidth || 16) / (video.videoHeight || 9); u.cz.value = Math.max(0, Math.min(1, zoom));
      u.glow.value = CRT.glow; u.noise.value = CRT.noise; u.mk.value = CRT.mask; u.dim.value = CRT.dim; u.mode.value = CRT.mode; // po pełnym przybliżeniu gęstość kratki dociągnięta do całej liczby pikseli na luminofor: bez tego kratka dudniła z pikselami ekranu (tęczowe pasy)
      let tr = CRT.tri, sn = 0; if (zoom >= 1) { const n = Math.max(Math.ceil(devicePixelRatio || 1), 2, Math.round(W / (3 * tr))); tr = W / (3 * n); sn = 1; }   // luminofor co najmniej ok. 1 px CSS (przy 2 px urządzenia na gęstych ekranach telefonów kratka dudniła)
      u.tri.value = tr; u.snap.value = sn; u.on.value = Math.min(px, W);
      u.comp.value = 1 / [.825, .84, .88][CRT.mode];   // średnia jasność linii (paski są znormalizowane w shaderze)
      out.render(sc, cam); return true;
    },
    dispose() { if (tex) tex.dispose(); if (oTex) oTex.dispose(); mat.dispose(); geo.dispose(); },
  };
}
