# Powierzchnie wnętrz hotelu: podłogi, ściany, sufity, cokoły

Kod: `powierzchnie.py` (układy i UV, samosprawdzenie: `python3 powierzchnie.py`). Tekstury: `t/`, źródła `tex_hol.py`, `tex_hotel.py`. Wzór użycia: `hol.py` (hol gotowy).
Zasady wiązań spisane z ogólnej wiedzy o okładzinach z tamtych lat, bez sprawdzania w źródłach.

## Zasady, zawsze
1. **Jedno zero na pomieszczenie.** Podłoga: przecięcie osi pokoju (albo osi drzwi) ze ścianą wejściową. Ściany: podłoga (v = 0) i oś ściany. Nigdy zero osobno dla każdego kawałka ściany, nadproża czy wnęki.
2. **Na mijankę.** Kolejny rząd przesunięty o pół płyty: kamień, lastryko, gres, glazura, sufit podwieszony. Nigdy spoina nad spoiną. Wyjątki z natury materiału: parkiet mozaikowy (kwadraty na przemian wzdłuż i w poprzek), jodełka, pionowa boazeria, tapeta.
3. **Docinki** jednakowe z obu stron i nie węższe niż 1/3 płyty kamiennej ani pół płytki. Gdy wychodzi pasek: fryz przy ścianie albo przesunięcie zera o pół płyty (`kafle(..., fryz='auto')` robi to samo).
4. **Narożnik wewnętrzny:** warstwy na tej samej wysokości na obu ścianach. **Narożnik zewnętrzny i ościeże:** płyta zawija się za róg (`dalej=`), a warstwy przewiązują się na przemian. Spoina nigdy nie leży na krawędzi zewnętrznej.
5. **Otwory:** spoina na krawędzi otworu albo co najmniej 1/3 płyty od niej; nad drzwiami cała płyta nadproża.
6. **Cokół wszędzie**, gdzie ściana nie jest płytką do podłogi. Styki cokołu wypadają w spoinach podłogi. Cokół urywa się na ościeżnicy, nie przechodzi przez drzwi.
7. **Zmiana podłogi** tylko pod skrzydłem drzwi, z progiem albo listwą. Wzór podłogi i ściany nie musi się zgadzać, zgadzać się mają osie.
8. **Skala jest stała** (tabela niżej). Nie rozciągać tekstury, żeby „weszła”. Słoje i deski biegną wzdłuż elementu.
9. **Geometria:** dwie powierzchnie nie leżą w jednej płaszczyźnie; ściana schodzi 1,5 cm za cokół i wchodzi za gzyms, żeby nie było szczelin.
10. **Styl:** wiarygodny materiał, potem uproszczenie do wczesnego PS2 (`styl()`): 512 px, krótka paleta, miękkie filtrowanie. Bez brudu, napisów, złota i pomarańczu.

## Otwory drzwiowe

Wymiary w świetle futryny: **1,05 × 2,10 m**, wąskie co najmniej **0,95 × 2,10 m** (`DRZWI`; `drzwi()` odrzuca mniejsze). Futryna 5 cm, opaska 6–12 cm.

1. **Ściana kończy się na futrynie albo zawija w ościeże**, nigdy w połowie. Drzwi: ściana dochodzi pod opaskę. Przejście bez drzwi: ta sama płyta skręca w głąb, spoiny idą dalej na tej samej wysokości (`oscieze()`; kamień: `dalej=` jak w `hol.py`).
2. **Podziałkę ustala się od drzwi**, razem z narożnikami: każdy docinek przy opasce i w narożniku ma co najmniej 1/3 płyty, w obu rzędach mijanki (`przy_drzwiach()`). Funkcja dobiera zero, zmianę podziałki do 5% i szerokość opaski, tę samą z obu stron drzwi. Kamień: `uklad_kamieni` z `otwory`, sprawdza `sprawdz`.
3. **Próg** (`prog()`): listwa 8 cm, jej środek leży dokładnie na granicy dwóch podłóg, pod zamkniętym skrzydłem. Obie podłogi dochodzą do tej linii. Ta sama podłoga po obu stronach: bez listwy, siatka biegnie dalej.
4. **Cokół** (`cokol()`) kończy się na zewnętrznej krawędzi opaski, a w przejściu bez futryny zawija się w ościeże.
5. **Materiał:** piętra gości ciemny orzech (`drewno`), zaplecze emalia butelkowa zieleń albo kość słoniowa (gładka barwa, bez słojów, lekko matowa). Obie strony jednych drzwi mogą się różnić, granica leży w grubości skrzydła. Słoje wzdłuż elementu: stojaki i skrzydło pionowo, nadproże poziomo. Każdy element bierze inny kawałek tekstury.
6. **Światło:** ościeże ma wspólne krawędzie z licem ściany, a mur jest zamkniętą bryłą, więc światło nie przecieka w narożnikach. Między skrzydłem a futryną 3 mm, za nimi pełny mur albo drugi pokój. Ościeże i skrzydło mają zwykłą gęstość mapy światła, wtedy cień w głębi otworu wychodzi z wypieku sam; nie malować go na teksturze. Po wypieku `odszum.py` (każda wyspa osobno, brzegi bez jasnych kresek).
8. **Wygląd (uwaga autora):** w holu, pasażu i korytarzu 0,95 × 2,25 m, futryna 6,5 cm, dwie wysokie płyciny i krótsze pod nimi. Dwie ramy nigdy się nie stykają: drzwi–okienko co najmniej 50 cm ściany, do pilastra 15 cm. Podgląd obiektywem 35–40 stopni z miejsca gracza.
7. **Miejsce:** od narożnika do opaski co najmniej 10 cm (`zamek()`).

