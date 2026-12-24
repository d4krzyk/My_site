# Elewacja hotelu: projekt tekstur (dla wykonawcy)

Pliki: `t/*.png` (robi je `tekstury.py`), plansze `projekt-1.png` i `projekt-2.png`. `proba.py` to działający wzór wszystkich reguł poniżej (UV, warianty, materiał); `spr.cjs` sprawdza na `hotel.js`, że żadna fuga nie przecina okna ani drzwi (573 otwory, 0 przecięć).
Układ jak w `model.js`: x w prawo, z w głąb, y w górę, metry. **y i numery pięter są tu prawdziwe** (kod n ≥ 7 to piętro n+6, czyli y kodu + 21,6; dach y = 122,4). H = 3,6.

## Zasada
Beton płyt jest spokojnym tłem. Jaśniejsze, gładkie: żebra, pas, belki górne, wykusze (rysują bryłę z daleka). Odcisk desek: portal, słupy daszka, szyb wind, belki i skośne listwy wysunięcia. Kamień tylko przy wejściu. Hotel jest cały i zadbany.

## Pliki
| Plik | px | kafel / pole | zawartość |
|---|---|---|---|
| `plyty` | 1024 | atlas, rząd = 3,6 m | 3 kolumny: u 0–0,375 i 0,375–0,75 (płyta 3,3 m), 0,75–1 (wąska 2,2 m). Górny rząd (v 0,5–1): płyta pełna, 4 otwory po ściągach. Dolny (v 0–0,5): płyta z oknem, 2 otwory na y = 0,5 m |
| `beton` | 512 | 3,6 × 3,6 m | gładki; fuga tylko na v = 0 |
| `deski` | 512 | 3,6 × 3,6 m | deski wzdłuż u; przerwa robocza na u = 0 |
| `kamien` | 512 | 3,6 × 3,6 m | piaskowiec z holu; rzędy 0,9 m, płyty 1,2 m, co drugi rząd +0,6 |
| `taras` | 512 | 3,6 × 3,6 m | płukane kruszywo, płyty 0,6 × 0,6 |
| `okna` | 1024 | atlas, niżej | rama, szyba i zasłony razem |
| `szklo` | 512 | dwa pasy | v 0,5–1: wielka szyba (u bezszwowe, 7,2 m); v 0–0,5: wykusz, 4 pola po 0,25 u |
| `detale` | 512 | 4 pola 0,5 | lewe górne: kratka; prawe górne: drzwi techniczne; lewe dolne: wrota dostaw z odbojem; prawe dolne: 4 próbki: grafit (rama), stal, zieleń / kość słoniowa |
| `basen` | 256 | 1,2 × 1,2 m | płytki 10 cm |
| `zacieki` | 512×256 | nakładka MNOŻONA, biel = nic | v 0,5–1: pas pod gzymsy, 7,2 × 1,8 m, u bezszwowe; v 0–0,5: 3 pola pod parapety (x px 1–171, 171–341, 341–511) |
| `zmiennosc` | 512 | 28,8 × 57,6 m | dane liniowe, nie sRGB: R odcień, G deszcz, B próg dla przyszłych zniszczeń (dziś nieużywany) |

Wszystkie razem w WebP q94: ok. 340 KB (limit 1,5 MB). Nie schodzić poniżej q90, bo znika faktura betonu.

## Zmienność (obowiązkowa na: plyty, beton, deski, kamien, taras)
`barwa = tekstura(sRGB) × ton × (0,85 + 0,30·R) × (0,88 + 0,24·G)`; pobranie z położenia w świecie, bez UV: `u = (x+z)/28,8`, `v = y/57,6`. Tak samo w Blenderze i w grze (jedno dodatkowe pobranie). Dzięki x+z wzór przechodzi przez narożnik bez szwu. **Nie wypiekać jej do mapy światła**, bo ta jest za rzadka, a B będzie potrzebne do zniszczeń. Mnożyć wartości sRGB (w Blenderze współczynnik do potęgi 2,2). Szkła, okien i detali nie mnożyć.

`ton` = kolor wierzchołków: płyta 1 ± 0,055 losowo na płytę; żebra 1,10; pas i belki górne 1,11; wykusze 1,06 ± 0,015; daszek 1,08; deski szybu 1 ± 0,05 na piętro; cokół 0,85.

