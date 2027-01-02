cd /tmp/hotel/test; export OMP_NUM_THREADS=1; for i in 0 1 2 3; do (timeout 110 ../bl/v/bin/python t_pokoj.py $i/4 2>&1 | tail -4) & done; wait
