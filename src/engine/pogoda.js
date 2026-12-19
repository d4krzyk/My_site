// pogoda i pora dnia za oknem pokoju z telewizorem (Krzyk → muzyka).
// Źródło: Open-Meteo bez klucza (bieżący kod pogody WMO, wschód i zachód słońca), współrzędne to stolica strefy czasowej gościa (bez geolokalizacji),
// pamięć podręczna w sessionStorage ok. 30 min, limit czasu 4 s. Gdy się nie uda: pogoda losowana sezonowo z ziarnem daty (ta sama przez cały dzień),
// a wschód i zachód słońca z przybliżonego wzoru astronomicznego.

// stolice (albo duże miasta) stref czasowych; nieznana strefa = Warszawa
const TZ = {
  'Europe/Warsaw': [52.23, 21.01], 'Europe/London': [51.51, -.13], 'Europe/Dublin': [53.35, -6.26], 'Europe/Berlin': [52.52, 13.4], 'Europe/Paris': [48.86, 2.35],
  'Europe/Madrid': [40.42, -3.7], 'Europe/Rome': [41.9, 12.5], 'Europe/Amsterdam': [52.37, 4.9], 'Europe/Prague': [50.08, 14.44], 'Europe/Vienna': [48.21, 16.37],
  'Europe/Stockholm': [59.33, 18.07], 'Europe/Oslo': [59.91, 10.75], 'Europe/Helsinki': [60.17, 24.94], 'Europe/Kyiv': [50.45, 30.52], 'Europe/Kiev': [50.45, 30.52],
  'Europe/Vilnius': [54.69, 25.28], 'Europe/Lisbon': [38.72, -9.14], 'America/New_York': [40.71, -74.01], 'America/Chicago': [41.88, -87.63],
  'America/Denver': [39.74, -104.99], 'America/Los_Angeles': [34.05, -118.24], 'Asia/Tokyo': [35.68, 139.69], 'Australia/Sydney': [-33.87, 151.21],
};
const WAW = TZ['Europe/Warsaw'];
const KEY = 'krzyk-pogoda', TTL = 30 * 60e3;

export function place() {
  let tz = ''; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
  return { tz, known: !!TZ[tz], ll: TZ[tz] || WAW };
}

// kody WMO → rodzaj pogody za oknem
export function fromWmo(c) {
  if (c <= 1) return 'czysto'; if (c <= 3) return 'chmury'; if (c === 45 || c === 48) return 'mgla';
  if ((c >= 51 && c <= 67) || (c >= 80 && c <= 82)) return 'deszcz'; if ((c >= 71 && c <= 77) || c === 85 || c === 86) return 'snieg';
  if (c >= 95) return 'burza'; return 'chmury';
}

// wschód i zachód słońca (minuty od północy czasu lokalnego gościa), wzór NOAA w przybliżeniu
export function sunTimes(date, lat, lon) {
  const rad = Math.PI / 180, y0 = new Date(date.getFullYear(), 0, 0), N = Math.floor((date - y0) / 864e5), g = 2 * Math.PI / 365 * (N - 1);
  const eq = 229.18 * (.000075 + .001868 * Math.cos(g) - .032077 * Math.sin(g) - .014615 * Math.cos(2 * g) - .040849 * Math.sin(2 * g));
  const dec = .006918 - .399912 * Math.cos(g) + .070257 * Math.sin(g) - .006758 * Math.cos(2 * g) + .000907 * Math.sin(2 * g) - .002697 * Math.cos(3 * g) + .00148 * Math.sin(3 * g);
  const c = Math.cos(90.833 * rad) / (Math.cos(lat * rad) * Math.cos(dec)) - Math.tan(lat * rad) * Math.tan(dec), ha = Math.acos(Math.max(-1, Math.min(1, c))) / rad;
  const off = -date.getTimezoneOffset();
  return { sr: 720 - 4 * (lon + ha) - eq + off, ss: 720 - 4 * (lon - ha) - eq + off };
}

