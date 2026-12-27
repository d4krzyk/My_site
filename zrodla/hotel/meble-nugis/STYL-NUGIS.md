# Meble świata Nugis: zasady (obowiązują każdy model)
Obejrzyj najpierw `wzor.png` i `wzor-tyl.png` (wzorce z `W.py`, to jest cel) oraz `../hol2/z/k4.png` i `../hol2/z/t0.png` (hol, w którym stoją).

**Klimat:** beztroski, zabawkowy świat dawnych gier o życiu z ok. 2000–2008 (Habbo Hotel, Club Penguin, Animal Crossing City Folk, The Sims 2, MySims, Harvest Moon). Bierzemy tylko zasady i nastrój, kształty są własne. Hotel jest jednak z PRL: **rzecz i jej konstrukcja są z PRL lat 70., a sposób pokazania jest z gierek.** Nic nie może wyglądać jak z wiejskiej chatki ani z bajki dla przedszkolaków.

1. **Grubo i kanciasto, jak bohater gry (uwaga autora 2026-12-25).** Bohater ma sylwetkę z wyraźnych, ściętych płaszczyzn i zdecydowanych kątów, a cieniowanie w środku miękkie; meble mają wyglądać, jakby zrobił je ten sam modelarz. Proporcje grube: blaty 7–9 cm, nogi 7–10 cm (kwadratowy przekrój, zwężane, rozchylone), rurki 3–4 cm, gałki 5–7 cm. Zamiast łuków **jedno duże ścięcie**, zamiast jajek **profil z kilku prostych odcinków**: podłokietnik wyższy z przodu i opadający do tyłu, oparcie szersze w środku i ścięte u góry, pochylone fronty maszyn. Do tego służą `bok` (profil boczny) i `plyta` (obrys z przodu). Boki korpusów są prawie płaskie. Okrągłe zostają rzeczy naprawdę okrągłe (kule, garnki, tarcze: 8 boków) i miękka pościel. Nie przesadzaj w drugą stronę: to nie są pudła z klocków, każda bryła ma skosy i zwężenia. Wysokość i rzut jak dawniej (`wymiary.json`; `sprawdz` dopuszcza 7 cm zapasu na boki i 10 cm w górę).
2. **Prosto.** Jeden pomysł na przedmiot i 3–6 dużych części, po których od razu poznaje się, co to jest (telewizor: ekran, dwie gałki, antena). Zamiast dziesięciu małych przycisków trzy duże. Szczegół, którego nie widać z 4 metrów, wypada. Gdy stary model miał dużo drobiazgów, zostaw 2–4 duże.
3. **Czytelna sylwetka** z kamery patrzącej z góry pod kątem 30–40°, z każdej strony. Tył i boki też są zrobione.
4. **PRL, nie chatka:** proste korpusy na skośnych nogach albo na cokole, bez gzymsów, toczonych ozdób, serduszek i kwiatków. Wolno: pionowe żłobki jak na ladzie, bordowy cokół, tapicerka, duże gałki, lastryko.
5. **Fizyczny sens:** wiadomo, na czym stoi, co niesie blat i gdzie jest uchwyt. Nic nie lewituje, nic się nie przebija na wylot, części wchodzą w siebie na 1–2 cm. Siedzisko 0,44–0,48 m, blat stołu 0,75, blat roboczy 0,88, lada 1,1.
6. **Maszyny i rury:** jedna spokojna bryła, jeden lub dwa duże zegary, jedno koło albo dźwignia. Rur najwyżej kilka, proste, równoległe, grube (8–14 cm), każda kończy się kołnierzem na maszynie, w podłodze, ścianie albo suficie. Autor odrzucił plątaninę rur.
7. **Barwy (na razie proste, tekstury dopracujemy później):** `drewno` (miodowe) i `kolory` z listy `K` w `baza2.py`. Najwięcej: biel, krem, piasek, miód; do tego ceglasty, granat, stonowany niebieski, szałwia, musztarda w małych ilościach; ciemne bordo tylko w dodatkach. Metal: `metal`. Najwyżej 4 barwy na przedmiot. **Zakazane:** fiolet i róż (należą do Nugis), złoto, turkus na dużych powierzchniach, czerwień obok zieleni i wszystko, co kojarzy się ze świętami, prawdziwe marki, napisy i litery, ludzie, stojące popielniczki (id `a_popielnica` i `b_popiel` zrób jako mały kosz).
8. **Trójkąty:** drobiazg do 700, mebel do 1600, duża maszyna do 2500. Mają iść na połączenia i rzeźbę kształtu (niżej), nie na wygładzanie łuków.
9. **Rodzina:** jeśli rzecz jest już we wzorcach, użyj `jak('a_sedes','w_wc')` albo wzorca z inną barwą. Inne wersje tej samej rzeczy (łóżko podwójne, dłuższa kanapa) mają te same proporcje i części co wzorzec.

