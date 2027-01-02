# Lampa survivalowa (podgląd)

Lampa dla postaci na noc i do ciemnych miejsc. Na stronie jej jeszcze nie ma.

- `podglad/lampa.js`: model z kodu, światło (dookoła albo snop) z miękkim cieniem postaci i ręka, która lampę niesie (`niesie`).
- `podglad/scena.js`, `podglad/index.html`: łąka nocą, ciemny korytarz i przyciski.
- `buduj.py`: składa `podglad/cialo.js` z `postac.js`, `emotki.js` i `gracz.js` (pliku wynikowego nie ma w repozytorium). Obok trzeba położyć `three.min.js` z `public/krzyk/nugis/`.
- `kol.cjs`: odstęp lampy od ciała w każdym ruchu (ma nie schodzić poniżej ok. −1 cm).
- `z.cjs`: zrzuty.
