#!/bin/bash
# bash wszystko.sh          : całość (bryła z wejściem, tekstury, UV i światło, trzy wersje dalekie, webp, próbka starości, pomiar), ok. 10 min
# bash wszystko.sh tekstury : bez składania bryły (model/hotel.blend zostaje)
cd "$(dirname "$0")"; P=../../v/bin/python; export OMP_NUM_THREADS=3
[ "$1" = tekstury ] || (cd model && ../$P bryla.py && ../$P czesci.py bez && ../$P sprawdz.py) > model/rob/calosc.log 2>&1
(cd biala-tekstury && ../$P tekstury.py plyty beton deski taras stopnie kamien reszta) && ZESTAW=biala $P tekstury_h.py && ZESTAW=biala $P teksturuj.py | grep 'glb\|strefy'
for z in czysta morska ceglasta biala; do ZESTAW=$z $P dalej.py | grep 'glb\|gęstość'; ZESTAW=$z $P -c "import eksport;eksport.webp('./','t-$z')" | tail -1; done
rm -rf t; mkdir t; cp t-biala/*.webp t/; $P stara.py; $P sprawdz_uv.py > sprawdz_uv.txt; tail -3 sprawdz_uv.txt
