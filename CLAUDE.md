# KRZYK: notatki projektu

Nie nazywaj projektu „Zejście” — nigdzie (teksty, nagłówki, tytuły, komentarze).

Portfolio Daniela (d4krzyk): Next.js (eksport statyczny) na GitHub Pages. Działy: Brama (strona główna), Krzyk, Maszynologia.
Tła i grafiki działu Krzyk powstają ze skryptów generujących (kolaż, tła, tektura); w repozytorium są gotowe pliki w `public/krzyk/`.

## Persony (dział Krzyk → „persony”)

Na stronie są pokazane jako teatralne maski w stylu PS1 (nie głowy).

1. **Lękowa** (nazwa na stronie: **Anxtan**) — boi się i dużo analizuje, overthinking, często mówi szybko i dużo, wiecznie przestraszona życiem.
   Estetyka: haunted, nawiedzona.
2. **Wyluzowana** (nazwa na stronie: **Nugis**) — spokojna, nie przejmuje się życiem, cieszy się prostymi chwilami; bardzo energiczna, głośna,
   czasem zbyt impulsywna i nie przemyśla niektórych rzeczy; traci czas na głupotki, dużo goofy momentów.
   Estetyka: indie sleaze / hyperpop, chilled 2000s.
3. **Poważna** (nazwa na stronie: **Stoir**; biała maska, męski gotycki makijaż, bez aureoli; rusza się szarpnięciami jak manekin) — skupiona na rozwoju wewnętrznym, nie traci czasu na głupoty; posępna i zadziorna, patrzy z góry,
   obserwatorska; wysokie skupienie na duchowości i poczuciu połączenia ze sobą.
   Estetyka: gotycka, sakralna.

W polu wyborów są tylko trzy maski (bez ukrytej czwartej za nimi).

**Czwarta persona jest sekretem.** Ma być ukryta najgłębiej, niewidoczna przy pierwszym oglądaniu strony;
najwyżej rzadkie, ulotne skrawki (gdzie i jak — do ustalenia z autorem). Nie opisuj jej w tekstach strony, w repozytorium
ani w opisach commitów i PR-ów — szczegóły zna tylko autor.

## Kamera HC90E (przejście z kasety miniDV do sekcji Obraz)

Na ekranie LCD kamery jest na razie zastępcze zdjęcie (`public/krzyk/lcd.webp`). Gdy powstanie sekcja ze zdjęciami,
podmienić je na zdjęcie z tej sekcji. Na pionowych ekranach (telefon) animacja jest obrócona o 90°, a obraz na LCD ma format 9:16.

## Głosy person (czytanie opisu)

Gdy persona staje się aktywna, jej opis wpisuje się litera po literze (`src/engine/persvoice.js`), a każda litera gra „blip” głosu (`src/engine/voices.js`,
synteza WebAudio, bez plików dźwiękowych). Głosy: Anxtan to bardzo szybkie dukanie jak odwrócona nagrana mowa (narastanie i ucięcie, jąkanie), Nugis to wolne
blipy ślizgające się w górę jak w Undertale (koniec słowa wyżej), Stoir to niski, obrażony głos z akcentem (spadek tonu, podniesienie na końcu słowa).
Dźwięk jest domyślnie wyłączony i bez wyboru; włącza go wybór w bramie albo ikonka oscyloskopu w rogu (zob. „Persony w rogu i dźwięk”; przycisk „głosy” usunięty). Przy ponownym wejściu na personę
gra tylko jej imię. Przy ograniczeniu animacji nic z tego nie działa, a pełny tekst zostaje w DOM (ukryty span dla czytników ekranu).

## Otwieranie projektów (Maszynologia)

Kliknięcie nazwy projektu w Release info albo `open <projekt>` w terminalu odtwarza animację przejścia (`src/engine/projopen.js`), potem otwiera się
repozytorium na GitHubie (w tej samej karcie, bez przycisku; powrót przyciskiem „wstecz” usuwa nakładkę). Każdy projekt ma własną animację w swoim kolorze, w niskiej rozdzielczości 320×180 (piksel ×3, dither Bayera,
bitmapowa czcionka): Visual Echoes (sonar, echa odszyfrowują bębny), WikiRooms (pokój po pokoju, na końcu drzwi), Remuz.io (korektor LED, potem
analizator na cały ekran), MusicClubApp (winyl 3D nad szachownicą Amigi, napis wokół płyty rozświetla się jak kula disco), ShadowDetection (lampa okrąża
siatkę, cienie, na końcu rozświetla przejście), GameInJava (automat, jackpot, spadające komórki). Na pionowym ekranie (telefon) sceny mają osobny układ pionowy, nie obrót poziomego: płótno 180 px szerokości i wysokość z proporcji ekranu, większa siatka
wyśrodkowana pionowo, efekty (sonar, analizator, lampa, wiry) sięgają całej wysokości, nazwa projektu w końcowej klatce złamana na wiersze.
Przed animacją strona się zawala: od miejsca kliknięcia (albo od terminala) rozlewa się ciemność z ditherem, na jej froncie pasmo zakodowanych bloków w kolorze
projektu, ekran gaśnie, a animacja wyłania się z ciemności progiem Bayera (`collapse` w `openProject`).
Dopóki trwa animacja, kolejne kliknięcia projektów i komendy `open` są ignorowane, a nakładka przejmuje klawiaturę (Esc pomija animację i od razu przenosi na repozytorium).
Linki w Release info: przerysowanie tekstu NFO (animacja przewijania) czeka na puszczenie przycisku myszy, inaczej kliknięcie przepadało.
**W przyszłości projekty dostaną własne podstrony z prezentacją** (zob. plan niżej): animacja ma wtedy prowadzić do podstrony zamiast do GitHuba, więc
miejsce docelowe jest jedną funkcją (`finish` w `openProject`), a sama animacja zostaje bez zmian.

## Telefon → kontakt (przejście)

Klik w telefon: model wylatuje z karty, kamera najeżdża na ekran modelu, aż LCD wypełni okno (na telefonie szerokość). Na ekraniku 84×48
(Nokia 3310, `src/engine/nokia.js`): „HALO? / CZY TO...?", fala krzyku jak na oscyloskopie wycina z siebie KRZYK, potem zielony szum zalewa stronę
i odsłania sekcję kontaktu: pod koniec całość (obraz LCD, przyciemnienie i szum) rozpuszcza się stopniowo ditherem na blokach, a nie znika naraz.

## Wybór sekcji i przewijanie (Krzyk)

- **Blokada kart:** dopóki trwa animacja jednej opcji (walkman, maski, kaseta, telefon), pozostałe są nieaktywne i przygaszone (`rooms-busy` w `initRooms`, wspólna flaga dla wszystkich kart).
- **Układ wyboru (A0):** bez napisu „wybierz”; komputer: trzy płyty w rzędzie (muzyka, persony, obraz), pod nimi niski, szeroki pasek kontaktu z leżącym telefonem (płótno 210×90); całość w jednym ekranie. **Telefon (≤700 px): wszystkie cztery kafelki jednakowe, jeden pod drugim; kontakt to zwykły kwadratowy kafelek ze stojącym telefonem (nie leży)**. Dwa układy telefonu opisuje `phoneLay()` w `psx.js`; przejście kontaktu startuje z tego, co stoi w kafelku (na komputerze z leżącego telefonu, który w locie podnosi się do pionu).
- **Przewijanie sekcjami (wariant B):** komputer: `points()` w `klatki.js`, skok kółkiem i klawiszami od przystanku do przystanku. Sekcja niższa od okna (albo wyższa najwyżej o 10%) stoi pośrodku okna, w muzyce liczy się sam pokój (`.mu-host`), żeby telewizor i pilot było widać w całości; wyższa stoi górą u góry okna, a wyższa o ponad 25% dostaje jeszcze przystanek u dołu; sekcja person ma przystanek dla każdej persony (42% okna nad jej częścią); przystanki bliżej niż 1/4 okna to ten sam kadr i zostaje wcześniejszy (wcześniej początek person i pierwsza persona były dwoma prawie takimi samymi kadrami); za ostatnim przystankiem jeden skok na sam dół, potem ruch w dół nic nie robi.
  Dotyk (`pointer:coarse`): przeglądarka przyciąga do sekcji przez CSS `scroll-snap-type:y mandatory` na `html.k-snap` (klasę dokłada i zdejmuje `initKlatki`, nie przy ograniczeniu animacji); wysokie sekcje przewijają się w środku swobodnie; pole wyborów na telefonie przyciąga parami kafelków (muzyka i persony, potem obraz i kontakt: przystanek na trzecim kafelku), a pokój z muzyką staje pośrodku ekranu. Gestów palca nie przejmujemy w JS, bo psułoby to przewijanie z rozpędem. Test: `krzyk: przewijanie sekcjami` w `tests/strona.spec.mjs` (prawdziwego przeciągnięcia palcem nie da się zasymulować w przeglądarce bez okna, test przewija skryptem).

## Wydajność przewijania na telefonie

Puste bloki przy szybkim przewijaniu (rastrowanie nie nadążało) powodowały: wersy w tle Krzyka (`.k-lines`, warstwa wysokości całej strony z maską i `mix-blend-mode:screen`, setki spanów pisanych litera po literze przy każdym wjeździe w kadr), obrócone duże sekcje i podwójny cień tekstu. Na telefonie (≤700 px) wersy są od razu gotowe (bez `prep` i bez pisania), bez maski i mieszania, sekcje bez obrotu, jeden cień tekstu;
pisany tekst, który wyjechał z okna w trakcie pisania, kończy się od razu (`typeOut`); przejścia masek person są szybsze, a części person niższe. Test: przewijanie skryptem z `Emulation.setCPUThrottlingRate` 4× i pomiar czasu klatek (średnia spadła z ok. 63 do ok. 40 ms).

Maszynologia (NFO): wiersze wjeżdżające w okno rozszyfrowują się po kolei przy krawędzi, ale przy szybkim przewijaniu (prędkość > 0,4 px/ms) albo gdy w kolejce czeka więcej niż 3 wiersze, wszystkie wiersze w oknie od razu stają się czytelne (`burst` w `sStep`); wcześniej wiersze czekały w kolejce i w tekście były puste pasy (widać je było na nagraniu z telefonu). Test: skrypt przewija w kółko co klatkę o 55 px i liczy wiersze w oknie różne od tekstu docelowego (było do 3, jest 0).

