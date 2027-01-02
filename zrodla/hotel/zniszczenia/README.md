# Szkic zniszczeń z zewnątrz

Autor przyjął ten szkic (2027-01-01). Gotowy model jest w `model/`.

Drugi szkic do oceny: oś czasu (cały hotel, para, gaz, 50 lat), średnia wyrwa w narożniku (wybór autora) i zniszczenia wyższych pięter. To szkic, nie gotowy model.

- `rana.js`: kształt wszystkich wyrw jako funkcja (ten sam wzór w shaderze i w JS: po zmianie jednego zmienić drugi), `PLYTY` to odpadłe płyty ścian, `PASY` to brakujące kawałki pasa.
- `ruina.js`: pokoje widoczne w wyrwach z prawdziwego planu (`plan.json` i `meble.json`, wyciągi z `../model/`), pręty, gruz (`zniszcz`), pnącza i trawa (`zielen`), okna po 50 latach (`oknaStare`), pas okien między windami (`szpros`), sypiący się tynk (`syp`).
- `silnik.js`: silnik z `../podglad/` z wycinaniem wyrw, zaciekami, opadającą łąką i pułapem chmur.
- `index.html`: widoki; `KAD` to pierwszy i trzeci kadr łąki z `public/krzyk/nugis/laka.html` przeliczone na układ hotelu. W trzecim kamera stoi dalej niż w grze, bo hotel jest szerszy od obecnej wieży, a mgła w pierwszym jest trochę słabsza.

Reszta plików (three.js, modele, tekstury, `czesci.js`, `wzory.js`, `zabawka.js`, `okna.json`) jest z `../podglad/` i `../elewacja/`.
