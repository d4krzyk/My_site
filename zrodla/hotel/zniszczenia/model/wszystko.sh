rm -f l?.txt; for e in 1 2 3 4; do bash calosc.sh $e > l$e.txt 2>&1 || { echo KONIEC ZLE $e >> l4.txt; exit; }; done; echo KONIEC 0 >> l4.txt
