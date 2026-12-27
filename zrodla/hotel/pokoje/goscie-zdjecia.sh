cd /tmp/claude-0/s/111232509825/scratchpad/tek
f(){ node pokaz-pokoj.cjs kon ../gp/$1.png $2 w=900 kol=3 kat=$3 zb=.9 2>&1 | tail -1; }
Q=(go_jeden,go_jeden_lazienka,go_jeden2,go_jeden2_lazienka,go_trzy,go_trzy_lazienka,go_cztery,go_cztery_lazienka,go_rodz_a go_rodz_a2,go_rodz_al,go_rodz_al2,go_rodz_b,go_rodz_bl,go_front_a,go_front_al,go_front_b,go_front_bl go_lewy,go_lewy_lazienka,go_lewy3,go_lewy3_lazienka,go_narozny,go_narozny_lazienka,go_wykusz,go_wykusz_p,go_wykusz_lazienka go_wykusz_d,go_vip,go_vip_tv,go_vip_s,go_vip_h,go_vip_g,go_vip_lazienka,prl_pokoj,prl_lazienka go_rw,go_rw_tv,go_rw_s,go_rw_d,go_rw_h,go_rw_lazienka)
for i in 0 1 2 3 4; do f a$i ${Q[$i]} 40 & f b$i ${Q[$i]} 220 & [ $((i%2)) = 1 ] && wait; done; wait
