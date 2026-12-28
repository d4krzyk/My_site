cd /tmp/claude-0/s/111232509825/scratchpad/tek
f(){ node pokaz-pokoj.cjs kon ../gpar/$1.png $2 w=900 kol=3 kat=$3 zb=.9 2>&1 | tail -1; }
Q=(szatnia,kiosk,kasa wymiana,biuro,kierownik bar,kawiarnia,kuchnia_b fryzjer,wc_m,wc_k wc_p,bagaz,sprzatanie dostawy,spizarnia,przyjecie schody,winda_1,winda_2)
n=0; for i in ${N:-0 1 2 3 4 5 6}; do f a$i ${Q[$i]} 40 & f b$i ${Q[$i]} 220 & [ $((++n%2)) = 0 ] && wait; done; wait
