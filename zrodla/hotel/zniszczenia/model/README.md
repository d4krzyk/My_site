# Hotel po 50 latach: model zniszczeń z zewnątrz

Dziury nie są rysowane: płyty hotelu pękają, a kawały spadają w symulacji. To, czego brakuje w ścianach, leży pod budynkiem albo wisi na prętach.

Kolejność (ścieżki robocze są na początku plików, katalog wyników to `rz/`):

1. `dane_r.py`: ściany, pokoje i meble wszystkich pięter w jednym pliku. Piętra 0–7 mają meble ze spaceru, wyższe z planu (`../../rzuty/`).
2. `pekaj.py`: podział płyt na kawały, pola zniszczeń (gaz w narożniku, róg dachu, szyb wind, spód wykusza, odpadłe płyty) i kontrola, czy to, co zostaje, ma podparcie. `pekaj_f.py` to wspólne funkcje.
3. `przyg.py`: łączenie kawałów w bryły, wybór tych, które wiszą, i mebli, które spadają.
4. `spad.py G`, `R`, `S`: upadek w Blenderze (Bullet), trzy części naraz. Najdłuższa trwa ok. 4 min. `ocen.py` mówi, co uciekło albo jeszcze się rusza.
5. `siatka.py`: przycięcie gotowej bryły hotelu, potem `caly.sh` (`siatka2.py` wnętrza, gruz, pręty; `cien_r.py` światło nieba; `zapisz.py` plik dla przeglądarki; `lic.py` obrysy wyrw dla pnączy, trawy i szyb).
6. `sprawdz_r.py`: bilans gruzu, podparcie, wolna ścieżka do wejścia, nic pod ziemią, liczba trójkątów. Ma nie pokazać żadnego „ZLE”.

`podglad/` to strona z podglądem. Reszta jej plików (three.js, bryły, tekstury) jest z `../../podglad/` i `../../elewacja/`. Plik `ruina.bin` (ok. 6 MB) nie leży w repozytorium, powstaje ze skryptów.