## Piksele kwadratowe

Wszystkie pełnoekranowe płótna z ditherem (rozkład kart, szczelina przejścia, kurtyna sigili, klatki przewijania) mają siatkę liczoną z rozmiaru okna i rozmiar CSS równy dokładnie `płótno × piksel` (a nie `100vw × 100vh` ani stały 16:9), bo inaczej na telefonie piksele rozciągają się w prostokąty. Nowe takie płótno rób tak samo.
Cracktro w Maszynologii nie przelicza się przy zmianie samej wysokości okna (pasek adresu na telefonie), tylko przy zmianie szerokości albo wyraźnej zmianie wysokości.

## Karty: wybór drogi w bramie i nawigacja kartami

- **Wybór drogi w bramie** (`src/engine/gatecards.js`, markup w `Gate.js`): po zejściu dwie karty (awersy z `public/cards/`: II ze słońcem = Krzyk, IV z księżycem = Maszynologia), bez napisów „poziom -1/-2”.
  Wyłaniają się z cienia (dither odpływa): na komputerze od spodu, na telefonie z boków, ustawione na ukos (lewa i prawa, przechylone), a tekst (nazwa, opis) leży obok karty prosto i czytelnie.
  Po wyborze wybrana karta się spala (magiczny płomień od dołu, piksele żarzą się biało/cyjanowo/turkusowo, zwęglają się na granat i odlatują jako cyjanowy pył; z frontu unoszą się runy-zaklęcia; paleta `PAL` w `gatecards.js`), druga gaśnie w cieniu, potem kurtyna sigili (`veil.js`).
  Kliknięcia są blokowane do końca wyłaniania i po wyborze; przy ograniczeniu animacji karty są od razu i wybór przenosi bez spalania.
- **Nawigacja kartami:** napis przy bieżącej karcie to „tu jesteś” / „you are here”.
- **Spalony róg karty IV (Maszynologia):** na rewersie (`back-2`, `mini-2`) jest po prawej, na awersie (`face-maszynologia`) po lewej, bo po obróceniu karty róg ma być po drugiej stronie.
  Nad spalenie dochodzi magiczny żar (krawędź przypalenia pulsuje cyjanem i bielą, cyjanowe płomyki, iskry, a w płomieniach powoli ulatniają się runy) (`emberCorner`): w bramie i na karcie w rozkładzie nawigacji.
  Napisy przy kartach w bramie nie łamią się na kilka linii (`white-space:nowrap`; na telefonie `[ IT ]` schodzi pod nazwę).

## Brama (strona główna)

Przy ładowaniu sztandary **powstają z płomienia na krawędziach** (odwrócone spalenie w `tornTab`, `gate.js`: cyjanowy ogień rozpala się przy brzegu, jego czoło sunie w głąb pola `BV`, za nim jest materiał, przed nim jeszcze nic; lewy startuje wcześniej niż prawy; nie jest to rozjaśnienie CSS), a środkowa ramka z napisem buduje się jak ramki w Maszynologii (`gateOuter` w `gate.js`, jak `redFrame`: płyta wyłania się ditherem od góry z rozjarzonym cyjanowym brzegiem, ozdoby rosną od narożników i rombu, 18 kl./s), tekst wchodzi po niej (`frameTxt`); przy ograniczeniu animacji nic z tego nie działa. Ramka startuje dopiero po wczytaniu czcionek i ułożeniu strony (`document.fonts.ready` + 2 klatki), bo wcześniej mierzona szerokość była za mała i ramka przeskakiwała, a napis wychodził poza nią. **Zmiana języka:** ramka z przyciskiem nie przestawia się w locie; napis w niej gaśnie, obecna ramka znika tą samą animacją puszczoną wstecz (`pre._gOut`, płyta rozsypuje się ditherem od dołu, ozdoby cofają się do narożników), a potem buduje się od nowa już pod nowy napis (`frame()`); pozostałe napisy bramy zmieniają się przez `decodeSwap`. Po zejściu nagłówek wyboru drogi to pytanie „Co cię tu sprowadza?” / „What brings you here?” (bez opisu pod spodem; hasło „sztuka z chaosu” zostaje tylko w tekstach Krzyka i metadanych). Znacznik przy Krzyku to „[ Sztuka ]” po polsku i „[ Art ]” po angielsku (`#gArt`).


**Próg telefon/komputer (700 px):** układ bramy (pionowa 9:16 z pasami runów u góry i u dołu albo pozioma z pasami po bokach, `GP` w `initGate`) liczy się przy starcie, więc gdy okno przekroczy próg (zwężenie okna przeglądarki, obrót telefonu), `Gate.js` montuje bramę od nowa (`key`); jeśli gość już zszedł, nowa brama od razu pokazuje wybór drogi (`opts.skip`, klasa `skipped` ukrywa sztandary). Wcześniej runy rozciągały się w złym układzie.

Kręgi ze znaków w tle (`gate.js`, pętla 30 kl./s) obracają się bez przerwy, każdy z własną prędkością i kierunkiem (0,06–0,4 rad/s). Liczba znaków w kręgu rośnie przez podwajanie
(8, 16, 32…), a nowe znaki wyłaniają się między istniejącymi, więc przy rozszerzaniu kręgu nic nie przeskakuje; rozmiar czcionki zmienia się płynnie przez skalę. Nie wracać do
przeliczania liczby znaków co klatkę: każda jej zmiana rozstawiała cały krąg od nowa (zacięcia).

## Nazwy person (sekcja Krzyk → persony)

Nazwa aktywnej persony (tekstura 192×42, piksel wstążki ≈ 2,3 px ekranu, żeby litery były czytelne; na telefonie wstążka szeroka na ok. 2/3 ekranu) to niskorozdzielcza, miękka tekstura na wstążce z 8 wielokątów (`initPersonaTitles` w `src/engine/psx.js`): mapowanie afiniczne,
przyciąganie wierzchołków do pikseli, fala i skręt biegnące bez przerwy oraz smuga ruchu (echo), wzór z dema PS1 z Euskal 2001; **stylu wstążki nie zmieniać**. Wstążka stoi w tym samym rzędzie co maska w rogu, zawsze po jej prawej stronie (komputer i telefon; na telefonie węższa, zasłanianie przyciemnionych masek jest dopuszczalne) (zob. „Persony w rogu i dźwięk”). Przy wejściu słowo wynurza się
z ciemności jako pognieciona kreska i się prostuje, przy wyjściu zwija się i gaśnie. Zwykły `h3` zostaje w stronie (ukryty wizualnie), a przy ograniczeniu
animacji w systemie nagłówek jest zwykłym tekstem.

## Język PL/EN i animowana zmiana

**Blokada:** zmiana języka uruchamia animacje, więc `setLang` ignoruje kolejne kliknięcia do końca animacji (`LANG_MS` w `lang.js`, zdarzenie `krzyk-lang-busy`; nieaktywny klawisz jest przygaszony). Bez tego szybkie przełączanie nakładało animacje i część tekstu zostawała bez efektu. Przełącznik to jedna pikselowa płytka z suwakiem, który skokowo przesuwa się na aktywny język. Ma **identyczne, stałe położenie na każdej stronie** (prawy górny róg, `top:12px; right:12px`), a ikonka kart stoi pod nim (`top:28px; right:-19px`: płótno ma przezroczyste marginesy, więc rysunek kart (x 23–106 z 136 px) leży równo z prawą krawędzią przełącznika), tak samo na komputerze i telefonie; bez chowania przy przewijaniu. Na telefonie nic nie może wystawać poza szerokość okna (`overflow-x:clip` na bramie, html i body), bo przeglądarka poszerza wtedy układ i elementy `position:fixed` (przełącznik, ikonka dźwięku) się przesuwają.

Przełącznik języka (`LangKeys`, zdarzenie `krzyk-lang`, `src/lib/lang.js`) zmienia tylko teksty informacyjne. **Nazwy własne zostają bez zmian:** persony (Anxtan, Nugis, Stoir), KRZYK, imię i nazwisko autora,
nazwy projektów i instytucji, napisy w tle (wersy kolażu, listing cracktro, ekran Nokii w przejściu kontaktu). Nazwy działów mają wersje (Brama/Gate, Maszynologia/Machinology: też tytuł i prompt na stronie Maszynologii).
Zmiana jest animowana zgodnie z motywem miejsca, żeby nie było nagłego przeskoku:
- **Krzyk (maszyna do pisania):** nagłówki i podpisy cofają się wstecz i piszą od nowa (`retype` w `krzykfx.js`, `src/engine/krzyklang.js`), akapity tak samo bez rozbijania na litery (`typeSwap` w `xlate.js`);
  opis aktywnej persony czyta się od nowa jej głosem (`persvoice.js`). Teksty poza oknem podmieniają się od razu. Teksty dwujęzyczne w znacznikach: atrybut `data-en` (oryginał PL zostaje w `data-pl`), `data-en-aria` dla etykiet;
  start strony ustawia język w `useLayoutEffect` (bez mignięcia polskiego tekstu).
- **Maszynologia i brama (dekodowanie):** stary tekst rozsypuje się w bloki ▓▒░ i rozkodowuje w nowy (`decodeSwap`). NFO układa się od nowa z `BL_PL`/`BL_EN` w `maszyn.js` (długość wierszy jest inna, więc ryciny rosną znów pod nowy układ);
  terminal ma dwujęzyczne pomoc, `man`, komunikaty i pliki (`FILES_EN`, `lg`/`tr` w `term.js`), ścieżki i polecenia zostają polskie jak w systemie plików (`projekty`, `doswiadczenie`).
- Przy ograniczeniu animacji (`RM`) tekst podmienia się natychmiast.
- Dodając nowy tekst informacyjny, dodaj od razu wersję angielską w tym samym miejscu (`data-en`, słownik albo drugi blok).

## Muzyka (pokój z telewizorem)

