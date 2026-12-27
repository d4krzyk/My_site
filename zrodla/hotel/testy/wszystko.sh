# wszystkie testy modeli naraz (4 procesy)
cd /tmp/hotel/test; export OMP_NUM_THREADS=1; P=../bl/v/bin/python
for f in A2 B2 C1 C2; do (timeout 100 $P t_model.py $f 2>&1 | tail -4) & done; wait; for f in D2 V2 W P1; do (timeout 100 $P t_model.py $f 2>&1 | tail -4) & done; wait
