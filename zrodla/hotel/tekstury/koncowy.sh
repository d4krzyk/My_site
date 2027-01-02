# końcowy eksport części: bash koncowy.sh PLIK… -> kon/PLIK.bin/.json, log w z/kon-PLIK.txt
cd /tmp/hotel/tek; for f in "$@"; do ids=$(python3 -c "import json;print(' '.join(json.load(open('kon/$f.json'))))"); ../bl/v/bin/python eksport.py $f -o kon $ids > z/kon-$f.txt 2>&1 & done; wait; cd ../meb2; for f in "$@"; do tail -n1 ../tek/z/kon-$f.txt; grep '!!!' ../tek/z/kon-$f.txt; done
