// Dźwięki Maszynologii: dyskretne, bo tu czyta się CV. Nie ma tła ani dźwięku przy przewijaniu; odzywa się tylko to, czego gość dotknął (nazwa projektu, terminal), raz cicho samo rozkodowanie strony przy wejściu,
// a dopiero po kliknięciu projektu gra na pierwszym planie przejście. Próbki w public/maszyn/snd (miks z nagrań CC0, źródła w public/krzyk/CREDITS.txt); odtwarzacz i zasady: probki.js.
// `zawal`: 0 = kliknięcie (DUR w projopen.js), `p-XX`: 0 = początek sceny projektu albo profilu (GH, LI); zmieniając czasy animacji, trzeba zmiksować próbki od nowa.
import { probki } from './probki';
import { asset } from '../lib/base';

const PR = ['VE', 'WR', 'RM', 'MC', 'SD', 'GJ', 'GH', 'LI'];
const P = probki({ start: .6, najedz: .5, klaw1: .5, klaw2: .5, klaw3: .5, enter: .9, druk: .75, zawal: 1.3, 'p-VE': .85, 'p-WR': 1.2, 'p-RM': 1, 'p-MC': 1, 'p-SD': 1, 'p-GJ': 1, 'p-GH': .9, 'p-LI': .9 }, n => asset(`/maszyn/snd/${n}.mp3`), 'maszyn', ['zawal', ...PR.map(k => 'p-' + k)]);
export const graj = P.graj;
export const initMaszGlos = () => P.init(['start', 'najedz', 'klaw1', 'klaw2', 'klaw3', 'enter', 'druk', 'zawal']);

// najechanie na nazwę w Release info: jedno ciche kliknięcie przekaźnika, najwyżej trzy na sekundę
let ost = 0; const rzadko = ms => { const t = performance.now(); if (t - ost < ms) return false; ost = t; return true; };
export const najedz = key => { if (!rzadko(320)) return; graj('najedz'); if (key) P.przygotuj(['p-' + key]); };
let k = 0; export const klaw = () => { k = (k + 1 + (Math.random() * 2 | 0)) % 3; graj('klaw' + (k + 1), 0, 0, .75 + Math.random() * .35); };
// przejście: zawalenie strony, a po `scena` ms ścieżka projektu; zwraca funkcję, która wszystko wycisza (Esc)
export function przejscie(key, scena) { const a = graj('zawal'), b = graj('p-' + key, scena / 1000); return czas => { a(czas); b(czas); }; }
