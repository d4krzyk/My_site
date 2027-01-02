// testy strony (Playwright): uruchamiane w CI przy każdym PR i przed publikacją (npm test po npm run build)
import { test, expect } from '@playwright/test';
import { readFileSync } from 'node:fs';

// przedrostek zależy od budowy (PAGES=1 → /My_site)
const BASE = readFileSync('out/index.html', 'utf8').includes('/My_site/_next/') ? '/My_site' : '';
const PAGES = [['brama', '/'], ['krzyk', '/krzyk/'], ['maszynologia', '/maszynologia/']];

test.beforeEach(async ({ context, page }) => {
  // bez sieci zewnętrznej (YouTube, kanał RSS): test nie zależy od cudzych serwerów
  await context.route(u => u.hostname !== 'localhost', r => r.abort());
  await page.addInitScript(() => {
    window.__krzykTest = {};
    // licznik kontekstów WebGL (cała strona ma mieć jeden: glbudget.js)
    const gl = new Set(), orig = HTMLCanvasElement.prototype.getContext;
    HTMLCanvasElement.prototype.getContext = function (t, ...a) { const c = orig.call(this, t, ...a); if (c && /webgl/.test(t)) gl.add(this); return c; };
    window.__krzykTest.gl = () => gl.size;
  });
});

// zbiera błędy JS strony
const watch = page => { const errs = []; page.on('pageerror', e => errs.push(e.message)); return errs; };
// brama czeka na klik „zejdź”; po zejściu karty wyboru drogi wyłaniają się z cienia
const descend = async page => { await page.locator('#gEnter').click(); await expect(page.locator('.paths.ready')).toBeVisible({ timeout: 20_000 }); };
// przewija stronę skokami po całej wysokości (moduły startują, gdy sekcja wjedzie w okno)
const sweep = async page => {
  const h = await page.evaluate(() => document.documentElement.scrollHeight);
  for (let y = 0; y < h; y += 600) { await page.evaluate(y => window.scrollTo({ top: y, behavior: 'instant' }), y); await page.waitForTimeout(150); }
};
const overflow = page => page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);

for (const [name, path] of PAGES) {
  test(`${name}: ładuje się bez błędów JS`, async ({ page }) => {
    const errs = watch(page);
    await page.goto(BASE + path);
    if (name === 'brama') await descend(page); else { await page.waitForTimeout(2500); await sweep(page); }
    await page.waitForTimeout(1000);
    expect(errs).toEqual([]);
  });

  test(`${name}: nic nie wystaje w bok`, async ({ page }) => {
    await page.goto(BASE + path);
    await page.waitForTimeout(1500);
    expect(await overflow(page)).toBeLessThanOrEqual(0);
    if (name === 'brama') await descend(page); else await sweep(page);
    expect(await overflow(page)).toBeLessThanOrEqual(0);
  });
}

test('krzyk: jeden kontekst WebGL na całą stronę', async ({ page }) => {
  await page.goto(BASE + '/krzyk/');
  await page.waitForTimeout(2500);
  await sweep(page);
  await page.waitForTimeout(1000);
  expect(await page.evaluate(() => window.__krzykTest.gl())).toBe(1);
});

test('zmiana języka: PL → EN', async ({ page }) => {
  await page.addInitScript(() => { try { localStorage.setItem('krzyk-lang', 'pl'); } catch (e) {} });
  await page.goto(BASE + '/maszynologia/');
  const keys = page.locator('.lang-keys');
  await expect(keys).toHaveAttribute('data-on', 'pl');
  await keys.getByRole('button', { name: 'EN' }).click();
  await expect(keys).toHaveAttribute('data-on', 'en');
  await expect(page.locator('html')).toHaveAttribute('lang', 'en');
  expect(await page.evaluate(() => localStorage.getItem('krzyk-lang'))).toBe('en');
  // napis działu odkodowuje się w nową wersję
  await expect(page.locator('.nfo-title')).toHaveText(/Machinology/, { timeout: 10_000 });
});

test('telewizor: kaseta rusza film z pliku', async ({ page }) => {
  const errs = watch(page);
  // filmy bez pliku są pomijane; pierwszy klip dostaje lokalny plik (pole „f” w clips.json), a plik to mała plansza testowa
  await page.route('**/krzyk/clips.json*', async r => { const j = JSON.parse(readFileSync('out/krzyk/clips.json', 'utf8')); j.clips[0].f = 'klipy/test.mp4'; await r.fulfill({ json: j }); });
  await page.route('**/krzyk/klipy/test.mp4', r => r.fulfill({ body: readFileSync('tests/fixtures/klip.mp4'), contentType: 'video/mp4' }));
  await page.goto(BASE + '/krzyk/');
  await page.waitForTimeout(1500);
  await page.evaluate(() => document.getElementById('k-muzyka').scrollIntoView({ behavior: 'instant' }));
  await expect.poll(() => page.evaluate(() => window.__krzykTest.tape && window.__krzykTest.tape().ready), { timeout: 30_000 }).toBe(true);
  // wyświetlacz VFD magnetowidu bez kasety pokazuje godzinę z zegara gościa
  const vfd = () => page.evaluate(() => window.__krzykTest.vfd().text);
  await expect.poll(vfd, { timeout: 5_000 }).toMatch(/^\d{1,2}:\d{2}$/);
  // włącznik telewizora: na wejściu wyłączony (cisza, ciemny ekran), klik włącza, drugi klik wyłącza (bez szumu „BRAK SYGNAŁU” i jego dźwięku)
  const o = n => page.evaluate(n => window.__krzykTest.obj(n), n);
  let pw = await o('power'); expect(pw.power).toBe(false); expect(pw.noise).toBe(false); expect(pw.lum).toBeLessThan(40);
  await page.mouse.click(pw.x, pw.y);
  await expect.poll(async () => (await o('power')).noise, { timeout: 20_000 }).toBe(true);
  pw = await o('power'); await page.mouse.click(pw.x, pw.y);
  await expect.poll(async () => { const s = await o('power'); return !s.power && !s.noise && s.lum < 40; }, { timeout: 30_000 }).toBe(true);   // gaśnięcie liczy się z klatek (wolne CI)
  pw = await o('power'); await page.mouse.click(pw.x, pw.y);
  await expect.poll(async () => { const s = await o('power'); return s.power && s.noise && s.lum > 40; }, { timeout: 30_000 }).toBe(true);
  // wyłączony telewizor włącza się sam po kliknięciu kasety
  pw = await o('power'); await page.mouse.click(pw.x, pw.y);
  await expect.poll(async () => (await o('power')).power, { timeout: 10_000 }).toBe(false);
  let at = null;
  await expect.poll(async () => { const t = await page.evaluate(() => window.__krzykTest.tape()); const same = at && Math.abs(t.x - at.x) < 1 && Math.abs(t.y - at.y) < 1; at = t; return same; },
    { timeout: 15_000, intervals: [400] }).toBe(true);
  await page.mouse.click(at.x, at.y);
  expect((await o('power')).power).toBe(true);
  // w trakcie wsuwania film stoi, rusza dopiero po wsunięciu kasety i rozruchu (stan „play”)
  await expect.poll(() => page.evaluate(() => { const v = document.querySelector('.mu-yt video'); return !!v && v.paused && window.__krzykTest.tape().state === 'in'; }), { timeout: 5_000 }).toBe(true);
  // przy błędzie wypisuje stan (kaseta, wideo, błędy strony), żeby w CI było widać, na czym stanęło
  await expect.poll(() => page.evaluate(() => { const v = document.querySelector('.mu-yt video'); const ok = v && !v.paused && v.currentTime > 0;
    return ok ? true : JSON.stringify({ st: window.__krzykTest.tape().state, v: !!v, paused: v && v.paused, t: v && v.currentTime, rs: v && v.readyState, err: v && v.error && v.error.code, src: v && v.currentSrc.slice(-30) }); }).then(r => r === true ? r : r + ' | ' + errs.join(' ; ')),
    { timeout: 30_000 }).toBe(true);   // czas pokoju liczy się z klatek (krok najwyżej 100 ms), więc na wolnym CI (WebGL programowy, ok. 1–3 kl./s) rozruch 1,4 s trwa realnie kilkanaście sekund
  expect(await page.evaluate(() => window.__krzykTest.tape().state)).toBe('play');
  // w trakcie filmu: ▶ i czas „ile/na ile” (m:ss/m:ss)
  await expect.poll(vfd, { timeout: 15_000 }).toMatch(/^▶\d+:\d{2}\/\d+:\d{2}$/);
  // pilot: klik odsyła go przed telewizor; „głośniej” przy wyłączonym dźwięku włącza dźwięk, „ciszej” ścisza film o kreskę
  let r = await o('remote'); await page.mouse.click(r.x, r.y);
  await expect.poll(async () => (await o('remote')).zr, { timeout: 20_000 }).toBe(1);   // lot pilota też liczy się z klatek (wolne CI)
  const v0 = (await o('remote')).vol;
  r = await o('volup'); await page.mouse.click(r.x, r.y);
  await expect.poll(() => page.evaluate(() => localStorage.getItem('krzyk-sound'))).toBe('on');
  r = await o('voldn'); await page.mouse.click(r.x, r.y);
  await expect.poll(async () => (await o('remote')).v).toBeCloseTo((v0 - 1) / 10, 5);
  expect(errs).toEqual([]);
});

// w pokoju z muzyką jest kursor strony (oko nad przedmiotem, klucz obok), a klik nie zmienia klas na <html> (to przerysowywało tło całej strony i robiło je na chwilę czarnym)
test('muzyka: kursor strony, klik nie rusza tła', async ({ page, isMobile }) => {
  test.skip(isMobile, 'na dotyku nie ma kursora');
  await page.goto(BASE + '/krzyk/');
  await page.waitForTimeout(1500);
  await page.evaluate(() => document.getElementById('k-muzyka').scrollIntoView({ behavior: 'instant' }));
  let at = null;
  await expect.poll(async () => { const t = await page.evaluate(() => window.__krzykTest.tape && window.__krzykTest.tape()); const same = at && t && t.ready && Math.abs(t.x - at.x) < 1 && Math.abs(t.y - at.y) < 1; at = t; return !!same; }, { timeout: 30_000, intervals: [400] }).toBe(true);
  const kur = () => page.evaluate(() => { const e = document.querySelector('.mu-room'); return { oko: e.hasAttribute('data-kz-eye'), wlasny: /url\(/.test(getComputedStyle(e).cursor) }; });
  await page.mouse.move(at.x, at.y - 120); await page.mouse.move(at.x, at.y);
  await expect.poll(kur).toEqual({ oko: true, wlasny: true });
  await page.evaluate(() => { window.__zmiany = 0; new MutationObserver(m => { window.__zmiany += m.length; }).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] }); });
  await page.mouse.down();
  expect(await page.evaluate(() => document.querySelector('.mu-room').getAttribute('data-kz'))).toBe('glow');
  await page.mouse.up(); await page.waitForTimeout(600);
  expect(await page.evaluate(() => window.__zmiany)).toBe(0);
  const rog = await page.evaluate(() => { const r = document.querySelector('.mu-room').getBoundingClientRect(); return { x: r.left + r.width * .5, y: r.top + r.height * .06 }; });
  await page.mouse.move(rog.x, rog.y);
  await expect.poll(kur).toEqual({ oko: false, wlasny: true });
});

