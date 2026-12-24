# Hotel: konstrukcja (bryła)

Jedna zamknięta bryła betonu całego budynku (z zewnątrz i w środku), podzielona na obiekty. Metry, x w prawo, z w głąb, y w górę, prawdziwe numery pięter (−1…33, dach = 34). W Blenderze: (x − 12,5; z; y).

## Pliki
| Plik | Co to |
|---|---|
| `hotel.blend` | cały model, kolekcje: skorupa, pietra, trzon, dach, wejscie, stolarka, porecze, szyby-ramy, stal-woda, daleka |
| `wyp/*.glb` | eksport: `skorupa`, `skorupa-daleka`, `pietro-m1`, `pietro-00`…`pietro-33`, `trzon`, `dach`, `wejscie`, `stolarka`, `porecze` |
| `drzwi.json` | wszystkie otwory drzwiowe: piętro, środek, kierunek ściany, światło, otwór w murze, grubość muru, czy skrzydło otwarte |
| `czesci.json` | obiekty, siatki, trójkąty, materiały |
| `sprawdz.py`, `sprawdz.txt` | dowód: pomiary na gotowym modelu i ich wynik |
| `bryla-1.png`, `bryla-2.png` | rendery: strony, dach, wejście, przekroje, piętra |
| `three-podglad.png`, `podglad3/` | eksport wczytany w three.js r128 i skrypt testu (`node podglad3/test.cjs`) |
| `plan/` | kopia planu pl16 z poprawkami; pełna lista zmian w `plan/zmiany.json` |
| `wszystko.sh` | plan → bryła → podział → eksport → sprawdzenie (ok. 2,5 min) |

## Obiekty i nazwy
- `skorupa`, `fundament`, `szyb-wind`, `dach`, `trzon-NN` (obie klatki, winda towarowa), `pietro-NN`, `szyby`, `ramy`, `stal-prowadnica|kabina|drabinka`, `woda`, `skorupa-daleka`.
- `wejscie`, `wejscie-przedsionek`, `wejscie-szyby`, `wejscie-ramy`: **osobny, wymienny moduł**. W skorupie jest tylko otwór 3,2 × 3,1 m (x 10,9–14,1); wszystkie wymiary wariantu są w `dane.py`, `WEJSCIE`.
- `oscieznica-PIĘTRO-ścianaC-środek`, `skrzydlo-…`: kopie wspólnych siatek (jedna siatka na wymiar).
- Materiał ścianki: `część|plik` według tabeli z `elewacja/PROJEKT.md` (np. `sciana-front|plyty`). Atrybut `pomieszczenie` na ściance = numer pomieszczenia na piętrze. UV robocze: 1 = 3,6 m.
- Fugi z PROJEKT.md są krawędziami siatki, poziome na każdym piętrze, także na żebrach, wieży i szybie.

## Drzwi
- Światło 0,95 m; 2,25 m na piętrach gości, 2,10 m na zapleczu (−1, 7, 18, 27, 33). Otwór w murze 1,01 × 2,28 / 2,13. CLAUDE.md mówi o 1,05 m do pokoi: obowiązuje późniejsze ustalenie 0,95.
- Dwuskrzydłowe zostały tam, gdzie były (sale, korytarze); kabiny 0,58 m i klapy 1,2 m bez zmian.
- Ościeżnica stalowa na całą grubość muru: widać 6,5 cm, wystaje 1,8 cm, fazka 6 mm. Próg leży dokładnie na granicy dwóch podłóg. Osobne materiały: `oscieze`, `futryna`, `skrzydlo`, `prog`.
- Na trasach gościa skrzydła są otwarte i leżą przy ścianie, poza przejściem; pozostałe zamknięte.
- **Gdzie nie ma pełnego odstępu 15 cm od narożnika / 30 cm między otworami:** pokoje przy x = 17,8 (piętra z rzędem pokoi: 6 cm do narożnika, 20 cm między otworami); x = 10, z ok. 16,2 (12,5 cm); z = 12,6, x ok. 10,1 na piętrach 13–17 (10 cm); x = 17,8, z ok. 30,4 na 24–25 (10 cm); toaleta na piętrze 1, x 6,02–7,03 (4,5 cm).