Sekcja `#k-muzyka` w Krzyku (`src/engine/muzyka.js`, markup w `krzyk/page.js`, style `.mu-*` w `globals.css`): kanciasta wyrwa (zajmuje prawie całą sekcję: `tear()` od 2,5% do 97,5%, żeby ramka nie zasłaniała modeli) **wycięta wprost w tle strony** (scena ma `clip-path` wg `tear()`; sekcja nie ma tektury ani własnego tła, dookoła widać prawdziwe tło, na telefonie też), brzegi na przezroczystej warstwie `.mu-edge` (raster, suche pociągnięcia czarnego pędzla, czerwony tusz; bez taśm i bez białego brzegu). Nagłówek sekcji jest tylko dla czytników ekranu,
za nią ciemny pokój PSX: dywan okrągły, ściana w pasy, okno z podniesionymi roletami po prawej (za nim wieś, pora dnia i pogoda; plama światła z okna na podłodze), plakat, kable, telewizor po lewej z magnetowidem, jedna kaseta i pilot na dywanie.
Modele w `public/krzyk/3d/` (`old_tv`, `vhs_player`, `vhs_tape`, `remote`). Z siatki magnetowidu wycięty jest wbudowany, leżący fragment kasety (`stripFront`), bo animowana kaseta jest osobna (inaczej były dwie).
**Podświetlenie (`src/engine/muhl.js`):** kaseta na dywanie i pilot w spoczynku po najechaniu dostają biały pikselowy obrys 1–2 px z rzadką poświatą z ditherem Bayera i plamą światła na dywanie, a dopóki go nie podświetlono, nad przedmiotem podskakuje pikselowy znacznik ▼ (z wariantu D), który przy podświetleniu gaśnie skokami 10 kl./s i potem wraca (pogrubiona kopia siatki rysowana od tyłu, z przyciąganiem wierzchołków jak w `ps1()`, w tej samej scenie); na dotyku (bez najechania) rzadki puls raz na 6 s, kaseta i pilot na zmianę; przy ograniczeniu animacji na dotyku stały, słaby obrys; gaśnie, gdy przedmiot jest w ruchu albo w powiększeniu. Sterowanie tylko klikiem w obiekty (bez przycisków): kaseta → wsuwa się do magnetowidu i rusza klip, magnetowid → wysuwa kasetę, pilot → zmienia klip, telewizor → kamera najeżdża i ekran wypełnia kadr (Esc albo kolejny klik cofa).
Ekran i wyświetlacz VFD to płótna 2D przyklejone homografią do modelu. **Wyświetlacz VFD magnetowidu (2026-12-19, `vfdDraw`, `vfd`, `vfdFlush` w `muzyka.js`):** płótno 160×40 jak prawdziwy VFD: cyfry i litery z 7 segmentów (turkusowo-zielone `#5cffd8` z poświatą), pod nimi przygaszone wszystkie segmenty (duch „8”), po lewej jedno pole ikon ▶ / ❚❚ (duchy obu się nakładają). Treść: bez kasety (i po wysunięciu) godzina z zegara gościa, np. „21:47” (godzina bez zera wiodącego, dwukropek miga co sekundę, przy ograniczeniu animacji stoi); kaseta dotyka klapki i rozruch: „LOAd”; zmiana utworu: „Ch02”; film: ▶ i „ile/na ile” (np. „1:23/3:45”, zapis za długi na pole zmniejsza się w całości); pauza: ❚❚ i ten sam czas; wysuwanie: „EJEct”; błąd taśmy: „Err” (słowa jednakowe w PL i EN). Płótno przerysowuje się tylko przy zmianie treści albo gdy coś je zasłania. **Kaseta i pilot przed magnetowidem zasłaniają wyświetlacz:** nakładka DOM leży nad sceną, więc co klatkę obwiednia kasety i pilota (prostopadłościan w ich własnym układzie, przycięty płaszczyzną VFD, tylko część przed nią) jest rzutowana na ekran, przeliczona odwrotną homografią do układu płótna i wycięta z niego (`destination-out`, `vfdCuts`). Tekstura w scenie 3D odpadła, bo w scenie 512×320 wyświetlacz ma ok. 30×8 pikseli i cyfry byłyby nieczytelne. Hak testowy: `__krzykTest.vfd()` zwraca `{ text, cut }` (np. „21:47”, „▶1:23/3:45”, „II 1:23/3:45”). **Nie dodawać migających cząsteczek** (kurz, losowe kreski na ekranie): wyglądały źle i zostały usunięte; szum jest tylko na pustym ekranie.
Telefon (≤700 px): wariant „dwa piętra” — scena pionowa 288×480 (`LAYOUTS.port`): telewizor z magnetowidem u góry, dywan z kasetą i pilotem pod nim, zoom dopasowany do szerokości; układ przełącza się też przy zmianie szerokości (`applyLayout`).
**Okno: wieś, pora dnia i pogoda (2026-12-19, `src/engine/okno.js`, `src/engine/pogoda.js`):** za oknem nie ma już miasta, tylko widok z domku daleko za miastem: jedno drzewo tuż za oknem na pagórku z trawą, stary płot z żerdzi, pole w pasach, mały drewniany dom sąsiada (deski, narożne belki, cień pod okapem, dach z gontu, ceglany komin 2 px; wygląda tak samo o każdej porze roku, śnieg na dachu tylko przy śniegu; w nocy świeci okno; prowadzi do niego szeroka, udeptana ścieżka jednym łagodnym łukiem aż do drzwi, a lewy płotek kończy się kilka pikseli przed nią), dwa rzędy świerków, dwa pasma wzgórz, w nocy bardzo daleka łuna. Tekstura 96×112 (`windowView`) przerysowuje się co ok. 100 ms, płaskie pasy nieba bez ditheru, wszystko z ziarna (bez migotania). Górną część tekstury zasłaniają zwinięte rolety, więc pasy nieba, słońce, gwiazdy i chmury są niżej (od wiersza ok. 30). Księżyca nie ma (usunięty na prośbę autora, wyglądał słabo); w nocy zostają gwiazdy. **Chmury** (`CLOUDS`, `drawCloud`): kłęby z kół (największe pośrodku) na płaskim spodzie, jasny brzeg na wierzchu, baza, cień od spodu i po stronie odwrotnej do słońca; dwie warstwy (dalsza mniejsza, niżej, bliżej barwy nieba, wolniejsza); liczba i wielkość zależą od pogody (deszcz i burza: ciemne, duże, gęste), o zachodzie i świcie spód podświetlony ciepło, w nocy ledwo jaśniejsze od nieba; płyną o całe piksele (kształt stały), przy ograniczeniu animacji stoją.
**Drzewo (`src/engine/drzewo.js`, zasady z referencji pixel artu od autora):** całe drzewo jest lekko pochylone w lewo (ścinanie zależne od wysokości w `buildTree`: pień mocniej, korona i gałęzie mniej). Ugięty pień zwężający się ku górze, z korzeniami i skośnymi bruzdami kory (ciemny bok, środek, jasny brzeg od słońca). **Korona** (`CROWN`): pełna, spłaszczona elipsa (szersza niż wyższa, płaski spód nad pniem) z dodatkowym płatem liści wysuniętym w lewo (`CROWN.lobe`), na prośbę autora (wcześniej wychodziła „choinkowa”, potem jak kula); z wypełnienia bryły i kęp: pierścień kęp na obrysie (zewnętrzny brzeg kęp dotyka obrysu, więc sylwetka jest zaokrąglona i falista), rząd kęp na spodzie, kępy w środku; cztery grupy do kołysania. **Cieniowanie liści** (`leafShade`, `leafTex`, `gloF`, `crownUV`): jedna gładka bryła dla całej korony (płat po lewej ma własny pion światła, więc nie odstaje ciemną plamą), jasny wierzch i ciemniejszy dół (najciemniej płynnie w głębi nad pniem), strona od słońca tylko trochę jaśniejsza; fakturę robią drobne kiście liści (komórki Voronoi ok. 3,4 px, każda jak mała kulka z jaśniejszą stroną od słońca i ciemniejszą szczeliną po stronie cienia; jak etap III/IV w referencji); bez ciemnych łuków i pasów na spodach kęp (wyglądały sztucznie). Gałęzie to drzewo binarne z osobnego ziarna: każda dzieli się na 2 (czasem 3) pod kątem 25–45°, grubość maleje (konary 3–4 px, dalej 1 px rysowane pixel-perfect, bez schodków w kształcie L), końce (widełki Y) tworzą zaokrągloną sylwetkę, końcówki lądujące przy innych są pomijane. Pory roku: wiosna kwitnie, lato zielone, jesień pomarańczowa z pojedynczymi kępami złotszymi i kilkoma spadającymi liśćmi (po 2 px), listopad (`listopad`, też w haku testowym) to gołe gałęzie z płatami liści tylko przy gałęziach i w obrysie korony, zima gołe gałęzie, przy śniegu biel na wierzchu łagodnych gałęzi. Z liśćmi cieńsze gałęzie widać tylko w prześwitach korony. Kołysanie przesuwa całe grupy kęp o pełne piksele (faktura jedzie z nimi), mocniej przy deszczu i burzy, przy ograniczeniu animacji stoi. Arkusze w powiększeniu najlepiej robić skryptem poza repozytorium (`renderTree` rysuje do bufora kodów; całe okno da się renderować w Node na atrapie płótna 2D z `fillRect`).
**Reszta krajobrazu:** **perspektywa jak z pokoju** (`HOR`, `FH`, `VPX`): kamera stoi nisko, poniżej parapetu, i na lewo od okna, więc horyzont leży nisko w oknie (dużo nieba, drzewo widziane od dołu, ziemia mocno skrócona: niska wysokość oka `FH`), a linie biegnące w głąb (płot, ścieżka) zbiegają się w punkcie zbiegu na lewo od okna (`VPX`); wcześniej krajobraz był rysowany jak z góry, co nie pasowało do kadru. Płot z żerdzi to jeden ciągły rząd słupków w rzucie perspektywicznym prostej na ziemi (`FENCES`: prawy płotek od prawego dolnego rogu w głąb w lewo, a osobny lewy płotek stoi w poprzek od lewej krawędzi okna aż do ścieżki, która przechodzi między nimi; płot nie ciągnie się do domu (autor tak chciał); słupki rozstawione w świecie, wysokość z odległości; rysowany po drzewie, bo stoi bliżej niż pień, a kępki trawy przy słupkach i pniu nigdy nie wchodzą na korę; dawniej krótkie odcinki z odpadłą żerdzią wyglądały jak ławki), dwie żerdzie rysowane kolumna po kolumnie jak czworokąt (górna krawędź i grubość liczone liniowo między słupkami z ich wysokości, więc grubość maleje w głąb płynnie i monotonicznie, bez skoków 1↔2 px), z jasnym wierzchem, drewnem i ciemnym spodem, słupki z jasnym bokiem od słońca, kępki trawy u nasady, zimą śnieg na wierzchu. Łąka: grzbiet pagórka i kilka wierszy pod nim płynnie przechodzą w barwę pola i horyzontu (bez jasnej kreski na grzbiecie, pierwszy plan nie odcina się od dalszego); płaty jaśniejszej i ciemniejszej trawy z gładkiego szumu i kępki w kształcie V, większe i rzadsze ku dołowi (bez pojedynczych pikseli), cień drzewa po stronie przeciwnej słońcu. Pole: pasy, które bliżej są szersze i wyraźniejsze, a daleko zlewają się z horyzontem. Świerki: piętra gałęzi z ciemnym spodem, jasny bok od słońca, pod rzędem pas lasu bez prześwitów; dalszy rząd mniejszy, jaśniejszy i bardziej niebieski, śnieg na piętrach tylko przy padającym śniegu (zima bez śniegu: ciemnozielone świerki, szarobrązowa łąka i pole, gołe drzewo, bez bieli). Dom sąsiada stoi na polu przed lasem, z pasem cienia pod ścianą (bez prześwitu i bez pikseli lasu pod spodem) i drzwiami szerokimi na 2 px (1 px z daleka ginął), do których prowadzi **udeptana ścieżka** (`pathXw`, `PATHX`, `PATHW`, `ROAD`): od dołu kadru (od naszego domu) do drzwi, przez przerwę między płotkami (nie przecina żerdzi); w świecie to jeden łagodny łuk o stałej szerokości rzutowany perspektywicznie (Z = `FH` / (y − `HOR`)), więc na ekranie sama zwęża się w głąb bez gwałtownych skrętów; wiersze łączą się bez przerw, środek jaśniejszy, brzegi ciemniejsze z trawą, kępki trawy jej nie zasłaniają; zimą przysypana z ciemniejszymi śladami stóp, w deszczu ciemniejsza z kałużami. (Pozioma droga gruntowa przez pole była próbowana i odrzucona przez autora: wyglądała brzydko.) Pora dnia z zegara gościa (świt, dzień, zachód, noc; barwy przechodzą płynnie między klatkami kluczowymi wokół wschodu i zachodu słońca), pogoda: czysto, chmury, deszcz (ukośne smugi, krople na szybie), śnieg, mgła, burza (rzadki błysk co 20–40 s, wyłączony przy ograniczeniu animacji). Wszystko za oknem, też śnieg na płotkach i świerkach, opady, kałuże i ścieżka, ma barwę pory dnia (`gv`), bez stałej bieli, która w nocy świeciła. Pole w tle ma słabe pasy z miękką fakturą, a grzbiet łąki przechodzi w pole na 8 wierszach ditherem Bayera (bez schodków przezroczystości); kępki trawy mają jedną rodzinę barw blisko i daleko. Za ścieżką po lewej jest pastwisko, a po prawej, na kawałku łąki od ścieżki do miedzy (z przerwą od domu, nie sięga za niego; grzbiet łąki jest tam obniżony), duży pikselartowy łan pszenicy ozimej aż do prawej krawędzi okna, wzorowany na referencjach autora, zawsze za prawym płotkiem i kończący się 3 wiersze przed nim (pas trawy wzdłuż płotka; lewy brzeg przy pierwszym słupku, `CROP`, `FX0`, `FY0`, `FENCEY`, `WFRONT`), z czystym brzegiem bez zielonych pikseli (kępki u nasady słupka tylko tam, gdzie pod słupkiem jest trawa), z kłosami wystającymi na dalekim skraju i lekko zasłaniającymi podstawę lasu; latem i wiosną kłosy kołyszą się na wietrze (przy ograniczeniu animacji stoją): wierzch z krótkich poziomych kresek w trzech tonach, z przodu ściana łanu z pionowych źdźbeł i kłosów, latem i wiosną fala wiatru; wiosną zielony łan, latem złote kłosy, jesienią ściernisko, w listopadzie wschody nowego zasiewu, zimą przygaszone rzędy albo śnieg. Gwiazdy jak na prawdziwym niebie: nieliczne (38), losowo, większość słabych, lekka smuga drogi mlecznej, pod chmurami i drzewem. Światło w pokoju (otoczenie, światło z okna, plama światła na podłodze) ma barwę pory i pogody; **plama światła** (`beamTex`, `fS`, kierunek `LD` w `muzyka.js`) to rzut równoległy odsłoniętej szyby (pod pakietem rolet) na podłogę: dwie szyby przedzielone szprosem, miękki brzeg, u góry wąski cień pakietu rolet, pada w głąb pokoju i trochę w lewo (nie wchodzi na łóżko), stała (bez pulsowania); w nocy słaba i chłodna (dawne paski jak od opuszczonych żaluzji na podłodze i ścianie usunięte, bo rolety są podniesione); noc wygląda jak dawny pokój; na telefonie okna nie widać, zostaje barwa światła. Rolety są podniesione (pakiet listew u góry), okno obniżone (`WY` 1,2).
**Kable i łóżko (2026-12-19, `src/engine/meble.js`, statyczne, materiały z `ps1()`):** kable w wariancie B od autora. Każdy kabel wychodzi z małej kostki gniazda na tyle obudowy (punkty zmierzone na modelach: tył kineskopu płaski w z = -0,39, tył magnetowidu w z = -0,231), opada krzywą Béziera prostopadle od obudowy i kładzie się stycznie na podłodze (środek rurki na wysokości promienia, bez szczeliny i bez wchodzenia pod podłogę), dalej leży po podłodze (`cablePts`): zasilanie telewizora i magnetowidu biegną obok siebie bez krzyżowania do **czarnej** listwy przy ścianie (mała czerwona dioda, dwie wtyczki, trzecie gniazdo wolne), z boku listwy kabel po podłodze i w górę do wtyczki w białym gniazdku w ścianie; gruby SCART robi za urządzeniami łuk po podłodze z magnetowidu do telewizora. Stare kable i gniazdko schowane za telewizorem usunięte. Łóżko pod oknem po prawej: drewniana rama (wezgłowie niższe niż parapet), biały materac i poszewka, kołdra w ciemnym, stonowanym granacie (siatka z fałdami, zwisa z lewego boku i w nogach), poduszka zaokrąglona low poly (sfera 10×6 przerobiona na zaokrąglony prostokąt z pękatym środkiem, cieńszymi brzegami i lekkim zapadnięciem, oparta o wezgłowie). Na kołdrze są żółte gwiazdki (tekstura 160×80 w `bed()`: przygaszone złoto z jaśniejszym środkiem, pięcioramienne, czteroramienne błyski i kropki, lekka poświata przez `emissiveMap`, bez migania; na zwisie z lewego boku, który w kadrze pokoju widać najlepiej, i rzadziej na wierzchu, gdzie piksel wzoru ma 2 teksele w poprzek, żeby nie był rozciągnięty). Na telefonie (`LAYOUTS.port`) łóżka nie ma (`bedG.visible` w `applyLayout`).
Źródło pogody (`pogoda.js`): Open-Meteo bez klucza (`weather_code`, wschód i zachód słońca), współrzędne to stolica strefy czasowej gościa z małej tabeli (nieznana strefa: Warszawa), bez geolokalizacji, pamięć w `sessionStorage` 30 min, limit 4 s. Bez sieci: pogoda losowana z ziarnem daty według miesiąca (ta sama przez cały dzień), wschód i zachód ze wzoru NOAA. Hak testowy (tylko gdy test ustawi `window.__krzykTest`): `__krzykTest.pogoda({ tod, wx, season, t, flash })` wymusza porę, pogodę, porę roku, czas animacji i błysk, `__krzykTest.pogodaStan()` zwraca źródło (`api`/`los`), pogodę i godziny słońca. Test: `muzyka: bez sieci okno bierze pogodę zapasową`.
Sekcje w Krzyku nie mają widocznych podpisów (tabliczki „muzyka” i „persony” oraz nagłówki obrazu i kontaktu ze znacznikami A3, A4 usunięte na prośbę autora 2026-12-18, bo zabierały miejsce i psuły kadr): nagłówki `h2` zostają tylko dla czytników ekranu. Później: plakietki z tytułami utworów, z których wysuwa się kaseta i rusza klip z YouTube.

