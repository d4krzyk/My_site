# Tekstury mebli świata Nugis: zasady i warsztat
Autor (dosłownie): „zrób dobrze tekstury do tych mebli i pokoi z taką samą precyzją i kontrolą. Zrób kontrole, czy tekstury się dobrze nakładają i nie rozciągają dla każdego mebla.” oraz „nie robić tych tekstur generycznych, tylko każda tekstura z różnymi technikami malowania, bez takich prostych, generycznych linii”.

**Cel:** każda rzecz wygląda na ręcznie pomalowaną przez jednego malarza, a każdy materiał inną techniką. Klimat gierek z lat 2000–2008 (Animal Crossing City Folk, Sims 2, MySims) i PRL. Obejrzyj wzór: `../tek/z/w1.png`.
Dalej obowiązują zasady autora: prosto i porządnie, bez nadmiaru szczegółów; nic żółtego na bieli, nic świątecznego (czerwień z zielenią, gwiazdki), bez napisów i marek, bez złota, fiolet i róż tylko dla Nugis, żadnego brudu (to nowy, wesoły hotel). Kształtów modeli nie zmieniamy, chyba że trzeba naprawić błąd widoczny dopiero z teksturą.

## Jak to działa
1. `uvm.py` rozwija każdą część jak karton (bez rozciągania) i przypisuje **technikę**. Drewno układa `slojeuv` (słój wzdłuż części).
2. `cienuj.py` maluje osobną cieniówkę każdej rzeczy: cień w łączeniach, jaśniejsze krawędzie, ciemniejszy dół. Nic nie musisz robić.
3. Barwę części (`K` w `baza2.py`) mnoży się przez szarą teksturę techniki.

**Techniki barwione** (dla `kolory` i `metal`):
| technika | jak malowana | do czego |
|---|---|---|
| `emalia` | szeroki pędzel, widać pociągnięcia | malowane drewno, blacha malowana pędzlem, ściany szafek, książki, pudełka, warzywa, jedzenie |
| `lakier` | gładka emalia piecowa, rozmyte przejścia | lodówki, kuchenki, pralki, maszyny, wózki, duże białe obudowy |
| `ceramika` | akwarela, kałuże szkliwa | umywalki, wanny, talerze, wazony, izolatory |
| `plastik` | gwasz, miękkie łaty | telefony, gałki, bakelit, guma, kable, koła |
| `blacha` | długi suchy pędzel | stal, chrom, rury, okucia (domyślnie wszystko z `metal`) |
| `tkanina` | krzyżowe kreski lnu | pościel, zasłony, ubrania, obrusy, parawany, worki, płótno |
| `plusz` | tysiące krótkich dotknięć | ręczniki, dywaniki, koce, chodniki, futro, szczotki |
| `skora` | gąbka i zmarszczki | skórzane siedziska, walizki, piłki, worek bokserski, materace gimnastyczne |
| `papier` | kreda na ziarnie | papiery, książki od strony kartek, mapy, kartony, abażury bez światła |
Własne barwy mają: `drewno`, `listwa` (bordowy lakier), `obicie` (ceglaste), `obicie-g` (granat), `lastryko`, `beton`, `szklo`, `swiatlo`, `lisc`, `dywan`.

**Przypisanie:** plik `tech/<PLIK>.json` (każdy tylko swój): `{"a_fotel":{"granat":"tkanina","*":"emalia"}}`. Klucze wewnątrz: `#12` (numer części, ważniejszy od reszty), nazwa barwy z `K`, `metal:szary1` albo `metal` (części z materiału metal), `*` (pozostałe). Bez wpisu: `metal`→`blacha`, porcelana→`ceramika`, papier→`papier`, reszta→`emalia`. **Przejdź świadomie każdą rzecz**, domyślna `emalia` jest dobra tylko tam, gdzie naprawdę jest malowana powierzchnia. Gdy rzecz jest zrobiona przez `jak(...)` albo `wstaw(...)`, dostaje własny wpis pod swoim id.