## Płyty: siatka fug
Fugi poziome: **każde y = n·3,6** (dokładnie poziom piętra). Fugi pionowe:
| Ściana | piętra | fugi |
|---|---|---|
| front (z = 0), x | 0–1 (do 7,2 m) | 0; 3,6; 7,2 · kamień i portal · 18; 21,6; 25,2 |
| | 2–17 | 0; 3,6; 7,2; **9,5; 11,5; 13,5; 15,5**; 18; 21,6; 25,2 |
| | 18–33 | 0; 3,95; 7,9; 9,5; 11,5; 13,5; 15,5; 17,3; 21,25; 25,2 |
| prawy bok (x = 25,2), z | 0–33 | 0; 2,9; 5,8; 8,7; 11,775; 14,85; 17,925; 21; 24,075; 27,15; 30,225; 33,6 |
| lewy bok (x = 0), z | 0–33 | 0; 3,3; 6,6; 9,5; 12,7; 14; 17,2; 20,1; 22,6 · szyb · 29,8; 33,6 |
| tył (z = 33,6), x | 0–1 | 0; 3,6; 7,2; 10,8; 14,4 · wieża · 20,8; 21,6; 25,2 |
| | 2–33 | na krawędziach filarów: 0; 2,15; 4,3; 6,5; 7,9; 10,1; 11,5; 13,7; 14,4 · wieża · 20,8; 22,3; 24,5; 25,2 (we wnękach 2,2 m wąska płyta z oknem) |
| tylna wieża | wszystkie | boki (x = 14,4 i 20,8) z: 33,6; 37,05; 40,5; tył (z = 41,3) x: 16,7; 20 |

- Fugi 9,5 / 11,5 / 13,5 / 15,5 leżą na osiach żeber: żebro wyrasta z fugi, a szczelina okna (10,5; 12,5; 14,5) jest zawsze pośrodku pola. Pod żebrem widać samą fugę.
- **Płyta to jedno pole atlasu rozciągnięte od fugi do fugi**, a nie kafel świata. Ścianę ciąć na fugach i krawędziach otworów; UV liczyć z położenia w płycie, więc kawałki dookoła okna składają się w jedną płytę.
- Kolumna: szerokość < 2,75 m → wąska. Inaczej `w = (i + 2n + ⌊n/3⌋) mod 4` (i: numer płyty, n: piętro); `w mod 2` wybiera kolumnę, `w > 1` odbija u. Płyta z otworem → dolny rząd. Nie odbijać v i nie obracać.
- Dozwolone rozciągnięcie w poziomie 0,8–1,2 (kolumna 12,7–14 na lewym boku na piętrach bez okna: 0,6, dopuszczone, bo jest wąska i między żebrami).