test('krzyk: przewijanie sekcjami', async ({ page }, info) => {
  await page.goto(BASE + '/krzyk/');
  await page.waitForTimeout(2500);
  const vh = await page.evaluate(() => innerHeight);
  if (info.project.name === 'komputer') {
    // kółko: każdy ruch to skok do następnego przystanku, bez dwóch przystanków na ten sam kadr
    await page.mouse.move(600, 400);
    const ys = [];
    for (let i = 0; i < 12; i++) { await page.mouse.wheel(0, 120); await page.waitForTimeout(900); ys.push(await page.evaluate(() => scrollY)); }
    const stops = ys.filter((y, i) => !i || y !== ys[i - 1]);
    expect(stops.length).toBeGreaterThan(5);
    for (let i = 1; i < stops.length; i++) expect(stops[i] - stops[i - 1]).toBeGreaterThan(vh * .25);
  } else {
    // dotyk: przyciąganie do sekcji (scroll-snap); krótki ruch z góry strony dociąga do pola wyborów
    await expect(page.locator('html')).toHaveClass(/k-snap/);
    await page.evaluate(() => window.scrollBy({ top: 300, behavior: 'smooth' }));
    await page.waitForTimeout(1200);
    const [y, top] = await page.evaluate(() => [scrollY, document.querySelector('.k-choose').getBoundingClientRect().top + scrollY]);
    expect(Math.abs(y - top)).toBeLessThan(4);
  }
});

test('muzyka: bez sieci okno bierze pogodę zapasową', async ({ page }) => {
  const errs = watch(page);
  await page.goto(BASE + '/krzyk/');
  await page.waitForTimeout(1500);
  await page.evaluate(() => document.getElementById('k-muzyka').scrollIntoView({ behavior: 'instant' }));
  await expect.poll(() => page.evaluate(() => !!window.__krzykTest.pogodaStan), { timeout: 30_000 }).toBe(true);
  // Open-Meteo jest zablokowane: po nieudanym zapytaniu zostaje pogoda losowana z ziarnem daty i wyliczony wschód/zachód słońca
  await page.waitForTimeout(1000);
  const s = await page.evaluate(() => window.__krzykTest.pogodaStan());
  expect(s.src).toBe('los');
  expect(['czysto', 'chmury', 'deszcz', 'snieg', 'mgla', 'burza']).toContain(s.wx);
  expect(s.ss).toBeGreaterThan(s.sr);
  // wymuszenie pory i pogody (hak testowy) nie psuje rysowania
  for (const tod of ['swit', 'dzien', 'zachod', 'noc']) { await page.evaluate(tod => window.__krzykTest.pogoda({ tod, wx: 'burza', flash: 1 }), tod); await page.waitForTimeout(150); }
  expect(errs).toEqual([]);
  expect(await page.evaluate(() => window.__krzykTest.gl())).toBe(1);
});

test('persony: ekran wyboru (Anxtan prowadzi do lokacji, Stoir nie)', async ({ page }, info) => {
  const errs = watch(page);
  const phone = info.project.name === 'telefon';
  await page.goto(BASE + '/krzyk/');
  await page.waitForTimeout(1500);
  await page.evaluate(() => document.getElementById('k-persony').scrollIntoView({ behavior: 'instant' }));
  const hits = page.locator('#k-persony .kp-hit');
  await expect(hits).toHaveCount(3);
  // ekran wyboru pokrywa cały ekran
  const r = await page.locator('#k-persony .kp-sel').boundingBox(), vh = await page.evaluate(() => innerHeight);
  expect(Math.abs(r.y)).toBeLessThan(2); expect(r.height).toBeGreaterThanOrEqual(vh - 2);
  // Stoir: maska bez lokacji, klik nie ściemnia ekranu i nie przenosi (na dotyku pierwsze dotknięcie tylko budzi maskę, drugie byłoby wyborem)
  const stoir = hits.nth(2);
  if (phone) { await stoir.tap({ force: true }); await stoir.tap({ force: true }); } else await stoir.click({ force: true });   // aria-disabled: Playwright uznaje przycisk za nieaktywny
  await page.waitForTimeout(1200);
  expect(new URL(page.url()).pathname).toMatch(/\/krzyk\/$/);
  expect(await page.locator('.kp-fade').count()).toBe(0);
  // Anxtan: komputer z klawiatury (Tab do przycisku i Enter), telefon dwoma dotknięciami; ekran gaśnie skokami i przenosi na podstronę lokacji
  const anx = hits.nth(0);
  if (phone) { await anx.tap(); await anx.tap(); } else { await anx.focus(); await page.keyboard.press('Enter'); }
  await page.waitForURL(/\/krzyk\/anxtan\/$/, { timeout: 15_000 });
  await expect(page.locator('.anx-ent h1')).toHaveText('Anxtan');
  expect(errs).toEqual([]);
});

// na dotyku pierwsze dotknięcie tylko budzi maskę, także tuż po wczytaniu strony (dawniej przez pierwsze 4 s od razu wybierało)
test('persony: Nugis prowadzi na łąkę', async ({ page }, info) => {
  const errs = watch(page); await page.goto(BASE + '/krzyk/'); await page.waitForTimeout(700);
  await page.evaluate(() => document.getElementById('k-persony').scrollIntoView({ behavior: 'instant' }));
  const nug = page.locator('#k-persony .kp-hit').nth(1);
  if (info.project.name === 'telefon') {
    await page.evaluate(() => { const teraz = performance.now.bind(performance), k = teraz() - 1000; performance.now = () => teraz() - k; });   // zegar strony: sekunda po wczytaniu, niezależnie od szybkości maszyny
    await nug.tap(); await page.waitForTimeout(400); expect(await page.locator('.kp-fade').count()).toBe(0); await nug.tap();
  } else { await nug.focus(); await page.keyboard.press('Enter'); }
  await page.waitForURL(/\/krzyk\/nugis\/$/, { timeout: 15_000 });
  await expect(page.locator('.anx-ent h1')).toHaveText('Nugis');
  expect(errs).toEqual([]);
});

// łąka Nugis (public/krzyk/nugis/laka.html): ramka z gotową sceną
const laka = async page => { await page.goto(`${BASE}/krzyk/nugis/`); const f = () => page.frames().find(f => /laka\.html/.test(f.url()));
  await expect.poll(async () => await f()?.evaluate(() => document.documentElement.dataset.gotowe === '1' && !!window.GLOS).catch(() => false), { timeout: 90_000 }).toBe(true); return f; };

test('nugis: łąka, przyciski strony, język, chodzenie pod wieżę', async ({ page, isMobile }) => {
  test.setTimeout(150_000); const errs = watch(page), f = await laka(page), { width, height } = page.viewportSize();
  await expect(page.locator('.snd-icon')).toBeVisible(); await expect(page.locator('.cards-nav .deck')).toBeVisible(); expect(await overflow(page)).toBeLessThanOrEqual(0);
  const napis = f().locator(isMobile ? '.palec' : '.mysz'), jezyk = l => page.evaluate(l => dispatchEvent(new CustomEvent('krzyk-lang', { detail: l })), l);
  await jezyk('pl'); await expect(napis).toContainText('Dotknij trawy'); await jezyk('en'); await expect(napis).toContainText('Touch grass'); expect(await f().evaluate(() => __chod.stan().napis)).toBe(1);
  // klik w łąkę: postać rusza w to miejsce (czas przewija skrypt, bo na wolnej maszynie klatka trwa sekundy)
  const st = () => f().evaluate(() => { const s = __chod.stan(); return { x: s.x, z: s.z, v: s.v, cel: s.cel }; }), p0 = await st();
  if (isMobile) await page.touchscreen.tap(width * .3, height * .85); else await page.mouse.click(width * .3, height * .85);
  await f().evaluate(() => { __chod.recznie(true); for (let i = 0; i < 40; i++) __chod.krok(.05); }); const p1 = await st(); expect(Math.hypot(p1.x - p0.x, p1.z - p0.z)).toBeGreaterThan(.3);
  // klik w wieżę: postać biegnie sama przez trzy kadry (łąka, trasa z góry, wejście) aż do progu, cały czas w obrazie, i umie wrócić (czas przewijany skryptem)
  const r = await f().evaluate(() => { __chod.recznie(true); const C = __chod, [x, z, ok, dalej] = C.promien(innerWidth * (innerHeight > innerWidth ? .52 : .41), innerHeight * .45); C.cel(x, z, true); C.P.dalej = dalej; let t = 0, poza = 0, tw = 0, zad = false; const kadry = [];
    while (t < 60) { C.krok(.05); t += .05; const s = C.stan(); if (kadry[kadry.length - 1] !== s.kadr) kadry.push(s.kadr); if (s.rogi.some((v, i) => (i % 2 ? v < -1.03 : Math.abs(v) > 1.02))) poza++; if (C.P.zad > 0) zad = true; if (s.kadr === 3 && !s.cel) break; }
    C.rysuj(); const prog = C.naLok(C.P.x, C.P.z)[1]; C.P.dalej = false; while (tw < 60 && C.stan().kadr !== 1) { const s = C.stan(); if (!s.cel) C.cel(...(s.kadr === 3 ? C.lok(0, 180) : [C.osX(70), -70]), true); C.krok(.05); tw += .05; } return { ok, dalej, t, poza, zad, kadry, prog, wrocil: C.stan().kadr }; });
  // kadr z góry: po trawie wolno chodzić wszędzie i kadr się nie zmienia; zmienia go tylko ścieżka
  const w = await f().evaluate(() => { const C = __chod, o = []; for (const [a, b] of [[.12, .3], [.95, .35], [.9, .9], [.08, .55]]) { C.kadr(2, C.osX(94) + 1, -94); C.krok(.05); C.rysuj(); const [x, z] = C.promien(innerWidth * a, innerHeight * b); C.cel(x, z, true); for (let i = 0; i < 500 && C.stan().cel; i++) C.krok(.05); const s = C.stan(); o.push(s.kadr === 2 && !s.cel && Math.abs(s.x - C.osX(-s.z)) > 2 && Math.abs(s.rogi[0]) < 1); }
    C.cel(C.osX(110), -110, true); for (let i = 0; i < 500 && C.stan().kadr === 2 && C.stan().cel; i++) C.krok(.05); return { o, dalej: C.stan().kadr, napis: C.stan().napis }; });
  expect(w).toEqual({ o: [true, true, true, true], dalej: 3, napis: 0 });
  expect(r).toMatchObject({ ok: true, dalej: true, zad: false, kadry: [1, 2, 3], wrocil: 1 }); expect(r.t).toBeLessThan(20); expect(r.poza).toBeLessThan(3); expect(r.prog).toBeLessThan(56);
  expect(errs).toEqual([]);
});