## Ręczna robota (uwaga autora po pierwszym przebiegu, najważniejsza)
Autor: „niektóre wyglądają zbyt słabo połączone częściami i samym kształtem, który wygląda zbyt generycznie i nie odręcznie doprecyzowane”. Czyli model nie może wyglądać jak kilka gotowych klocków zsuniętych razem. Porównaj swoje rzeczy z `wzor.png`, `wzor-tyl.png` i zbliżeniami `wzor-blisko1–3.png`; przeczytaj `stolarka.py` i nowe `W.py`, bo tam widać, jak to się robi.

**A. Połączenia: każda część ma powód, żeby trzymać się sąsiedniej.**
- Noga nie jest wetknięta pod spód: wyrasta z ramy albo jest przedłużeniem słupka (`rama`, `noga2`; krzesło: tylna noga i słupek to jeden gięty kawałek).
- Szuflady i drzwiczki siedzą w otworach korpusu i mają ciemną szczelinę dookoła (`skrzynia` + `szuflada`), a nie są naklejone. Klapy, drzwi urządzeń i pokrywy mają szczelinę i zawias.
- Blat ma podcięcie od spodu i mały, celowy okap (`blat`). Płaszczyzny nie kończą się w przypadkowym miejscu: licują się albo wyraźnie wystają.
- Poduszka leży między bokami dopasowana do ich kształtu, ma ściankę, szew i wypchany środek (`siedzisko`). Tkanina opada i zawija się.
- Rura wchodzi w kołnierz, gałka stoi na podkładce, kosz wisi na uchwycie, koło siedzi w widełkach, lampa ma obręcz i oprawkę. Gdzie materiał się zmienia, jest listwa, obręcz albo szczelina.
- Obudowa i jej wnęka (ekran, panel, komora) to jedna skorupa zawinięta do środka (zobacz `w_telewizor`), a nie prostokąt położony na pudełku.

**B. Kształt: narysowany dla tej jednej rzeczy.**
- Zanim zaczniesz, nazwij jej **jedną cechę charakterystyczną** i przerysuj ją (bok fotela przechodzący jednym ruchem w skrzydło oparcia, skos telefonu z podniesionymi widełkami). Bez takiej cechy rzecz jest generyczna.
- Profile rób z 7–13 ręcznie dobranych punktów (`deska`, `loft3`, `pasek`), nierównych: szerzej u dołu, wcięcie w talii, przód inny niż tył. `bryla` to tylko dla rzeczy, które naprawdę są pudłem.
- Krawędzie są lekko wygięte (`obrys(..., luk=…)`), dolne krawędzie desek mają łuk albo wycięcie, naroża ścięcia różnej wielkości.
- Uchwyty, nogi i krawędzie powtarzają się w całej rodzinie (bordowa muszla, stopka na nodze, pióro blatu), ale bryły nie.

**Miara (autor, 2026-12-25): „nie przesadzaj, żeby nie były mocno ze szczegółami, tylko po prostu proste, ale zrobione porządnie”.** Porządnie znaczy: dobry kształt i czyste połączenie. Szczegół, którego nie widać z 4 m albo który tylko „jest, bo w prawdziwym jest” (śrubki, dodatkowe szwy, zawiasy, tabliczki, nity, etykiety, małe lampki), wypada. Typowy mebel to 5–9 widocznych części, maszyna 8–12. Lepiej jedna dobrze narysowana bryła niż pięć poprawnych. Wzorce są górną granicą szczegółowości, nie punktem wyjścia.

