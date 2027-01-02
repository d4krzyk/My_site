# Hotel po 50 latach: model zniszczeń z zewnątrz

Dziury nie są rysowane: płyty hotelu pękają, a kawały spadają w symulacji. To, czego brakuje w ścianach, leży pod budynkiem albo wisi na prętach.

Kolejność (ścieżki robocze są na początku plików, katalog wyników to `rz/`):

1. `dane_r.py`: ściany, pokoje i meble wszystkich pięter w jednym pliku. Piętra 0–7 mają meble ze spaceru, wyższe z planu (`../../rzuty/`).
2. `pekaj.py`: podział płyt na kawały, pola zniszczeń (gaz w narożniku, róg dachu, szyb wind, spód wykusza, odpadłe płyty) i kontrola, czy to, co zostaje, ma podparcie. `pekaj_f.py` to wspólne funkcje.
3. `przyg.py`: łączenie kawałów w bryły, wybór tych, które wiszą, i mebli, które spadają.
4. `spad.py G`, `R`, `S`: upadek w Blenderze (Bullet), trzy części naraz. Najdłuższa trwa ok. 4 min. `ocen.py` mówi, co uciekło albo jeszcze się rusza.
5. `calosc.sh 1`, `2`, `3`, `4` po kolei (każdy etap do ok. 2 min, w środku liczy równolegle):
   - `siatka.py` przycina gotową bryłę hotelu: wyrwy, pas, wykusz, bez okruchów wiszących na niczym.
   - `siatka2.py` robi wnętrza, gruz i pręty, a z niego uruchamiają się `okna_m.py` (wszystkie szyby i pokoje z planu za nimi; szkło i sufity w `okna_r.py`) i `wejscie_r.py` (drzwi, gruz w przejściu i prawdziwy hol ze spaceru).
     Wspólne kształty są w `ksztalt.py` (cięcie, przełomy, rury, pogięta blacha, mech), dach w `dach_r.py` (niecka basenu, otwór w skorupie wind, przebity strop szybu), zbiorniki filtrów w `zbiorniki_m.py`, a hol z piwnicą i zawaloną windą w `hol_r.py`.
   - Przed pierwszym uruchomieniem `basen_r.py` i `zbiorniki.py`: tekstury basenu i zbiorników.
   - `zielen.py`: pnącza z łodygami, które rosną po prawdziwych ścianach, i trawa na półkach.
   - `lic.py`: obrysy wyrw i kępy trawy dla podglądu.
   - `atlas.py A`, `W`, `L`, `O`, `Z`: karty ścian, odpadający tynk i zacieki, miękkie światło, odpryski w pokojach, zapis tekstur i siatek. Wspólne rzeczy w `atlas_f.py` (światło liczy `embreex`).
6. `sprawdz_r.py`: bilans gruzu, podparcie, wolna ścieżka do wejścia, przejście w drzwiach szersze od postaci, nic pod ziemią poza piwnicą, liczba trójkątów. Ma nie pokazać żadnego „ZLE”.

`podglad/` to strona z podglądem. Reszta jej plików (three.js, bryły, tekstury) jest z `../../podglad/` i `../../elewacja/`. Plik `ruina.bin` (ok. 10 MB) nie leży w repozytorium, powstaje ze skryptów.
