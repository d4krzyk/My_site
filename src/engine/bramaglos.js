// dźwięki bramy: zejście (kamień, ogień sztandarów, pękająca ramka), dno (niskie uderzenie, daleki gong, wyłaniające się karty), spalenie karty, kurtyna znaków.
// Próbki w public/gate/snd; odtwarzacz i zasady: probki.js.
import { probki } from './probki';
import { asset } from '../lib/base';

const P = probki({ dol: 2.1, dno: 1.6, karta: 5, kurtyna: 2.2 }, n => asset(`/gate/snd/${n}.mp3`), 'brama', ['dol', 'dno', 'karta', 'kurtyna']);   // głośność (głośność główna strony jest niska)
export const graj = P.graj, cisza = P.cisza, initBramaGlos = () => P.init();