## Telewizor odtwarza utwory (filmy z kanału @zchaosu)

Lista filmów kanału „CHAOTYCZNE WYRAZY EKSPRESJI” (`public/krzyk/clips.json`, id kanału `UCgylhn-JysNUsZeHJWQdb2g`, od najnowszych) powstaje w `scripts/clips.mjs`, uruchamianym przed budową (`prebuild` w `package.json`): pobiera kanał RSS bez klucza API i łączy go z zapisaną listą (RSS daje tylko 15 najnowszych, starsze zostają z pliku); brak sieci nie psuje budowy. Workflow Pages buduje stronę też codziennie (cron), więc nowe filmy trafiają do telewizora same; plik `clips.json` warto co jakiś czas zatwierdzić w repozytorium.
Odtwarzanie (`muzyka.js`): kliknięcie kasety wsuwa ją, film się wczytuje, a rusza (`startClip`) dopiero po wsunięciu kasety i rozruchu, przy przejściu w stan `play`; tak samo przy zmianie utworu (test telewizora sprawdza, że w trakcie wsuwania film stoi). Film leży pod płótnem ekranu w tej samej nakładce, przyklejonej do modelu; płótno rysuje na nim prążki, ciemniejsze rogi i napisy OSD (PLAY, tytuł, `KLIP nn`), a wyświetlacz VFD pokazuje czas. Klik w pilot odsyła go lotem łukiem z dywanu przed telewizor: lewituje czubkiem do góry, odchylony do tyłu o 45° tak, że przyciski patrzą na widza (ekran ku kamerze i w górę), lekko obrócony i delikatnie się unosi i kołysze, powiększony (`remHold`, `remS`, `qHold` w `muzyka.js`; na telefonie niżej i większy, żeby nie wchodził pod ekran telewizora, bo ekran to nakładka DOM nad płótnem WebGL i zasłania wszystko, co leży za nim). Kamera się nie rusza. Na pilocie jest sześć klikanych przycisków (bryły z ikonami, wciskają się; każdy ma niewidoczną, większą strefę trafienia dla palca, bez zachodzenia stref na siebie): górny rząd poprzedni (|◀) i następny (▶|), dolny pauza/wznów (▶❚❚, w całości zielony, trójkąt nie dotyka kresek) i od początku (■, czerwony kwadrat jak „reset”). Ikony świecą własnym kolorem (materiał z czarną bazą i `emissiveMap`), bo przy ciemnym oświetleniu pokoju kolory się brudziły i wyglądały na białe. Ikony rysowane są w układzie ekranu i obracane o 90°, bo UV denka walca idą wzdłuż osi pilota. **Pod nimi, z odstępem, ciszej i głośniej** (fioletowe przyciski z głośnikiem: jedna fala i trzy fale; wariant C wybrany przez autora 2026-12-19): głośność filmu 0–10 kresek (`vol`, `setVol` w `muzyka.js`, pamiętana w `localStorage` `krzyk-tv-vol`), pasek jak w starych telewizorach (napis „GŁOŚNOŚĆ”/„VOLUME” i rząd kresek pośrodku dołu ekranu, gaśnie po ok. 2 s, `volBar`; przy filmie rysowany na OSD, więc przechodzi przez filtr); „głośniej” przy wyłączonym dźwięku strony najpierw go włącza (`setSound`), „ciszej” wtedy tylko pokazuje „DŹWIĘK WYŁ.”. iOS Safari ignoruje `volume` elementu wideo (tam działa tylko włączanie dźwięku). Wszystkie przyciski pilota wyglądają jak gumowe nasadki z jego tekstury (szaroniebieska guma oświetlona jak model, nasadka lekko zwężona ku górze); świeci tylko ikona i cienki, przygaszony rant. Klik poza przyciskami albo Esc odsyła pilota na dywan; „pauza” przy pustym magnetowidzie wsuwa kasetę, a pozostałe działają, gdy kaseta jest w środku.
Zmiana utworu (`jump`) jest równa: poprzedni film milknie od razu (pauza), ekran wraca do niebieskiego z napisem „▶▶ NEXT” / „◀◀ PREV”, nowy utwór ma pełny rozruch (silnik, klaps, szum śledzenia do startu, potem OSD z tytułem); zerowany jest stan „film widoczny” (`shown`), inaczej szum śledzenia zostawał włączony, a OSD się nie pokazywało. Podczas pauzy ekran pokazuje „PAUSE ❚❚”, a wyświetlacz VFD „II” z czasem. Koniec filmu sam włącza następny utwór (wysunięcie kasety pauzuje). Podczas pauzy ekran pokazuje „PAUSE ❚❚”, a wyświetlacz VFD „II” z czasem.
Ekran w trakcie ładowania naśladuje magnetowid VHS: gdy kaseta się wciąga, szum przechodzi w klasyczny niebieski ekran z wolno wędrującym pasmem śledzenia (jedyne losowe pasmo, tylko w tym stanie), z napisem „PLAY ▶” (OSD miga), a gdy film ruszy, ekran od razu pokazuje sam film. **Na filmie nie ma szumu; film idzie przez lekki filtr kineskopu (`src/engine/crt.js`, zob. niżej)**; szum jest tylko, gdy wideo nie jest załadowane (niebieski ekran, szum bez kasety, błąd taśmy); dźwięk zatrzaśnięcia ścieżki to sam pisk, bez szumu. **Napisy OSD (PLAY, tytuł) widać tylko ok. 4 s po starcie i płynnie gasną; potem zostają same prążki i ciemniejsze rogi**, bo w prawdziwej telewizji napisy nie wiszą cały czas (czas na wyświetlaczu VFD magnetowidu zostaje).
**Dźwięk filmu podlega ikonce oscyloskopu:** przy wyłączonym dźwięku film startuje wyciszony (bez podpowiedzi na ekranie, napis o dźwięku usunięty na prośbę autora). Gdy film się nie ładuje (brak sieci, wyłączone osadzanie), ekran zostaje z korektorem i napisem „BŁĄD TAŚMY” albo „ŁADOWANIE…”.
Efekty dźwiękowe magnetowidu (`src/engine/vhssound.js`; grają tylko przy włączonym dźwięku) to **próbki z plików** w `public/krzyk/snd/` (mp3 mono 22 kHz, razem ok. 72 KB), przycięte z nagrań od autora (Pixabay / freesound: `59_vhs_casette_in`, `60_vhs_casette_out`, `vhs-startup`, `vhs-caset`, `real-vhs`, `creepy-distortion`; dokładne fragmenty w sekundach oryginału są w komentarzu `SND` w `vhssound.js`), z krótkim wejściem i wyjściem bez trzasków i wyrównaną głośnością (głośność każdej próbki w `SND`). Wczytują się leniwie (`fetch` + `decodeAudioData` do wspólnego `AudioContext`) dopiero przy włączonym dźwięku; adres katalogu liczy `muzyka.js` względem `clips.json` (`V.setBase`), bo strona żyje pod `/My_site`. Dopóki plik się nie wczytał albo się nie wczyta, gra stara synteza WebAudio (stuk, silnik, bęben, klaps, syk). Co gra i kiedy:
- `in.mp3` (`tapeIn`): gdy kaseta dotyka klapki (1,4 s z 2 s ruchu); zatrzask w próbce wypada tuż przed końcem ruchu, potem ładowanie taśmy. Rozruch po wsunięciu trwa 1,4 s (`bootMs`; wcześniej przez nieaktualne `e` stan `boot` po wsunięciu kończył się w tej samej klatce), po zmianie utworu 0,7 s.
- `play.mp3` (`playStart`): koniec rozruchu, start taśmy; `pause.mp3` (`pauseClick`): pauza, wznów, od początku.
- `hiss.mp3` (`trackingHiss`, pętla 4 s szumu taśmy): niebieski ekran od startu do chwili, gdy film ruszy; potem syntezowany pisk zatrzaśnięcia ścieżki (`trackLock`).
- `switch.mp3` (`switchNoise`): zmiana utworu (pilot, koniec filmu): przekaźnik i krótki szum telewizora z brzęczeniem; klik pilota (`remoteClick`) zostaje syntezowany.
- `eject.mp3` (`ejectSeq`): silnik, a po `EJ` = 850 ms wyskok kasety; tyle kaseta czeka w magnetowidzie, zanim zacznie wyjeżdżać (stan `out`).
- `static.mp3` (`noSignal`, pętla 1,15 s szumu telewizora, cicho): pusty ekran „BRAK SYGNAŁU” i „BŁĄD TAŚMY”; `error.mp3` (`tapeError`, brzęczące zakłócenie): raz, gdy film się nie wczyta.
Pętle mają 0,1 s zapasu z obu stron (opóźnienie dekodera mp3 nie rozrywa szwu) i są pilnowane co klatkę przez pętlę animacji pokoju (`keep`): gdy pokój wyjedzie z okna albo karta jest w tle, po 0,45 s cichną i wracają po powrocie. Wyłączenie dźwięku ucisza pętle. Strona do odsłuchu (porównanie z syntezą) powstaje ze skryptu poza repozytorium; pliki przycinał skrypt ffmpeg + numpy (nie ma go w repozytorium, bo oryginały nie są w nim).
Napisy na ekranie nigdy nie są ucięte: gdy tekst (tytuł, podpowiedzi) jest szerszy niż ekran, przesuwa się bokiem w całości (`ticker`, po krótkim postoju na początku), a czas widoczności OSD wydłuża się tak, by dało się go przeczytać.
**Tylko pliki lokalne (2026-12-18, decyzja autora):** telewizor gra wyłącznie klipy, które mają w `clips.json` pole `f` (`klipy/<id>.mp4`; dopisuje je `clips.mjs`, jeśli plik leży w `public/krzyk/klipy/`), zwykłym `<video>` (`mkLocal` w `muzyka.js`); filmów bez pliku (też nowych z RSS) nie pokazuje wcale, a odtwarzacz YouTube został usunięty. Lista w `clips.json` zostaje pełna, żeby `klipy.mjs` mógł dopasować nowe pliki po tytule. Pliki robi `node scripts/klipy.mjs <folder z oryginałami>`: dopasowanie po id YouTube w nazwie albo po tytule, ffmpeg do 480 px szerokości, H.264 (CRF 28, do 600 kb/s) i AAC 128 kb/s z `faststart`, potem przelicza `clips.json`. Gdy przeglądarka nie pozwoli grać z dźwiękiem, film gra wyciszony.
**Filtr kineskopu (`crtScreen` w `crt.js`, wzór od autora: zrzut z emulatora z shaderem CRT):** jeden przebieg przez `sharedRenderer`: wypukłe szkło (w pokoju słabsza, rośnie płynnie przy najeździe), lekki rozjazd kolorów, linie obrazu (ok. 240, wiązka gaussowska grubsza w jasnych miejscach), kratka luminoforów R, G, B (128 triad na szerokość, paski w skali telewizora; każdy świeci tym szerzej, im jaśniejsza jego barwa, więc biel zostaje bielą, a nasycony kolor naświetla swój pasek), poświata i naświetlenie, ciemne rogi, ziarno, migotanie; siła w `CRT`. **Liczone w świetle liniowym z krzywą odpowiedzi luminoforu** (pobudzenie `gain`, miękkie nasycenie 1 − e^(−x), nadmiar rozlewa się na sąsiednie paski: `halo`), na końcu powrót do gammy: jasne miejsca są pełnym światłem, a paski widać głównie w średnich tonach i cieniach (wcześniej kratka na wartościach z gammą miała wszędzie ten sam kontrast i była zbyt widoczna). Linie i kratka gasną, gdy są na ekranie za małe (w pokoju). **W trakcie najazdu kamery kratki i linii nie ma** (płótno leży wtedy jeszcze w nakładce 3D na wygiętym szkle i przeglądarka je przeskalowuje: paski 2–3 px dudniły z pikselami ekranu, wyginały się i przebarwiały, a na końcu przeskakiwały na płaskie); wyłaniają się płynnie w ok. 0,4 s dopiero po położeniu płótna płasko (`fx`, `rf` w `crt.js`). **Po pełnym przybliżeniu płótno filtra leży płasko nad ekranem** (wyjęte z nakładki 3D do `.mu-view`, klasa `mu-crt-flat`, rozmiar i położenie piksel w piksel z ekranem urządzenia), a gęstości kratki i linii są dociągnięte do całych pikseli (luminofor co najmniej `devicePixelRatio` px): w nakładce 3D przeglądarka przeskalowywała płótno i kratka przebarwiała obraz (fioletowe, czerwone i zielone plamy). Wcześniejsza wersja z sygnałem NTSC, wiązką i pełną maską szczelinową zasłaniała film gęstymi kropkami i była ciemna; **nie wracać do niej**. Film 16:9 wypełnia ekran 4:3 z przyciętymi bokami. **Napisy OSD w trakcie filmu (PLAY, PAUSE, tytuł) przechodzą przez ten sam filtr:** `muzyka.js` rysuje je na osobnym przezroczystym płótnie 192×144 (`osdC`), a `crtScreen.draw(..., osd)` nakłada je na film w `src()` w układzie całego ekranu 4:3 (bez przycięcia), więc dostają wypukłość, poświatę, rozjazd kolorów i kratkę jak obraz, a nie leżą nad nim jak wklejone; płótno ekranu `ovTv.c` jest wtedy puste. **Przez filtr idzie też wszystko poza filmem** (szum z „BRAK SYGNAŁU”, niebieski ekran z pasmem śledzenia, BŁĄD TAŚMY, gaśnięcie przy wysuwaniu): rysują się na płótnie 2D `ovTv.c` (192×144, nie leży już na stronie, jest tylko źródłem obrazu), a `crtScreen.draw` przyjmuje je zamiast `<video>` (4:3, bez przycinania, własna tekstura dla każdego źródła). Płótno filtra (`crtCv`) istnieje od startu pokoju, a nie dopiero z filmem, i po przybliżeniu też leży płasko (`mu-crt-flat`); niebieski ekran nie ma już własnych linii obrazu (dudniły z liniami filtra).
Nie sprawdzone na prawdziwym urządzeniu: realne odtwarzanie (w środowisku testowym strumienie wideo są zablokowane, test używał atrapy API) i czy iOS Safari pokazuje film w elemencie z transformacją 3D (gdy nie, zostaje wariant: w pokoju miniatura z korektorem, a film dopiero po powiększeniu telewizora).

