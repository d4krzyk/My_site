// najechanie z dźwiękiem (ikonka kart, karty w rozkładzie, karty wyboru drogi w bramie): odzywa się przy każdym nowym wejściu kursora i przy fokusie z klawiatury.
// Gdy to element sam wsuwa się pod nieruchomy kursor (zwinięte karty, wyłaniająca się karta), milczy: przeglądarka zgłasza wtedy wejście w miejscu ostatniego ruchu.
let lx, ly, ruch = false, sledzi = false;
const sledz = () => { if (sledzi) return; sledzi = true; addEventListener('pointermove', e => { ruch = e.clientX !== lx || e.clientY !== ly; lx = e.clientX; ly = e.clientY; }, { capture: true, passive: true }); };
// mozna(): czy element jest teraz czynny; odRuchu: po wsunięciu się pod kursor (albo odblokowaniu) odzywa się przy pierwszym prawdziwym ruchu na nim, a bez tego dopiero przy następnym wejściu
export function najechanie(el, { mozna = () => true, graj, odRuchu = true }) {
  sledz(); let byl = false;
  const proba = () => { if (byl || !mozna()) return; byl = true; graj(); };
  el.addEventListener('pointerenter', e => { if (e.pointerType === 'touch' || lx === undefined) return; if (e.clientX === lx && e.clientY === ly) { if (!odRuchu) byl = true; return; } proba(); });
  el.addEventListener('pointermove', e => { if (e.pointerType !== 'touch' && ruch) proba(); });
  el.addEventListener('pointerleave', () => { byl = false; });
  el.addEventListener('focus', () => { if (mozna() && el.matches(':focus-visible')) graj(); });
}