**C. Czego nie robić:** nie ratuj nudnego kształtu dodatkowymi drobiazgami ani ozdobami, dalej obowiązuje prostota (punkt 2), kanciastość (1) i PRL (4). Jeżeli po zmianie rzecz ma więcej elementów, ale tę samą sylwetkę, to jeszcze nie jest poprawiona.

**Sprawdzian przed odhaczeniem każdej rzeczy (w dużym zbliżeniu, 3–5 rzeczy na obraz):** 1) czy umiem pokazać, czym każda część jest przymocowana, 2) czy po samym cieniu poznaję, co to jest, 3) czy ktoś mógłby ją pomylić z klockiem z innego modelu, 4) czy nie ma dziur, czarnych plam i przebić.

## Praca
- Plik swojej części: `X.py` (np. `A2.py`) w tym katalogu: `from stolarka import *; import W` na górze (rodziny: `W.tapicerowane`, `W.komoda`, `W.lozko`, `W.abazur`), dalej `@mebel def id(): …`, na końcu `if __name__=='__main__': braki('A'); arkusz('A2')`. Nazwy bez zmian (plan hotelu ich używa). Przód zawsze w stronę −z.
- `baza2.py`, `W.py` i pliki innych osób tylko czytasz. Narzędzia opisane są w komentarzach `baza2.py`: najczęściej `bryla`, `poduszka`, `toczone`, `rurka`, `noga`, `nogi`, `front`, `galka`, `uchwyt`, `klosz`, `plyta`, `klocek`, `loft`, `wstaw`.
- Podgląd: `../bl/v/bin/python A2.py id1 id2 …` (najlepiej 6–10 rzeczy, ok. 15–25 s), `--tyl`, `--bok`, `--prosto`. Obraz w `z/`. **Pracują naraz inne osoby na 4 rdzeniach: zawsze ustaw `W1=1` i uruchamiaj jeden podgląd naraz.** Żeby obrazy się nie nadpisywały, nazwa arkusza to nazwa twojego pliku.
- Dawny model tej rzeczy (co to jest i jak stało): `../bl/meble/A.py`, `B.py`, `C.py`, `D.py`, obrazy `../bl/meble/A-1.png` itd. To tylko opis rzeczy, nie wzór wyglądu.
- **Każdą rzecz obejrzyj z przodu i z tyłu** i popraw, zanim pójdziesz dalej. Najczęstsze błędy: za cienkie, za dużo drobiazgów, dziury z tyłu, coś lewituje, przebijające się powierzchnie, rzecz trudna do rozpoznania.
- `!!!` w wyniku oznacza błąd: za duży wymiar, brak styku z podłogą, wywrócona bryła. Na końcu nie może być żadnego. Rzeczy wiszące i leżące na blacie: `@wisi` nad `@mebel`.

## Jedna bryła, bez nakładania (prośba autora 2026-12-25)

Gotowy mebel to **jedna zamknięta bryła**: `scal.py` sumuje wszystkie części, wyrzuca ściany ukryte w środku i zostawia jedną skorupę. Żeby to zadziałało:
- każda część jest szczelna (ma denka; żadnych luźnych płaszczyzn) i **wchodzi w sąsiednią na 3–10 mm**; nic nie wisi obok i nic nie styka się tylko powierzchnią,
- dwie powierzchnie patrzące w tę samą stronę nigdy nie leżą w tej samej płaszczyźnie: różnica co najmniej 3 mm albo jedna wyraźnie schowana; dotyczy też naklejek, listew, frontów, wzorów i cienkich płyt,
- krawędzie części nie przecinają się pod ostrym, przypadkowym kątem; tekstura nie urywa się w połowie ścianki,
- osobne bryły zostają tylko tam, gdzie rzecz tego wymaga: liście, wiszące ubrania, kule w stojaku, krzesła przy stole, zestaw kilku przedmiotów, rzecz zawieszona na ścianie obok drugiej.
`sprawdz` pisze o tym sam (`NAKŁADAJĄ SIĘ`, `NIESZCZELNE CZĘŚCI`, `OSOBNYCH BRYŁ`), a bez renderu: `python nakladki.py A2 [id…]`, `python scal.py A2 [id…]`.

