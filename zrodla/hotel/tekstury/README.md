# Tekstury mebli i pokoi (świat Nugis)

Wszystko jest malowane pędzlem z `pedzle.py` (płótno zawija się bez szwu): podmalówka, suche pociągnięcia, laserunki, gąbka, szpachla, mokre w mokre. Każdy materiał ma inną technikę; bez linii i kół od linijki.

Skrypty czekają na układ `/tmp/hotel/`: `meb2` = `../meble-nugis`, `tek` = ten folder, `pok` = `../pokoje`, `kat` = `../meble-nugis/katalog`, `bl/meble` = `../meble`; strona (`tek/www`) to pliki z `katalog`. Python z `bpy`, `numpy`, `scipy`, `PIL`, `xatlas`, `embreex`, `trimesh`.

1. `python wlasne.py`, `python neutralne.py`, `python mal_*.py`: malują kafle do `t/`. Techniki neutralne (emalia, lakier, tkanina, blacha…) mnożą się przez barwę części. Gotowe kafle: `ark0–2.webp` (położenie w `arkusze.json`).
2. `meble-nugis/tech/*.json`: technika każdej części mebla; zasady w `meble-nugis/TEKSTURY.md`.
3. `python eksport.py A2 -o kon`: jedna bryła, rozłożona jak karton (`uvm.py`), z malowaną cieniówką w złączach i na krawędziach (`cienuj.py`). Od razu wypisuje kontrolę (`tekstury.py`): rozciągnięcie, rozmazanie, gęstość, widoczne szwy, gołe kolory, nakładanie. Musi być `do poprawy: 0`.
4. `../pokoje/`: `pokoje.py` wycina pokoje z planu hotelu i nadaje im powierzchnie, `kontrola_s.py` sprawdza kafle ścian i podłóg, `sprawdz_p.py` pokoje.
5. `katalog/zbuduj.sh`: składa stronę katalogu.

**Komplety (`V2`):** kafle maluje `mal_V2.py`; `bash v2.sh` eksportuje w czterech procesach (lista rzeczy w `v2ids.txt`), a `python zlacz.py` składa wynik w `kon/V2`.

Materiały i meble PRL: `python mal_P.py [nazwa…]`, kontrola brył `pspr.py`, eksport `bash p.sh` (cztery procesy, kilka sekund).
