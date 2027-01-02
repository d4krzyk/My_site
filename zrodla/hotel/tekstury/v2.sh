# bash v2.sh id…: eksport V2 w czterech procesach naraz -> pr-V2/V2-*.json
cd /tmp/hotel/tek; export OMP_NUM_THREADS=1; ids="${@:-$(cat v2ids.txt)}"; for i in 0 1 2 3; do ../bl/v/bin/python eksport.py V2 -o pr-V2 -c $i/4 $ids > z/v2-$i.txt 2>&1 & done; wait; cat z/v2-?.txt | grep -v "^V2" | cut -c1-600