## Komplety (2026-12-27)

Wariant mebla to rzecz z innego kompletu: własna konstrukcja, a nie to samo pudło w innym kolorze. Wymiary jak w `wymiary.json`, żeby rzuty się zgadzały. Pliki: `V2.py`, technik `tech/V2.json`.
- **Miód** (bez dopisku): miodowe drewno, skośne nogi, bordowe muszle, ceglane obicie, niebieska pościel, dywan w łuki (`n_dywan_a`).
- **Orzech** (`_o`): gruba rama zacięta na skos (`ramaO`), płozy, długie jasne listwy zamiast uchwytów, piaskowy sztruks, ceglasta pościel i koc w kratę, dywan w fale (`n_dywan_b`).
- **Lakier i rurka** (`_l`): białe skrzynki o ściętych narożach na giętej rurce, szałwiowe fronty z okrągłym otworem na palec, jasne blaty, musztardowe obicie, dywan w kamyki (`n_dywan_c`).

Duże meble w pokoju są z jednego kompletu. `n_` to rzeczy brakujące w rzutach, `g_` drobiazgi gości (każdy do kliknięcia). Termos z kubkiem i klapki to celowo dwie osobne bryły.

## Styl PRL, próbki (2026-12-27, czekają na ocenę autora)

Autor chce mebli i pokoi jak w PRL/ZSRR lat 70. i 80., ale z estetyką naszej postaci (kanciasta sylwetka, miękkie cieniowanie, malowane tekstury). Zdjęcia od autora są tylko wzorem i nie trafiają do repozytorium. Pierwsze modele: `P1.py` (przedrostek `p_`), materiały `../tekstury/mal_P.py` i `mal_P2.py`, pokoje na próbę `../pokoje/prl.py`.

