'use client';
import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import { BASE } from '@/lib/base';
import { getLang, applyLangStatic } from '@/lib/lang';
import { tloPod } from '@/lib/sound';
import CardsNav from '@/components/CardsNav';

// lokacja Nugis: łąka z wieżą, po której gość prowadzi postać. Całość to osobna strona w `public/krzyk/nugis/laka.html`, osadzona tu na cały ekran.
const HREFS = { 1: '/krzyk/#k-persony' };
export default function NugisEntry() {
  const ref = useRef(null);
  const [src, setSrc] = useState(null);
  const napisz = m => { try { ref.current.querySelector('iframe').contentWindow.postMessage(m, '*'); } catch (e) {} };
  useLayoutEffect(() => { applyLangStatic(ref.current, getLang()); setSrc(`${BASE}/krzyk/nugis/laka.html?lang=${getLang()}`); }, []);
  useEffect(() => {
    const on = e => { applyLangStatic(ref.current, e.detail); napisz({ lang: e.detail }); };
    addEventListener('krzyk-lang', on); return () => removeEventListener('krzyk-lang', on);
  }, []);
  // dźwięk strony (karty) prowadzi: łąka schodzi na jego czas w tło
  useEffect(() => tloPod((v, s) => { if (s) napisz({ tlo: s }); }), []);
  return (
    <>
    <CardsNav current={-1} hrefs={HREFS} />{/* -1: żadna karta nie jest „tu jesteś”; Krzyk wraca na ekran wyboru person */}
    <main className="anx-ent nug-ent" ref={ref}>
      <h1 className="anx-h1">Nugis</h1>
      {src && <iframe className="anx-fr" title="Nugis" src={src} allow="" />}
    </main>
    </>
  );
}
