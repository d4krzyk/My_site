# Hotel: źródła modelu

Pliki robocze hotelu z lokacji Nugis. Nic stąd nie trafia na stronę (folder jest poza `public/`).

| Folder | Co w nim jest |
|---|---|
| `model/` | cały budynek: `hotel.blend`, skrypty (`bryla.py`, `rdzen.py`, `czesci.py`, `stolarka.py`, `porecze.py`, `zloz.py`), wymiary w `dane.py`, kontrola `sprawdz.py` (wynik: 0 błędów), plan pięter w `plan/`, opis w `KONSTRUKCJA.md` |
| `elewacja/` | budynek z zewnątrz z teksturami (`hotel-elewacja.glb`, `hotel-dach.glb`, `hotel-wejscie.glb`, wersja daleka), trzy malowania (`t-biala`, `t-morska`, `t-ceglasta`, barwy w `barwy.json`), próbka starej farby w `stara/`, kontrola `sprawdz_uv.py` (0 błędów), opis w `WYKONANIE.md` |
| `podglad/` | strona podglądu 3D z wyborem części i kolorów (kod; modele i tekstury bierze z `elewacja/`) |
| `elewacja/wejscie/` | wejście: gruby dach na dwóch kamiennych ścianach; scalone z bryłą w `model/` |
| `hol/` | hol: skrypt, tekstury i wypalanie światła, opis powierzchni w `POWIERZCHNIE.md` |
| `hol-nugis/` | ten sam hol w świecie Nugis: malowane tekstury (`maluj.html`, zapis przez `node maluj.cjs`), układ mebli `uklad.py` (wspólny z testem `testy/hol.sh`), geometria `hol.py`, potem `wyp.py` i `odszum.py`; strona próbki w `strona/` (postać i three.js jak w `hol/`) |
| `meble-nugis/` | to samo wyposażenie w świecie Nugis: narzędzia kształtu `baza2.py` (korzysta z `meble/baza.py`) i połączeń `stolarka.py`, wzorce `W.py`, zasady `STYL-NUGIS.md` |
| `tekstury/` | malowane tekstury mebli i pokoi, eksport i kontrola (rozciąganie, szwy, nakładanie); zobacz `tekstury/README.md` |
| `pokoje/` | pokoje świata Nugis wycięte z planu: powierzchnie, meble na miejscach, kontrole |
| `chodzenie/` | wstępny spacer po hotelu (parter, piętra 1–7, dach): `dane.py` liczy z planu przejścia i mapy wolnego miejsca oraz wybiera potrzebne modele, `pakuj.py` składa tekstury, `sciany.py` (po `dane.py`) robi grube ściany i ciemne zarysy sąsiednich pokoi, `gazety.py` przenosi stojak z gazetami w gotowej bryle holu (po ponownym wypaleniu holu niepotrzebne, bo `uklad.py` ma już nowe miejsce), po nim `pilastry.py` spłaszcza żłobkowane słupy (też niepotrzebne po wypaleniu, bo `hol.py` ma nowy kształt), `hotel.js` to scena (kamera, drzwi, windy, schody, dither), `gracz.js` ruch postaci (ten sam kod jest w `public/krzyk/nugis/laka.html`: zmieniać w obu), `okno-windy.js` tablica z piętrami z klapek (czcionka `dos.otf` to `public/fonts/krzyk-dos.otf`); modele, tekstury i bryła holu powstają z pozostałych folderów. `testy/trasy.cjs` przechodzi pieszo między wszystkimi drzwiami, `przejscia.cjs` przechodzi przez każde drzwi i schody strzałkami prosto i na skos, klikiem i biegiem i mierzy, czy skrzydło nie wchodzi w ciało, `wyspy.cjs` szuka wolnej podłogi, do której nie da się dojść, `klik.cjs` klika jak gość, `klaw.cjs` sprawdza klawiaturę w windzie, `ruch.cjs` bieg, hamowanie i przeciskanie, `losowo.cjs` klika losowo i szuka czarnych ekranów, `wyjscie.cjs` sprawdza wyjście z windy kliknięciem poza nią, `war.cjs` robi klatki animacji tablicy, `prof.cjs` i `wej.cjs` pokazują, co zatrzymuje obraz (długie zadania, wejścia do pokoi), `podpisy.cjs` pilnuje, żeby podpisy drzwi nie nachodziły na siebie, `zas.cjs` sprawdza, kiedy rozpuszcza się to, co zasłania postać, `tempo.cjs` licznik płynności i tryb małej pamięci, a `winda.cjs`, `drzwi.cjs`, `poza.cjs` i `zdj.cjs` robią zdjęcia |
| `rzuty/` | nowy podział pokoi (1–4 osoby) jako rzuty z góry z prawdziwych modeli: układy `nowe.js` (doklejane do wnętrza `B.js`), ściany, kontrola kolizji i dojść `dane.cjs`, rysowanie `rysuj.cjs`; ścieżki jak w warsztacie `/tmp/hotel/rzuty` |
| `meble/` | modele wyposażenia (A parter i pierwsze piętro, B pokoje, apartamenty i sauna, C kino, kręgielnia, sale, kuchnia i restauracja, D piwnica, technika i dach) i zasady stylu |

Skrypty Pythona działają z modułem `bpy` 5.3 z PyPI. Część ma wpisane ścieżki katalogu roboczego, w którym powstały; przy ponownym uruchomieniu trzeba je poprawić.
Układ: metry, x w prawo, y w górę, z w głąb budynku; w Blenderze (x − 12,5; z; y), w three.js (x − 12,5; y; −z).
Kolor drugiej farby nakłada shader: numer strefy jest w kanale alfa koloru wierzchołków, barwy w `barwy.json`.
