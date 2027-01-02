# po siatka2.py: dalsza część całości
P=v/bin/python; rm -f l?.txt; (until grep -q "^KON" k1.txt; do sleep 1; done; grep -q "^KON 0" k1.txt && $P zielen.py && $P lic.py && $P atlas.py A) > l1.txt 2>&1 || { echo KONIEC ZLE 1 > l4.txt; exit; }
for e in 2 3 4; do bash calosc.sh $e > l$e.txt 2>&1 || { echo KONIEC ZLE $e >> l4.txt; exit; }; done; echo KONIEC 0 >> l4.txt
