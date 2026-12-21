'use client';
import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import { BASE } from '@/lib/base';
import { getLang, applyLangStatic } from '@/lib/lang';

// lokacja Anxtan: wejście (ulica, włazem w dół, spadanie szybem) i komora. Całość to osobne strony w `public/krzyk/anxtan/`
// (wejscie.html składa ulicę i szyb w jednym płótnie z kwadratowymi pikselami, potem odsłania komorę), osadzone tu na cały ekran.
export default function AnxtanEntry() {
  const ref = useRef(null);
  const [src, setSrc] = useState(null);
  useLayoutEffect(() => { applyLangStatic(ref.current, getLang()); setSrc(`${BASE}/krzyk/anxtan/wejscie.html?lang=${getLang()}`); }, []);
  useEffect(() => {
    // zmiana języka w trakcie: napisy strony od razu, opisy przedmiotów w komorze przez wiadomość do ramki
    const on = e => { applyLangStatic(ref.current, e.detail); try { ref.current.querySelector('iframe').contentWindow.postMessage({ lang: e.detail }, '*'); } catch (err) {} };
    addEventListener('krzyk-lang', on); return () => removeEventListener('krzyk-lang', on);
  }, []);
  // wejście z ekranu wyboru: „wróć” cofa w historii (strona person wraca z pamięci, na ekranie wyboru); wejście z adresu: zwykły link
  const back = e => { try { if (document.referrer && new URL(document.referrer).origin === location.origin && history.length > 1) { e.preventDefault(); history.back(); } } catch (err) {} };
  return (
    <main className="anx-ent" ref={ref}>
      <h1 className="anx-h1">Anxtan</h1>
      {src && <iframe className="anx-fr" title="Anxtan" src={src} allow="" />}
      <a className="anx-back" href={`${BASE}/krzyk/#k-persony`} onClick={back} data-en="← back to the personas">← wróć do person</a>
    </main>
  );
}
