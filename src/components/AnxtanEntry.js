'use client';
import { useEffect, useLayoutEffect, useRef, useState } from 'react';
import { BASE } from '@/lib/base';
import { getLang, applyLangStatic } from '@/lib/lang';
import { setGuiBusy } from '@/lib/gui';
import { tloPod } from '@/lib/sound';
import CardsNav from '@/components/CardsNav';

// lokacja Anxtan: wejście (ulica, włazem w dół, spadanie szybem) i komora. Całość to osobne strony w `public/krzyk/anxtan/`
// (wejscie.html składa ulicę i szyb w jednym płótnie z kwadratowymi pikselami, potem odsłania komorę), osadzone tu na cały ekran.
const HREFS = { 1: '/krzyk/#k-persony' };
export default function AnxtanEntry() {
  const ref = useRef(null);
  const [src, setSrc] = useState(null);
  useLayoutEffect(() => { applyLangStatic(ref.current, getLang()); setSrc(`${BASE}/krzyk/anxtan/wejscie.html?lang=${getLang()}`); }, []);
  useEffect(() => {
    // zmiana języka w trakcie: napisy strony od razu, opisy przedmiotów w komorze przez wiadomość do ramki
    const on = e => { applyLangStatic(ref.current, e.detail); try { ref.current.querySelector('iframe').contentWindow.postMessage({ lang: e.detail }, '*'); } catch (err) {} };
    addEventListener('krzyk-lang', on); return () => removeEventListener('krzyk-lang', on);
  }, []);
  // dźwięk strony (karty) prowadzi: ulica i muzyka komory schodzą na jego czas w tło
  useEffect(() => tloPod((v, s) => { if (s) try { ref.current.querySelector('iframe').contentWindow.postMessage({ tlo: s }, '*'); } catch (e) {} }), []);
  useEffect(() => {
    // ramka zgłasza, że trwa animacja (łapa, spadanie, ładowanie, pobudka, zapalanie świateł): język i karty są wtedy przygaszone i nieczynne
    const on = e => { const f = ref.current?.querySelector('iframe'); if (f && e.source === f.contentWindow && e.data?.anx === 'busy') setGuiBusy(e.data.v); };
    addEventListener('message', on); return () => { removeEventListener('message', on); setGuiBusy(false); };
  }, []);
  return (
    <>
    <CardsNav current={-1} hrefs={HREFS} />{/* -1: żadna karta nie jest „tu jesteś”, więc można wybrać każdą z trzech; Krzyk wraca na ekran wyboru person */}
    <main className="anx-ent" ref={ref}>
      <h1 className="anx-h1">Anxtan</h1>
      {src && <iframe className="anx-fr" title="Anxtan" src={src} allow="" />}
    </main>
    </>
  );
}
