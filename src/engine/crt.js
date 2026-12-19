// filtr kineskopu CRT dla ekranu telewizora (sekcja muzyki): film, a także szum „BRAK SYGNAŁU”, niebieski ekran i inne ekrany z płótna 2D 192×144; jeden przebieg przez wspólny renderer z glbudget (bez nowego kontekstu WebGL):
// wypukłe szkło, lekki rozjazd kolorów, linie obrazu (wiązka gaussowska grubsza w jasnych miejscach), kratka luminoforów R, G, B w skali telewizora
// (każdy pasek świeci tym szerzej, im jaśniejsza jego barwa, więc biel zostaje bielą), poświata i naświetlenie jasnych miejsc, ciemne rogi, ziarno, migotanie.
// Linie i kratka gasną, gdy na ekranie są za małe (w pokoju); po pełnym przybliżeniu płótno leży płasko nad ekranem piksel w piksel (muzyka.js),
// a gęstości są dociągnięte do całych pikseli: w nakładce 3D przeglądarka przeskalowywała płótno i kratka się przebarwiała.
// Wcześniejsza wersja (sygnał NTSC, pełna maska szczelinowa) zasłaniała film gęstymi kropkami; nie wracać do niej.
import * as THREE from 'three';
import { sharedRenderer } from './glbudget';

// siła efektów (0 = brak): glow i bloom poświata jasnych miejsc, mask i lines kratka luminoforów i linie obrazu, dim: ile świeci luminofor obcej barwy,
// tri: triad na szerokość ekranu, rows: linii obrazu na wysokość (po przybliżeniu obie gęstości dociągnięte do całych pikseli)
// gain: pobudzenie luminoforów (krzywa nasycenia 1 − e^(−x)), halo: ile nadmiaru światła rozlewa się na sąsiednie paski
export const CRT = { glow: .3, bloom: .4, noise: .03, mask: 1, lines: 1, dim: .08, tri: 128, rows: 240, gain: 1.6, halo: .35 };

const VERT = 'varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }';
const FRAG = `
precision highp float;
uniform sampler2D vid; uniform vec2 res; uniform float t, vA, cz, glow, noise, mk, dim, tri, on, snap, lines, lineK, maskK, bloom, gain, halo, fx, rf;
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
  vec3 c = vec3(src(su + vec2(dx, 0.)).r, src(su).g, src(su - vec2(dx, 0.)).b);   // lekki rozjazd kolorów
  // cała reszta liczy się w świetle liniowym (jak świeci luminofor), a dopiero na końcu wraca do gammy ekranu: dzięki temu w cieniach luminofory prawie gasną,
  // a w jasnych miejscach mocno się naświetlają i rozlewają (wcześniej kratka liczona na wartościach z gammą miała wszędzie podobny kontrast)
  c = pow(c, vec3(2.2));
  vec3 g = vec3(0.);                                  // poświata: rozmyte jasne miejsca (też w świetle liniowym)
  for (int i = 0; i < 8; i++) { float a = float(i) * .785398; vec2 r = vec2(cos(a), sin(a)); g += pow(src(uv + r * vec2(.012, .016)), vec3(2.2)) + pow(src(uv + r.yx * vec2(.03, .04)), vec3(2.2)) * .7; }
  g /= 13.6; c += max(g - .25, 0.) * glow;
  vec2 fc = gl_FragCoord.xy;
  vec2 mu = mix(uv, vUv, snap);                       // po przybliżeniu kratka i linie płaskie, piksel w piksel (wypukłość zmieniała ich gęstość i dudniły z pikselami)
  // linie obrazu (ok. 240): wiązka gaussowska, w jasnych miejscach grubsza, więc ciemne przerwy między liniami widać głównie w cieniach
  float lpx = res.y / lines, la = max(smoothstep(1.8, 2.8, lpx) * rf, fx) * mk;
  if (la > 0.) {
    float f = fract(mu.y * lines) - .5, lum = dot(clamp(c, 0., 1.), vec3(.3, .55, .15)), sg = mix(.16, .42, pow(lum, .35));
    float bm = exp(-f * f / (2. * sg * sg)) / min(1., sg * 2.5066);   // energia linii zachowana: obraz nie ciemnieje
    c = mix(c, c * bm, la * lineK);
  }
  // kratka luminoforów (paski R, G, B jak w Trinitronie) w skali telewizora; gaśnie, gdy na ekranie jest za mała, żeby ją narysować bez mory
  float ph = tri * 3. / on, amp = max((1. - smoothstep(.36, .56, ph)) * rf, fx) * mk * maskK;
  if (amp > 0.) {
    float p = fract(mu.x * tri);
    // pasek świeci tym szerzej, im mocniej pobudza go jego składowa (wąski w cieniu, szeroki w świetle)
    float kx = mix(2.2, 1., smoothstep(.2, .3, ph) * (1. - snap * .6));
    vec3 k = mix(vec3(kx), vec3(.25), pow(clamp(c, 0., 1.), vec3(.45)));
    vec3 m = dim + (1. - dim) * vec3(bump(p, 1. / 6., k.r), bump(p, .5, k.g), bump(p, 5. / 6., k.b));   // średnio 1: kratka nie zmienia jasności
    // odpowiedź luminoforu (krzywa jak tablica LUT): światło rośnie z pobudzeniem i nasyca się miękko, a nadmiar rozlewa się jako poświata na sąsiednie
    // paski obu kolorów, więc biel i jasne barwy stają się pełnym, jednolitym światłem, a ciemne i średnie tony zostają w wyraźnych paskach
    vec3 e = c * m * gain, o = 1. - exp(-e);
    float sp = dot(max(e - o, 0.), vec3(.33)) * halo;
    o += sp * (1. - o);
    c = mix(c, o, amp);
  }
  c += max(g - .15, 0.) * bloom;                      // naświetlenie (bloom) wokół jasnych miejsc, po kratce i liniach
  c = pow(max(c, 0.), vec3(1. / 2.2));                // z powrotem do gammy ekranu
  c *= 1.06 * (.985 + .015 * hash(vec3(floor(t / 40.), 1., 2.)));   // migotanie klatek
  c += (hash(vec3(fc, floor(t / 40.))) - .5) * noise;              // ziarno
  vec2 v = uv * (1. - uv); c *= pow(clamp(v.x * v.y * 18., 0., 1.), .25) * edge;   // ciemne rogi
  gl_FragColor = vec4(clamp(c, 0., 1.), 1.);
}`;

