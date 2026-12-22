// dźwięki nawigacji kartami (ikonka w rogu, na każdej stronie): rozkład (cichy, mroczny chór pod lotem i odwracaniem kart), zwijanie, wybór karty i kurtyna znaków (ta sama co w bramie).
// Próbki w public/gate/snd, zmiksowane pod czasy z cards.js; odtwarzacz i zasady: probki.js.
import { probki } from './probki';
import { asset } from '../lib/base';

const P = probki({ najazd: .55, rozklad: 1.2, zwin: .9, wybierz: 1.5, kurtyna: 2.2 }, n => asset(`/gate/snd/${n}.mp3`), 'karty', ['rozklad', 'wybierz', 'kurtyna']);
let stop = () => {}, cicho = () => {}, kiedy = -1e4;
// najechanie na ikonkę: palec przesuwa się po trzech kartach; cicho i najwyżej raz na sekundę, milknie po kliknięciu i nie odzywa się tuż po zwinięciu kart (ikonka znów jest wtedy pod kursorem)
export const najazd = () => { const t = performance.now(); if (t - kiedy < 1000) return; kiedy = t; cicho = P.graj('najazd'); };
// koniec zwijania: ikonka znów jest pod kursorem, więc jeszcze 1,5 s milczy (liczone stąd, bo na wolnym urządzeniu zwijanie trwa dłużej)
export const zwiniete = () => { kiedy = performance.now() + 500; };
export const karty = n => { cicho(.05); kiedy = performance.now() + 1500; stop(.2); stop = P.graj(n); if (n === 'rozklad') P.przygotuj(['zwin', 'wybierz', 'kurtyna']); };
export const kurtyna = () => P.graj('kurtyna');
export const initKartyGlos = () => { setTimeout(() => P.init(['najazd', 'rozklad']), 1200); };   // reszta dopiero po pierwszym otwarciu