## Persony w rogu i dźwięk

- **Maski (`initPersonaStage` w `psx.js`):** trzy maski stoją u góry w rzędzie. Aktywna persona wyjeżdża łukiem w lewy górny róg sceny (sticky), maska patrzy w środek strony, obok niej stoi nazwa jako falująca wstążka PS1 (`initPersonaTitles` dokłada jej płótno do kontenera `.kp-cn`, pojawia się po wylądowaniu maski; tag persony zostaje tylko w opisie), a pozostałe maski są przyciemnione: na komputerze stają małe po prawej stronie tego samego rzędu (nie nachodzą na nazwę), na telefonie zostają pośrodku.
  Płótno z maskami (`.kp-stage-in`) ma szerokość okna, kamera stoi daleko z wąskim kątem (`CAMD`, `FOV`), żeby maski przy krawędziach się nie wyginały, i leży na pierwszym planie, więc maski mogą wychodzić poza brązową planszę (jej tło `.kp-stage::before` zostaje szerokości planszy; plansza ma być jeszcze przerobiona).
  Przejście jest po kolei: najpierw poprzednia maska wraca do rzędu (cień), dopiero potem następna wychodzi do rogu. Opis zaczyna się pisać po wylądowaniu maski (`personaSeated` zamiast `personaActive` w `persvoice`).
  Dukanie: `persvoice` zgłasza każdą wpisaną literę (`setPersonaTalk`), maska w rogu rusza się w jej rytmie, każda inaczej (Anxtan drży i strzela na boki, Nugis podskakuje i kiwa głową, Stoir szarpie się jak manekin); działa też bez dźwięku.
