# Testy kontrolne mebli, pokoi i otworów

Zasada autora (2026-12-27): żaden mebel ani pokój nie jest gotowy, dopóki nie przejdzie wszystkich testów. Warianty powstają dopiero z poprawionych modeli i przechodzą te same testy. Testy są sprawdzone na uwagach autora (`uwagi.json`): test, który nie widzi znanego błędu, poprawia się, zanim poprawi się mebel.

Kolejność (całość trwa ok. minuty):

1. `dump.py PLIK` dla A2, B2, C1, C2, D2, V2, W, P1: części każdego mebla razem z tym, która linia je zbudowała.
2. `wszystko.sh` (`t_model.py`): przenikanie, przedmioty wbudowane w mebel, udawane pochylenie, podparcie, brak wnętrza, wymiary postaci, woda z kranu, ruch kół. Znaki szczególne modeli są w `karty.py`.
3. `pokoje.sh` (`t_pokoj.py`): kolizje, ściany, parapety, drzwi, okna, podparcie, dojście (promień 0,29 m), kierunek krzeseł, telefonów i mikrofonów, powtórki, sens rzeczy w pokoju, dywany.
4. `node zrzut-scian.cjs`, potem `t_otwory.py`: drzwi, okna i otwory. Na planie: wymiary, odległość od narożnika i sąsiedniego otworu, sufit, podłoga za progiem, zderzenia skrzydeł, meble na opasce. Na gotowej ścianie: nakładające się powierzchnie, opaska dookoła, listwy dochodzące do opaski, próg, prawdziwa klamka na wysokości 0,98–1,12 m, grubość skrzydła, półka okienka, widok za otworem.
5. `node obok.cjs wynik.png id,id kat=-32,150`: mebel obok postaci w tej samej skali, do oceny wzrokiem.
6. `zloz.py`: strona z listą błędów.

`B` to błąd, `U` to miejsce do obejrzenia.

Zmiany po uwagach autora (2026-12-27):
- „Coś stoi na stałe”: test zgłasza każdą grupę małych części, która dotyka mebla tylko od spodu, także bez nazwy. To pozycje `U` do obejrzenia, bo trafia też w krany i pokrętła. Z 29 przeoczonych rzeczy widzi 20; pozostałe (ubrania na wieszaku, sztućce w koszu, deska, linijka, mop) nadal trzeba wyłapać wzrokiem.
- „Brak wnętrza” dotyczy tylko rzeczy z listy `GLEBIA` w `karty.py`; reszcie wystarczy malowana kratka.
- Okno w gładkim, otynkowanym wgłębieniu z parapetem nie musi mieć opaski.
- `t_pokoj.py 0/1 '^prl' mapa` sprawdza wybrane pokoje i rysuje mapę dojścia; `PROBA=20.47` bierze książki tylko z jednego regału (x), bo jest ich ponad tysiąc.

Zmiany po uwagach autora (2026-12-28):
- `t_pokoj.py`, E4: do każdego krzesła, fotela, sofy, loży, leżaka i hokera musi dać się dojść od drzwi. `B` „nie da się usiąść”: nawet bokiem (36 cm). `U` „siada się bokiem”: postać musi się przecisnąć (będzie miała taką animację), przy zwykłym dojściu na 60 cm nie.
- E5: wnęka albo uskok ściany o szerokości 13–30 cm.
- `restauracja.sh` puszcza dowolną grupę pokoi: `TAG=x bash restauracja.sh '^r_' 3`.

## Czego skrypt nie widzi (oglądać wzrokiem)

Styl PRL/ZSRR i zgodność z postacią, sensowność kształtu, wzór zasłon taki jak na elewacji, płaskie obrazki zrobione bryłami, szerokość zakładki kołdry, dziwnie wygięte uchwyty. Lista pytań do każdego modelu: czy tak wyglądałoby to w PRL w latach 70. i 80.; czy sylwetka jest kanciasta, a cieniowanie miękkie; czy da się tego użyć; czy widać, do czego służy; czy tył i bok są zrobione tak samo dobrze jak przód.

Ścieżki w skryptach wskazują na katalog roboczy `/tmp/hotel`.