## Część → materiał
| Część (model.js) | plik | skala i wyrównanie | szorstkość | uwagi |
|---|---|---|---|---|
| ściany front, boki, tył do 6,9 m, tylna wieża | `plyty` | siatka wyżej | 0,88 | |
| ścięcia tylnej wieży, wnęka jej okna, filary z tyłu | `beton` | v = y/3,6; u po obwodzie /3,6 | 0,88 | fuga na piętrach; filar 0–4,3 to wyjątek: `plyty`, dwie wąskie z fugą x = 2,15 |
| żebra frontu i lewego boku, żebra wysunięcia | `beton` | v = y/3,6; u po obwodzie /3,6 + 0,25·numer | 0,88 | ton 1,10 |
| pas (y 66,0–68,4), belki 120–123,8 (front, bok), belka i murek dachu | `beton` **obrócony o 90°** | u = y/3,6; v = x/3,6 (boki: z/3,6) | 0,88 | fugi pionowe co 3,6 m od x = 0 i z = 0, nigdy na narożniku; góra i spód: te same linie |
| wykusze: pasy betonu, wsporniki | `beton` obrócony | v = i/5, i = segment łuku 0–20 | 0,88 | fuga dokładnie pod słupkiem szyby (i = 5, 10, 15) |
| wykusze: szyba (między pasami y+0,95 a y+2,99) | `szklo`, v 0–0,5 | ćwiartka łuku = jedno pole 0,25 u; pole = (ćwiartka + los piętra) mod 4 | 0,16 | słupki geometria 0,10 m, `detale` grafit |
| szyb: obie skorupy | `deski`, pionowo | u = y/3,6; v = długość po obwodzie/3,6 + los piętra k/23 | 0,88 | deski urywają się na każdym piętrze; ośmiokątny otwór: grubość ściany `beton`, bez fugi |
| szczelina wind | `beton`; prowadnice i drzwi `detale` stal / grafit | v = y/3,6 | 0,88 / 0,35 | nic nie wypełnia szczeliny |
| wysunięcie: ściana frontowa, tylna i końcowa | `beton` | u = x/3,6 (końcowa z/3,6); v = y/3,6 | 0,88 | okna y+0,2…3,2, więc fuga trafia w strop |
| wysunięcie: 5 belek od spodu, skośne listwy | `deski` | u wzdłuż skosu/3,6 od x = 25,2; v w poprzek | 0,88 | każda belka v +0,31 |
| wysunięcie: płyta spodnia i poprzeczki | `beton` | v wzdłuż skosu/3,6; u = z/3,6 | 0,88 | |
| wielkie szyby (spód, przedsionek, okna końcowe 4,2 m) | `szklo`, v 0,5–1 | jedna szyba = v całe, u = szerokość/7,2 | 0,16 | dookoła rama z geometrii 6 cm, grafit; bez podziałów |
| okna między żebrami wysunięcia | `okna` z0, z1 | jak prostokąt 0,7 × 3,0 przycięty skosem | 0,38 | |
| kratki piętra technicznego (tył) i wieży | `detale` kratka | jedno pole na otwór 2,2 m; ramka zostaje | 0,5 | listwy w teksturze, bez osobnych brył |
| ściana wejścia x 7,2–18, y 0–6,3 | `kamien` | u = (x−7,2)/3,6; v = y/3,6 (7 pełnych rzędów) | 0,8 | |
| portal (3 uskoki), słupy daszka | `deski` | stojaki pionowo: u = y/3,6; nadproża: u = (x−10,7)/3,6 | 0,88 | środkowy uskok ton 1,03, zewnętrzny 1,06 |
| daszek (y 6,3–7,0) | `beton` obrócony | v = (x−6,7)/2,9 | 0,88 | fugi 9,6; 12,5; 15,4: na krawędziach portalu i na osi |
| przedsionek w środku | `kamien` ściany, `taras` podłoga | jak wyżej | 0,8 | drzwi: `szklo` + ramy grafit, uchwyty stal |
| podest, schody, cokół (y −0,6–0), rampa, brzeg brodzika | `taras` | u = x/3,6, v = z/3,6; podstopnice u = x/3,6 | 0,9 | cokół 0,85: ciemna podstawa oddziela beton od trawy |
| wrota dostaw (x = 20,8, z 33,95–35,5), drzwi z tyłu | `detale` | jedno pole na otwór | 0,5 | |
| dach: posadzka | `taras` | u = x/3,6; v = z/3,6 | 0,9 | |
| niecka, brodzik | `basen` | 1,2 m od narożnika niecki (13; 5) | 0,35 | brzeg niecki `taras` |
| pergola, słupy baru, domek schodów, pawilon | `beton` | v = y/3,6; belki obrócone | 0,88 | |
| barierki, drabinki, natryski | `detale` stal | bez skali | 0,35 | |

**Okna** (piksele od lewego górnego rogu; brać 1 px do środka):
n0 0,0,256,320 · n1 256,0 · n2 512,0 · n3 768,0 (te same rozmiary) → otwory 1,5–1,6 × 1,9–2,3
s0 0,320,341,272 · s1 341,320,342,272 · s2 683,320,341,272 → 2,2 × 1,9 (tył), 3,2 × 2,25 (front), parter 2,35 × 2,4
z0 0,592,104,432 · z1 104,592,104,432 → szczeliny frontu 0,76 × 3,13
b0 208,592,324,432 · b1 532,592,324,432 → loggie 2,35 × 3,05 (słupek przy skrzydle drzwi) · k0 856,592,168,432 → szczelina lewego boku 1,3 × 3,34 i okno wieży
Losowanie (stałe ziarno z położenia): n: n0, n3, n1, n3, n2, n0; s: s0, s1, s2, s1; z: z0, z1, z0; b po równo; odbicie u w połowie okien. Szyba cofnięta 0,22 m; ościeże `beton` z wycinka v 0,06–0,91 (bez fugi). Między żebrami cofnięcie 0,22, w loggii 0,2.

**Zacieki**: prostokąt 4 mm przed ścianą (w grze `MultiplyBlending`, `polygonOffset`, bez zapisu głębi): pod parapetem szer. okna + 0,2 m, wys. 0,98 m; pod pasem y 64,2–66 na froncie. Tylko tam, gdzie parapet jest co najmniej 0,5 m nad fugą. Nie na kamieniu i nie na deskach. W dalekiej wersji hotelu pominąć.