## Co było źle i gdzie to poprawiono
W starym modelu (`model.js`) bryły tylko stały obok siebie albo w sobie. Teraz cały beton to jedna suma, więc wewnątrz ścian nic nie zostaje.
1. **Ściany w powietrzu i w oknach** (113 zgłoszeń, zostało 0): x 5,2 (piętra 7–12), x 8,1 przy tyle (wszystkie piętra), z 14,4 w wykuszu (13–17), ściany piętra 33 przy niecce.
2. **Brakujące stropy i spoczniki:** przedsionek wieży na dachu nie miał podłogi (wyjście windy towarowej i drugich schodów w pustkę); drzwi kina na piętrze 3 otwierały się 3,6 m nad podłogą, więc widownia i podest są teraz w konstrukcji.
3. **Drzwi donikąd:** winda gości w piwnicy (za nią ziemia), drzwi wind na piętrach, gdzie winda nie staje; drzwi maszynowni (18) prowadziły wprost w otwór kanału, przesunięte na x 11,2–12,6.
4. **Zasłonięte okna:** schodkowy spód bocznego wykusza zakrywał górę okien piętra 12, teraz wsporniki stoją tylko przy filarach między oknami; tylny pas u góry zakrywał 40 cm okien piętra 33, więc jest niższy (0,65 m).
5. **Wykusz i belka górna na osi 12,5**, jak portal i żebra. Dół żeber dokładnie na poziomie piętra. Tylne filary od 7,2.
6. **Prawy bok:** okna 0,3 m od fug, słupek loggii nie stoi już przed szybą.
7. **Niecka basenu** stoi na ścianach i 30 filarkach 0,5 × 0,5 m, które do niej dochodzą (brakowało 5 cm).
8. **Hol:** ściany piętra 1 i brzeg stropu są zlicowane z holem.
9. **Kamień przy wejściu** to okładzina 3 cm (był w płaszczyźnie betonu).
10. **Zamknięte puste miejsca bez drzwi** (szacht w wieży za windą, klin pod wysunięciem, piony przy łazienkach) nie mają wewnętrznych ścianek, bo nikt ich nie zobaczy.

Punkty z „Do poprawy w bryle” (PROJEKT.md): 1–5 i 7 zrobione; 6 bez zmian, zgodnie z uwagą; 8 (v od krawędzi stopnia) należy do UV przy teksturowaniu.

## Dla osób robiących meble, plan i hol
- Przenieść zmiany z `plan/zmiany.json` do planu głównego. Lada kiosku stoi na z 6,40, a nie 6,10 jak w `wnetrza/zmiany-planu.md`, żeby kasa z 7,06 miała na czym stać.
- Meble `c_stopien_*`, `c_podest_kina`, `d_filar` i `d_pergola` są już w bryle: nie wstawiać drugi raz.
- Ścianki holu są w `pietro-00`. Gdy wchodzi gotowy hol (`hol.py`), trzeba je tam podmienić.