- **Dźwięk (`src/lib/sound.js`):** stan w `localStorage` (`krzyk-sound`: `on`/`off`, domyślnie brak wyboru = wyłączony), zdarzenie `krzyk-sound`, wspólny `AudioContext` (`audio()`); po odświeżeniu strony wznawiany pierwszym gestem.
  Brama nie ma ostrzeżenia ani wyboru dźwięku (usunięte na prośbę autora); dźwięk włącza się tylko ikonką oscyloskopu w lewym dolnym rogu każdej strony (`components/SoundIcon.js`, w `layout.js`): wykończenie A (srebrny monitor ze śrubkami i cieniem), płaska linia = wył, fala krzyku z poświatą = wł,
  pod spodem „dźwięk” i „wł/wył” (EN: „sound”, „on/off”). Gdy nie ma jeszcze wyboru, ikonka kilka razy pulsuje. Głosy person (`persvoice`) grają tylko przy włączonym dźwięku.

## Konteksty WebGL (limit przeglądarki)

Przeglądarki (zwłaszcza Android) dają ok. 8 aktywnych kontekstów WebGL, a strona Krzyk miała ich 9 (cztery płyty wyboru, scena person, trzy napisy person, pokój w muzyce); po przekroczeniu limitu przeglądarka po cichu zabija najstarsze
i takiego kontekstu nie da się odzyskać: na telefonie znikał telewizor (zostawał sam ekranik 2D na białej/pustej scenie), a persony się psuły. Zwalnianie kontekstów poza ekranem nie wystarczało.
Dlatego **cała strona ma jeden kontekst WebGL**: `src/engine/glbudget.js` (`sharedRenderer`) daje każdemu płótnu lekkiego „przedstawiciela” renderera (ten sam interfejs: `setSize`, `setClearColor`, `autoClear`, `clear`, `render`, `dispose`),
a scenę rysuje wspólny renderer na ukrytym płótnie i od razu kopiuje obraz na płótno 2D elementu (`autoClear = false` = kopiowanie addytywne, jak w napisach person z echem). `ps1()` i napisy person już z tego korzystają.
Nowe płótno WebGL zawsze twórz przez `ps1()` albo `sharedRenderer(canvas)`, nigdy `new THREE.WebGLRenderer` (w teście liczy się liczba utworzonych kontekstów, powinna być 1).

## Plan na przyszłość: kolejność prac (ustalone z autorem 2026-11-02)

Robić po kolei, od góry. Po skończeniu punktu oznaczyć go „(zrobione)” i dopisać szczegóły do właściwej sekcji wyżej.

### Etap 1. Domknąć to, co już jest

1. **(zrobione 2026-12-17)** **Fonty lokalnie.** Martian Mono i VT323 leżą w `public/fonts/` (woff2, podzbiór łaciński z rozszerzeniem i ramkami/blokami; Martian Mono zmienny 300–600, szerokość 112,5 jak w Google Fonts) i są podpięte w `layout.js` przez `@font-face` pod stałymi nazwami, jak pozostałe kroje, z `preload`. Nie przez `next/font/local`, bo ono zmienia nazwę kroju, a płótna (ekran i wyświetlacz telewizora) rysują czcionką „VT323” po nazwie. Zmienne `--font-martian` i `--font-vt` ustawia ten sam blok. Budowa nie pobiera już nic z Google Fonts.
2. **(zrobione 2026-12-17)** **Testy w CI.** `tests/strona.spec.mjs` (Playwright, `npm test` po `npm run build`; serwer plików `tests/serve.mjs` zdejmuje przedrostek `/My_site`), w workflow Pages po budowie: przy PR i przed każdą publikacją (też codzienną), a gdy nie przejdą, strona się nie publikuje; wyniki nieudanych testów jako artefakt `wyniki-testow`. Dwa ekrany (komputer 1366×860, telefon 390×844), sieć zewnętrzna zablokowana. Telewizor: atrapa `window.YT` i punkt zaczepienia `window.__krzykTest.tape()` w `muzyka.js` (położenie kasety na ekranie, działa tylko gdy test ustawi `window.__krzykTest`); test klika kasetę jak gość. Nowe sprawdzenia dopisywać w tym pliku. Zakres:
   - strony ładują się bez błędów JS,
   - jest jeden kontekst WebGL,
   - na telefonie nic nie wystaje w bok,
   - zmiana języka działa,
   - telewizor rusza film z pliku po wsunięciu kasety.
3. **Sprawdzenie na prawdziwych urządzeniach** (dotąd prawie wszystko testowane tylko w emulacji Chromium): jeden przegląd według listy na Androidzie, iPhonie (Safari) i komputerze z gładzikiem.
   Do sprawdzenia: telewizor i YouTube (w tym film w elemencie z transformacją 3D na iOS i autoodtwarzanie), pilot i jego przyciski na dotyk, persony, brama, zmiana języka, przewijanie sekcjami na gładziku, powrót z GitHuba przyciskiem „wstecz”, głośność efektów dźwiękowych. Potem poprawki.

### Etap 2. Uzupełnić treść

4. **Sekcja Kontakt.** Teraz „w budowie”. Prawdziwe dane (mail, GitHub, LinkedIn, YouTube @zchaosu), działające bez animacji i czytelne dla czytników ekranu, w klimacie Nokii z przejścia kontaktu.
5. **(zmienione 2026-12-18)** **Ujednolicenie nagłówków:** zamiast tabliczek wszystkie podpisy sekcji usunięte (zostają tylko dla czytników ekranu), razem ze znacznikami A3 i A4.
6. **CV do pobrania** w Maszynologii (PDF albo prosta strona tekstowa do druku), bo rekruter nie zawsze przebije się przez animacje.
7. **Sekcja Obraz** (aparat DSC-V1 do przeglądania zdjęć). Najpierw wizualizacja 2–3 wariantów w artefakcie, wybór autora, potem wdrożenie. Po powstaniu sekcji podmienić zdjęcie na LCD kamery HC90E (`public/krzyk/lcd.webp`, zob. „Kamera HC90E”).
8. **Plansza person.** Przerobić brązową planszę (dziś dużo pustej tektury między personami).
9. **Zdjęcie autora pod CV** (Maszynologia), w formie progowej, ditherowanej (czarno-czerwona, jakby w cieniu).
   Zaproponować warianty (np. próg + dither Bayera w czerni i krwi, z żarzącymi się oczami, rozpad w piksele przy odkodowaniu razem z resztą animacji wejścia).
   Używać tylko zdjęć dostarczonych przez autora i bez innych osób; zdjęcie ma być częścią animowanego odkodowania strony.
   **Stan (2026-10-31):** autor ma zdjęcie na Dysku Google. Linku nie zapisuję w repozytorium (jest publiczne, a oryginał nie ma być publiczny; na stronie ma być tylko wersja progowa); gdy przyjdzie czas, autor poda go ponownie.
