'use client';
import { useEffect, useRef, useState } from 'react';

// Edytor układu dla autora: zamiast opisywać słowami „trochę wyżej”, autor ustawia odstępy i rozmiary suwakami i widzi zmianę od razu.
// Włącza się tylko dopiskiem ?edytor w adresie (zwykły gość go nie widzi; zmiany żyją tylko w przeglądarce autora, nic nie trafia na serwer).
// Suwaki ustawiają zmienne CSS --e-* na <html>; style w globals.css czytają je z wartością domyślną (var(--e-h1gap, …)).
// „Zatwierdź” daje krótki JSON: autor wkleja go w rozmowie, a Claude wpisuje te wartości na stałe do globals.css.
// Wartości dotyczą bieżącego ekranu (komputer albo telefon mają osobne style), więc zatwierdza się osobno dla każdego.

// probe: [selektor, odczyt z wyliczonego stylu] — suwak startuje od wartości, którą strona ma teraz
const px = p => (el, cs) => parseFloat(cs[p]);
const GATE = [
  { k: '--e-shift', l: 'Całość w pionie', u: 'px', min: -250, max: 250, st: 1, probe: null, d: 0 },
  { k: '--e-h1', l: 'Nagłówek: rozmiar', u: 'px', min: 18, max: 100, st: 1, probe: ['#gTitle', px('fontSize')] },
  { k: '--e-h1gap', l: 'Nagłówek: odstęp do kart', u: 'px', min: 0, max: 160, st: 1, probe: ['#gTitle', px('marginBottom')] },
  { k: '--e-ps', l: 'Karty: rozmiar', u: '', min: 1, max: 5, st: .25, probe: ['.pcard', el => el.offsetWidth / 44] },
  { k: '--e-paths', l: 'Odstęp między opcjami', u: 'px', min: 0, max: 220, st: 1, probe: ['.paths', (el, cs) => parseFloat(cs.flexDirection === 'column' ? cs.rowGap : cs.columnGap)] },
  { k: '--e-path', l: 'Karta ↔ napis', u: 'px', min: 0, max: 140, st: 1, probe: ['.path', (el, cs) => parseFloat(cs.rowGap) || parseFloat(cs.columnGap)] },
  { k: '--e-nm', l: 'Nazwa: rozmiar', u: 'px', min: 12, max: 70, st: 1, probe: ['.path .nm', px('fontSize')] },
  { k: '--e-tag', l: 'Znacznik [ Sztuka ]: rozmiar', u: 'px', min: 8, max: 32, st: 1, probe: ['.path .nm small', px('fontSize')] },
  { k: '--e-frame', l: 'Ramka zaznaczenia: luz', u: '', min: 2, max: 16, st: 1, probe: null, d: 7 },
  { k: '--e-subgap', l: 'Hasła: odstęp od nazwy', u: 'px', min: 0, max: 80, st: 1, probe: ['.path .sub', px('marginTop')] },
  { k: '--e-sub', l: 'Hasła: rozmiar', u: 'px', min: 8, max: 22, st: 1, probe: ['.path .sub', px('fontSize')] },
  { k: '--e-sublh', l: 'Hasła: interlinia', u: '', min: 1, max: 2.4, st: .05, probe: ['.path .sub', (el, cs) => parseFloat(cs.lineHeight) / parseFloat(cs.fontSize)] },
];
const KEY = 'krzyk-edytor';
const round = (v, st) => Math.round(v / st) * st;
const fmt = (v, st) => +v.toFixed(st < 1 ? 2 : 0);

