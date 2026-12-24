# Elewacja „surowa”: trzy materiały na cały budynek
Styl wczesnego PS2 i Dreamcasta: małe, miękko filtrowane tekstury, kilka bliskich odcieni, bez map normalnych, odbić i połysku. Bez światła malowanego na ścianach. Wersja kremowa (`../t`, `../wejscie/hotel/t`) zostaje do porównania.

1. **Beton, ciepła szarość** (średnia ok. 168,161,153). Ściany między oknami: płukany żwirek w gładkiej ramce 10 cm (`plyty`). Żebra, pasy, belki, wykusze, szyb: odcisk desek 12 cm (`beton`, `deski`).
2. **Brąz anodowany** 4a392c: wszystkie ramy, drzwi, kratki; szyby lekko brązowe z jednym prostym gradientem; zasłony stonowane.
3. **Piaskowiec z holu**: tylko wejście (`kamien`, `kamien-w`), średnia barwa równa `../../wnetrza/t/piask.png`.

## Podmiana
Nazwy, układ i UV 0–1 jak w `../t`; mniejsza jest tylko liczba pikseli.

| plik | px | co się zmienia |
|---|---|---|
| plyty | 512 | żwirek; **bez otworów po ściągach** (oba rzędy to pełne płyty) |
| beton | 256 = 3,6 m | **deski biegną wzdłuż v**, fuga na v = 0. Na żebrach deski stoją pionowo, na pasach i belkach (UV obrócone) leżą poziomo. Zostawić dotychczasowe UV |
| gladki (nowy) | 256 = 3,6 m | to samo bez fugi, bezszwowe: ościeża, spody, miejsca bez podziału |
| deski | 256 = 3,6 m | deski wzdłuż u, przerwa na u = 0, jak dotąd |
| okna | 512 | brązowe ramy i szyby; świecą tylko `n1` i `s2` |
| okna-swiatlo (nowy) | 256 | ten sam układ, czarne poza świecącymi szybami: `emissiveMap`, siła ok. 0,6 |
| szklo | 256 | gradient bez chmur; u bezszwowe, v od dołu do góry szyby |
| kamien, taras, detale, zmiennosc, stopnie, deski-w, kamien-w | 256 | układ bez zmian; `stopnie` jak `../wejscie/t/stopnie.png`; `deski-w` 256×128 = 2,4 × 1,2 m |
| basen, zacieki | 128, 256×128 | zmniejszone; zacieki ledwo widoczne |

## Własne atlasy okien i płyt
`tekstury.py` ma te same funkcje i argumenty co `../tekstury.py`: `plyta, betonowa, zwir, szyba, cieplo, zaslona, rama, c, KS, ZB, BO, RAMA`. Wystarczy podmienić import. **Gęstość: 71 px/m** (rząd piętra = 256 px), czyli połowa dotychczasowej; ziarna liczą się w pikselach, więc przy 142 px/m byłyby dwa razy drobniejsze. Okna można liczyć w dwukrotnej skali i zmniejszyć (`mniej(a,2)`). Filtrowanie trójliniowe z mipmapami, `anisotropy` 2–4, bez odbić (materiał Lambert).

## Wejście D: `wejscie.glb`, `wejscie.blend` (skrypt `wejscie_d.py`)
1370 trójkątów, 5 materiałów, układ hotelu (x − 12,5; z; y), podłoga holu = 0, teren = −0,6. Nazwa materiału = nazwa pliku w `t/`. Kolor wierzchołków to drobna różnica tonu płyt (mnożyć). `wejscie-szyba` jest przezroczysta.

- Dach x 7,8–17,2 (szerokość wykuszy), wysunięty 3,90 m, rogi R 1,50 z pięciu odcinków, fazka 3 cm. **Spód dachu na fudze 3,60**, góra 4,55; pas 0,95 jak na wykuszach. Jeden uskok 0,45, jego spód 3,15.
- Stoi na dwóch ścianach z piaskowca: grubość 0,60, x 9,5–10,1 i 14,9–15,5, wysunięte 3,15 m. Zewnętrzna krawędź trafia w fugi 9,5 i 15,5. Między nimi 4,80 m wolnego przejścia. Warstwy 0,45, płyty 0,90, wiązanie ciągłe na narożnikach.
- Drzwi w otworze 10,9–14,1 × 3,10: światło ościeżnicy 2,10 × 2,30, dwa skrzydła, pola stałe po bokach i u góry, pochwyty 0,70 m z obu stron. `wejscie-skrzydlo-L` i `-P` mają oś na zawiasie: obrót +90° i −90° wokół pionu (y w three.js) otwiera je do środka.
- Podest do z = −4,5, cztery podstopnice po 15 cm, stopnice 36 cm, x 8,0–17,0; policzki do 7,55 i 17,45.
- **Do zrobienia na budynku:** usunąć stary moduł z `dane.py` (okładzina, uskoki portalu, lizeny, słupy, daszek). Piętra 0–1 od frontu pokryć płytami: na parterze 7,2–9,5 i 15,5–18, na pierwszym piętrze fugi 9,5; 11,5; 13,5; 15,5. Pas nad drzwiami (x 9,5–15,5, y 3,15–3,60) zasłania uskok. Cokół poza schodami: x < 7,55 i x > 17,45.
- Lampy: kolor lampy w `wejscie-metal` ma nie zależeć od światła; blask na suficie i kamieniu wypalić w mapie światła.

Podglądy: `wejscie-d.png`, `rob/D-*.png` (`kadr_d.py`, `plansza_d.py`).
