# Testy kontrolne mebli, pokoi i otworów

Zasada autora (2026-12-27): żaden mebel ani pokój nie jest gotowy, dopóki nie przejdzie wszystkich testów. Warianty powstają dopiero z poprawionych modeli i przechodzą te same testy. Testy są sprawdzone na uwagach autora (`uwagi.json`): test, który nie widzi znanego błędu, poprawia się, zanim poprawi się mebel.

Kolejność (całość trwa ok. minuty):

1. `dump.py PLIK` dla A2, B2, C1, C2, D2, V2, W: części każdego mebla razem z tym, która linia je zbudowała.
2. `wszystko.sh` (`t_model.py`): przenikanie, przedmioty wbudowane w mebel, udawane pochylenie, podparcie, brak wnętrza, wymiary postaci, woda z kranu, ruch kół. Znaki szczególne modeli są w `karty.py`.
3. `pokoje.sh` (`t_pokoj.py`): kolizje, ściany, parapety, drzwi, okna, podparcie, dojście (promień 0,29 m), kierunek krzeseł, telefonów i mikrofonów, powtórki, sens rzeczy w pokoju, dywany.
4. `node zrzut-scian.cjs`, potem `t_otwory.py`: drzwi, okna i otwory. Na planie: wymiary, odległość od narożnika i sąsiedniego otworu, sufit, podłoga za progiem, zderzenia skrzydeł, meble na opasce. Na gotowej ścianie: nakładające się powierzchnie, opaska dookoła, listwy dochodzące do opaski, próg, prawdziwa klamka na wysokości 0,98–1,12 m, grubość skrzydła, półka okienka, widok za otworem.
5. `node obok.cjs wynik.png id,id kat=-32,150`: mebel obok postaci w tej samej skali, do oceny wzrokiem.
6. `zloz.py`: strona z listą błędów.

`B` to błąd, `U` to miejsce do obejrzenia.

## Czego skrypt nie widzi (oglądać wzrokiem)

Styl PRL/ZSRR i zgodność z postacią, sensowność kształtu, wzór zasłon taki jak na elewacji, płaskie obrazki zrobione bryłami, szerokość zakładki kołdry, dziwnie wygięte uchwyty. Lista pytań do każdego modelu: czy tak wyglądałoby to w PRL w latach 70. i 80.; czy sylwetka jest kanciasta, a cieniowanie miękkie; czy da się tego użyć; czy widać, do czego służy; czy tył i bok są zrobione tak samo dobrze jak przód.

Ścieżki w skryptach wskazują na katalog roboczy `/tmp/hotel`.