export function crtScreen(canvas) {
  if (typeof window !== 'undefined' && window.__krzykTest) window.__krzykTest.crt = CRT;   // testy i zrzuty mogą przestawić ustawienia
  const out = sharedRenderer(canvas), cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), geo = new THREE.PlaneGeometry(2, 2);
  const u = { vid: { value: null }, res: { value: new THREE.Vector2(1, 1) }, t: { value: 0 }, vA: { value: 16 / 9 }, cz: { value: 0 }, mk: { value: 0 }, dim: { value: CRT.dim }, tri: { value: 90 }, on: { value: 400 }, snap: { value: 0 }, lines: { value: 240 }, lineK: { value: 1 }, maskK: { value: 1 }, bloom: { value: .3 }, gain: { value: 1.6 }, halo: { value: .35 }, glow: { value: CRT.glow }, noise: { value: CRT.noise } };
  const mat = new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms: u, depthTest: false, depthWrite: false }), sc = new THREE.Scene();
  sc.add(new THREE.Mesh(geo, mat));
  // tekstura dla każdego źródła osobno (film <video> albo płótno 2D ekranu), żeby przełączanie między nimi nie tworzyło tekstur od nowa
  const texs = new Map(); let W = 0, Hh = 0, Zf = false, oTex = null, oCv = null, fAt = -1;
  const texOf = s => { let x = texs.get(s); if (!x) { x = s instanceof HTMLCanvasElement ? new THREE.CanvasTexture(s) : new THREE.Texture(s);
    x.minFilter = x.magFilter = THREE.LinearFilter; x.generateMipmaps = false; x.flipY = false; texs.set(s, x); } return x; };
  u.osd = { value: null }; u.osdOn = { value: 0 }; u.fx = { value: 0 }; u.rf = { value: 1 };
  return {
    // video: element <video> albo płótno 2D ekranu (4:3, bez przycinania), t: czas w ms, px: szerokość ekranu na stronie w px urządzenia, zoom: postęp najazdu kamery 0–1 (płynna zmiana wypukłości),
    // osd: przezroczyste płótno 2D 4:3 z napisami magnetowidu (albo null, gdy napisów nie ma), przechodzi przez filtr razem z filmem; pxH: wysokość ekranu w px urządzenia
    draw(video, t, px, zoom = 0, osd = null, pxH = 0) {
      const cvs = video instanceof HTMLCanvasElement;
      if (!cvs && video.readyState < 2) return false;
      const tex = texOf(video); u.vid.value = tex;
      // płótno ma rozdzielczość ekranu na stronie (do 1280, skokami); kratka jest w układzie telewizora, więc nie zależy od pikseli urządzenia
      const w = zoom >= 1 ? Math.max(192, Math.min(2400, Math.round(px))) : Math.max(192, Math.min(1280, Math.round(px / 64) * 64));   // po pełnym przybliżeniu piksel w piksel (przeskalowanie np. 832 → 864 dawało tęczowe pasy)
      const h = zoom >= 1 && pxH ? Math.max(144, Math.min(2400, Math.round(pxH))) : Math.round(w * 3 / 4);   // po przybliżeniu też wysokość piksel w piksel (na telefonie ekran jest rozciągnięty w pionie)
      if (w !== W || h !== Hh || (zoom >= 1) !== Zf) { W = w; Hh = h; Zf = zoom >= 1; out.setSize(W, h); u.res.value.set(W, h);
        // po przybliżeniu płótno ma rozmiar CSS ekranu i odwrotną skalę: nakładka 3D składa je wtedy w skali 1, bez przeskalowania pikseli (przeglądarka rozmywała kratkę)
        // po przybliżeniu płótno ma rozmiar CSS dokładnie W × h pikseli urządzenia (muzyka.js kładzie je wtedy płasko nad ekranem); w pokoju 192×144 w nakładce 3D
        const d = devicePixelRatio || 1; canvas.style.width = (zoom >= 1 ? W / d : 192) + 'px'; canvas.style.height = (zoom >= 1 ? h / d : 144) + 'px'; canvas.style.transform = ''; }
      tex.needsUpdate = true;
      if (osd && osd !== oCv) { if (oTex) oTex.dispose(); oCv = osd; oTex = new THREE.CanvasTexture(osd); oTex.minFilter = oTex.magFilter = THREE.LinearFilter; oTex.generateMipmaps = false; u.osd.value = oTex; }
      if (osd) oTex.needsUpdate = true; u.osdOn.value = osd ? 1 : 0;
      u.t.value = t; u.vA.value = cvs ? video.width / video.height : (video.videoWidth || 16) / (video.videoHeight || 9); u.cz.value = Math.max(0, Math.min(1, zoom));
      u.glow.value = CRT.glow; u.noise.value = CRT.noise;  u.dim.value = CRT.dim; u.maskK.value = CRT.mask; u.lineK.value = CRT.lines; u.bloom.value = CRT.bloom; u.gain.value = CRT.gain; u.halo.value = CRT.halo; u.mk.value = 1;
      // po pełnym przybliżeniu gęstość kratki dociągnięta do całej liczby pikseli na luminofor: bez tego kratka dudniła z pikselami ekranu (tęczowe pasy)
      let tr = CRT.tri, sn = 0; if (zoom >= 1) { const n = Math.max(Math.ceil(devicePixelRatio || 1), 2, Math.round(W / (3 * tr))); tr = W / (3 * n); sn = 1; }   // luminofor co najmniej ok. 1 px CSS (przy 2 px urządzenia na gęstych ekranach telefonów kratka dudniła)
      u.tri.value = tr; u.snap.value = sn; u.on.value = Math.min(px, W);
      // w trakcie najazdu płótno leży jeszcze w nakładce 3D (wygięte szkło, przeglądarka je przeskalowuje): kratka 2–3 px dudniła wtedy z pikselami
      // ekranu (tęczowe plamy, wyginające się paski), a na końcu przeskakiwała na płaską. Dlatego od początku najazdu kratka i linie z pokoju gasną,
      // a po położeniu płótna płasko (piksel w piksel) wyłaniają się płynnie w ok. 0,4 s
      if (sn) { if (fAt < 0) fAt = t; } else fAt = -1;
      u.fx.value = sn ? Math.min(1, (t - fAt) / 400) : 0; u.rf.value = 1 - Math.min(1, Math.max(0, zoom) / .12);
      let ln = CRT.rows; if (zoom >= 1) ln = Hh / Math.max(2, Math.round(Hh / ln)); u.lines.value = ln;   // linie obrazu: po przybliżeniu całe piksele na linię
      out.render(sc, cam); return true;
    },
    dispose() { texs.forEach(x => x.dispose()); texs.clear(); if (oTex) oTex.dispose(); mat.dispose(); geo.dispose(); },
  };
}
