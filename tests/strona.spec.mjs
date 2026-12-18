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
    // atrapa IFrame API YouTube: zapisuje, co telewizor kazał odtworzyć
    const yt = window.__yt = { made: [], played: 0 };
    window.YT = { Player: class {
      constructor(el, o) { this.o = o; yt.made.push(o.videoId); setTimeout(() => o.events.onReady({ target: this }), 30); }
      playVideo() { yt.played++; if (yt.at == null) yt.at = window.__krzykTest.tape ? window.__krzykTest.tape().state : ''; setTimeout(() => this.o.events.onStateChange({ data: 1 }), 30); }
      pauseVideo() {} mute() {} unMute() {} seekTo() {} destroy() {} getCurrentTime() { return 0; }
      loadVideoById(id) { yt.made.push(id); } cueVideoById(id) { yt.made.push(id); }
    } };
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

test('telewizor: kaseta rusza film (atrapa YouTube)', async ({ page }) => {
  const errs = watch(page);
  // bez plików lokalnych (pole „f”), żeby telewizor sięgnął po YouTube
  await page.route('**/krzyk/clips.json*', async r => { const j = JSON.parse(readFileSync('out/krzyk/clips.json', 'utf8')); j.clips.forEach(c => delete c.f); await r.fulfill({ json: j }); });
  await page.goto(BASE + '/krzyk/');
  await page.waitForTimeout(1500);
  await page.evaluate(() => document.getElementById('k-muzyka').scrollIntoView({ behavior: 'instant' }));
  // modele wczytane, kaseta leży na dywanie
  await expect.poll(() => page.evaluate(() => window.__krzykTest.tape && window.__krzykTest.tape().ready), { timeout: 30_000 }).toBe(true);
  const clips = JSON.parse(readFileSync('out/krzyk/clips.json', 'utf8')).clips;
  // czeka, aż strona przestanie się przewijać (przewijanie sekcjami może jeszcze dociągać), i dopiero klika w kasetę
  let at = null;
  await expect.poll(async () => { const t = await page.evaluate(() => window.__krzykTest.tape()); const same = at && Math.abs(t.x - at.x) < 1 && Math.abs(t.y - at.y) < 1; at = t; return same; },
    { timeout: 15_000, intervals: [400] }).toBe(true);
  await page.mouse.click(at.x, at.y);
  // kaseta wsuwa się (~2 s), potem telewizor ładuje API i odtwarza pierwszy klip
  await expect.poll(() => page.evaluate(() => window.__yt.made.length), { timeout: 15_000 }).toBeGreaterThan(0);
  expect(await page.evaluate(() => window.__yt.made[0])).toBe(clips[0].id);
  await expect.poll(() => page.evaluate(() => window.__yt.played), { timeout: 8_000 }).toBeGreaterThan(0);
  // film rusza dopiero po wsunięciu kasety i rozruchu (stan „play”), nie w trakcie wsuwania
  expect(await page.evaluate(() => window.__yt.at)).toBe('play');
  expect(errs).toEqual([]);
});

test('telewizor: lokalny plik filmu zamiast YouTube', async ({ page }) => {
  const errs = watch(page);
  // pierwszy klip dostaje lokalny plik (pole „f” w clips.json), a plik to mała plansza testowa
  await page.route('**/krzyk/clips.json*', async r => { const j = JSON.parse(readFileSync('out/krzyk/clips.json', 'utf8')); j.clips[0].f = 'klipy/test.mp4'; await r.fulfill({ json: j }); });
  await page.route('**/krzyk/klipy/test.mp4', r => r.fulfill({ body: readFileSync('tests/fixtures/klip.mp4'), contentType: 'video/mp4' }));
  await page.goto(BASE + '/krzyk/');
  await page.waitForTimeout(1500);
  await page.evaluate(() => document.getElementById('k-muzyka').scrollIntoView({ behavior: 'instant' }));
  await expect.poll(() => page.evaluate(() => window.__krzykTest.tape && window.__krzykTest.tape().ready), { timeout: 30_000 }).toBe(true);
  let at = null;
  await expect.poll(async () => { const t = await page.evaluate(() => window.__krzykTest.tape()); const same = at && Math.abs(t.x - at.x) < 1 && Math.abs(t.y - at.y) < 1; at = t; return same; },
    { timeout: 15_000, intervals: [400] }).toBe(true);
  await page.mouse.click(at.x, at.y);
  // w trakcie wsuwania film stoi, po rozruchu gra plik lokalny, a YouTube nie jest ładowany
  await expect.poll(() => page.evaluate(() => { const v = document.querySelector('.mu-yt video'); return !!v && v.paused && window.__krzykTest.tape().state === 'in'; }), { timeout: 5_000 }).toBe(true);
  await expect.poll(() => page.evaluate(() => { const v = document.querySelector('.mu-yt video'); return v && !v.paused && v.currentTime > 0; }), { timeout: 10_000 }).toBe(true);
  expect(await page.evaluate(() => window.__krzykTest.tape().state)).toBe('play');
  expect(await page.evaluate(() => window.__yt.made.length)).toBe(0);
  expect(errs).toEqual([]);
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
