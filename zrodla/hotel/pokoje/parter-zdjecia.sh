cd /tmp/claude-0/s/111232509825/scratchpad/tek
f(){ node pokaz-pokoj.cjs kon ../gpar/$1.png $2 w=900 kol=3 kat=$3 zb=.9 2>&1 | tail -1; }
Q=(szatnia,kiosk,kasa wymiana,biuro,kierownik bar,kawiarnia,kuchnia_b fryzjer,wc_m,wc_k)
for i in 0 1 2 3; do f a$i ${Q[$i]} 40 & f b$i ${Q[$i]} 220 & [ $((i%2)) = 1 ] && wait; done; wait