## Tekstury

| Nazwa w kodzie | Materiał | Kafel (m) | Element (m) | Układ |
|---|---|---|---|---|
| `piask` | piaskowiec, płyta po płycie | atlas | 1,20 × 0,75 | mijanka, `uklad_kamieni` |
| `posadzka` | marmur | 2,4 | 1,20 × 0,60 | mijanka |
| `listwa` | ciemny kamień: fryz, cokół | 1,2 | dł. 1,20 | styk co 1,20 |
| `lastryko-plyty` | lastryko, dwa odcienie na przemian | 1,6 | 0,40 × 0,40 | mijanka |
| `gres` | gres nieszkliwiony | 1,6 | 0,20 × 0,20 | mijanka |
| `plytki`, `plytki-zielone` | glazura kość słoniowa, zieleń | 1,2 | 0,15 × 0,15 | mijanka |
| `parkiet` | mozaika parkietowa | 1,6 | 0,20 × 0,20 | kwadraty na przemian |
| `jodelka` | klepka w jodełkę | 1,6 | słupek 0,20 | jodełka |
| `boazeria` (plik `drewno`) | orzech | 1,2 | 0,30 | pionowo |
| `deski-sosna` | sosna, świerk | 1,2 | 0,10 | pionowo |
| `deski`, `beton` | beton w szalunku z desek, gładki | 2,4 | deska 0,15 | poziomo, styki na przemian |
| `tapeta` | papierowa, raport 0,20 | 0,6 | bryt 0,60 | od osi ściany |
| `tynk` | tynk malowany | 2,4 | brak spoin | |
| `wykladzina` | bordo, wachlarze | 1,6 | 0,40 × 0,20 | rzędy na przemian |
| `wykladzina-gladka` | zieleń | 1,6 | brak spoin | |
| `kaseton` | płyty sufitowe | 1,2 | 0,60 × 0,60 | mijanka |

## Pomieszczenia

„Oś” = środek pomieszczenia w poprzek drogi wejścia. Wysokości od gotowej podłogi.

