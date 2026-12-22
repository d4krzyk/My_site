// dźwięki bramy: tło czekania (głuchy wiatr i cicho palące się brzegi sztandarów), powstające sztandary i ramka z przyciskiem, zejście (kamień, ogień sztandarów, pękająca ramka),
// dno (niskie uderzenie, daleki gong, wyłaniające się karty), spalenie karty, kurtyna znaków.
// Próbki w public/gate/snd; odtwarzacz i zasady: probki.js. `sztandary`: 0 = wczytanie sztandaru, czasy jak `ign` w gate.js (lewy 0,35–2,25 s, prawy 0,8–2,7 s); `ramka` 1,3 s i `ramkaz` 0,8 s jak `run` w gateOuter.
import { probki } from './probki';
import { tloPod } from '../lib/sound';
import { asset } from '../lib/base';

const TLO = 22;      // długość pętli tła (s)
const P = probki({ dol: 2.1, dno: 1.6, karta: 2.1, kurtyna: 2.2, tlo: .8, sztandary: .85, ramka: .7, ramkaz: .45 }, n => asset(`/gate/snd/${n}.mp3`), 'brama', ['dol', 'dno', 'karta', 'kurtyna', 'sztandary']);   // głośność (głośność główna strony jest niska)
export const graj = P.graj, cisza = P.cisza, byl = P.byl;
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
