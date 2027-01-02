# całość po symulacji; etapy liczą się równolegle
P=v/bin/python; set -eo pipefail
case $1 in
1) $P siatka.py; $P siatka2.py | cut -c1-500; $P zielen.py; $P lic.py; $P atlas.py A;;
2) (for c in 0 1 2 3; do $P atlas.py W $c 4 & done; wait);;
3) ($P atlas.py L A & $P atlas.py L B & wait);;
4) $P atlas.py O; $P atlas.py Z;;
esac
