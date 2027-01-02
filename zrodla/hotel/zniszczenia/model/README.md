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
     `parter_r.py` stawia cały parter z planu wokół holu (ściany, drzwi, okienka, sprzęty w pokojach, które widać), `szyb_r.py` dziurę przez wszystkie piętra od dachu do holu (hol wind na każdym piętrze, każdy strop złamany inaczej), `dziury_p.py` kształt tej dziury na każdym piętrze (`ZAS`: zasięg w metrach; z < 22,5 znaczy, że pękła też ściana pokoju), `mozaika_r.py` resztki mozaiki w holu, `donice_r.py` donice na dachu z uschniętymi roślinami, `meble_r.py` łamie przygniecione drewniane meble i skraca zgniłe nogi.
     Na końcu `osiadanie.py` opuszcza każdą luźną rzecz, aż czegoś dotknie, i układa ją tak, żeby środek ciężkości był nad podparciem (`rownowaga`), `dowiaz.py` opuszcza, dosuwa albo usuwa wszystko, czego nic nie trzyma, a `nakl.py` usuwa podwójne powierzchnie.
     Meble upraszcza `uprosc` tylko tak mocno, żeby w bryle nie było dziur (`dziury.py` pokazuje modele, które je mają).
   - Przed pierwszym uruchomieniem `basen_r.py` i `zbiorniki.py`: tekstury basenu i zbiorników.
   - `zielen.py`: pnącza z łodygami, które rosną po prawdziwych ścianach, i trawa na półkach.
   - `lic.py`: obrysy wyrw i kępy trawy dla podglądu.
   - `atlas.py A`, `W`, `L`, `O`, `Z`: karty ścian, odpadający tynk i zacieki, miękkie światło, odpryski w pokojach, zapis tekstur i siatek. Wspólne rzeczy w `atlas_f.py` (światło liczy `embreex`).
6. `sprawdz_r.py`: bilans gruzu, podparcie, wolna ścieżka do wejścia (kawałów, które wisiałyby pionowo, nie ma w modelu: to część rumowiska w holu wind), przejście w drzwiach szersze od postaci, nic pod ziemią poza piwnicą, liczba trójkątów. Ma nie pokazać żadnego „ZLE”.
   `sprawdz_d.py nakl`, `plan`, `pustka`, `luz`, `styk`, `waga` (można naraz; `styk`: każdy osobny kawałek geometrii łączy się z budynkiem, liczy `wisi.py`; `waga`: równowaga luźnych rzeczy): podwójne powierzchnie, zgodność parteru z planem, czy z holu nie widać pustki, czy nic nie wisi w powietrzu. Też bez „ZLE”.
7. `latka.py` przerabia podgląd: sadza, zacieki i rdza na elewacji oraz starzenie każdego materiału osobno (klasa materiału jest w `u.x` rzeczy z bufora `mebel`, `KLASY` w `siatka2.py`). Trawa i barwy ziemi są z prawdziwej łąki Nugis (`trawa_laka.js`), a gruz zostawia w trawie wolne miejsca (`mapa_gruzu`). Model jest podzielony na kawałki (`kawalki`): poza kadrem się nie rysują, a trójkąty mniejsze od piksela są pomijane; `RUINA.PELNY.value=1` rysuje wszystko, do porównań. Podgląd domyślnie nie ma żadnych efektów; przycisk „Jak w grze” je włącza.

`podglad/` to strona z podglądem. Reszta jej plików (three.js, bryły, tekstury) jest z `../../podglad/` i `../../elewacja/`. Plik `ruina.bin` (ok. 10 MB) nie leży w repozytorium, powstaje ze skryptów.

## Kolizje gruzu i światło (siódma wersja)

- `uloz.py` układa luźne kawały od dołu: każdy opiera się na trzech punktach, ze środkiem ciężkości nad podparciem; czego nie da się oprzeć, znika. `kolizje.py` znajduje kawały wbite w siebie. Sprawdza to `sprawdz_d.py wbite` (najwyżej 6 par głębiej niż 6 cm). Bilans w `sprawdz_r.py` liczy się z symulacji, sprzed tego usuwania.
- `podglad/swiatlo.js` i `swiatlo_l.py` (doklejany na końcu `latka.py`): jedno słońce z miękkim cieniem, światło nieba z drugiej mapy głębi, smugi w dziurach i wejściu, mgła i chmury nad szczytem w pierwszym kadrze. Cienie liczą się raz, nie co klatkę. Nastroje A, B i C są w `NASTROJ`.
- `reszta.sh` czeka na koniec `siatka2.py` (`KON 0` w `k1.txt`) i robi resztę.
