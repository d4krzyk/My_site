cd /tmp/claude-0/s/111232509825/scratchpad/tek
f(){ node pokaz-pokoj.cjs kon ../gpi/$1.png $2 w=900 kol=3 kat=$3 zb=.9 2>&1 | tail -1; }
Q=(p_klub p_bibl p_konf p_hol,p_brydz p_dyrektor,p_ksieg p_biuro,p_kor p_lekarz,p_zabieg p_pokojowe,p_magazyn p_wc_k,p_wc_m,p_sprz d_reczniki,d_wc_m,d_wc_k)
n=0; for i in ${N:-0 1 2 3 4 5 6 7 8 9}; do f a$i ${Q[$i]} 40 & f b$i ${Q[$i]} 220 & [ $((++n%2)) = 0 ] && wait; done; wait
for z in 'a 40' 'b 220'; do set -- $z; node pokaz-pokoj.cjs kon ../gpi/dach-$1.png d_dach w=4800 kol=1 kat=$2 zb=1.0 2>&1 | tail -1; done
