'use client';
import { useEffect, useLayoutEffect, useRef } from 'react';
import { asset } from '@/lib/base';
import { getLang, applyLangStatic } from '@/lib/lang';

// warstwy nad tłem działu Krzyk: hasło kolażu, stempel KRZYK, wersy w tle; animacje z engine/krzykfx
export function KrzykLayers() {
  return (
    <>
      <div className="k-lines" aria-hidden="true" />
      <canvas className="k-asm" aria-hidden="true" />
      <div className="k-safe" aria-hidden="true" />
      <div className="k-motto">
        <p data-t="" className="m1" data-en="art out of chaos.">sztuka z chaosu.</p>
        <p data-t="" className="m2" data-en="expression in what surrounds us.">ekspresja w tym, co nas otacza.</p>
      </div>
      <img className="k-stamp" src={asset('/krzyk/stamp.webp')} alt="KRZYK" draggable="false" />
    </>
  );
}

const TARGET = { walkman: 'k-muzyka', heads: 'k-persony', minidv: 'k-obraz', phone: 'k-kontakt' };

// uruchamia animacje i pole wyborów 3D; dzieci to znaczniki strony
export default function KrzykFx({ children }) {
  const ref = useRef(null);
  // język ustawiamy przed pierwszym rysowaniem (bez mignięcia polskiego tekstu), zanim animacje rozbiją napisy na litery
  useLayoutEffect(() => { const sec = ref.current.closest('.krzyk'); if (getLang() === 'en') applyLangStatic(sec, 'en'); else applyLangStatic(sec, 'pl'); }, []);
  useEffect(() => {
    let off = [], alive = true;
    const sec = ref.current.closest('.krzyk');
    const mu = sec.querySelector('#k-muzyka .mu-host');
    // szew tła na telefonie: dolna krawędź górnego obrazu (kolaż) przechodzi w tło środkowe ditherem Bayera zamiast twardej kreski (maska `--kdm` dla `.k-bgs::before`):
    // kafelek 4 bloki × 32 wiersze, blok 3 px CSS, przezroczystość rośnie w dół (krycie maleje)
    try { const PX = 3, B = 96, RW = B / PX, dpr = devicePixelRatio || 1, BAY = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5];
      const c = document.createElement('canvas'); c.width = Math.round(4 * PX * dpr); c.height = Math.round(B * dpr); const x = c.getContext('2d'); x.fillStyle = '#000';
      for (let r = 0; r < RW; r++) { const lv = Math.round(r / (RW - 1) * 16); for (let q = 0; q < 4; q++) if (BAY[(r & 3) * 4 + q] < 16 - lv) x.fillRect(Math.round(q * PX * dpr), Math.round(r * PX * dpr), Math.ceil(PX * dpr), Math.ceil(PX * dpr)); }
      sec.style.setProperty('--kdm', 'url(' + c.toDataURL() + ')'); } catch (e) {}
    if (mu) import('@/engine/muzyka').then(({ initMuzyka }) => { if (alive) off.push(initMuzyka(mu, { bg: asset('/krzyk/bg-mid.webp'), tv: asset('/krzyk/3d/old_tv.glb'), vcr: asset('/krzyk/3d/vhs_player.glb'), tape: asset('/krzyk/3d/vhs_tape.glb'), clips: asset('/krzyk/clips.json'), remote: asset('/krzyk/3d/remote.glb') })); });
    import('@/engine/krzykglos').then(({ initKrzykGlos, nieboGlos }) => { if (!alive) return; off.push(initKrzykGlos()); const n = sec.querySelector('.kp-sel'); if (n) off.push(nieboGlos(n)); });   // dźwięki: tylko przy włączonym dźwięku strony
    import('@/engine/krzyklang').then(({ initKrzykLang }) => { if (alive) off.push(initKrzykLang(sec)); });
    import('@/engine/krzykfx').then(({ initKrzykFx }) => { if (alive) off.push(initKrzykFx(sec, { pieces: n => asset(`/krzyk/pieces/${n}`) })); });
    // przewijanie sekcjami: wariant B (skok blokowy); ?klatki=a — taśma filmowa
    import('@/engine/klatki').then(({ initKlatki }) => { if (alive) off.push(initKlatki(sec, { mode: new URLSearchParams(location.search).get('klatki') === 'a' ? 'film' : 'block' })); });
    // ekran wyboru person: niebo między wymiarami (2D, cykl palety), maski w scenie 3D, imiona na wstążkach, głos imienia po najechaniu
    const sel = sec.querySelector('.kp-sel');
    if (sel) import('@/engine/niebo').then(({ initNiebo }) => { if (alive) off.push(initNiebo(sel.querySelector('.kp-sky'), asset('/krzyk/niebo.png'))); });
    if (sel) import('@/engine/klikniecia').then(({ initKlikniecia }) => { if (alive) off.push(initKlikniecia(sel, sel.querySelector('.kp-masks'))); });   // iskry po kliknięciu, jak na ulicy Anxtan
    import('@/engine/psx').then(({ initRooms, initPersonaStage, initPersonaTitles }) => {
      if (!alive) return;
      if (sel) { const parts = [...sel.querySelectorAll('.kp-part')];
        off.push(initPersonaStage(sel.querySelector('.kp-masks'), parts, { say: k => import('@/engine/persvoice').then(m => m.sayName(k)) }));
        off.push(initPersonaTitles(parts)); }
      // instant: skok bez przewijania (gdy ekran zasłania animacja przejścia, np. słuchawki albo portal person)
      const go = (kind, instant) => { const el = document.getElementById(TARGET[kind]); if (!el) return;
        el.scrollIntoView({ behavior: instant || matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth', block: 'start' });
        history.replaceState(null, '', '#' + TARGET[kind]); };
      off.push(initRooms(ref.current, { go, assets: {
        walkman: asset('/krzyk/3d/walkman.glb'), minidv: asset('/krzyk/3d/minidv.glb'), hc90e: asset('/krzyk/3d/hc90e.glb'),
        phone: asset('/krzyk/3d/phone.glb'), lcd: asset('/krzyk/lcd.webp') } }));
    });
    return () => { alive = false; off.forEach(f => f && f()); };
  }, []);
  return <div ref={ref} className="k-fx">{children}</div>;
}