| Pomieszczenie | Podłoga | Ściana | Sufit | Cokół | Zero i uwagi |
|---|---|---|---|---|---|
| Hol, portal, pasaż, hol wind na parterze | `posadzka` + fryz `listwa` | `piask`, belki `deski` | beton, kaseton konstrukcyjny | `listwa` 12 cm | oś x = 12,5; gotowe w `hol.py` |
| Hol wind na piętrach | `lastryko-plyty`, fryz | `piask` przy windach, reszta `tynk` | `tynk` | `listwa` 10 cm | oś między windami |
| Korytarz pokoi | `wykladzina` | `boazeria` do 0,90, wyżej `tynk` | `tynk` | drewno 8 cm | oś korytarza; wachlarze ku windom; zero wspólne na całą długość |
| Pokój gościa | `wykladzina-gladka` | `tynk`; za łóżkiem `tapeta` | `tynk` | drewno 8 cm | tapeta od osi łóżka, cała ściana, styk w narożniku |
| Pokój narożny, rodzinny, z salonikiem | `parkiet` | `tynk`, jedna ściana `tapeta` | `tynk` | drewno 8 cm | oś okna |
| VIP: salon, gabinet, sypialnia | `jodelka` | `boazeria` na ścianie głównej, reszta `tynk` | `tynk` | drewno 10 cm | jodełka od osi wykusza, słupki ku oknu; łuk: tekstura się nie wygina, fryz wzdłuż łuku |
| Łazienka pokoju | `gres` | `plytki` do 2,10, wyżej `tynk` | `tynk` | z tej samej glazury | oś umywalki; pełny rząd od podłogi, 14 rzędów |
| Łazienka VIP | `gres` | `plytki-zielone` do 2,10 | `tynk` | z glazury | jak wyżej |
| Toalety, natryski, szatnie sportowe | `gres` | `plytki` do 2,10 | `tynk` | z glazury | ścianki kabin stoją na spoinach |
| Kuchnie, zmywalnia, przygotowalnia, chłodnie, cukiernia | `gres` | `plytki` do sufitu | `tynk` | z glazury | oś ciągu roboczego |
| Sala balowa, dansing | `jodelka` (parkiet), pod stolikami `wykladzina` | `boazeria` do 2,40, pilastry `piask` | kaseton konstrukcyjny z betonu | drewno 12 cm | oś estrady; pilastry pod belkami |
| Restauracja, antresola, gabinety do kolacji | `parkiet` | `boazeria` do 0,90, wyżej `tynk` | `tynk` między belkami `deski` | drewno 10 cm | oś okien; pola między belkami równe |
| Kawiarnia, bary, klub z widokiem | `lastryko-plyty`; przy stolikach `parkiet` | `boazeria`, `tynk` | `tynk` | `listwa` albo drewno | granica podłóg wzdłuż lady |
| Sala kinowa | `wykladzina-gladka` | `boazeria` do 1,20, wyżej ciemny `tynk` | `kaseton` w ciemnym odcieniu | drewno 8 cm | oś ekranu; stopnie: spoina na krawędzi |
| Kabina projekcyjna, radiowęzeł, kabiny tłumaczy | `wykladzina-gladka` | `kaseton` jako okładzina akustyczna | `kaseton` | drewno 8 cm | oś okienka |
| Flipery, kręgielnia, świetlice, kluby, tenis stołowy | `lastryko-plyty`; tory `parkiet` wzdłuż | `tynk`, `boazeria` do 0,90 | `kaseton` | `listwa` 10 cm | oś torów |
| Sala gimnastyki, siłownia | `parkiet` | `deski-sosna` do 1,80, wyżej `tynk` | belki `beton` | drewno 10 cm | oś sali |
| Sala narad, biura, lekarz, fryzjer, biblioteka, czytelnia | `parkiet` (lekarz, fryzjer: `lastryko-plyty`) | `tynk`; biblioteka i sala narad `boazeria` | `kaseton` | drewno 8 cm | oś drzwi |
| Recepcja za ladą, szatnia, kiosk, wymiana walut | jak w holu, bez fryzu w środku | `boazeria`, `tynk` | `tynk` | `listwa` | siatka z holu bez przerwy |
| Sauna | `gres`, na nim łaty `deski-sosna` | `deski-sosna` | `deski-sosna` | brak, deska 1,5 cm nad podłogą | deski pionowo od osi pieca |
| Łaźnia, ciepły basen, basen na dachu | `gres` | `plytki-zielone` | `tynk` | z glazury | oś niecki; niecka: rząd od górnej krawędzi w dół |
| Masaż, zabiegi, wypoczynek | `lastryko-plyty` | `plytki` do 1,50, wyżej `tynk` | `tynk` | z glazury | oś pokoju |
| Pokoje i stołówka personelu, szwalnia | `lastryko-plyty` | `tynk` | `tynk` | `listwa` 10 cm | oś drzwi |
| Pralnia, pokojowe, magazyn pościeli | `gres` | `plytki` do 1,50, wyżej `tynk` | `tynk` | z glazury | oś drzwi |
| Piwnica: węzeł, hydrofornia, rozdzielnia, wentylatornia, warsztat | `beton` | `beton` | `deski` | brak, wyoblenie 5 cm | dylatacje co 2,40 od osi drzwi |
| Schron, magazyny | `beton` | `deski` | `beton` | brak | wysokość desek wspólna w narożnikach |
| Piętra techniczne, filtry basenu | `beton`; mokre `gres` | `beton` | `deski` | brak | niecka jak basen |
| Klatki schodowe | spoczniki `lastryko-plyty`, stopnie z całej płyty lastryko | `deski` | `beton` | `listwa` po linii biegu | spoczniki od osi biegu; deski jednym poziomem przez całą klatkę |
| Kabina windy | `lastryko-plyty` | `boazeria` | `tynk` | stal 10 cm | oś kabiny |
| Dach, taras | `lastryko-plyty` | `beton` | brak | `listwa` | oś basenu, spadek ku rynnom w ścieżce |

## Użycie

```python
from powierzchnie import *
W = uklad_kamieni(x0, x1, YD, 1.2, otwory, zewn)      # otwory: [(x0,x1,y0,y1)], zewn: narożniki zewnętrzne
assert not sprawdz(W, 1.2, zewn, [o[:2] for o in otwory], True, otwory)
F, B = plaszczyzna(x0, x1, z0, z1, 'gres', fryz='auto')   # pola z UV i fryz
D = drzwi(srodek); o = [D['otwor']]                        # przejście bez futryny: (s0, s1, y0, y1, 'goly')
q, zero, opaski, _ = przy_drzwiach(0, a, .15, o, mij=1)    # sciana(..., otwory=o) liczy to samo
C = cokol(0, a, o, opaski); L = prog(D['swiatlo'], z_granicy)
```

`sprawdz` musi zwrócić pustą listę dla każdej ściany. Po zmianie planu uruchomić jeszcze raz. Poza holem układy z tabeli nie były jeszcze oglądane w scenie.

## Gdy zmieni się bryła budynku

Wymiary ścian brać z modelu, nie przepisywać liczb z tego pliku. Hol jest policzony dla bryły z 2026-12-23: ściany x = 7,35 i 17,65, oś 12,5, front z = 0,3, wejście 10,9–14,1 × 3,15 m. Po przesunięciu którejś z tych ścian albo poszerzeniu drzwi: poprawić wymiary w `hol.py`, uruchomić go, `sprawdz`, potem `wyp.py p80`, `odszum.py` i odświeżyć `www/hol.js`. Układ płyt przelicza się sam, mapa światła wymaga nowego wypieku (ok. 5 min).
