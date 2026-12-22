// dźwięki nawigacji kartami (ikonka w rogu, na każdej stronie): rozkład (cichy, mroczny chór pod lotem i odwracaniem kart), zwijanie, wybór karty i kurtyna znaków (ta sama co w bramie).
// Próbki w public/gate/snd, zmiksowane pod czasy z cards.js; odtwarzacz i zasady: probki.js.
import { probki } from './probki';
import { asset } from '../lib/base';

const P = probki({ rozklad: 1.2, zwin: .9, wybierz: 1.5, kurtyna: 2.2 }, n => asset(`/gate/snd/${n}.mp3`), 'karty', ['rozklad', 'wybierz', 'kurtyna']);
let stop = () => {};
export const karty = n => { stop(.2); stop = P.graj(n); if (n === 'rozklad') P.przygotuj(['zwin', 'wybierz', 'kurtyna']); };
export const kurtyna = () => P.graj('kurtyna');
export const initKartyGlos = () => { setTimeout(() => P.init(['rozklad']), 1200); };   // reszta dopiero po pierwszym otwarciu