10. **Muzyka: plakietki z tytułami utworów**, z których wysuwa się kaseta i rusza klip.

### Etap 3. Jakość dla odwiedzających

11. **Pominięcie intro dla wracających:** bramę i intro można pominąć jednym klawiszem albo strona pamięta, że gość już je widział.
12. **Wydajność:** pomiar Lighthouse na telefonie. Mniejsze wersje teł Krzyka na telefon (największe ok. 800 KB, po zdekodowaniu dziesiątki MB pamięci), leniwe ładowanie modeli 3D dopiero przed sekcją.
13. **Dostępność:** telewizor, pilot i kafelki wyboru działają dziś tylko kliknięciem w płótno 3D. Dodać odpowiedniki z klawiatury (Tab i Enter na niewidocznych przyciskach) i opisy dla czytników ekranu.
14. **SEO i udostępnianie:** obrazek Open Graph (podgląd linku), opisy stron PL/EN, favicon, `sitemap`.
15. **Statystyki bez ciasteczek** (np. Plausible lub GoatCounter), tylko jeśli autor zechce.

### Etap 4. Później

16. **Maszynologia: podstrony projektów (po obronie magisterki, bez pośpiechu).** Opis, zrzuty, linki dla projektów z GitHuba. Animacja otwierania ma wtedy prowadzić do podstrony zamiast do GitHuba (`finish` w `openProject`).
17. **Czwarta persona:** miejsce i forma do ustalenia z autorem (zob. „Persony”).

### Dopisane 2026-11-15 (tylko zapisane, jeszcze nie robione; autor nie miał czasu)

Najpierw błędy (18–20), potem nowe funkcje; sensownie przed Etapem 2 albo razem z krokiem 3 (przegląd na urządzeniach).

18. **(zrobione 2026-12-18, zob. 27)** **Przewijanie w sekcji Krzyk na komputerze** dziwnie się zachowuje u autora. Sprawdzić `points()` w `klatki.js` (skoki od sekcji do sekcji) na kółku myszy, gładziku i klawiaturze; zapytać autora o przeglądarkę i urządzenie wejściowe oraz co dokładnie jest dziwne (skacze, hamuje, utyka), odtworzyć w teście z emulacją kółka i gładzika.
19. **(zrobione 2026-12-17)** **Nagłówek wyboru drogi w bramie** („Co cię tu sprowadza?”) stoi za nisko i nakłada się na karty. Naprawa: odstęp pod nagłówkiem `clamp(26px,5vh,48px)` (telefon `clamp(30px,5vh,44px)`), karty są przechylone i unoszą się po najechaniu. Poprawić położenie w pionie na komputerze i telefonie (po zejściu, w PL i EN).
20. **(zrobione 2026-12-17)** **Ikonka dźwięku zasłonięta napisem** podczas przewijania w Maszynologii: był to pasek stanu pagera (`.pager`, z `z-index:60` w tym samym rogu); przesunięty obok ikonki (`left:84px`, telefon `64px`). Ikonka (`SoundIcon`, lewy dolny róg) ma być zawsze na wierzchu albo napis ma ją omijać.
21. **(zrobione 2026-12-19: przyciski na pilocie i pasek OSD, zob. „Telewizor odtwarza utwory”)** **Telewizor: ciszej i głośniej.** Dwa przyciski (na pilocie i/lub klik na telewizorze) oraz pasek głośności pośrodku ekranu jak w starych telewizorach (OSD: napis „GŁOŚNO” i rząd kresek, znika po chwili). Głośność dotyczy filmu (`volume` elementu `<video>`) i powinna współgrać z ikonką dźwięku i głośnością główną z `lib/sound`.
22. **Mini odtwarzacz po wyjściu z sekcji Muzyka.** Gdy muzyka gra dalej, w rogu (np. po lewej) pojawia się małe okienko „teraz leci” z tytułem oraz przyciskami pauza, następny, poprzedni. Propozycja wykonania:
    - wygląd: miniaturowy model 3D walkmana z kasetą, który wyłania się z przezroczystości ditherem (jak maski person), w stylu PS1 przy niskiej liczbie klatek (rysowanie co kilka klatek, jedna scena z `sharedRenderer`, bez nowego kontekstu WebGL); na telefonie mniejszy lub sam pasek z tytułem;
    - najpierw wydzielić odtwarzacz i pilota z `muzyka.js` do osobnego modułu na poziomie strony (stan: aktualny klip, pauza, głośność), żeby film grał, gdy pokój z telewizorem jest poza oknem; `<video>` zostaje w DOM (poza ekranem, nie `display:none`), a pokój i mini odtwarzacz tylko pokazują ten sam stan;
    - przyciski mini odtwarzacza wołają te same funkcje co pilot (`jump`, `togglePause`); pojawia się przy opuszczeniu sekcji, znika po zatrzymaniu muzyki albo po powrocie do telewizora;
    - wcześniej zrobić wizualizację 2–3 wariantów w artefakcie (walkman z kasetą, małe okienko z kasetą, sam pasek), wybór autora.
23. **Dźwięki dla całej strony** (przejścia, karty, maski, przełącznik języka, kliknięcia, brama) w tym samym stylu syntezy WebAudio co `vhssound.js` i `voices.js`, plus **minimalna regulacja głośności** przy ikonce dźwięku, która nie zajmuje miejsca: rozwija się po najechaniu (na telefonie po dotknięciu), np. suwak albo kilka kresek jak w telewizorze, albo ikonka rozsuwa się w pasek. Pomysły do przedyskutowania z autorem przed wdrożeniem (też wersja z klawiatury i dla czytników ekranu).

24. **(zrobione 2026-12-17, na razie brama)** **Edytor układu dla autora** (`src/components/LayoutEditor.js`, style `.led` w `globals.css`): adres strony z dopiskiem `?edytor` (np. `…/My_site/?edytor`) pokazuje panel z suwakami; zwykły gość go nie widzi, zmiany żyją tylko w przeglądarce autora (`localStorage`). Suwaki ustawiają zmienne `--e-*` na `<html>`, a style bramy czytają je z dotychczasową wartością jako domyślną (`var(--e-h1gap, …)`; luz ramki zaznaczenia czyta `ensure` w `gate.js`). Suwaki startują od wartości odczytanych ze strony. Przyciski: „zejdź”, „pokaż zaznaczenie” (ramka na obu opcjach), „cofnij”, „zatwierdź” (JSON do schowka i w polu tekstowym: strona, ekran komputer/telefon, okno, zmiany). **Gdy autor wklei taki JSON:** wpisać wartości na stałe w miejsce domyślnych w `globals.css`, osobno dla komputera i telefonu (`@media (max-width:700px)`), sprawdzić zrzutami i zrobić PR. Pierwsze użycie (2026-12-17): autor ustawił bramę na komputerze (okno 1302×938); wartości wpisane jako domyślne, płynne rozmiary przeliczone na `clamp` z tym oknem jako górną granicą, karty ×4 dopiero od 1100×820. Kolejne strony: dopisać listę pól jak `GATE` i zamienić stałe w stylach na `var(--e-…, stała)`.

25. **(zrobione 2026-12-19, wycięcie kształtu kasety i pilota z nakładki, zob. „Muzyka”)** **Muzyka: wyświetlacz VFD magnetowidu („12:00”) zasłania kasetę.** Przy animacji wsuwania kasety napis z wyświetlacza (płótno 2D przyklejone homografią do modelu) leży nad kasetą, co wygląda nierealistycznie. Poprawić kolejność warstw: kaseta przed magnetowidem ma zasłaniać wyświetlacz (np. rysować VFD w scenie 3D jako teksturę z testem głębokości albo przycinać nakładkę, gdy kaseta jest przed nią).


### Raport z przeglądu na urządzeniach (2026-12-17, punkt 3; do zrobienia po kolei)

Autor sprawdził stronę na Androidzie, iPhonie i laptopie. Działa: wejście do bramy, spalenie karty, pilot, powiększenie telewizora, przejścia kontaktu i obrazu, głośność, Maszynologia (NFO, otwieranie projektów, terminal), ikonka dźwięku, karty nawigacji, szerokość na telefonie, film w telewizorze na iPhonie.

