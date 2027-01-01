# całość po symulacji: siatka -> światło -> zapis -> wyrwy
set -e
v/bin/python siatka2.py | grep -v "{'s-"; (for c in 0 1 2; do ../bl/v/bin/python cien_r.py $c 3 >/dev/null & done; wait); v/bin/python zapisz.py ../ruina4; v/bin/python lic.py