## Narożniki i styki
1. Materiał zmienia się tylko na krawędzi bryły, w uskoku albo na fudze. Nigdy w połowie ściany.
2. Narożnik zewnętrzny jest zawsze końcem płyty: po obu stronach fuga na krawędzi, a poziome fugi schodzą się na tej samej wysokości.
3. Kamień styka się z płytami na x = 7,2 i 18 i wystaje przed nie o 3 cm; u góry kończy się pod daszkiem.
4. Deski obiegają narożnik po długości obwodu (bez zerowania v), inaczej deska przeskakuje.
5. Gładki beton na płytach (żebro, pas, wykusz) zawsze wystaje co najmniej 5 cm; nie malować go na płasko.
6. Fazka 1,5–2 cm na betonie dostaje UV sąsiedniej ściany.

## Do poprawy w bryle
1. **Linie fug w `model.js`** są inne niż tutaj: front x 3,6 i 18; lewy bok z = 4,1; tył x = 3,6…21,6 schowany za filarami. Usunąć je i brać siatkę z tabeli.
2. **Dół żeber** frontu jest 0,3 m pod stropem (`n*H-.3`), więc fuga żebra wypada 0,3 m nad jego końcem. Lepiej kończyć na n·3,6. Tekstury działają w obu wersjach.
3. **Oś 12,5 i 12,6**: portal, daszek i żebra stoją symetrycznie wokół x = 12,5, a wykusz (7,9–17,3) i belka górna (7,2–18) wokół 12,6. Przesunąć te dwa o 0,1 m w lewo; wtedy fugi piętra 18–33: 3,9; 7,8; 17,2; 21,2.
4. **Kamień** leży dziś w płaszczyźnie betonu (z = 0): dać okładzinę 3 cm, x 7,2–18, y 0–6,3. Wysokie na 6 m słupy daszka stoją na x 7–7,7 i 17,3–18 i zasłaniają styk: dobrze.
5. **Prawy bok**: okna 10,125–11,625 (i powtórzenia) mają tylko 0,15 m do fugi, a z drugiej strony 1,4 m. Nic nie jest przecięte, ale ładniej byłoby co najmniej 0,3 m.
6. **Parapety loggii** (z 15,3–20,55) nie dochodzą do fug 14,85 i 21; to osobna, wystająca bryła, więc może zostać.
7. **Filary z tyłu** zaczynają się na y = 6,9, a fuga jest na 7,2: zacząć je od 7,2 albo zostawić 6,9 z fugą na filarze; nie robić dodatkowej fugi 0,3 m wyżej na ścianie.
8. **Stopnie** mają 0,36 m, a płyta 0,6 m: dla każdego stopnia zacząć v od jego krawędzi, żeby fuga nie szła wzdłuż noska.

## Lista kontrolna
- [ ] `node spr.cjs`: 0 przecięć; po zmianie bryły uruchomić jeszcze raz (sprawdza okna i drzwi czterech ścian; przejścia do wykuszy i wysunięcia pomija).
- [ ] Poziome fugi schodzą się na wszystkich narożnikach, także z żebrami i szybem.
- [ ] Żadne dwie sąsiednie płyty nie są tym samym polem w tym samym odbiciu.
- [ ] Otwory po ściągach nie są przecięte oknem.
- [ ] Zmienność działa i nie ma szwu na narożnikach; `zmiennosc` wczytana jako dane, nie barwa.
- [ ] Deski: szyb i stojaki pionowo, nadproża i belki wzdłuż.
- [ ] Mipmapy i filtr anizotropowy (co najmniej 4) na płytach, deskach i kamieniu. Atlasy `plyty`, `okna`, `detale`: `ClampToEdge`.
- [ ] Widok ze 160 m w 640×360: czytelne żebra, pas, wykusz; żadnej regularnej kraty plam ani mory z desek.
- [ ] Widok z 5 m przy wejściu: słoje desek i kamień ostre, sylwetka 1,8 m ma dwie płyty kamienia wysokości.
- [ ] Bez rdzy, napisów, sylwetek w oknach i cieni malowanych na teksturze.

## Miejsce na zniszczenia
`zmiennosc.B` jest progiem: `gl(p, p+0,08, B)` odsłania drugą teksturę (mech, odprysk), a p rośnie ku dołowi, pod gzymsami i przy narożnikach. Zacieki i mech dokładać tą samą mnożoną nakładką; tekstur bazowych nie zmieniać, bo cały hotel wraca w wizji Nugis.

## Czego nie sprawdzono
Tył, tylna wieża i dach mają policzone reguły, ale nie były renderowane (tak samo pola `detale` i `basen`). Nie sprawdzono w three.js, z mgłą gry ani na telefonie.