**Własny malunek.** Gdy rzecz go potrzebuje (wzór dywanu, obraz, tarcza zegara, klawiatura pianina, sukno bilardowe, plecionka, siatka głośnika, etykieta bez liter), namaluj teksturę pędzlami z `../tek/pedzle.py` w swoim pliku `../tek/mal_<PLIK>.py` (przeczytaj `neutralne.py` i `wlasne.py`: tak się maluje). Nazwa pliku zaczyna się od twojej części, np. `b2-dywan-fale`. Kafel w metrach dopisz funkcją `KAFEL['nazwa']=…` na górze swojego pliku mebli (`import uvm`), użyj jako materiału części, a jeśli obraz ma trafić dokładnie na ściankę, podaj własne `uv`. Rozmiar najwyżej 512, małe rzeczy 128–256. **Zakazane:** `fillRect`, `ImageDraw`, równe linie, kratki i kropki co do piksela, idealne koła i elipsy, gradienty z funkcji, czysty szum bez pociągnięć. Linia ma drżeć i mieć zmienną grubość, wzór ma być za każdym razem trochę inny, kolor plamy nigdy nie jest jednolity. Różnicuj techniki (akwarela, gwasz, suchy pędzel, gąbka, szpachla, kreda). Nie maluj na teksturze światła padającego z jednej strony ani cieni pod przedmiotami.
Nowych rzeczy tego typu ma być niewiele: tylko tam, gdzie gładka barwa wygląda na niedokończoną. Prostota ma pierwszeństwo.

## Praca (katalog `/tmp/hotel/tek`, P = `../bl/v/bin/python`)
- Eksport z kontrolą: `$P eksport.py A2 -o pr-A2 id1 id2 …` (ok. 0,8 s na rzecz; bez id cała część, wtedy dziel: `-c 0/2` i `-c 1/2`). Naraz najwyżej **jeden** proces i `OMP_NUM_THREADS=1`: pracuje kilka osób na 4 rdzeniach.
- Podgląd (prawdziwy wygląd ze strony): `node pokaz.cjs pr-A2 A2 z/A2-1.png id1,id2,… kat=-32,150` (przód i tył; do 9 rzeczy na obraz; inne: `w=600 kol=2 wz=40 zb=2 cel=x,y,z`). Podgląd bierze ostatni eksport z podanego katalogu, więc id muszą być w nim.
- `!!!` w wyniku eksportu to błąd do naprawienia: ROZCIĄGNIĘTE, ROZMAZANE, ZŁA GĘSTOŚĆ, SZWY (wzór przeskakuje na gładkiej powierzchni), goły kolor, cieniówka. Najpierw sprawdź przyczynę: zła technika, dziwna geometria części (`#n`), brak własnego `uv`. Nie podnoś progów w `tekstury.py`. Jeśli przyczyna leży we wspólnym pliku (`uvm.py`, `baza2.py`, `stolarka.py`, `scal.py`, `cienuj.py`, `tekstury.py`, `pedzle.py`, `neutralne.py`), nie zmieniaj go: opisz dokładnie w raporcie i daj znać od razu wiadomością do `main`.
- **Każdą rzecz obejrzyj z przodu i z tyłu** w podglądzie. Pytaj: czy materiał poznaję bez podpisu, czy wzór idzie sensownie (słój wzdłuż, splot nie przekręca się na sąsiednich ściankach), czy skala wzoru pasuje do wielkości rzeczy, czy nic nie wygląda jak płaski kolor z programu albo jak generator, czy duże płaszczyzny są spokojne, czy bliźniacze rzeczy są spójne.
- Po zmianie geometrii: `nakladki.py` i `scal.py` jak dotąd (0 błędów).
- Na końcu: cała część z eksportu bez `!!!` (naturalne wyjątki wypisz z powodem) i krótki raport: co przypisane, jakie nowe tekstury, co nadal jest słabe.