// pogoda zapasowa: losowana z ziarnem daty, prawdopodobieństwa według miesiąca [czysto, chmury, deszcz, śnieg, mgła, burza]
const MONTH = [
  [.18, .34, .08, .28, .12, 0], [.2, .34, .1, .26, .1, 0], [.26, .34, .2, .1, .1, 0], [.32, .3, .28, .02, .06, .02], [.38, .28, .22, 0, .04, .08], [.42, .24, .18, 0, .03, .13],
  [.46, .22, .16, 0, .02, .14], [.46, .24, .16, 0, .03, .11], [.38, .3, .2, 0, .08, .04], [.24, .34, .26, .02, .14, 0], [.16, .36, .26, .1, .12, 0], [.16, .34, .12, .26, .12, 0],
];
const KINDS = ['czysto', 'chmury', 'deszcz', 'snieg', 'mgla', 'burza'];
export function fallbackWx(date = new Date()) {
  let s = (date.getFullYear() * 10000 + (date.getMonth() + 1) * 100 + date.getDate()) % 2147483647 || 1;
  for (let i = 0; i < 4; i++) s = (s * 16807) % 2147483647;
  let u = s / 2147483647; const p = MONTH[date.getMonth()];
  for (let i = 0; i < p.length; i++) { if (u < p[i]) return KINDS[i]; u -= p[i]; }
  return 'chmury';
}

const hm = s => { const m = /T(\d\d):(\d\d)/.exec(s || ''); return m ? +m[1] * 60 + +m[2] : null; };
const local = () => { const { tz, known, ll } = place(), st = sunTimes(new Date(), known ? ll[0] : 52, known ? ll[1] : -new Date().getTimezoneOffset() / 4); return { tz, known, ll, ...st }; };

// stan startowy (od razu, bez sieci): pogoda zapasowa i wyliczony wschód/zachód
export function initialWeather() { const L = local(); return { wx: fallbackWx(), sr: L.sr, ss: L.ss, src: 'los' }; }

// pogoda z sieci; obietnica zawsze się spełnia (przy błędzie zwraca stan zapasowy)
export function fetchWeather() {
  const L = local(), base = initialWeather();
  try { const c = JSON.parse(sessionStorage.getItem(KEY) || 'null'); if (c && Date.now() - c.at < TTL && c.tz === L.tz) return Promise.resolve({ ...base, ...c.w }); } catch (e) {}
  if (typeof fetch !== 'function') return Promise.resolve(base);
  const ctl = typeof AbortController === 'function' ? new AbortController() : null, to = setTimeout(() => ctl && ctl.abort(), 4000);
  const url = `https://api.open-meteo.com/v1/forecast?latitude=${L.ll[0]}&longitude=${L.ll[1]}&current=weather_code,is_day&daily=sunrise,sunset&timezone=auto&forecast_days=1`;
  return fetch(url, ctl ? { signal: ctl.signal } : {}).then(r => { if (!r.ok) throw new Error('http ' + r.status); return r.json(); }).then(d => {
    const code = d && d.current ? d.current.weather_code : null; if (typeof code !== 'number') throw new Error('brak kodu');
    const w = { wx: fromWmo(code), src: 'api' };
    // wschód i zachód z odpowiedzi tylko dla znanej strefy (godziny są w czasie miejsca, które zgadza się z zegarem gościa)
    if (L.known && d.daily) { const sr = hm(d.daily.sunrise && d.daily.sunrise[0]), ss = hm(d.daily.sunset && d.daily.sunset[0]); if (sr != null && ss != null && ss > sr) { w.sr = sr; w.ss = ss; } }
    try { sessionStorage.setItem(KEY, JSON.stringify({ at: Date.now(), tz: L.tz, w })); } catch (e) {}
    return { ...base, ...w };
  }).catch(() => base).finally(() => clearTimeout(to));
}
