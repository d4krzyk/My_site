# Elewacja hotelu: biała farba, wejście w jednej bryle

## Pliki dla gry
- `hotel-elewacja.glb` (2292 kB, 53 781 trójkątów), `hotel-dach.glb` (289 kB, 6 649), `hotel-wejscie.glb` (34 kB, 490: tylko ramy, szyby, dwa skrzydła drzwi, lampy i próg), `hotel-daleka.glb` (91 kB, 1 900; jedna siatka i jedna tekstura).
- `t/` = `t-biala/`: 16 tekstur webp, 256 kB, ok. 15 MB w pamięci karty; 71 pikseli na metr wszędzie (daleka 3 px/m).
- `t-czysta/`, `t-morska/`, `t-ceglasta/`: tylko `daleka.webp` i `daleka-swiatlo.webp` (po 93 kB); reszta tekstur wspólna.
- `barwy.json`: biel, nazwy stref farby i palety (`czysta` = wszystko białe).
- `podglad-biala.png` (plansza), `podglad3/` (podgląd three.js r128: mgła, poświata i dither jak w laka.html).

## Farba
Tekstury betonu są białe i mają tylko relief (żwirek, deski, fugi). Druga barwa nie jest teksturą: numer strefy siedzi w kanale alfa koloru wierzchołków (`k = round((1 - a) * 10)`), a gra mnoży teksturę przez `paleta[k] / biel` (`null` = bez zmiany). Zmiana palety to zmiana sześciu liczb, bez nowego modelu. **Zwykłe wczytanie glb bez tego mnożenia pokaże hotel cały biały.** Wersja daleka ma farbę wypieczoną, więc po zmianie palety trzeba ją wypiec: `ZESTAW=<paleta> python dalej.py`.
Strefy: 0 ściany, 1 loggie z prawej, 2 cokół i drzwi zaplecza, 3 wieża wind, wieża schodów i pas (28,6% pionowych powierzchni), 4 pola pod oknami we wnękach, 5 reszta wnęk. Granica zawsze na krawędzi bryły, fudze albo linii parapetu.
Przybrudzenie pod parapetami (front, prawy bok) i światło są w kolorze wierzchołków.

## Wejście
`model/` to kopia `../../hotel` ze zmianami w `bryla.py`, `czesci.py`, `dane.py`, `zloz.py`: dach, kamienne ściany, podest, stopnie i policzki są w tej samej sumie brył co skorupa, otwór drzwi ma 3,20 x 3,15 m. `model/sprawdz.py`: 0 błędów (0 krawędzi otwartych, 0 niemanifoldowych, 1 bryła). `../../hotel` jest bez zmian: żeby przyjąć wejście, trzeba przenieść te cztery pliki.

## Poprawki konstrukcji i światła
- Pas wygina się łukiem frontowego wykusza (`luk(WYKUSZE[0])`) i jest jego podstawą: jedno lico od y=66 do 69,35; fugi pasa liczone od osi 12,5. Schodków pod wykuszem nie ma.
- Wsporniki bocznego wykusza (`WYK['wsp_bok']`): cztery, szerokie na 0,4 m, pośrodku filarów, od spodu wycięte łukiem. `pomiar.py` mierzy, czy beton zasłania okna z przodu (0 promieni).
- Daszek dostaw kończy się na x=22,15, 25 cm przed oknem; nad drzwiami zostaje 1,35 m wysięgu.
- `cien.py`: ścianki dzielone równolegle do krawędzi tam, gdzie cień się łamie (próg 5%), i przekątne trójkątów dobrane do cienia. Kształtu nie zmienia.

## Po 50 latach (próbka)
`stara.py` rysuje jedną mapę ściany frontowej `stara/luszcz.png` (R farba, G zacieki, B nalot). Shader w `podglad3/index.html` (`STARY`) odsłania pod farbą surowy beton `t-surowa/` w tym samym układzie UV. Mapa jest dopasowana tylko do dołu frontu; pozostałe ściany wymagają własnych.

## Odtworzenie i pomiar
`bash wszystko.sh` (całość) albo `bash wszystko.sh tekstury`; podgląd `node podglad3/test.cjs czysta|biala|morska|ceglasta|stara [kadry]`; plansza `python plansza.py`. `sprawdz_uv.txt`: 0 błędów.
Wyjątki pomiaru: krawędzie pod ziemią i rogi fazki 3 cm nie są liczone; `hotel-wejscie.glb` nie jest mierzony.

## Uwagi dla konstruktora
- W grze ukryć 13 obiektów stolarki z `rob/drzwi-zewnetrzne.json` (drzwi zewnętrzne są w `hotel-elewacja.glb`).
- Spód wykuszy i ściany niecki należą w modelu do pięter, dlatego elewacja ma ich kopie odsunięte o 2–6 mm.