## Podparcie i instalacje (dodane, z zewnątrz nic się nie zmienia)
- **Antresola restauracji (31):** podciąg pod całym wolnym brzegiem, od ściany do ściany, bez słupów. Pod stropem ma 0,44 m (razem ze stropem 0,70), a nie 0,50, bo jego spód jest wtedy równo z górą tylnych okien, zamiast wchodzić przed szybę. Pod nim zostaje 2,90 m.
- **Maszynownia (18):** trzy podciągi 0,4 × 0,5 m pod stropem, w osiach x 7,2, 12,5 i 17,8; dwa z nich leżą pod ścianami piętra 19. Pod nimi 2,84 m.
- **Kanały wentylacyjne** nie kończą się już nad piętrem 1. Obudowany odcinek idzie pod sufitem piętra 1 (spód 2,9 m), pionem w rogu przy z 23,05–23,5 przez parter i dochodzi do centrali w piwnicy. Pion zajmuje na piętrach −1, 0 i 1 miejsce x 17,2–17,7: nie stawiać tam mebli; trasy omijają go o co najmniej 45 cm.
- **Kaseton holu:** druga i czwarta z pięciu belek poprzecznych (z 4,56 i 8,86) są wyższe o 20 cm, spód 6,19 m. Biegną przez całą szerokość, więc układ jest symetryczny względem osi 12,5 i względem środka holu. Od wejścia nie zasłaniają mozaiki (góra 6,14 m, z 12,44). **`hol.py` ma własny sufit:** w wywołaniu `kaseton` belki o indeksach 1 i 3 trzeba obniżyć z 6,39 na 6,19.
- **Balustrady** obu klatek: słupki co trzy stopnie, pochwyt 0,9 m nad stopniami, dwie poprzeczki, na dachu barierka nad otworem. Jedna siatka na klatkę (836 trójkątów), kopie na piętrach.
- **Klamki:** szyld, trzpień i uchwyt po obu stronach skrzydła, na wysokości 1,05 m, w siatce skrzydła. Nie mają ich drzwi wind. Otwarte skrzydło jest lekko odchylone od ściany, bo klamka nie wchodzi w mur.

## Do decyzji autora
Zostaje tak, jak jest, chyba że autor zechce inaczej:
1. **Okna klatki schodowej z tyłu:** spocznik widać w połowie okna, 7 cm za szybą. Cztery równe wnęki wymagają jednakowych okien.
2. **Schron w piwnicy:** podciąg i dwa słupy 0,4 × 0,4 m pod ścianą holu x = 7,2.
3. **Odstępy drzwi pokoi** (wyżej): pełne wymagają krótszej wanny.
4. **Piętra 7–12:** wnęka przy oknie (5,2–7,2) należy teraz do sypialni; **13–17:** filar dzieli wykusz na dwa przejścia; **WC przy tyle** jest węższe (1,03 m).
5. **Stopnie widowni** mają 0,5 m, przejście ma półstopnie jako mebel (`c_schodki_widowni`).
6. **Szklane drzwi wejściowe** nie mają pochwytów; należą do wariantu wejścia, który autor dopiero wybierze.

## Wynik sprawdzenia
`sprawdz.txt`: 0 błędów. Beton: 35 896 ścianek, jedna bryła, 0 krawędzi otwartych i niemanifoldowych, 0 zerowych i podwójnych ścianek, 0 nakładających się płaszczyzn bliżej niż 5 mm, 0 niezamierzonych przeniknięć. 1204 otwory drzwiowe: podłoga po obu stronach na tym samym poziomie, wolne przejście i wymiar zgodny. 970 szyb, z jedynym wyjątkiem: spoczniki klatki (punkt 1 na liście decyzji). Schody: najmniejszy prześwit 2,38 m. Szczelność: 134 560 promieni, żaden nie uciekł. Skorupa 25 866 trójkątów, największe piętro 2 848, wersja daleka 1 734.
Plan: `sens` i `trasy` bez uwag; `strefy` też bez uwag; `kol0` 3 kolizje (dwie celowe balustrady i zarys rur na piętrze 33).

three.js r128: 41 plików `glb` bez błędów i ostrzeżeń, 358 tys. trójkątów razem (z kopiami), 551 siatek w pamięci. Układ: three = (x − 12,5; y; −z), sprawdzony gabarytem i promieniami. Szyby są jednostronne: od środka ich nie widać, dopóki materiał nie dostanie `DoubleSide`.

## Czego model nie sprawdza
Nośność oceniona „na zdrowy rozum” (rozpiętości i podparcie), bez obliczeń. Fazki są tylko na ościeżnicach, skrzydłach i progach; na betonie blisko gościa trzeba je dodać razem z teksturami. Piętra różnią się drobiazgami, więc każde ma własną siatkę; wspólne są ościeżnice i skrzydła.