- **Meblościanka:** gładkie fornirowane moduły po 0,80 m, dół głębszy (0,44 m) niż góra (0,32 m), szafa na pełną głębokość, wnęki wyłożone jasną brzozą, barek z klapą, małe szuflady, przesuwane szyby, małe mosiężne gałki, cofnięty czarny cokół. Fornir mahoń, orzech albo czeczota, na połysk.
- **Siedziska:** rama z bocznych drabinek i dwie cienkie poduchy; fotel klubowy z czarnymi nakładkami na podłokietnikach; wersalka; krzesło tapicerowane i gięte ze szczeblami.
- **Ściany (wzory autora, 2026-12-27, „bardziej drewniane”):** boazeria z pionowych desek (sosnowa w przedpokojach pokoi, ciemna w klubie) i panele z forniru w salach; najwyżej jedna lub dwie ściany w sali, reszta jasna. Odcinek ściany z własnym materiałem ma w `S` pole `w`; `pokoj3d.js` sam dodaje listwę u góry i na styku.
- **Boazeria, trzy układy (notatki autora, 2026-12-27):** lamperia do 1–1,2 m z listwą, która jest zarazem wąską półką (korytarze, za sofą, łóżkiem i biurkiem); do samego sufitu w przedpokojach i na jednej reprezentacyjnej ścianie; jodełka (`s-boazeria-skos`) najwyżej na jednej ścianie w sali. Deski sosnowe pod lakierem, który zżółkł do bursztynu, w narożnikach ćwierćwałki. W `o` pola `l`, `lh`, a dla odcinka ściany `S.l`, `S.lh`.
- **Drewno:** mahoń jest ciemny i wyraźnie czerwony, na lepszych meblach z cienką mosiężną żyłką i toczonymi nogami; czeczota ma zawijasy odbite lustrzanie na sąsiednich drzwiach; do tego orzech, tek w listwy, żółta brzoza z czarnym szkłem i jesion. Słój na frontach zawsze pionowo.
- **Tkaniny:** oprócz gładkich obić są wzorzyste: bordowy adamaszek, kwiaty, plecionka. Narzuta to jeden obraz na całą szerokość łóżka, który przechodzi na boki bez przerwy.
- **Dywany (zdjęcia autora):** „perskie” z fabryki, każdy to jeden symetryczny obraz (`Pers` w `mal_P2.py`: ćwiartka odbita w dwóch osiach): kremowy z granatem, w brązach, bordowy, wiśniowy, schodkowy; obok kilim i wzory z lat 70. Pole gęsto wypełnione drobnymi kwiatami, szlak z motywem w każdym narożniku. Najwyżej jeden taki dywan w pokoju.
- **Podłogi:** łazienka to ośmiokątne płytki z ciemnymi kwadracikami, pokój PCV w plecionkę. Drobna mozaika odrzucona. Tapety ze wstążek i gałązek, nigdy same równe paski.
- **Kontrola:** rzecz wisząca musi sięgać sufitu z dokładnością do 2 cm (`t_pokoj.py`).
- **Drzwi:** `d-skaj` pikowane, z wypukłymi rombami (wejście do pokoju, klub), `d-fornir` gładkie (sale), `d-lazienka` białe z mleczną szybką i kratką. Wybór: `o.dr`, `o.drs` (według ściany) albo siódme pole otworu. Podgląd wszystkich: `DRZWI=1 python prl.py`.
- **Klub:** bilard pusty, z prawdziwymi łuzami; bile, kije i trójkąt osobno; bar z pikowanym frontem.
- **Łazienka:** wanna w obudowie z białych płytek (bez nóżek), umywalka na ścianie z widocznym syfonem, czarny pas na płytkach, drobna mozaika.
- Mebel jest pusty. Książki, radio, zegar i naczynia to osobne modele ustawiane w pokoju; pochylona książka jest tym samym modelem, obróconym i opartym o sąsiada.
- **Komplety po zmianie:** „Orzech” ciemny na połysk, „Jesion” jasny i prosty zamiast „Miodu”, „Lakier i rurka” do barów i kawiarni. Warianty dopiero z przyjętych mebli.

## Trzecia wersja próbek PRL (2026-12-27, czeka na ocenę autora)
- **Tkanina:** wzór jest rozpisany na nitki albo węzły (`splot` w `tekstury/mal_P3.py`): piksel to jedna nitka, grubsza na dywanie, drobniejsza na obiciu. Tapety i PCV mają niską rozdzielczość, ale są wygładzone jak słaby druk.
- **Układ wzoru na meblu:** `_pas` w `P1.py` kładzie wzór pionowo i na środku każdej części, nigdy po przekątnej.
- **Połysk** daje światło sceny (`POL`, `ODB`). Na podłogach, szybach i lustrach nie maluje się odblasków.
- **Klamki, gałki i pałąki** są pękate jak buty i łapki postaci. Klamka to osobny model `p_klamka`.
- **Jedna rodzina wyposażenia:** ośmiokąt o ściętych rogach (`osm`), orzech, mosiądz i mleczne szkło: kinkiet, lampka, lampa sufitowa, zegar, wieszak. W łazience kinkiet ma białą deseczkę.
- **Zwykły pokój hotelowy:** szafa za rogiem i jeden długi mebel `p_blat_h` (telewizor, biurko, walizka) zamiast meblościanki. Telewizor stoi na blacie i ma drewno mebli z pokoju.
- **Szyby w drzwiach** są prawdziwą bryłą: listwy i cofnięte szkło (`SZ` w `pokoj3d.js`).
- **Uwagi autora do trzeciej wersji (2026-12-27):** ciemny brokat wypada. Tkaniny są matowe, bez wpisu w `POL`, a wzór adamaszku nie ma jasnych krawędzi, które udają połysk. Łóżko ma w nogach deskę, a kapa opada tylko po bokach, więc nie ma rogów do zaginania. Półka jest tylko w jednym łóżku, inne mają zagłówek ścięty, obity albo niski (`lozko(…, zag)`). Boazeria na narożniku kończy się jedną listwą, która obejmuje róg.
- **Szczegółowość ma pasować do postaci:** bez modeli, które przy niej wyglądają na z innej gry.

