# Powierzchnie pokoi świata Nugis (podłogi, ściany, sufity, cokoły)
Autor: „tekstury do pokoi z taką samą precyzją i kontrolą”, „nie robić ich generycznych, tylko każda z różnymi technikami malowania, bez prostych, generycznych linii”. Przeczytaj też `../meb2/TEKSTURY.md` (zasady malowania, silnik `pedzle.py`) i tabelę pomieszczeń w `../bl/wnetrza/POWIERZCHNIE.md` (materiał i układ; **barwy i styl zmieniamy na świat Nugis**).

**Zasady autora dla wnętrz (obowiązują):**
- beztroski, zabawkowy świat gierek 2000–2008 na bryle i materiałach PRL; w każdym pomieszczeniu **jeden główny kolor**, najwyżej **dwa duże wzory**; bordo, miodowe drewno i ciepła biel łączą całość;
- ściany białe są naprawdę białe, nigdy nie żółkną; góra ścian spokojna, wzór tylko na dole albo na jednej ścianie;
- turkus na dużych płaszczyznach wygląda jak szpital: nie używać; fiolet i róż tylko dla Nugis; nic świątecznego (czerwień z zielenią, duże czerwone ściany, gwiazdki, kwiatki); bez złota;
- **żadnych idealnie równych płytek, desek i cegieł**: płytki różnią się odcieniem i kształtem, fugi drżą; ale prosto i spokojnie, bez nadmiaru szczegółów;
- hol jest wzorem: piaskowa tapeta w łuki z lat 70. ton w ton, biała boazeria z drewnianą listwą, jasne lastryko w nierównych płytach (`../hol2/z/k0.png`; tam tapeta jest jeszcze niebieska, wybrana jest piaskowa, a obicia granatowe).

**Tekstury** maluj w `../tek/mal_<twoja nazwa>.py`, zapis do `../tek/t/s-<nazwa>.png` (512×512, muszą łączyć się bez szwu: silnik zawija płótno; wzór dziel na całkowitą liczbę powtórzeń). Kafel w metrach zapisz w `../pok/kafle-<twoja nazwa>.json`: `{"s-glazura-piasek":1.2}`. Sprawdzaj na `podglad([...],'nazwa',3)` (3×3), czy nie widać powtarzającej się plamy. Skala: płytka 15 cm to 15 cm, deska 12–15 cm.
Prawdziwe materiały mają swoją technikę, np. glazura: akwarela z kałużami szkliwa i jaśniejszym brzegiem; tynk: szpachla; tapeta: wałek i szablon z niedobitym kolorem; wykładzina: tysiące dotknięć; parkiet: osobno malowane klepki; beton: szpachla i gąbka; sosna: laserunki.
