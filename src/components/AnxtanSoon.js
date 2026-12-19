'use client';
import { useEffect, useLayoutEffect, useRef } from 'react';
import { BASE } from '@/lib/base';
import { getLang, applyLangStatic } from '@/lib/lang';

// zaślepka lokacji Anxtan: czarny ekran, imię, „wkrótce” i powrót do ekranu wyboru person (przycisk „wstecz” przeglądarki też działa)
export default function AnxtanSoon() {
  const ref = useRef(null);
  useLayoutEffect(() => { applyLangStatic(ref.current, getLang()); }, []);
  useEffect(() => { const on = e => applyLangStatic(ref.current, e.detail); addEventListener('krzyk-lang', on); return () => removeEventListener('krzyk-lang', on); }, []);
  // wejście z ekranu wyboru: „wróć” cofa w historii (strona person wraca z pamięci, na ekranie wyboru); wejście z adresu: zwykły link
  const back = e => { try { if (document.referrer && new URL(document.referrer).origin === location.origin && history.length > 1) { e.preventDefault(); history.back(); } } catch (err) {} };
  return (
    <main className="anx-soon" ref={ref}>
      <h1>Anxtan</h1>
      <p className="anx-s" data-en="▓ location coming soon">▓ lokacja wkrótce</p>
      <a className="anx-back" href={`${BASE}/krzyk/#k-persony`} onClick={back} data-en="← back to the personas">← wróć do person</a>
    </main>
  );
}
