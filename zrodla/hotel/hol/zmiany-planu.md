# Zmiany planu parteru: drzwi i okienka (2026-12-24)

Układ planu: x w prawo, z w głąb, metry. Wymiary drzwi **w świetle po wykończeniu**; dziura w murze jest z każdej strony (i u góry) o 3 cm większa, futryna ma 6,5 cm widocznej szerokości. Kod: `zm2.py` (nakładany na `hol.py` po `zm.py`).

Drzwi w holu, pasażu i korytarzu mają teraz **2,25 m wysokości**.

| Miejsce | Było | Jest |
|---|---|---|
| Szatnia, okienko, ściana x = 7,2 | z 1,20–3,00 | z **1,00–2,30**, y 1,00–2,40 |
| Szatnia, drzwi, x = 7,2 | z 3,20–4,15 | z **3,065–4,015** |
| Kiosk, okienko, x = 7,2 | z 5,05–6,10 | z **5,35–6,85**, y 1,00–2,40 |
| Kiosk, drzwi do holu, x = 7,2 | z 6,30–7,25 | **usunięte** |
| Kiosk, drzwi z szatni, ściana z = 4,4 | brak | x **5,70–6,65**, wys. 2,10 |
| Toalety, drzwi, x = 7,2 | z 9,55–10,50 | bez zmian, wys. 2,25 |
| Biuro recepcji, x = 17,8 | z 6,40–7,30 | z **6,565–7,515** |
| Kierownik, x = 17,8 | z 10,30–11,20 | z **10,085–11,035** |
| Fryzjer (pasaż), x = 7,2 | z 18,85–19,80 | bez zmian, wys. 2,25 |
| Dwuskrzydłowe na schody, z = 26,9 | x 11,90–13,30, wys. 2,20 | x **11,95–13,25** |
| Dwuskrzydłowe w korytarzu, z = 29,8 | x 4,40–5,70 | bez zmian, wys. 2,25 |
| Pojedyncze w korytarzu, z = 29,8 | x 9,00–9,95 | bez zmian, wys. 2,25 |
| Korytarz dostaw, x = 14,4 | z 24,60–25,55 | bez zmian, wys. 2,25 |

Okienko wymiany walut (x = 17,8, z 1,20–3,00) bez zmian.

## Meble

- Tablica na klucze: z 7,89–9,71 (7 kolumn zamiast 8), z gzymsem 7,78–9,82. Wcześniej dotykała futryn.
- `a_szafka_recepcji` (17,475; 8,8): szerokość 1,92 zamiast 2,40.
- Rośliny przy froncie: (7,76; 0,62) i (17,24; 0,62), skala 0,92.
- Do poprawienia w planie: w kiosku regały `a_regal_kiosk` przy z = 4,66 i `a_skrzynki`, `a_kasa` przy tej samej ścianie muszą zostawić wolne przejście przy nowych drzwiach (x 5,70–6,65); `a_lada_okienka` w kiosku ma środek w z = 6,10. W szatni lada przy okienku ma środek w z = 1,65, a wieszaki zostawiają dojście do drzwi kiosku.

## Odstępy (między zewnętrznymi krawędziami ram)

Szatnia: okienko–drzwi 0,61; drzwi–pilaster 0,17. Kiosk: pilaster–okienko 0,39. Recepcja: drzwi–tablica 0,20 z obu stron, lada–drzwi biura 0,07. Reszta drzwi co najmniej 0,28 od pilastra.
