'use client';
import { useEffect, useRef, useState } from 'react';
import { useRouter } from 'next/navigation';
import { asset } from '@/lib/base';
import { getLang, setLang } from '@/lib/lang';

// zasoby sztandarów: wersje pionowe (desktop) i poziome do obrotu (telefon) + zakres ryciny w pikselach pasa
const GATE_ASSETS = {
  sun3: asset('/gate/sun.png'), moon3: asset('/gate/moon.png'),
  sun3p: asset('/gate/sun-p.png'), moon3p: asset('/gate/moon-p.png'),
  sunArt: [166, 137], moonArt: [159, 112], moonArtP: [179, 112],
};
const PATHS = ['/krzyk/', '/maszynologia/'];

export default function Gate() {
  const ref = useRef(null);
  const router = useRouter();
  // układ bramy (telefon pionowo z pasami runów u góry i u dołu, komputer z pasami po bokach) liczy się przy starcie;
  // gdy okno przekroczy próg 700 px (zwężenie okna, obrót telefonu), brama montuje się od nowa, inaczej runy rozciągały się w złym układzie
  const [gen, setGen] = useState(0);
  const skip = useRef(false);
  useEffect(() => {
    const mq = matchMedia('(max-width:700px)');
    const on = () => { skip.current = !!document.querySelector('.gate.done'); setGen(g => g + 1); };
    mq.addEventListener('change', on); return () => mq.removeEventListener('change', on);
  }, []);
  useEffect(() => {
    let alive = true;
    import('@/engine/gate').then(({ initGate }) => {
      if (alive && ref.current) { const lang = getLang(); document.documentElement.lang = lang; initGate(ref.current, { assets: GATE_ASSETS, lang, setLang, skip: skip.current, onPath: i => import('@/engine/veil').then(({ veilGo }) => veilGo(PATHS[i], ['krzyk', 'maszynologia'][i], h => router.push(h))) }); }
    });
    return () => { alive = false; };          // pętle animacji same się kończą, gdy brama zniknie z dokumentu
  }, [router, gen]);

  return (
    <main className="gate-page" ref={ref} key={gen}>
      <div className="gate" id="gate">
        <canvas className="tun" id="tun" width="480" height="270" />
        <canvas className="tab l" id="sunT" aria-hidden="true" />
        <canvas className="tab r" id="moonT" aria-hidden="true" />
        <div className="layer entry"><div className="frame dos" id="gFrame" /></div>
        <div className="layer intro">
          <div>
            <h1 className="h3" id="gTitle" data-build="">Co cię tu sprowadza?</h1>
            <nav className="paths" aria-label="Działy">
              <button type="button" className="path" data-i="0"><span className="pcard"><img alt="" src={asset('/cards/face-krzyk.png')} draggable="false" /></span><span className="ptxt"><span className="nm">Krzyk <small id="gArt">[ Sztuka ]</small></span><span className="sub" id="gS1">muzyka · obraz · odsłony</span></span></button>
              <button type="button" className="path" data-i="1"><span className="pcard"><img alt="" src={asset('/cards/face-maszynologia.png')} draggable="false" /></span><span className="ptxt"><span className="nm"><span id="gMach">Maszynologia</span> <small>[ IT ]</small></span><span className="sub" id="gS2">projekty · doświadczenie · CV</span></span></button>
            </nav>
          </div>
        </div>
      </div>
    </main>
  );
}
