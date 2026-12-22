// dźwięki bramy: tło czekania (głuchy wiatr i cicho palące się brzegi sztandarów), powstające sztandary i ramka z przyciskiem, zejście (kamień, ogień sztandarów, pękająca ramka),
// na wierzchu osobna próbka samego pęknięcia (`pekniecie`, 0 = pierwsza klatka `shatter` w gate.js: trzask 0, rysy do 0,44, drżenie, 13 kawałków odpada 0,67–1,45 s; w `dol` są prawie same niskie tony, niesłyszalne na głośniczkach laptopa),
// najechanie na kartę wyboru (`najk` Krzyk, `najm` Maszynologia), dno (niskie uderzenie, daleki gong, wyłaniające się karty), spalenie karty, kurtyna znaków.
// Próbki w public/gate/snd; odtwarzacz i zasady: probki.js. `sztandary`: 0 = wczytanie sztandaru, czasy jak `ign` w gate.js (lewy 0,35–2,25 s, prawy 0,8–2,7 s); `ramka` 1,3 s i `ramkaz` 0,8 s jak `run` w gateOuter.
import { probki } from './probki';
import { tloPod } from '../lib/sound';
import { asset } from '../lib/base';

const TLO = 22;      // długość pętli tła (s)
const P = probki({ pekniecie: 1.7, dol: 2.1, najk: .5, najm: .42, dno: 1.6, karta: 2.1, kurtyna: 2.2, tlo: .8, sztandary: .85, ramka: .7, ramkaz: .45 }, n => asset(`/gate/snd/${n}.mp3`), 'brama', ['dol', 'dno', 'karta', 'kurtyna', 'sztandary']);   // głośność (głośność główna strony jest niska)
let powstaje = [];   // powstające sztandary i ramka milkną, gdy gość już schodzi
export const graj = (n, ...r) => { const z = P.graj(n, ...r); if (/^(sztandary|ramkaz?)$/.test(n)) powstaje.push(z); return z; };
// zejście: trzask pękającej ramki, pod nim kamień i cichy ogień; przy ograniczeniu animacji ramka znika od razu, więc zostaje sam trzask
export const zejscie = spokojnie => { powstaje.forEach(z => z(.25)); powstaje = []; const z = P.graj('pekniecie', 0, 0, 1, { odPoczatku: .5 }); if (spokojnie) setTimeout(() => z(.3), 300); P.graj('dol'); };
let kiedy = -1e4, cicho = () => {};
export const najedz = i => { const t = performance.now(); if (t - kiedy < 130) return; kiedy = t; cicho(.06); cicho = P.teraz(i ? 'najm' : 'najk', i ? .4 : -.4); };
export const wybor = i => { cicho(.05); P.graj('karta', 0, i ? .45 : -.45); };
export const cisza = P.cisza, byl = P.byl;
// tło gra, dopóki brama jest na stronie; po zejściu (sztandary spalone) zostaje z niego cień
export function initBramaGlos(gate) {
  P.init(); const L = P.petla('tlo', TLO); let duck = 1, dol = false, koniec = false;
  const ustaw = (czas = .5) => { if (!koniec) L.glosnosc(document.hidden ? 0 : (dol ? .3 : 1) * duck, czas); };
  const bez = tloPod(v => { duck = v; ustaw(v < 1 ? .15 : .7); }); document.addEventListener('visibilitychange', ustaw0);
  function ustaw0() { ustaw(.2); }
  gate.addEventListener('descend', () => { dol = true; ustaw(.6); });
  const id = setInterval(() => { if (gate.isConnected) return; clearInterval(id); koniec = true; bez(); document.removeEventListener('visibilitychange', ustaw0); L.koniec(.4); }, 300);
  ustaw();
}
