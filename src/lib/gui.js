// Przełącznik języka i karty w prawym górnym rogu na czas długiej animacji (np. spadanie w lokacji Anxtan): przygaszone i nieczynne,
// żeby nie przerywać sceny w połowie. Ikonka dźwięku działa zawsze. Klasa `gui-busy` na <html> robi wygląd, zdarzenie zmienia aria-disabled.
let busy = false;
export const guiBusy = () => busy;
export function setGuiBusy(v) {
  v = !!v; if (v === busy) return; busy = v;
  document.documentElement.classList.toggle('gui-busy', v);
  dispatchEvent(new CustomEvent('krzyk-gui-busy', { detail: v }));
}