export default function LayoutEditor() {
  const [on, setOn] = useState(false);
  const [vals, setVals] = useState({});      // zmienione wartości (tylko to, co ruszył autor)
  const [base, setBase] = useState({});      // wartości strony przed zmianami (start suwaków)
  const [open, setOpen] = useState(true);
  const [out, setOut] = useState('');
  const [sel, setSel] = useState(false);
  const selRef = useRef(false);
  const mode = () => (innerWidth <= 700 ? 'telefon' : 'komputer');

  useEffect(() => {
    const forced = process.env.NEXT_PUBLIC_EDITOR === '1';   // osobna budowa podglądu (artefakt w czacie): edytor zawsze włączony
    if (!forced && !/[?&]edytor\b/.test(location.search)) return;
    const p = location.pathname.replace(/\/+$/, '').replace(/^\/My_site/, '');
    if (!forced && p !== '') return;                 // na razie tylko brama
    setOn(true);
    try { const v = JSON.parse(localStorage.getItem(KEY) || '{}'); if (v && v.ekran === mode()) setVals(v.zmiany || {}); } catch (e) {}
  }, []);

  // odczyt wartości startowych z wyliczonych stylów (gdy elementy już są na stronie, czyli po zejściu)
  const probe = () => {
    const b = {};
    GATE.forEach(f => { if (!f.probe) { b[f.k] = f.d; return; } const el = document.querySelector(f.probe[0]); if (el) b[f.k] = fmt(round(f.probe[1](el, getComputedStyle(el)), f.st), f.st); });
    setBase(b);
  };
  useEffect(() => {
    if (!on) return;
    const t = setInterval(() => { if (document.querySelector('.paths.ready')) { clearInterval(t); probe(); } }, 300);
    return () => clearInterval(t);
  }, [on]);

  // wpisanie zmiennych na <html> i zapamiętanie w przeglądarce
  useEffect(() => {
    if (!on) return; const r = document.documentElement.style;
    GATE.forEach(f => { if (vals[f.k] == null) r.removeProperty(f.k); else r.setProperty(f.k, vals[f.k] + f.u); });
    try { localStorage.setItem(KEY, JSON.stringify({ ekran: mode(), zmiany: vals })); } catch (e) {}
    if (selRef.current) reselect();
  }, [vals, on]);

  // podgląd zaznaczenia: ramka jak po najechaniu na obie opcje naraz (po zmianie rysuje się od nowa)
  const hover = (type) => document.querySelectorAll('.path').forEach(el => el.dispatchEvent(new MouseEvent(type, { bubbles: true, relatedTarget: document.body })));
  const reselect = () => { hover('mouseout'); setTimeout(() => hover('mouseover'), 30); };
  const toggleSel = () => { const v = !selRef.current; selRef.current = v; setSel(v); hover(v ? 'mouseover' : 'mouseout'); };

  if (!on) return null;
  const get = f => (vals[f.k] != null ? vals[f.k] : base[f.k]);
  const set = (f, v) => setVals(o => ({ ...o, [f.k]: fmt(+v, f.st) }));
  const commit = () => {
    const z = {}; GATE.forEach(f => { if (vals[f.k] != null) z[f.k] = vals[f.k] + f.u; });
    const txt = JSON.stringify({ strona: 'brama', ekran: mode(), okno: `${innerWidth}×${innerHeight}`, zmiany: z });
    setOut(txt); try { navigator.clipboard && navigator.clipboard.writeText(txt); } catch (e) {}
  };
  const descend = () => { const b = document.getElementById('gEnter'); if (b) b.click(); };
  const changed = Object.keys(vals).length;

  return (
    <aside className={`led${open ? '' : ' shut'}`} aria-label="Edytor układu">
      <div className="led-h">
        <b>EDYTOR · brama · {typeof window !== 'undefined' ? mode() : ''}</b>
        <button type="button" onClick={() => setOpen(o => !o)}>{open ? '▾ zwiń' : '▴ edytor'}</button>
      </div>
      {open && <>
        {!base['--e-h1'] && <p className="led-n">Najpierw zejdź do wyboru drogi: <button type="button" onClick={descend}>zejdź</button></p>}
        <div className="led-list">
          {GATE.map(f => { const v = get(f); return (
            <label key={f.k} className={vals[f.k] != null ? 'ch' : ''}>
              <span>{f.l}</span>
              <input type="range" min={f.min} max={f.max} step={f.st} value={v ?? f.min} disabled={v == null} onChange={e => set(f, e.target.value)} />
              <output>{v == null ? '–' : v + f.u}</output>
              {vals[f.k] != null && <button type="button" title="wróć do wartości strony" onClick={() => setVals(o => { const n = { ...o }; delete n[f.k]; return n; })}>↺</button>}
            </label>); })}
        </div>
        <div className="led-b">
          <button type="button" aria-pressed={sel} onClick={toggleSel}>{sel ? '☑' : '☐'} pokaż zaznaczenie</button>
          <button type="button" onClick={() => { setVals({}); setOut(''); }} disabled={!changed}>cofnij wszystko</button>
          <button type="button" className="led-ok" onClick={commit} disabled={!changed}>zatwierdź ({changed})</button>
        </div>
        {out && <div className="led-out"><p>Skopiowane. Wklej to w rozmowie z Claude (jeśli schowek nie zadziałał, zaznacz i skopiuj):</p><textarea readOnly value={out} onFocus={e => e.target.select()} rows={4} /></div>}
      </>}
    </aside>
  );
}
