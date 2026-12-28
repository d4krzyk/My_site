cd /tmp/claude-0/s/111232509825/scratchpad/tek
f(){ node pokaz-pokoj.cjs kon ../gre/$1.png $2 w=${4:-900} kol=${5:-3} kat=$3 zb=${6:-.9} 2>&1 | tail -1; }
Q=(r_gab1,r_gab2 r_gab3,r_gab4 r_bufet,r_bar_w r_bar_k,r_bufet_b r_salon,r_wino r_wc_m,r_wc_k)
n=0; for i in ${N:-0 1 2 3 4 5}; do f a$i ${Q[$i]} 40 & f b$i ${Q[$i]} 220 & [ $((++n%2)) = 0 ] && wait; done; wait
[ -n "$D" ] && for r in $D; do f d-$r-a $r 40 2400 1 1.05 & f d-$r-b $r 220 2400 1 1.05 & wait; done