test('nugis: ciche dźwięki łąki i postaci tylko przy włączonym dźwięku', async ({ page }) => {
  test.setTimeout(150_000); const errs = watch(page), pliki = []; page.on('request', r => { if (/nugis\/snd\//.test(r.url())) pliki.push(r.url()); });
  await page.addInitScript(() => { window.__glosTest = []; }); const f = await laka(page), graly = () => f().evaluate(() => [...window.__glosTest]);
  await f().evaluate(() => { for (let i = 0; i < 30; i++) __chod.krok(.05); }); expect(pliki).toEqual([]);
  await page.locator('.snd-icon').click(); await expect.poll(graly, { timeout: 20_000 }).toEqual(expect.arrayContaining(['laka', 'szur'])); await expect.poll(() => f().evaluate(() => GLOS.info().wczytane), { timeout: 20_000 }).toBeGreaterThanOrEqual(21);
  await page.waitForTimeout(500); const { width, height } = page.viewportSize(); await page.mouse.click(width * .3, height * .8);
  const po = async s => { await f().evaluate(s => { __chod.recznie(true); for (let i = 0; i < s * 20; i++) __chod.krok(.05); }, s); return (await graly()).map(n => n.replace(/\d$/, '')); };
  expect(await po(12)).toEqual(expect.arrayContaining(['klik', 'krok'])); expect(await po(40)).toEqual(expect.arrayContaining(['zegarek', 'kurtka'])); expect(await po(40)).toContain('nuda'); expect(await po(70)).toContain('sen');
  await f().evaluate(() => { __glosTest.length = 0; for (let i = 0; i < 800; i++) { if (!__chod.P.cel && __chod.P.zad <= 0) __chod.cel(i % 2 ? -3 : 3, i % 3 ? -22 : -10, true); __chod.krok(.05); } }); const b = await po(1);      // bieg tam i z powrotem aż do zadyszki expect(b).toEqual(expect.arrayContaining(['krok', 'kolana'])); expect(b).not.toContain('sen');
  await page.locator('.snd-icon').click(); await expect.poll(() => f().evaluate(() => GLOS.info().graja.length), { timeout: 5_000 }).toBe(0);
  expect(errs).toEqual([]);
});

test('persony: maski patrzą na kursor, a w bezruchu jedna robi emotkę', async ({ page }, info) => {
  const errs = watch(page), phone = info.project.name === 'telefon';
  await page.addInitScript(() => { window.__krzykTest = window.__krzykTest || {}; });
  await page.goto(BASE + '/krzyk/');
  await page.waitForFunction(() => window.__krzykTest.maski);
  await page.evaluate(() => document.getElementById('k-persony').scrollIntoView({ behavior: 'instant' }));
  const st = () => page.evaluate(() => window.__krzykTest.maski.stan());
  if (!phone) {   // głowa odwraca się za kursorem (obrót wokół osi pionowej: w prawo dodatni, w lewo ujemny)
    // kursor stoi, więc po 4 s ruszyłaby emotka i na wolnej maszynie zabrałaby głowę w trakcie sprawdzania: przy każdym odczycie jest odkładana
    const { width, height } = page.viewportSize(), st = () => page.evaluate(() => { const m = window.__krzykTest.maski, s = m.stan(); m.cisza(); return s; });
    await page.mouse.move(width - 5, height / 2, { steps: 4 }); await expect.poll(async () => (await st()).rot.every(r => r[1] > .1), { timeout: 8000 }).toBe(true);
    await page.mouse.move(5, height / 2, { steps: 4 }); await expect.poll(async () => (await st()).rot.every(r => r[1] < -.1), { timeout: 8000 }).toBe(true);
  }
  await expect.poll(async () => (await st()).em.filter(e => e !== null).length, { timeout: 25_000 }).toBe(1);   // zawsze jedna naraz
  expect(errs).toEqual([]);
});

// scenki między maskami (engine/scenki): start z haka, przerwanie najechaniem, „Wpatrzone” bez końca aż do ruchu
const scenki = async page => {
  await page.goto(BASE + '/krzyk/');
  await page.waitForFunction(() => window.__krzykTest.maski);
  await page.evaluate(() => document.getElementById('k-persony').scrollIntoView({ behavior: 'instant' }));
  await page.waitForTimeout(1200);
};
const scenka = page => page.evaluate(() => window.__krzykTest.maski.stan().scenka);

test('persony: scenka rusza z haka, a najechanie ją przerywa', async ({ page }, info) => {
  const errs = watch(page);
  test.setTimeout(120_000);
  await page.addInitScript(() => { window.__ac = 0; for (const n of ['AudioContext', 'webkitAudioContext']) if (window[n]) window[n] = class extends window[n] { constructor(...a) { super(...a); window.__ac++; } }; });
  await scenki(page);
  for (const i of [0, 1, 2, 3]) {
    expect(await page.evaluate(i => window.__krzykTest.maski.scenka(i), i)).toBe(true);
    await expect.poll(async () => (await scenka(page))?.e ?? 0, { timeout: 8000 }).toBeGreaterThan(.4);
    const s = await scenka(page); expect(s.i).toBe(i); expect(s.off).toBe(false);
    const hit = page.locator('.kp-hit').nth(1);
    if (info.project.name === 'telefon') await hit.tap({ force: true }); else await hit.hover({ force: true });
    await expect.poll(() => scenka(page), { timeout: 5000 }).toBe(null);
    if (info.project.name !== 'telefon') await page.mouse.move(2, 2); else await page.waitForTimeout(4300);   // puknięta maska czuwa 4 s, dopóki nie zaśnie, scenki nie ruszają
  }
  expect(await page.evaluate(() => window.__ac)).toBe(0);   // dźwięk wyłączony: bez AudioContext
  expect(await page.evaluate(() => window.__krzykTest.gl())).toBe(1);
  expect(errs).toEqual([]);
});

test('persony: „Wpatrzone” trwa bez ruchu, a kończy się po ruchu kursora', async ({ page }) => {
  const errs = watch(page);
  await scenki(page);
  await page.mouse.move(3, 3);
  await page.evaluate(() => window.__krzykTest.maski.scenka(4));
  await expect.poll(async () => (await page.evaluate(() => window.__krzykTest.maski.stan())).stoi, { timeout: 40_000 }).toBe(true);
  const obraz = () => page.evaluate(() => document.querySelector('.kp-masks').toDataURL());
  const a = await obraz(); await page.waitForTimeout(1500);
  expect(await obraz()).toBe(a);                                                     // całkowity bezruch
  await page.mouse.move(4, 4); await page.waitForTimeout(300);
  expect((await scenka(page))?.off).toBe(false);                                     // drgnięcie do 3 px nie przerywa
  await page.mouse.move(40, 30);
  await expect.poll(() => scenka(page), { timeout: 5000 }).toBe(null);
  expect(errs).toEqual([]);
});

test('anxtan: wejście (ulica, szyb) i komora, bez błędów', async ({ page }) => {
  test.setTimeout(240_000);
  const errs = [];
  page.on('pageerror', e => errs.push(e.message));
  await page.emulateMedia({ reducedMotion: 'reduce' });   // bez animacji: klik od razu otwiera komorę (animacja wejścia sprawdzana ręcznie)
  await page.goto(`${BASE}/krzyk/anxtan/`);
  const fr = page.frameLocator('iframe.anx-fr');
  const wej = () => page.frames().find(f => /wejscie\.html/.test(f.url()));
  await expect.poll(async () => await wej()?.evaluate(() => !!window.INFO).catch(() => false), { timeout: 120_000 }).toBe(true);
  // stałe przyciski strony: język, karty (każda z trzech do wyboru) i dźwięk
  const gui = () => page.evaluate(() => document.documentElement.classList.contains('gui-busy'));
  await expect(page.locator('.lang-keys')).toBeVisible();
  await expect(page.locator('.snd-icon')).toBeVisible();
  expect(await gui()).toBe(false);
  await page.locator('.cards-nav .deck').click();
  await expect(page.locator('.scard:enabled .sr').nth(2)).toBeVisible({ timeout: 15_000 });
  await page.keyboard.press('Escape');
  await expect(page.locator('.spread')).toBeHidden();
  // zmiana języka na ulicy podmienia ulicę (hasła w szybie) i wraca
  const street = () => wej().evaluate(() => A.location.search);
  const other = await page.evaluate(() => (document.documentElement.lang === 'en' ? 'pl' : 'en'));
  await page.locator('.lang-keys button', { hasText: other.toUpperCase() }).click();
  await expect.poll(street, { timeout: 60_000 }).toContain(`lang=${other}`);
  // klawiatura: aktywny przycisk, Enter otwiera komorę
  await wej().evaluate(() => document.getElementById('kb').click());
  // w trakcie animacji język i karty są nieczynne, po pobudce wracają
  await expect.poll(gui).toBe(true);
  await expect(page.locator('.cards-nav .deck')).toHaveAttribute('aria-disabled', 'true');
  await expect(fr.locator('#fc.on')).toHaveCount(1, { timeout: 120_000 });
  await expect.poll(gui, { timeout: 60_000 }).toBe(false);
  expect(page.frames().filter(f => /ulica\.html/.test(f.url()))).toHaveLength(0);   // ulica oddała pamięć i kontekst WebGL
  const kom = () => page.frames().find(f => /komora\.html/.test(f.url()));
  // równe piksele: jeden piksel sceny to całkowita liczba pikseli urządzenia
  const px = await kom().evaluate(() => { const c = document.getElementById('c'); return c.getBoundingClientRect().width / c.width * devicePixelRatio; });
  expect(Math.abs(px - Math.round(px))).toBeLessThan(.01);
  expect(await kom().evaluate(() => document.getElementById('back').textContent)).toBe(other === 'en' ? '▾ BACK' : '▾ WRÓĆ');   // język zmieniony na ulicy
  const info = await kom().evaluate(() => window.__info());
  expect(info.items.map(i => i[0])).toEqual(expect.arrayContaining(['crt', 'phone', 'skeleton', 'drugs', 'reel']));
  expect(info.items.map(i => i[0])).not.toContain('board');
  // z klawiatury: Enter budzi maskę, Tab wybiera strefę, Enter przybliża, Esc wraca
  const key = k => kom().evaluate(k => window.dispatchEvent(new KeyboardEvent('keydown', { key: k })), k);
  await key('Enter');
  // głos Anxtan: przy wyłączonym dźwięku nie ma AudioContext, włączenie dźwięku strony w trakcie go tworzy, wyłączenie ucisza od razu
  const glos = () => kom().evaluate(() => window.__info().glos), dzwiek = v => page.evaluate(v => { localStorage.setItem('krzyk-sound', v ? 'on' : 'off'); window.dispatchEvent(new CustomEvent('krzyk-sound', { detail: v })); }, v);
  expect(await glos()).toBe(null);
  await dzwiek(true); expect(await glos()).toMatch(/running|suspended/);
  await dzwiek(false); expect(await glos()).toBe(null);
  await page.waitForTimeout(500);
  // muzyka: rusza po zapaleniu świateł, tylko przy włączonym dźwięku, i milknie od razu po wyłączeniu
  const muz = () => kom().evaluate(() => window.__info().muz);
  await page.waitForTimeout(3000); expect((await muz()).gra).toBe(false);
  await dzwiek(true); await expect.poll(async () => (await muz()).gra, { timeout: 15_000 }).toBe(true);
  // otoczenie z akustyką kanału: źródła w scenie, tylko przy włączonym dźwięku
  const oto = () => kom().evaluate(() => window.__info().oto); await expect.poll(async () => (await oto()).gra, { timeout: 15_000 }).toBe(true); expect((await oto()).zrodla).toEqual(expect.arrayContaining(['woda', 'leje', 'wiatrak', 'proj', 'tyka', 'f2', 'szczury']));
  await dzwiek(false); await expect.poll(async () => (await muz()).gra).toBe(false); expect((await oto()).gra).toBe(false);
  await key('Tab');
  expect(await kom().evaluate(() => window.__info().S.hov)).toBeTruthy();
  await expect.poll(() => kom().evaluate(() => { const i = window.__info(); return i.spj.id === i.S.hov && i.spj.k > .8; }), { timeout: 20_000 }).toBe(true);   // światło z oczu Anxtan pada na wybrany cel
  await key('Enter');
  await expect.poll(() => kom().evaluate(() => window.__info().S.zone)).toBeTruthy();
  await key('Escape');
  // zmiana języka w trakcie dociera do komory
  await page.evaluate(() => window.dispatchEvent(new CustomEvent('krzyk-lang', { detail: 'en' })));
  await expect.poll(() => kom().evaluate(() => document.getElementById('back').textContent)).toBe('▾ BACK');
  // karta Krzyk wraca na ekran wyboru person
  await page.locator('.cards-nav .deck').click();
  await expect(page.locator('.scard:enabled .sr').nth(2)).toBeVisible({ timeout: 15_000 });   // karty reagują dopiero po odwróceniu
  await page.locator('.scard').nth(1).click();
  await page.waitForURL(/\/krzyk\/#k-persony$/, { timeout: 30_000 });
  await expect(page.locator('#k-persony .kp-sel')).toBeInViewport({ ratio: .8, timeout: 15_000 });
  expect(errs).toEqual([]);
});

test('anxtan: stuknięcie we właz budzi twarz i sypie iskrami', async ({ page }) => {
  test.setTimeout(150_000);
  await page.goto(`${BASE}/krzyk/anxtan/`);
  const wej = () => page.frames().find(f => /wejscie\.html/.test(f.url()));
  await expect.poll(async () => await wej()?.evaluate(() => T0 !== null && now() > FADE).catch(() => false), { timeout: 120_000 }).toBe(true);
  // twarz odsunięta daleko w przyszłość: stuknięcie w zamkniętą pokrywę ma ją wywołać od razu
  const r = await wej().evaluate(() => {
    faces = [now() + 60]; const m = rect, b = c.getBoundingClientRect(), t = now();
    const at = (px, py) => c.dispatchEvent(new PointerEvent('pointerdown', { clientX: b.left + px * PX, clientY: b.top + py * PX, pointerType: 'touch' }));
    at(2, 2); const miss = isk.n, f1 = faces[0] - t; at((m[0] + m[2]) / 2, (m[1] + m[3]) / 2);
    return { miss, hit: isk.n, f1, f2: faces[0] - t };
  });
  expect(r.miss).toBe(1); expect(r.hit).toBe(2);
  expect(r.f1).toBeGreaterThan(50); expect(r.f2).toBeLessThan(1);
  // sama bliskość kursora też wypycha twarz, a oddalenie ją chowa
  const near = k => wej().evaluate(k => { faces = [now() + 60]; touchArm = null; const b = c.getBoundingClientRect(), m = rect; c.dispatchEvent(new PointerEvent('pointermove', { pointerType: 'mouse', clientX: b.left + (k ? (m[0] + m[2]) / 2 : 1) * PX, clientY: b.top + (k ? m[1] * .4 + m[3] * .6 : 1) * PX })); }, k);
  await near(true); await expect.poll(() => wej().evaluate(() => NEAR > .8 && clickable(now())), { timeout: 20_000 }).toBe(true);
  await near(false); await expect.poll(() => wej().evaluate(() => NEAR), { timeout: 20_000 }).toBeLessThan(.1);
});

// wiatr i gazety (public/krzyk/anxtan/gazety.js): przez kadr co jakiś czas przelatuje gazeta, papier się nie rozciąga i nie wchodzi pod ziemię, a zmiana języka niczego nie przerywa
test('anxtan: wiatr i gazety na ulicy', async ({ page }) => {
  test.setTimeout(150_000); const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.goto(`${BASE}/krzyk/anxtan/`);
  const wej = () => page.frames().find(f => /wejscie\.html/.test(f.url()));
  await expect.poll(async () => await wej()?.evaluate(() => T0 !== null && now() > 1 && !!A.GAZ).catch(() => false), { timeout: 120_000 }).toBe(true);
  const st = () => wej().evaluate(() => { const s = A.GAZ.stan(); return { ost: s.ost, lang: A.location.search }; }), a = await st();
  await expect.poll(async () => (await st()).ost, { timeout: 15_000 }).toBeGreaterThan(a.ost);                      // świat idzie razem z pętlą ulicy
  // zmiana języka: nowa ulica przejmuje gazety w tej samej chwili, w której były
  const other = await page.evaluate(() => (document.documentElement.lang === 'en' ? 'pl' : 'en')); await page.locator('.lang-keys button', { hasText: other.toUpperCase() }).click();
  await expect.poll(async () => (await st()).lang, { timeout: 60_000 }).toContain(`lang=${other}`); expect((await st()).ost).toBeGreaterThan(a.ost);
  // trzy minuty symulacji poza obrazem
  const r = await page.evaluate(async base => { const f = document.createElement('iframe'); f.style.cssText = 'position:fixed;left:-900px;width:64px;height:36px'; f.src = `${base}/krzyk/anxtan/ulica.html?w=64&h=36&lang=pl`; document.body.append(f);
    await new Promise(ok => { const w = setInterval(() => { try { if (f.contentDocument.title.startsWith('ok')) { clearInterval(w); ok(); } } catch (e) {} }, 100); });
    const A = f.contentWindow, o = { min: 9, naraz: 0, rozc: 0, nan: false, wiatr: [9, 0], nad: 0 }; A.street({ t: 0, ft: null, y: 0 });
    for (let i = 1; i < 180 * 25; i++) { A.GAZ.krok(i / 25); const I = A.GAZ.info(); o.wiatr = [Math.min(o.wiatr[0], I.wiatr), Math.max(o.wiatr[1], I.wiatr)]; o.naraz = Math.max(o.naraz, I.lata.filter(l => l && l.klej === null).length); if (I.lata.some(l => l && l.c[1] > .5)) o.nad++;
      if (i % 5 === 0) for (const s of A.GAZ.stan().A) { if (!s.zyje) continue; for (let k = 0; k < 35; k++) { const x = s.x[k * 3], y = s.x[k * 3 + 1]; if (!(Math.abs(x) < 20 && Math.abs(y) < 20)) o.nan = true; o.min = Math.min(o.min, y); if (k % 7 < 6) { const d = Math.hypot(x - s.x[k * 3 + 3], y - s.x[k * 3 + 4], s.x[k * 3 + 2] - s.x[k * 3 + 5]); o.rozc = Math.max(o.rozc, d / s.du); } } } }
    o.ile = A.GAZ.info().ile; A.freeGL(); f.remove(); return o; }, BASE);
  expect(r.nan).toBe(false); expect(r.min).toBeGreaterThan(-.01); expect(r.rozc).toBeLessThan(1.6);
  expect(r.wiatr[0]).toBeLessThan(1); expect(r.wiatr[1]).toBeGreaterThan(3.5);                                       // spokój i podmuchy
  expect(r.ile).toBeGreaterThan(8); expect(r.ile).toBeLessThan(30); expect(r.naraz).toBeLessThanOrEqual(2); expect(r.nad).toBeGreaterThan(300);
  expect(errs).toEqual([]);
});

// kursor strony (klucz i oko) nie przechodzi do ramek sam: ulica i komora ładują ten sam moduł (public/krzyk/kursor.js)
test('anxtan: kursor strony na ulicy i w komorze', async ({ page, isMobile }) => {
  test.skip(isMobile, 'na dotyku nie ma kursora');
  test.setTimeout(200_000);
  await page.emulateMedia({ reducedMotion: 'reduce' });      // właz klikalny od razu, bez animacji
  await page.goto(`${BASE}/krzyk/anxtan/`);
  const wej = () => page.frames().find(f => /wejscie\.html/.test(f.url())), kom = () => page.frames().find(f => /komora\.html/.test(f.url()));
  await expect.poll(async () => await wej()?.evaluate(() => T0 !== null && !!rect && lastHot === true).catch(() => false), { timeout: 120_000 }).toBe(true);
  // stan pod kursorem: element na wierzchu to płótno, a jego kursor to obrazek strony
  const kur = (f, x, y) => f.evaluate(([x, y]) => { const e = document.elementFromPoint(x, y); return { id: e.id, oko: e.hasAttribute('data-kz-eye'), wlasny: /url\(/.test(getComputedStyle(e).cursor), html: document.documentElement.className }; }, [x, y]);
  const blysk = f => f.evaluate(() => { window.__blysk = 0; new MutationObserver(() => { if (document.getElementById('c').getAttribute('data-kz') === 'glow') window.__blysk++; }).observe(document.getElementById('c'), { attributes: true }); });
  await page.mouse.move(6, 300); await page.mouse.move(8, 300);
  await expect.poll(() => kur(wej(), 8, 300)).toEqual({ id: 'c', oko: false, wlasny: true, html: '' });
  const w = await wej().evaluate(() => { const b = c.getBoundingClientRect(); return [b.left + (rect[0] + rect[2]) / 2 * PX, b.top + (rect[1] + rect[3]) / 2 * PX]; });
  await page.mouse.move(...w); await expect.poll(() => kur(wej(), ...w)).toEqual({ id: 'c', oko: true, wlasny: true, html: '' });
  await blysk(wej()); await page.mouse.click(...w);
  await expect.poll(() => wej().evaluate(() => window.__blysk)).toBeGreaterThan(0);
  await expect.poll(() => wej().evaluate(() => !!room && !busyNow()), { timeout: 120_000 }).toBe(true);
  // komora: maska na wodzie, potem przedmiot i „wróć”
  const poz = f => kom().evaluate(f => { const q = f === 'mask' ? window.__info().mask : window.__info().items.find(i => i[0] === f).slice(2), c = document.getElementById('c'), b = c.getBoundingClientRect(), s = b.width / c.width; return [q[0] * s + b.left, q[1] * s + b.top]; }, f);
  const nad = async (f, id = 'c') => expect.poll(async () => { const p = await poz(f); await page.mouse.move(p[0] + Math.random(), p[1]); return kur(kom(), ...p); }, { timeout: 20_000 }).toEqual({ id, oko: true, wlasny: true, html: '' });
  const obok = () => expect.poll(async () => { await page.mouse.move(650 + Math.random() * 4, 6); return kur(kom(), 652, 6); }, { timeout: 20_000 }).toEqual({ id: 'c', oko: false, wlasny: true, html: '' });
  await obok(); await nad('mask'); await obok(); await nad('mask');
  await blysk(kom()); await page.mouse.down(); await page.mouse.up();
  await expect.poll(() => kom().evaluate(() => window.__blysk)).toBeGreaterThan(0);
  await expect.poll(() => wej().evaluate(() => busyNow()), { timeout: 60_000 }).toBe(false);
  await nad('crt'); await page.mouse.down(); await page.mouse.up();
  await expect.poll(() => kom().evaluate(() => window.S.zone), { timeout: 20_000 }).toBe('office');
  await page.waitForTimeout(1500);
  await expect.poll(async () => { await page.mouse.move(680 + Math.random() * 4, 850); return kur(kom(), 682, 850); }).toEqual({ id: 'c', oko: true, wlasny: true, html: '' });   // „wróć”
  await obok();
});

// tabletki w fiolce i napój w butelce (fizyka.js): nic nie wychodzi za ścianki, bryły się nie przenikają, a po ruchu wszystko się uspokaja
test('anxtan: fizyka tabletek i napoju', async ({ page }) => {
  await page.goto(`${BASE}/krzyk/CREDITS.txt`);
  const w = await page.evaluate(async base => {
    const m = await import(`${base}/krzyk/anxtan/fizyka.js`); let s = 3; const los = () => (s = s * 16807 % 2147483647) / 2147483647;
    const sciany = [...Array.from({ length: 6 }, (_, i) => [Math.cos(i * Math.PI / 3), 0, Math.sin(i * Math.PI / 3), 1.5]), [0, -1, 0, 3.85], [0, 1, 0, 1.95]];
    const F = m.fiolka(sciany, Array.from({ length: 15 }, (_, i) => i % 3 ? m.KRAZEK : m.KAPSULKA), los, -3.85); let sciana = 0, a = 0;
    const krok = () => m.krokFiolki(F, [-Math.sin(a), -Math.cos(a), 0], [0, 0, Math.sin(a / 2), Math.cos(a / 2)], .04);
    for (let k = 0; k < 60; k++) krok(); for (let k = 0; k < 120; k++) { a += (k < 60 ? 2.3 : -1.5) * .04; krok(); sciana = Math.max(sciana, m.przenikanie(F).sciana); } for (let k = 0; k < 120; k++) krok();
    const P = Array.from({ length: 420 }, () => [los() - .5, los() * 2, los() - .5]), L = m.napoj(P, .5); let b = 0, przechyl = 0, obj = 0;
    for (let k = 0; k < 160; k++) { if (k < 10) b += .12; const c = Math.cos(b), z = Math.sin(b), M = [c, z, 0, 0, -z, c, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]; m.krokNapoju(L, [0, 0, Math.sin(b / 2), Math.cos(b / 2)], M, .04); przechyl = Math.max(przechyl, Math.abs(L.n[0]));
      obj = Math.max(obj, Math.abs(P.filter(p => (p[0] * c - p[1] * z) * L.n[0] + (p[0] * z + p[1] * c) * L.n[1] + p[2] * L.n[2] < L.d).length / 420 - .5)); }
    return { sciana, koniec: m.przenikanie(F), przechyl, obj, spokoj: Math.hypot(L.n[0], L.n[2]) };
  }, BASE);
  expect(w.sciana).toBeLessThan(.05); expect(w.koniec.sasiad).toBeLessThan(.09); expect(w.koniec.ruch).toBeLessThan(6);
  expect(w.przechyl).toBeGreaterThan(.1); expect(w.obj).toBeLessThan(.03); expect(w.spokoj).toBeLessThan(.02);
});

// wino w butelce: bryła jest zamknięta i przylega do szkła, a w żadnym z 60 ustawień (też do góry dnem) pod powierzchnią nie prześwituje puste wnętrze
test('anxtan: wino wypełnia butelkę pod każdym kątem', async ({ page, isMobile }) => {
  test.setTimeout(240_000); const errs = watch(page);
  await page.goto(`${BASE}/krzyk/anxtan/komora.html?noview&lang=pl${isMobile ? '&port' : ''}`);
  await page.waitForFunction(() => document.title === 'ok', null, { timeout: 120_000 });
  const w = await page.evaluate(() => {
    const T = window.__T, OB = window.__OB, cv = document.getElementById('c'); view(30); inspect('bottle', 30); let t = 30.6; view(t);
    const M = []; window.__IO().traverse(m => { if (m.isMesh && m.visible) M.push(m); }); const wino = M.find(m => m.userData.plyn), szklo = M.filter(m => m !== wino && m.geometry.index && m.geometry.attributes.position.count > 600)[0];
    // zamknięta: każda krawędź należy do dwóch trójkątów, przebiegana raz w jedną, raz w drugą stronę
    const I = wino.geometry.index.array, E = new Set(); for (let i = 0; i < I.length; i += 3) for (let k = 0; k < 3; k++) E.add(I[i + k] + '_' + I[i + (k + 1) % 3]);
    const zamk = E.size === I.length && [...E].every(e => E.has(e.split('_').reverse().join('_')));
    szklo.geometry.computeBoundingBox(); wino.geometry.computeBoundingBox(); const a = szklo.geometry.boundingBox, b = wino.geometry.boundingBox, luz = Math.max(b.min.x - a.min.x, a.max.x - b.max.x, b.min.y - a.min.y, b.min.z - a.min.z, a.max.z - b.max.z), wystaje = Math.min(b.min.x - a.min.x, a.max.x - b.max.x, b.min.y - a.min.y, b.min.z - a.min.z, a.max.z - b.max.z);
    // obraz: samo wino (reszta schowana), w miejscu każdego punktu wnętrza leżącego wyraźnie pod powierzchnią ma być czerwone
    const u = wino.material.uniforms, V = wino.geometry.attributes.position, P = [], p = new T.Vector3(), o = new T.Vector3((b.min.x + b.max.x) / 2, 0, (b.min.z + b.max.z) / 2);
    for (let i = 0; i < V.count; i++) for (const k of [.5, .8]) P.push([o.x + (V.getX(i) - o.x) * k, V.getY(i) * .96 - .04, o.z + (V.getZ(i) - o.z) * k]); for (const k of [-1.8, -1.2, -.8, -.4]) P.push([o.x, k, o.z]);
    M.forEach(m => { if (m !== wino) m.visible = false; }); const k2 = document.createElement('canvas'); k2.width = cv.width; k2.height = cv.height; const x = k2.getContext('2d', { willReadFrequently: true }); let n = 0, puste = 0, katow = 0;
    for (const rx of [-2.6, -.7, 0, .7, Math.PI]) for (let i = 0; i < 12; i++) { const ry = i * Math.PI / 6; Object.assign(OB, { x: rx, y: ry, tx: rx, ty: ry, z: 1, zb: 1, sam: 0 }); for (let k = 0; k < 3; k++) { OB.t = null; t += .04; view(t); } katow++;
      x.drawImage(cv, 0, 0); const D = x.getImageData(0, 0, cv.width, cv.height).data; wino.updateWorldMatrix(true, false);
      for (const q of P) { p.set(...q).applyMatrix4(wino.matrixWorld); if (p.dot(new T.Vector3(u.pow_.value.x, u.pow_.value.y, u.pow_.value.z)) > u.pow_.value.w - .05) continue; p.project(window.__icam); const X = Math.round((p.x + 1) / 2 * cv.width), Y = Math.round((1 - p.y) / 2 * cv.height), j = (Y * cv.width + X) * 4; n++; if (!(D[j] > 9 && D[j] > D[j + 1] * 1.6)) puste++; } }
    return { zamk, luz, wystaje, n, puste, katow };
  });
  expect(w.zamk).toBe(true); expect(w.wystaje).toBeGreaterThan(.01); expect(w.luz).toBeLessThan(.06); expect(w.katow).toBe(60); expect(w.n).toBeGreaterThan(5000); expect(w.puste / w.n).toBeLessThan(.002); expect(errs).toEqual([]);
});

// oglądanie przedmiotu myszą: trzymanie tylko obraca, przybliża kółko (też szczypanie na gładziku), dwuklik i klawisze; po odłożeniu przybliżenie wraca do 1
test('anxtan: trzymanie obraca, kółko i dwuklik przybliżają', async ({ page, isMobile }) => {
  test.skip(isMobile, 'mysz'); test.setTimeout(200_000); const errs = watch(page);
  await page.emulateMedia({ reducedMotion: 'reduce' }); await page.goto(`${BASE}/krzyk/anxtan/komora.html?live&fit&lang=pl`); await page.waitForFunction(() => document.title === 'ok' && window.__t() > 8, null, { timeout: 120_000 });
  await page.keyboard.press('Enter'); const ob = () => page.evaluate(() => window.__info().ob); await page.waitForTimeout(6000);
  await page.evaluate(() => { zoomTo('office', __t()); inspect('crt', __t()); }); await expect(page.locator('#cap .ob')).toHaveText('przeciągnij: obrót · kółko: przybliżenie');
  const X = 683, Y = 380; await page.mouse.move(X, Y); await page.mouse.down(); await page.waitForTimeout(1500); expect((await ob()).z).toBe(1);   // długie trzymanie
  await page.mouse.move(X + 160, Y, { steps: 6 }); await page.waitForTimeout(1200); const o1 = await ob(); expect(o1.z).toBe(1); expect(o1.y).toBeGreaterThan(.3); await page.waitForTimeout(3000); expect((await ob()).ty).toBeCloseTo(o1.ty, 5); await page.mouse.up();
  await page.mouse.wheel(0, -120); await expect.poll(async () => (await ob()).z, { timeout: 15_000 }).toBeGreaterThan(1.15); expect((await ob()).zb).toBeLessThan(1.3);
  for (let i = 0; i < 8; i++) await page.mouse.wheel(0, -120); await expect.poll(async () => (await ob()).zb).toBeCloseTo(1.65, 5);
  for (let i = 0; i < 9; i++) await page.mouse.wheel(0, 120); await expect.poll(async () => (await ob()).zb).toBe(1);
  // kroki w wierszach i szczypanie gładzika działają, a przeglądarka nic z nimi nie robi
  const kolo = o => page.evaluate(o => { const e = new WheelEvent('wheel', { bubbles: true, cancelable: true, ...o }); document.getElementById('c').dispatchEvent(e); return e.defaultPrevented; }, o);
  expect(await kolo({ deltaY: -3, deltaMode: 1 })).toBe(true); const z1 = (await ob()).zb; expect(z1).toBeGreaterThan(1.1); expect(z1).toBeLessThan(1.3);
  expect(await kolo({ deltaY: -8, ctrlKey: true })).toBe(true); expect((await ob()).zb).toBeGreaterThan(z1 * 1.05); await page.keyboard.press('-'); await page.keyboard.press('-'); await page.keyboard.press('-'); expect((await ob()).zb).toBe(1);
  await page.mouse.dblclick(X, Y); expect((await ob()).zb).toBeCloseTo(1.65, 5); await page.waitForTimeout(600); await page.mouse.dblclick(X, Y); expect((await ob()).zb).toBe(1);
  await page.keyboard.press('+'); await page.keyboard.press('Escape'); expect((await ob()).zb).toBe(1); expect(await kolo({ deltaY: -120 })).toBe(false); expect((await ob()).zb).toBe(1);
  await page.evaluate(() => inspect('phone', __t())); expect((await ob()).z).toBe(1); expect(errs).toEqual([]);
});

// uśpienie karty na telefonie: grafika przepada, płótna tekstur są puste; po powrocie mają odzyskać piksele (zapas.js)
test('anxtan: komora po uśpieniu karty odzyskuje tekstury', async ({ page }) => {
  test.setTimeout(120_000);
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.addInitScript(() => { window.__pl = []; const o = document.createElement.bind(document); document.createElement = (t, ...a) => { const e = o(t, ...a); if (t === 'canvas') window.__pl.push(e); return e; }; });
  await page.goto(`${BASE}/krzyk/anxtan/komora.html?live&fit&lang=pl`);
  await expect.poll(() => page.title(), { timeout: 90_000 }).toBe('ok');
  await page.waitForTimeout(1500);
  const pelne = () => page.evaluate(() => window.__pl.filter(c => { if (c.isConnected || !c.width || c.width > 256) return false; const x = c.getContext('2d'); return x && x.getImageData(0, 0, c.width, c.height).data.some(v => v); }).length);
  const przed = await pelne(); expect(przed).toBeGreaterThan(50);
  await page.evaluate(() => { const g = document.getElementById('c').getContext('webgl2') || document.getElementById('c').getContext('webgl'); window.__utrata = g.getExtension('WEBGL_lose_context'); window.__utrata.loseContext();
    window.__pl.forEach(c => { const x = !c.isConnected && c.getContext('2d'); if (x) x.clearRect(0, 0, c.width, c.height); }); });
  expect(await pelne()).toBeLessThan(5);
  await page.waitForTimeout(300); await page.evaluate(() => window.__utrata.restoreContext());
  await expect.poll(pelne, { timeout: 20_000 }).toBeGreaterThan(przed * .7)   /* reszta to płótna pomocnicze, nie tekstury */;
});

test('anxtan: komora na dotyk (pełny kadr, przesuwanie, strefa, przedmiot, wróć)', async ({ page }) => {
  test.setTimeout(200_000);
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.goto(`${BASE}/krzyk/anxtan/`);
  const wej = () => page.frames().find(f => /wejscie\.html/.test(f.url())), kom = () => page.frames().find(f => /komora\.html/.test(f.url()));
  await expect.poll(async () => await wej()?.evaluate(() => !!window.INFO).catch(() => false), { timeout: 120_000 }).toBe(true);
  await wej().evaluate(() => document.getElementById('kb').click());
  await expect.poll(() => wej().evaluate(() => !!room && !busyNow()), { timeout: 120_000 }).toBe(true);
  // kadr wypełnia okno, a środek obrazu jest w środku okna (nic nie ucięte z jednego boku)
  const k = await kom().evaluate(() => { const c = document.getElementById('c'), b = c.getBoundingClientRect(); return { l: b.left, t: b.top, w: b.width, h: b.height, s: b.width / c.width, sy: b.height / c.height, W: innerWidth, H: innerHeight }; });
  expect(k.w).toBeGreaterThanOrEqual(k.W - 1); expect(k.w).toBeLessThan(k.W + 2 * k.s); expect(k.h).toBeGreaterThanOrEqual(k.H - 1); expect(k.h).toBeLessThan(k.H + 2 * k.s);
  expect(Math.abs(k.l + k.w / 2 - k.W / 2)).toBeLessThan(1.5); expect(Math.abs(k.s - k.sy)).toBeLessThan(.01);
  const fire = (type, x, y) => kom().evaluate(([type, x, y]) => document.getElementById('c').dispatchEvent(new PointerEvent(type, { clientX: x, clientY: y, pointerType: 'touch', pointerId: 7, isPrimary: true, bubbles: true })), [type, x, y]);
  const tap = async (x, y) => { await fire('pointerdown', x, y); await fire('pointerup', x, y); };
  const drag = async dx => { const x = k.W / 2, y = k.H * .55; await fire('pointerdown', x, y); for (let i = 1; i <= 8; i++) await fire('pointermove', x + dx * i / 8, y); await page.waitForTimeout(150); await fire('pointerup', x + dx, y); await page.waitForTimeout(700); };
  const at = id => kom().evaluate(id => window.__info().items.find(i => i[0] === id).slice(2), id), S = () => kom().evaluate(() => [window.S.zone, window.S.insp && window.S.insp.id]);
  const scr = ([x, y]) => [x * k.s + k.l, y * k.s + k.t];
  await kom().evaluate(() => window.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter' })));
  await page.waitForTimeout(600);
  await expect.poll(() => wej().evaluate(() => busyNow()), { timeout: 60_000 }).toBe(false);
  const x0 = (await at('crt'))[0]; await drag(k.W * .35); const x1 = (await at('crt'))[0];
  expect(x1 - x0).toBeGreaterThan(20);                         // przeciągnięcie w prawo odsłania biuro po lewej
  expect(await S()).toEqual([null, null]);                     // i niczego nie klika
  await tap(...scr(await at('crt')));
  await expect.poll(async () => (await S())[0], { timeout: 15_000 }).toBe('office');   // jedno puknięcie wystarcza
  await page.waitForTimeout(2000);
  await tap(...scr(await at('crt')));
  await expect.poll(async () => (await S())[1], { timeout: 15_000 }).toBe('crt');
  expect(await kom().evaluate(() => +getComputedStyle(document.getElementById('back')).opacity)).toBeGreaterThan(.5);
  // obrót: nawet bardzo szybkie przeciągnięcie przez cały ekran nie obraca przedmiotu na drugą stronę; dwa palce przybliżają
  const ob = () => kom().evaluate(() => window.__info().ob), y0 = (await ob()).y;
  await fire('pointerdown', 20, k.H * .4); await fire('pointermove', k.W * .5, k.H * .4); await fire('pointermove', k.W - 10, k.H * .4); await fire('pointerup', k.W - 10, k.H * .4);
  await expect.poll(async () => (await ob()).y - y0, { timeout: 15_000 }).toBeGreaterThan(.4); expect((await ob()).y - y0).toBeLessThan(1.6);
  const palec = (type, id, x) => kom().evaluate(([type, id, x, y]) => document.getElementById('c').dispatchEvent(new PointerEvent(type, { clientX: x, clientY: y, pointerType: 'touch', pointerId: id, isPrimary: id === 7, bubbles: true })), [type, id, x, k.H * .4]);
  await palec('pointerdown', 7, k.W * .45); await palec('pointerdown', 8, k.W * .55); await palec('pointermove', 8, k.W * .7); await palec('pointermove', 7, k.W * .3); await palec('pointerup', 7, k.W * .3); await palec('pointerup', 8, k.W * .7);
  await expect.poll(async () => (await ob()).z, { timeout: 15_000 }).toBeGreaterThan(1.4); expect((await S())[1]).toBe('crt');
  await tap(k.W / 2, k.H - 12);
  await expect.poll(S, { timeout: 15_000 }).toEqual(['office', null]);
});

test('krzyk: kafelki rozpadają się i wracają', async ({ page }) => {
  test.setTimeout(90_000);
  await page.goto(`${BASE}/krzyk/`);
  await page.waitForFunction(() => window.__krzykTest?.rooms, null, { timeout: 30_000 });
  await page.evaluate(() => document.querySelector('[data-room]').scrollIntoView({ block: 'center', behavior: 'instant' }));
  await page.waitForTimeout(1500);
  const n = await page.locator('[data-room]').count(), gone = page.locator('[data-room].k-gone');
  // w chwili kliknięcia widać dalej prawdziwe kafelki (całe, bez dziur), a nakładka jest pusta: obraz nie przeskakuje; odłamki przejmuje po jednym
  const start = await page.evaluate(() => { const T = window.__krzykTest, el = [...document.querySelectorAll('[data-room]')]; T.rooms(true, el[0].dataset.room); T.rozpad.hold();
    const stan = () => { const o = document.querySelector('.k-shard-ov'), d = o.getContext('2d').getImageData(0, 0, o.width, o.height).data; let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i]) n++; return { px: n, gone: el.filter(e => e.classList.contains('k-gone')).length, clip: el.filter(e => e.style.clipPath).length }; };
    const a = stan(); let b = a; for (let t = .1; t < T.rozpad.T && !b.clip; t += .1) { T.rozpad.draw(t); b = stan(); } T.rozpad.draw(0); const c = stan(); T.rooms(true, el[0].dataset.room); return { a, b, c }; });
  expect(start.a).toEqual({ px: 0, gone: 0, clip: 0 }); expect(start.b.clip).toBeGreaterThan(0); expect(start.c).toEqual(start.a);
  await expect(gone).toHaveCount(n - 1, { timeout: 20_000 });
  await page.evaluate(() => window.__krzykTest.rooms(false));
  await expect(gone).toHaveCount(0, { timeout: 30_000 });
  await expect(page.locator('.k-shard-ov')).toHaveCount(0, { timeout: 30_000 });
  expect(await page.evaluate(() => [...document.querySelectorAll('[data-room]')].filter(e => e.style.clipPath || e.style.transform || e.style.transition).length)).toBe(0);
});

// iskry po kliknięciu na ekranie wyboru: każdy klik (także w puste miejsce i w maskę bez lokacji) daje znak na płótnie iskier
test('persony: kliknięcie sypie iskrami', async ({ page, isMobile }) => {
  await page.addInitScript(() => { window.__krzykTest = {}; });
  await page.goto('/My_site/krzyk/');
  await page.waitForFunction(() => window.__krzykTest.iskry && window.__krzykTest.maski);
  await page.evaluate(() => document.getElementById('k-persony').scrollIntoView({ behavior: 'instant' }));
  await page.waitForTimeout(800);
  const stoir = page.locator('.kp-part[data-p="2"] .kp-hit'), r = await stoir.boundingBox();
  const press = (x, y) => isMobile ? page.touchscreen.tap(x, y) : page.mouse.click(x, y);
  for (const [i, x, y] of [[1, r.x + r.width / 2, r.y + r.height / 2], [2, 24, r.y + r.height / 2]]) {
    await press(x, y);
    await expect.poll(() => page.evaluate(() => window.__krzykTest.iskry.n || 0)).toBe(i);
  }
});

test('brama: dźwięki grają tylko przy włączonym dźwięku', async ({ page, isMobile }) => {
  const errs = watch(page); test.setTimeout(90_000);
  await page.addInitScript(() => { window.__krzykTest = {}; window.__ac = 0; for (const n of ['AudioContext', 'webkitAudioContext']) if (window[n]) window[n] = class extends window[n] { constructor(...a) { super(...a); window.__ac++; } }; });
  const pliki = []; page.on('request', r => { if (r.url().includes('/gate/snd/')) pliki.push(r.url()); });
  const zejdz = async () => { await page.goto('/My_site/'); await page.locator('#gEnter').click(); await expect(page.locator('.paths.ready')).toBeVisible({ timeout: 25_000 }); };
  await zejdz(); expect(pliki).toEqual([]); expect(await page.evaluate(() => window.__ac)).toBe(0);
  await page.evaluate(() => localStorage.setItem('krzyk-sound', 'on'));
  await zejdz();
  const naj = () => page.evaluate(() => window.__krzykTest.brama.filter(n => n.startsWith('naj')));
  if (!isMobile) { for (const i of [0, 1, 0]) { await page.locator('.path').nth(i).hover(); await page.waitForTimeout(300); } expect(await naj()).toEqual(['najk', 'najm', 'najk']); }   // każde najechanie na kartę odzywa się osobno
  await page.locator('.path').first().click(); await page.waitForURL('**/krzyk/', { timeout: 20_000 });
  const byly = await page.evaluate(() => [...new Set(window.__krzykTest.brama)].filter(n => !['ramka', 'sztandary', 'najk', 'najm'].includes(n)).sort());   // kolejność wczytania bywa różna, a ramka i sztandary na wolnej maszynie wypadają po kliknięciu
  expect(byly).toEqual(['dno', 'dol', 'karta', 'kurtyna', 'pekniecie', 'tlo']); expect(errs).toEqual([]);
});

test('brama: w czasie czekania słychać tło, a sztandary i ramka powstają z dźwiękiem', async ({ page }) => {
  const errs = watch(page); await page.addInitScript(() => { window.__krzykTest = {}; }); await page.goto('/My_site/');
  await expect(page.locator('#gEnter')).toBeVisible(); await page.waitForTimeout(3500); expect(await page.evaluate(() => window.__krzykTest.brama || [])).toEqual([]);
  await page.locator('.snd-icon').click();                                            // dopiero teraz dźwięk: sztandary i ramka powstają jeszcze raz, żeby było je słychać
  await expect.poll(() => page.evaluate(() => [...new Set(window.__krzykTest.brama || [])].sort()), { timeout: 15_000 }).toEqual(['ramka', 'ramkaz', 'sztandary', 'tlo']);
  await expect(page.locator('#gFrame')).not.toHaveClass(/swap/); expect(errs).toEqual([]);
});

test('dźwięk: plus i minus tylko przy włączonym, głośność zostaje w pamięci', async ({ page }) => {
  const errs = watch(page); await page.addInitScript(() => localStorage.setItem('krzyk-lang', 'pl')); await page.goto('/My_site/maszynologia/');
  const ik = page.locator('.snd-icon'), v = page.locator('.snd-v'), poziom = () => page.locator('.snd-vol').getAttribute('aria-label');
  await expect(ik).toBeVisible(); await expect(v).toHaveCount(0);
  await ik.click(); await expect(v).toHaveCount(2); expect(await poziom()).toBe('Głośność 5 z 8');
  await page.locator('.snd-vol').evaluate(e => Promise.all(e.getAnimations().map(q => q.finished)));                              // już wysunięte zza oscyloskopu
  const [a, b, c] = await Promise.all([v.nth(0), v.nth(1), ik.locator('canvas')].map(l => l.boundingBox()));   // dwa kwadraty nad ikonką, razem jej szerokość
  expect(a.width).toBe(a.height); expect(b.y).toBe(a.y); expect(a.width + b.width).toBe(c.width); expect(b.x).toBe(a.x + a.width); expect(a.y + a.height).toBeLessThanOrEqual(c.y);
  for (let i = 0; i < 5; i++) await v.nth(1).click({ force: true });
  expect(await poziom()).toBe('Głośność 8 z 8'); await expect(v.nth(1)).toHaveAttribute('aria-disabled', 'true');
  await v.nth(0).click(); expect(await page.evaluate(() => localStorage.getItem('krzyk-vol'))).toBe('7');
  await page.reload(); await expect(v).toHaveCount(2); expect(await poziom()).toBe('Głośność 7 z 8');
  await ik.click(); await expect(v).toHaveCount(0); expect(errs).toEqual([]);
});

test('krzyk: dźwięki wejścia, kafelków i nieba tylko przy włączonym dźwięku', async ({ page, isMobile }) => {
  const errs = watch(page); test.setTimeout(150_000);
  await page.addInitScript(() => { window.__krzykTest = {}; window.__ac = 0; for (const n of ['AudioContext', 'webkitAudioContext']) if (window[n]) window[n] = class extends window[n] { constructor(...a) { super(...a); window.__ac++; } }; });
  const pliki = []; page.on('request', r => { if (r.url().includes('/krzyk/snd/')) pliki.push(r.url()); });
  const graly = () => page.evaluate(() => window.__krzykTest.krzyk || []), kafelek = k => page.locator(`[data-room="${k}"]`);
  const wolne = () => expect.poll(() => page.evaluate(() => !document.querySelector('.rooms-busy, .k-shatter')), { timeout: 30_000 }).toBe(true);
  await page.goto('/My_site/krzyk/'); await expect(page.locator('.krzyk.dev')).toHaveCount(1, { timeout: 20_000 });
  await kafelek('walkman').scrollIntoViewIfNeeded(); await kafelek('walkman').hover(); await page.waitForTimeout(1800);
  expect(pliki).toEqual([]); expect(await page.evaluate(() => window.__ac)).toBe(0);
  await page.evaluate(() => localStorage.setItem('krzyk-sound', 'on'));
  await page.goto('/My_site/krzyk/'); await expect.poll(graly, { timeout: 20_000 }).toEqual(expect.arrayContaining(['kolaz', 'stempel']));
  await expect.poll(async () => (await graly()).some(n => n.startsWith('klaw')), { timeout: 20_000 }).toBe(true);
  for (const [k, n] of [['walkman', 'sluchawki'], ['heads', 'portal'], ['minidv', 'kamera'], ['phone', 'telefon']]) {
    await kafelek(k).scrollIntoViewIfNeeded(); await wolne(); await page.evaluate(() => { window.__krzykTest.krzyk = []; });
    if (!isMobile) { await kafelek(k).hover(); await expect.poll(graly).toEqual(expect.arrayContaining([expect.stringMatching(/^na-/)])); }
    await kafelek(k).click(); await expect.poll(graly, { timeout: 30_000 }).toEqual(expect.arrayContaining(['rozpad', n]));
    await expect.poll(() => page.evaluate(() => !!document.querySelector('.rooms-busy')), { timeout: 30_000 }).toBe(false);
    if (k === 'heads') { const niebo = () => page.evaluate(() => window.__krzykTest.nieboGlos()); await expect.poll(async () => (await niebo()).g, { timeout: 15_000 }).toBeGreaterThan(.5); }
  }
  await kafelek('phone').scrollIntoViewIfNeeded(); await expect.poll(graly, { timeout: 15_000 }).toContain('powrot');
  expect((await page.evaluate(() => window.__krzykTest.nieboGlos())).k).toBe(0);                                                          // poza ekranem wyboru niebo milczy
  expect(errs).toEqual([]);
});

test('krzyk: odjechanie od klikniętej kasety nie blokuje kafelków', async ({ page }) => {
  const errs = watch(page); await page.addInitScript(() => { window.__krzykTest = {}; });
  await page.goto('/My_site/krzyk/'); await expect(page.locator('.krzyk.dev')).toHaveCount(1, { timeout: 20_000 });
  const kas = page.locator('[data-room="minidv"]'), zajete = () => page.evaluate(() => !!document.querySelector('.rooms-busy'));
  await kas.scrollIntoViewIfNeeded(); await page.waitForTimeout(2500);                                       // model kasety jest wczytany
  await kas.click(); expect(await zajete()).toBe(true);
  await page.evaluate(() => { document.documentElement.classList.remove('k-snap'); scrollTo(0, 0); });      // gość odjeżdża, zanim kaseta się zapadnie
  await expect(page.locator('.hc-ov')).toHaveCount(1, { timeout: 15_000 }); await expect.poll(zajete, { timeout: 30_000 }).toBe(false);
  expect(errs).toEqual([]);
});

test('anxtan: dźwięki ulicy, łapy, szybu i planszy tylko przy włączonym dźwięku', async ({ page }) => {
  test.setTimeout(240_000); const errs = []; page.on('pageerror', e => errs.push(e.message));
  await page.addInitScript(() => { window.__glosTest = []; });
  const pliki = []; page.on('request', r => { if (/anxtan\/snd\/(?!komora)/.test(r.url())) pliki.push(r.url()); });
  await page.goto(`${BASE}/krzyk/anxtan/`);
  const wej = () => page.frames().find(f => /wejscie\.html/.test(f.url())), graly = () => wej().evaluate(() => [...window.__glosTest]);
  await expect.poll(async () => await wej()?.evaluate(() => !!window.INFO && !!GL).catch(() => false), { timeout: 120_000 }).toBe(true);
  expect(pliki).toEqual([]);
  await page.locator('.snd-icon').click(); await expect.poll(graly, { timeout: 15_000 }).toEqual(expect.arrayContaining(['ulica', 'pokrywa', 'podmuch', 'trzepot', 'szura']));  // włączony w trakcie: rusza od razu
  await wej().evaluate(() => { GL.dal('bar'); GL.dal('pies'); }); await expect.poll(async () => (await graly()).filter(n => /^(bar|pies)\d/.test(n)).length, { timeout: 15_000 }).toBeGreaterThanOrEqual(2);      // saksofon z baru i pies z oddali
  await expect.poll(() => wej().evaluate(() => { if (clickT === null) document.getElementById('kb').click(); return clickT !== null; }), { timeout: 60_000, intervals: [100] }).toBe(true);
  await expect.poll(graly, { timeout: 30_000 }).toEqual(expect.arrayContaining(['lapa', 'szyb']));
  await expect.poll(graly, { timeout: 90_000 }).toContain('plansza');
  await expect.poll(() => wej().evaluate(() => room && GL.info().graja.length === 0), { timeout: 90_000 }).toBe(true);
  expect(errs).toEqual([]);
});

test('dźwięk: niebo person schodzi w tło, gdy prowadzi inny dźwięk, i wraca', async ({ page }) => {
  const errs = watch(page); test.setTimeout(60_000);
  await page.addInitScript(() => { window.__krzykTest = {}; try { localStorage.setItem('krzyk-sound', 'on'); } catch (e) {} });
  await page.goto('/My_site/krzyk/#k-persony'); await page.locator('.cards-nav .deck').click(); await expect.poll(() => page.evaluate(() => window.__krzykTest.karty || []), { timeout: 15_000 }).toContain('rozklad');
  const tlo = () => page.evaluate(() => window.__krzykTest.nieboGlos().tlo);
  await expect.poll(tlo, { timeout: 10_000 }).toBe(1); await page.evaluate(() => dispatchEvent(new CustomEvent('krzyk-glos-glowny', { detail: 2 }))); expect(await tlo()).toBeLessThan(.5);
  await expect.poll(tlo, { timeout: 5_000 }).toBe(1); expect(errs).toEqual([]);
});

test('język: suwak klika tylko przy włączonym dźwięku i tylko przy zmianie', async ({ page }) => {
  const errs = watch(page); await page.addInitScript(() => { window.__krzykTest = {}; if (!sessionStorage.getItem('raz')) { sessionStorage.setItem('raz', '1'); localStorage.setItem('krzyk-lang', 'pl'); } });
  const pliki = []; page.on('request', r => { if (r.url().includes('/suwak.mp3')) pliki.push(r.url()); });
  await page.goto('/My_site/maszynologia/'); const k = l => page.locator('.lang-keys button', { hasText: l }), wolny = () => expect(page.locator('.lang-keys')).not.toHaveClass(/busy/, { timeout: 8_000 });
  await k('EN').click(); await wolny(); expect(pliki).toEqual([]);
  await page.locator('.snd-icon').click(); await k('PL').click(); await expect.poll(() => page.evaluate(() => window.__krzykTest.jezyk || [])).toEqual(['suwak']);
  await wolny(); await k('PL').click(); await page.waitForTimeout(400); expect(await page.evaluate(() => window.__krzykTest.jezyk)).toEqual(['suwak']); expect(errs).toEqual([]);
});

test('karty: najechanie, rozkład, zwijanie i wybór mają dźwięk tylko przy włączonym dźwięku', async ({ page, isMobile }) => {
  const errs = watch(page); test.setTimeout(60_000);
  await page.addInitScript(() => { window.__krzykTest = {}; });
  const pliki = []; page.on('request', r => { if (r.url().includes('/gate/snd/')) pliki.push(r.url()); });
  const graly = () => page.evaluate(() => (window.__krzykTest.karty || []).filter(n => !n.startsWith('naj'))), otworz = async () => { await page.locator('.cards-nav .deck').click(); await expect(page.locator('.scard:enabled .sr').first()).toBeVisible({ timeout: 15_000 }); };
  await page.goto('/My_site/maszynologia/'); await otworz(); await page.keyboard.press('Escape'); await expect(page.locator('.spread')).toBeHidden(); expect(pliki).toEqual([]);
  await page.locator('.snd-icon').click();
  const ile = n => page.evaluate(n => (window.__krzykTest.karty || []).filter(k => k === n).length, n), deck = page.locator('.cards-nav .deck');
  if (!isMobile) { for (let i = 1; i < 4; i++) { await page.mouse.move(300, 600); await page.waitForTimeout(250); await deck.hover(); await expect.poll(() => ile('najazd')).toBe(i); } }   // każde wejście kursora; na dotyku najechania nie ma
  await otworz(); await expect.poll(graly).toEqual(['rozklad']);
  if (!isMobile) { const k = page.locator('.scard:enabled').first(), n = await ile('najr'); await page.mouse.move(20, 700); await page.waitForTimeout(250); await k.hover(); await expect.poll(() => ile('najr')).toBeGreaterThan(n); }
  const b = await deck.boundingBox(), przed = await ile('najazd'); await page.mouse.move(b.x + 60, b.y + 40);   // ikonka wraca pod nieruchomy kursor: cisza
  await page.keyboard.press('Escape'); await expect(page.locator('.spread')).toBeHidden(); await expect.poll(graly).toEqual(['rozklad', 'zwin']); await page.waitForTimeout(300); expect(await ile('najazd')).toBe(przed);
  await otworz(); await page.locator('.scard:enabled').first().click(); await expect.poll(graly, { timeout: 10_000 }).toEqual(['rozklad', 'zwin', 'rozklad', 'wybierz', 'kurtyna']);
  expect(errs).toEqual([]);
});

test('maszynologia: dyskretne dźwięki i przejście projektu tylko przy włączonym dźwięku', async ({ page, isMobile }) => {
  const errs = watch(page); await page.addInitScript(() => { window.__krzykTest = {}; }); const pliki = []; page.on('request', r => { if (r.url().includes('/maszyn/snd/')) pliki.push(r.url()); });
  const link = page.locator('a.lk[data-k="A"]').first(), graly = () => page.evaluate(() => [...(window.__krzykTest.maszyn || [])]);
  await page.goto('/My_site/maszynologia/'); await expect(link).toBeAttached({ timeout: 15_000 }); await page.waitForTimeout(2500); expect(pliki).toEqual([]);
  await page.evaluate(() => localStorage.setItem('krzyk-sound', 'on')); await page.reload(); await expect.poll(graly, { timeout: 15_000 }).toEqual(['start']);
  await page.waitForTimeout(2500); await page.mouse.wheel(0, 500); await page.waitForTimeout(900); expect(await graly()).toEqual(['start']);   // przewijanie i czytanie są ciche
  await expect(() => link.scrollIntoViewIfNeeded({ timeout: 2000 })).toPass({ timeout: 15_000 }); /* plik NFO układa się jeszcze od nowa i podmienia linki */ await page.waitForTimeout(800); if (!isMobile) { await link.hover(); await expect.poll(graly).toEqual(['start', 'najedz']); }
  await link.click(); await expect(page.locator('.pj-ov')).toBeVisible(); await expect.poll(graly, { timeout: 15_000 }).toEqual(expect.arrayContaining(['zawal', 'p-VE']));
  expect(errs).toEqual([]);
});

// link do profilu GitHub: zawalenie strony, scena z pnączami i przejście w tej samej karcie; adres sprawdzamy na żądaniu
test('maszynologia: przejście do profilu GitHub z linku i z terminala, Esc pomija', async ({ page }) => {
  test.setTimeout(90_000); const errs = watch(page), cele = []; page.on('request', r => { if (r.isNavigationRequest() && r.url().includes('github.com')) cele.push(r.url()); });
  const link = page.locator('a.lk[data-k="G"]').first(), ov = page.locator('.pj-ov'), PROFIL = 'https://github.com/d4krzyk';
  // zamiast zablokowanej sieci odpowiada atrapa, a test czeka, aż strona profilu się wczyta: niedokończone przejście przerywało następne page.goto
  await page.route(PROFIL, r => r.fulfill({ contentType: 'text/html', body: 'profil' })); const naProfilu = async czas => { await expect.poll(() => cele, { timeout: czas }).toEqual([PROFIL]); await page.waitForURL(PROFIL); };
  const wejdz = async () => { await page.goto(BASE + '/maszynologia/'); await expect(link).toBeAttached({ timeout: 15_000 }); await page.waitForTimeout(3000); await expect(() => link.scrollIntoViewIfNeeded({ timeout: 2000 })).toPass({ timeout: 15_000 }); await page.waitForTimeout(600); };
  await wejdz(); await expect(link).toHaveAttribute('href', PROFIL); await link.click(); await expect(ov).toBeVisible();
  await expect.poll(() => page.evaluate(() => { const c = document.querySelectorAll('.pj-ov canvas'); return c.length === 1 && c[0].style.visibility === ''; }), { timeout: 15_000 }).toBe(true); expect(cele).toEqual([]);   // scena gra, jeszcze bez przejścia
  // na scenie są białe pnącza i zielone złączenia
  await expect.poll(() => page.evaluate(() => { const c = document.querySelector('.pj-ov canvas'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; let z = 0, b = 0; for (let i = 0; i < d.length; i += 4) { if (d[i + 1] > 150 && d[i] < 140 && d[i + 2] < 140) z++; if (d[i] > 200 && d[i + 1] > 200) b++; } return z > 20 && b > 200; }), { timeout: 15_000 }).toBe(true);
  await naProfilu(20_000);
  // Esc w trakcie zawalania od razu przenosi na profil
  cele.length = 0; await wejdz(); await link.click(); await expect(ov).toBeVisible(); await page.keyboard.press('Escape'); await naProfilu(2500);
  // terminal
  cele.length = 0; await wejdz(); const inp = page.locator('#t-in'); await inp.fill('open gi'); await inp.press('Tab'); await expect(inp).toHaveValue('open github'); await inp.press('Enter');
  await expect(ov).toBeVisible(); await page.keyboard.press('Escape'); await naProfilu(2500); expect(errs).toEqual([]);
});

// link do profilu LinkedIn: analiza dokumentu i zdjęcie renderowane warstwami; płótno ma proporcje okna, więc nic nie jest przycięte
test('maszynologia: przejście do profilu LinkedIn z linku i z terminala', async ({ page }) => {
  test.setTimeout(90_000); const errs = watch(page), cele = [], ADRES = 'https://www.linkedin.com/in/d4krzyk'; page.on('request', r => { if (r.isNavigationRequest() && r.url().includes('linkedin.com')) cele.push(r.url()); });
  await page.addInitScript(() => { window.__krzykTest = {}; });
  const link = page.locator('a.lk[data-k="H"]').first(), ov = page.locator('.pj-ov');
  await page.route(ADRES, r => r.fulfill({ contentType: 'text/html', body: 'profil' })); const naProfilu = async czas => { await expect.poll(() => cele, { timeout: czas }).toEqual([ADRES]); await page.waitForURL(ADRES); };
  const wejdz = async () => { await page.goto(BASE + '/maszynologia/'); await expect(link).toBeAttached({ timeout: 15_000 }); await page.waitForTimeout(3000); await expect(() => link.scrollIntoViewIfNeeded({ timeout: 2000 })).toPass({ timeout: 15_000 }); await page.waitForTimeout(600); };
  await wejdz(); await expect(link).toHaveAttribute('href', ADRES);
  // pojedyncze klatki: zdjęcia nie ma, dopóki oko go nie zbada; potem sam granat, na końcu biel, a oczy rozjaśniają się dopiero w ostatniej warstwie
  const biel = await page.evaluate(async () => { const c = document.createElement('canvas'); c.width = 320; c.height = 180; const f = window.__krzykTest.projekt('LI', c, 320, 180, false, [1280, 720]), x = c.getContext('2d'); await new Promise(r => setTimeout(r, 1500));
    const ile = (t, a, b, w, h, min) => { f(t); const d = x.getImageData(a, b, w, h).data; let n = 0; for (let i = 0; i < d.length; i += 4) if (d[i] >= min) n++; return n; };
    return { bez: ile(4200, 17, 33, 56, 73, 120), granat: ile(5200, 17, 33, 56, 73, 200), koniec: ile(7850, 14, 4, 135, 60, 250), oczyPrzed: ile(6660, 45, 78, 72, 18, 140), oczyPo: ile(7850, 45, 78, 72, 18, 140) }; });
  expect(biel.bez).toBe(0); expect(biel.granat).toBe(0); expect(biel.koniec).toBeGreaterThan(1500); expect(biel.oczyPo).toBeGreaterThan(biel.oczyPrzed + 60);
  await link.click(); await expect(ov).toBeVisible();
  await expect.poll(() => page.evaluate(() => { const c = document.querySelectorAll('.pj-ov canvas'); return c.length === 1 && c[0].style.visibility === '' ? Math.abs(c[0].width / c[0].height / (innerWidth / innerHeight) - 1) < .01 : null; }), { timeout: 15_000 }).toBe(true); expect(cele).toEqual([]);
  await naProfilu(25_000);
  cele.length = 0; await wejdz(); const inp = page.locator('#t-in'); await inp.fill('open li'); await inp.press('Tab'); await expect(inp).toHaveValue('open linkedin'); await inp.press('Enter');
  await expect(ov).toBeVisible(); await page.keyboard.press('Escape'); await naProfilu(2500); expect(errs).toEqual([]);
});

// zaznaczenie ma barwić tylko tekst: wcięcia, puste wiersze i końce wierszy zostają przezroczyste i nie zasłaniają rycin
for (const jezyk of ['pl', 'en']) test(`maszynologia: zaznaczenie widać tylko na tekście (${jezyk})`, async ({ page }, info) => {
  await page.emulateMedia({ reducedMotion: 'reduce' }); await page.addInitScript(l => localStorage.setItem('krzyk-lang', l), jezyk);
  await page.goto(BASE + '/maszynologia/'); await expect(page.locator('#nfo a.lk').first()).toBeAttached({ timeout: 15_000 });
  const inp = page.locator('#t-in'); for (const c of ['cal', 'cowsay', 'tree', 'neofetch']) { await inp.fill(c); await inp.press('Enter'); await expect(inp).toHaveValue(''); }
  // zaznacza całość elementu i liczy cyjanowe piksele na tekście wierszy oraz poza nim (`wiersze`: elementy, w których od pierwszego do ostatniego znaku wolno barwić)
  const licz = async (sel, wiersze) => {
    await page.locator(sel).evaluate(el => { el.scrollIntoView({ block: 'start', behavior: 'instant' }); el.scrollTop = 0; getSelection().selectAllChildren(el); });
    await page.waitForTimeout(300); const png = await page.screenshot({ path: info.outputPath(`${sel.slice(1)}.png`) });
    return page.evaluate(async ({ png, sel, wiersze }) => {
      const img = new Image(); img.src = 'data:image/png;base64,' + png; await img.decode(); const c = document.createElement('canvas'); c.width = img.width; c.height = img.height; const x = c.getContext('2d'); x.drawImage(img, 0, 0);
      const d = x.getImageData(0, 0, c.width, c.height).data, S = c.width / innerWidth, box = document.querySelector(sel).getBoundingClientRect();
      const pola = [...document.querySelectorAll(wiersze)].flatMap(el => {   // prostokąty tekstu: od pierwszego do ostatniego znaku różnego od spacji
        const tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), zn = []; while (tw.nextNode()) [...tw.currentNode.data].forEach((g, i) => { if (/\S/.test(g)) zn.push([tw.currentNode, i]); });
        if (!zn.length) return []; const r = document.createRange(); r.setStart(...zn[0]); r.setEnd(zn.at(-1)[0], zn.at(-1)[1] + 1); return [...r.getClientRects()]; });
      const w = pola.map(() => 0); let poza = 0;
      for (let y = Math.max(0, Math.ceil(box.top)); y < Math.min(innerHeight, box.bottom); y++) for (let X = Math.max(0, Math.ceil(box.left)); X < Math.min(innerWidth, box.right); X++) {
        const i = (Math.floor((y + .5) * S) * c.width + Math.floor((X + .5) * S)) * 4; if (!(d[i] < 110 && d[i + 1] > 150 && d[i + 2] > 160)) continue;
        let na = false; pola.forEach((r, k) => { if (X + 1 >= r.left - 1 && X <= r.right + 1 && y + 1 >= r.top - 2 && y <= r.bottom + 2) { na = true; w[k]++; } }); if (!na) poza++; }
      return { poza, na: w.reduce((a, b) => a + b, 0), pola: w.filter(Boolean).length };
    }, { png: png.toString('base64'), sel, wiersze });
  };
  const nfo = await licz('#nfo', '#nfo > span'); expect(nfo.pola).toBeGreaterThan(15); expect(nfo.na).toBeGreaterThan(5000); expect(nfo.poza).toBe(0);
  const term = await licz('.t-out', '.t-out .tb'); expect(term.pola).toBeGreaterThan(5); expect(term.na).toBeGreaterThan(2000); expect(term.poza).toBe(0);
});
