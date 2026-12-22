// kursor strony (klucz i oko): wspólny moduł z ramkami lokacji person, zob. public/krzyk/kursor.js
import '../../public/krzyk/kursor.js';

export const initCursor = () => globalThis.Kursor.init();
export const oko = (el, on) => globalThis.Kursor.oko(el, on);
