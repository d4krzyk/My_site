// kliknięcie przełącznika języka: mały plastikowy suwak przeskakuje na drugi koniec. Cicho; tylko przy włączonym dźwięku i tylko, gdy język naprawdę się zmienia.
import { probki } from './probki';
import { asset } from '../lib/base';

const P = probki({ suwak: 1.1 }, n => asset(`/gate/snd/${n}.mp3`), 'jezyk');
export const suwak = () => P.graj('suwak');
export const initJezykGlos = () => P.init(['suwak']);