## Czwarta wersja próbek PRL: uproszczenie do stylu postaci (2026-12-27, czeka na ocenę autora)

**Jak zrobiona jest postać (zmierzone i obejrzane):** 4017 trójkątów, jedna tekstura 256×256, czyli ok. 1 piksel na centymetr, rozmyta filtrem. Każda część to szerokie, miękkie przejście światła i cienia, ciemniejszy dół, jedna–dwie linie szwu i mały kontrast w obrębie materiału. Sylwetka jest kanciasta, cieniowanie miękkie, a błyszczy tylko metal. Meble miały tekstury 4–13 razy gęstsze i dlatego wyglądały jak z innej gry.

- **Tekstury:** ok. 107 pikseli na metr. Domyślnie zmniejszamy istniejącą teksturę i ograniczamy paletę do 16–32 barw, jak w starych grach (prośba autora); od nowa malujemy tylko to, co po zmniejszeniu robi się plamą (mahoń, oliwkowe obicie, plecionka, płytki). Wszystko w `tekstury/mal_N.py`, z zachowanych dużych wersji.
- **Światło:** każdy materiał ma własne parametry w tablicy `SW` (`katalog/mebel3d.js`): tkaniny matowe, lakierowane drewno z szerokim, słabym połyskiem, metal jak klamra postaci, chłodny cień wszędzie. Pokoje biorą to samo światło.
- **Trójkąty:** zwykły mebel do ok. 1000, największy do ok. 2000. Płyty bez niewidocznych fazek, fazka dopiero od 5 mm. Wyjątki ogląda się pojedynczo, a decyzję podejmuje autor.
- **Nic cieńszego niż ok. 1,5–2 cm** na froncie: jedna szeroka listewka zamiast żyłki, mniej i szersze szczebelki.
- **Zasłonka nad wanną** (`p_zaslonka`, prośba autora): ceratka w koła na stalowym drążku od ściany do ściany, zsunięta na bok, dół wpuszczony do wanny. Nie może dotykać wanny; sprawdza to `testy/t_pokoj.py`, a po zmianie modelu trzeba najpierw uruchomić `t_model.py`, bo test pokoju czyta z niego bryły.

## Piąta wersja próbek PRL: decyzje autora i komplet VIP (2026-12-27)

- **Krany:** jedna rodzina w całym hotelu (`kran` w `P1.py`): gruby korpus, dwa sześciokątne kurki z bordowym i granatowym oczkiem, gruba wylewka. Przy wannie i na ścianie także słuchawka na grubym wężu, przy umywalce bez niej.
- **Ozdoby na ścianie:** relief i drobne figury są na teksturze, a bryła to gruba sylwetka albo płyta (`p-ryba`, `p-plakieta`; malowane w `mal_N.py`, brzegi plam nierówne).
- **Żyrandol:** grube ramiona, każdy klosz trochę innej wielkości i lekko przechylony. Przechył ma być mały i zamierzony; prawdziwe zniszczenia przyjdą później.
- **Krzesło do czytelni:** cztery szerokie szczebelki, grube nogi, poprzeczki w kształcie H.
- **Szkło w drzwiach:** tylko trzy rodzaje: bursztynowe w bąble (`s-szklo-luska`), żłobkowane (`s-szklo-prazki`), mleczne w grubą kratkę (`s-szklo-kratka`), każde 32 × 32 piksele. Bez ciemnych linii między bąblami, bo wtedy wygląda jak bruk. Skrzydła bez sęków i plam.
- **Komplet VIP:** `p_kredens_m`, `p_stol_m`, `p_krzeslo_m`, `p_vip_sciana`, `p_vip_lozko`, `p_vip_nocna`, `p_vip_rtv`, `p_vip_lawa`. Mahoń, toczone nogi z mosiężną stopką, szeroka mosiężna listewka tylko na frontach; ściany i kapa jasne. Stoi tylko w pięciu apartamentach.
