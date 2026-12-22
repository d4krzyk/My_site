// dźwięki nawigacji kartami (ikonka w rogu, na każdej stronie): najechanie (na ikonkę `najazd`, na kartę w rozkładzie `najr`), rozkład (cichy, mroczny chór pod lotem i odwracaniem kart), zwijanie, wybór karty i kurtyna znaków (ta sama co w bramie).
// Próbki w public/gate/snd, zmiksowane pod czasy z cards.js; odtwarzacz i zasady: probki.js.
import { probki } from './probki';
import { audio, soundOn } from '../lib/sound';
import { asset } from '../lib/base';

const P = probki({ najazd: .55, najr: .4, rozklad: 1.2, zwin: .9, wybierz: 1.5, kurtyna: 2.2 }, n => asset(`/gate/snd/${n}.mp3`), 'karty', ['rozklad', 'wybierz', 'kurtyna']);
let stop = () => {}, cicho = () => {}, kiedy = -1e4;
// najechanie: za każdym razem, gdy kursor wchodzi na nowo (kiedy to jest prawdziwe wejście, rozstrzyga najechanie.js); 130 ms przerwy tylko po to, żeby drżący na krawędzi kursor nie terkotał
const najedz = (n, pan) => { const t = performance.now(); if (t - kiedy < 130) return; kiedy = t; cicho(.06); cicho = P.teraz(n, pan); };
export const najazd = () => najedz('najazd', .3);                  // ikonka: palec przesuwa się po trzech kartach
export const najazdKarty = i => najedz('najr', (i - 1) * .4);      // karta w rozkładzie: palec chwyta jej brzeg
export const karty = n => { cicho(.05); stop(.2); stop = P.graj(n); if (n === 'rozklad') P.przygotuj(['zwin', 'wybierz', 'kurtyna']); };
export const kurtyna = () => P.graj('kurtyna');
// najechania (16 KB) pobierają się od razu, rozkład po chwili, reszta po pierwszym otwarciu; pierwszy ruch myszą budzi dźwięk przeglądarki, żeby nie robiło tego dopiero najechanie
export const initKartyGlos = () => {
  P.init(['najazd', 'najr']); const r = () => P.przygotuj(['rozklad']); setTimeout(r, 1200); addEventListener('krzyk-sound', e => { if (e.detail) r(); });
  addEventListener('pointermove', () => { if (soundOn()) audio(); }, { once: true, capture: true, passive: true });
};
