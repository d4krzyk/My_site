'use client';
import { useEffect, useRef } from 'react';
import { useRouter } from 'next/navigation';
import { asset } from '@/lib/base';
import { getLang, setLang, CARD_TEXT } from '@/lib/lang';

const HREF = ['/', '/krzyk/', '/maszynologia/'];
const FACE = ['brama', 'krzyk', 'maszynologia'];

// ikonka trzech kart w prawym górnym rogu; po kliknięciu rozkład kart z drogami do działów
export default function CardsNav({ current, hrefs }) {
  const ref = useRef(null);
  const router = useRouter();
  useEffect(() => {
    document.documentElement.lang = getLang();
    let alive = true;
    import('@/engine/cards').then(({ initCards }) => {
      if (!alive || !ref.current) return;
      initCards(ref.current, {
        current, text: CARD_TEXT, lang: getLang, setLang,
        minis: [0, 1, 2].map(i => asset(`/cards/mini-${i}.png`)),
        backs: [0, 1, 2].map(i => asset(`/cards/back-${i}.png`)),
        faces: FACE.map(k => asset(`/cards/face-${k}.png`)),
        onGo: i => import('@/engine/veil').then(({ veilGo }) => veilGo(hrefs?.[i] || HREF[i], FACE[i], h => router.push(h))),   // po haśle celu spada kurtyna sigili
      });
    });
    return () => { alive = false; };
  }, [current, hrefs, router]);
  return (
    <div className="cards-nav" ref={ref}>
      <button type="button" className="deck" aria-label="Rozdziały"><canvas /></button>
    </div>
  );
}