26. **(zrobione 2026-12-17)** **Brama na telefonie:** w pionie ramka zaznaczenia „Maszynologii” nachodziła na kartę IV (nazwy 24 px do 440 px szerokości, `.path` 94%); po obróceniu telefonu (`min-width:701px` i `max-height:520px`) karty i napisy nie mieściły się w wysokości: teraz układ jak na komputerze, tylko mniejszy (karty ×2, nazwy 22 px, mniejszy luz ramki w `ensure`).
27. **(zrobione 2026-12-18)** **Przewijanie sekcjami** (rozwija punkt 18): na telefonach nie ma skoków od sekcji do sekcji; na komputerze przystanki źle kadrują sekcje (często dwa przystanki na tę samą sekcję, przesunięte o pół). Dopracować `points()` w `klatki.js` i włączyć skoki na dotyku.
28. **Persony:** usunąć opisy person (finalnie nie będzie ich nigdzie; razem z pisaniem i głosem opisu w `persvoice`, ale imię przy wejściu na personę może zostać do ustalenia), usunąć tło z tekstury za maskami (`.kp-stage::before`), na komputerze nazwa (wstążka) bliżej maski w rogu.
29. **(zrobione 2026-12-18)** **Telewizor na telefonie:** muzyka rusza za wcześnie, jeszcze w trakcie wsuwania kasety; film ma startować dopiero po wsunięciu (stan `boot`).
30. **(zrobione 2026-12-19, wariant A wybrany przez autora z czterech: biała poświata)** **Muzyka: podświetlenie klikanych przedmiotów:** biała poświata wokół kasety i pilota po najechaniu (na telefonie np. delikatny puls), bo gość może nie wiedzieć, że coś robią.
31. **(zrobione 2026-12-19: okno i pogoda, zob. „Okno: wieś, pora dnia i pogoda”, oraz VFD, zob. „Muzyka”)** **Wyświetlacz VFD magnetowidu:** w trakcie filmu czas „ile / na ile” (np. 1:23/3:45); bez kasety aktualna godzina, a za oknem pokoju pora dnia z zegara gościa (dzień, zachód słońca, noc). Razem z punktem 25 (kolejność warstw VFD i kasety).
32. **Kafelki wyboru w Krzyku:** zamiast przygaszania pozostałe kafelki rozpadają się w mrok na trójkątne wielokąty 3D w stylu PS1 i znikają (a potem wracają).
33. **(zrobione 2026-12-18: 8 filmów lokalnie; pozostałych autor nie chce, telewizor gra tylko filmy z plikiem)** **Filmy lokalnie zamiast YouTube**: telewizor gra plik `public/krzyk/klipy/<id>.mp4`, gdy jest (zob. „Telewizor odtwarza utwory”); pliki robi `scripts/klipy.mjs` z oryginałów od autora (stąd nie da się ich pobrać z YouTube: wymaga logowania, a serwery wideo i strony do pobierania są zablokowane w sieci środowiska). Pierwotny opis: pliki wideo z kanału na stronie (lepszy klimat, bez oznaczeń YouTube). Sprawy do ustalenia: skąd pliki (autor je dostarczy), rozmiar (GitHub Pages: plik do 100 MB, repozytorium do ok. 1 GB; niska rozdzielczość i kompresja), co z automatycznym dopisywaniem nowych filmów (`clips.mjs`). Obok telewizora później klocki low poly PS1 (YouTube, Spotify i inne), prowadzące tam, gdzie można posłuchać utworów.
34. **Brakujące tłumaczenia:** część tekstów zostaje po polsku albo po angielsku po zmianie języka (np. napisy na ekranie telewizora: „BRAK SYGNAŁU”, „BŁĄD TAŚMY”, „ŁADOWANIE…”). Przejrzeć wszystkie strony w obu językach (autor może podać przykłady).
35. **Wydajność na słabszym laptopie (2018):** niektóre animacje zwalniają i się zacinają. Zmierzyć (Lighthouse, ograniczenie CPU) i odchudzić najcięższe miejsca (razem z punktem 12).
36. **Persony: lokacje 3D z przewodnikami (ustalone z autorem 2026-12-19, do zrobienia po pkt 28).** Z badania person (artefakt „Persony: propozycje”, prototypy na lokalnej gałęzi `eksperymenty-persony`) zostaje tylko pomysł **persony jako przewodnika**, ale w innej formie: każda z trzech person dostaje własną **lokację 3D** w stylu PS1 z kilkoma przedmiotami; po kliknięciu przedmiotu i oglądaniu go persona-przewodnik opowiada o nim (swoim głosem z `voices.js`). Przedmioty to modele PS1 wybrane wcześniej z autorem w artefaktach z przedmiotami (do odszukania i dobrania); na ich podstawie dobrać trzy lokacje pod klimat przedmiotów i person, ewentualnie stworzyć nowe przedmioty nawiązujące do autora. Każda lokacja ma własny sposób **otwarcia**:
    - **Stoir:** dopracowana rozeta z prototypu, ale działająca jak **krąg przywołania**: znaki/czary na rozecie podświetla się w odpowiedniej kolejności; poprawna kolejność sprawia, że rozeta pęka na wielokąty (PS1), a kamera wjeżdża i odsłania lokację: wnętrze boskiej gotyckiej katedry z przedmiotami.
    - **Nugis i Anxtan:** otwarcia i lokacje jeszcze nieustalone (prototypy z badania autorowi się nie spodobały); autor szuka referencji (filmy na YouTube) i je dośle, można też dalej szukać propozycji.
    Przy wdrożeniu: jedna scena przez `sharedRenderer`/`ps1()`, piksele kwadratowe, wersja na telefon, ograniczenie animacji, dostępność (przedmioty z klawiatury, opisy dla czytników ekranu), teksty PL/EN.

### Sposób pracy

- **Jedna rzecz to jeden mały PR** z opisem, co ma działać (kryteria akceptacji). Testy w CI; podglądu PR-ów nie ma (Netlify nie działa), więc autor sprawdza na telefonie na GitHub Pages zaraz po publikacji, a gdy coś jest źle, zmiana jest cofana albo poprawiana kolejnym PR-em.
- **Nowe sekcje najpierw jako wizualizacja** w artefakcie (2–3 warianty), dopiero potem kod (sprawdziło się przy muzyce i personach).
- **Lista kontrolna przed publikacją:** telefon i komputer, PL i EN, ograniczone animacje, dźwięk wł./wył.
- **Porządek w kodzie przy okazji zmian, nie osobno:** przy następnej zmianie w muzyce wydzielić odtwarzacz i pilota z `muzyka.js` do osobnych plików; długie opisy sekcji z `CLAUDE.md` można przenieść do `docs/`.
- **Nowa gałąź na każdy PR** zamiast jednej gałęzi łatanej po squash-merge'ach.

## Efekty demosceny: referencja techniczna (obowiązująca)

Zapisane na prośbę autora (2026-10-31). **Gdy autor prosi o zbudowanie lub optymalizację efektu demosceny, trzymaj się ściśle poniższych modeli matematycznych,
niskopoziomowej logiki i strategii optymalizacji.** (Treść zachowana po angielsku, jak ją podał autor.)

### 1. 2D & raster effects

* **Text Scroller / Sine Scroller**
  - Core logic: smooth horizontal pixel stepping (hardware scroll registers or Blitter shifts).
  - Math for sine variant: `Y_offset(x) = Amplitude * sin(Step * x + Time)`.
  - Rule: render font characters into a horizontal buffer, shift coordinates frame-by-frame, and modulate vertical position per column using a precomputed sine lookup table (LUT).

* **Copper Bars / Raster Bars**
  - Core logic: modulating the background color register precisely at specific screen scanlines (co-processor driven via WAIT and MOVE equivalents).
  - Rule: to allow multiple overlapping bars moving at independent speeds, a linear sorting algorithm (e.g. Insertion Sort) must run during the Vertical Blank Interrupt (V-Blank)
    to sort bar positions from top to bottom before generating the final raster instruction list.

* **Vertical Copper Bars**
  - Core logic: modulating color registers horizontally across a single scanline.
  - Rule: require cycle-exact timing loops. The CPU or co-processor must write to the color palette register multiple times within the tight window of a single horizontal line drawing phase.

* **BOBs (Blitter Objects) & Shade BOBs**
  - Core logic: drawing large quantities of arbitrary-sized animations directly into bitplanes instead of using hardware sprite limits.
  - Shade BOBs modifier: instead of a destructive copy, use bitwise logical operations (OR / AND) or pixel value incrementation upon overlap to cycle colors,
    creating additive blending and semi-transparency illusions.

* **Plasma Effect**
  - Core logic: organic, fluid-like moving color maps generated by compounding trigonometric functions.
  - Math: `Color_Index(x, y, t) = sin(x/a + t) + cos(y/b + t) + sin((x+y)/c + t) + sin(sqrt(x^2 + y^2)/d - t)`.
  - Rule: never compute sin/cos/sqrt in the main pixel loop. Precompute trig values into 8-bit integer LUTs and cycle the color palette indices (Color Cycling) rather than recalculating RGB values per pixel.

### 2. Image transformations & illusions

* **Twister Effect**
  - Core logic: simulating a twisting 3D ribbon or polygon bar line-by-line.
  - Rule: for each horizontal line y, calculate the current width and phase shift using a sine wave: `Width(y) = Base_Width * sin(y * Frequency + Time)`.
    Draw texture spans or colored blocks mapped to these dynamic bounds per line.

* **Roto-Zoomer**
  - Core logic: affine transformation applied to a fullscreen texture to rotate and scale simultaneously.
  - Math: `tex_x = (screen_x * cos(a) - screen_y * sin(a)) * scale; tex_y = (screen_x * sin(a) + screen_y * cos(a)) * scale`.
  - Rule: use fixed-point arithmetic (16.16 integers). Calculate the starting vector and delta steps (dx, dy). The inner loop must only consist of simple fixed-point additions:
    `tex_x += d_tex_x, tex_y += d_tex_y`.

* **Tunnel Effect**
  - Core logic: first-person illusion of flying through a textured cylinder.
  - Math: transform Cartesian screen coordinates (x, y) centered at (0,0) into polar coordinates: `Angle (U) = atan2(y, x)`, `Distance (V) = 1.0 / sqrt(x^2 + y^2)`.
  - Rule: precompute the (U, V) lookup values for every pixel on the screen into a massive 2D array (Transformation Map). In the real-time frame loop, simply offset the lookup
    indices: `Texture_Lookup(U + rotation_time, V + scroll_time)`.

* **Oscillating Circles**
  - Core logic: concentric or overlapping geometric vector circles waving dynamically.
  - Rule: render native vector circles where the radius R and center coordinates (Cx, Cy) are modulated via layered sine waves at varying frequencies.

### 3. Vector & real-time 3D effects

* **3D Flat/Shaded Vectors**
  - Core logic: real-time rendering of solid 3D mesh geometry.
  - Pipeline: 3D vertex rotations (matrix multiplication) -> perspective projection (`X_screen = X_3d / Z_3d, Y_screen = Y_3d / Z_3d`) -> face sorting (Painter's Algorithm / Z-sorting) -> polygon filling.
  - Flat shading math: `Intensity = DotProduct(Face_Normal, Light_Direction)`. Map intensity to a range of color shades.

* **Glass / Lens Vectors**
  - Core logic: translucent 3D wireframes overlaying background graphics.
  - Rule: project 3D vector lines, but replace standard drawing with additive blending loops: `Destination_Pixel = Minimum(Destination_Pixel + Line_Color, Max_Color_Value)`.

* **Vector Balls**
  - Core logic: representing 3D object vertices as independent spheres rather than connected lines.
  - Rule: track 3D points, apply rotation matrices, perform perspective projection, and draw pre-rendered 2D graphic balls (sprites/BOBs) at the projected (X, Y) coordinates.
    Scale the ball size based on the projected Z depth.

### 4. Audio synchronization

* **MOD Tracker Playroutines**
  - Core logic: synchronizing visuals directly with music patterns.
  - Rule: parse Amiga .MOD structure (channels, periods, samples, effects). Expose internal tracker playroutine variables (Current Row, Current Pattern, Active Channel Trigger)
    as global system interrupts. Use these registers to instantly modulate visual variables (e.g. trigger a screen flash when a bass drum sample fires on Channel 0).
