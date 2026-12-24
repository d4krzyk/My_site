// parter (0) i pierwsze piętro (1). obr: 0 przód w −z, 90 w −x, 180 w +z, 270 w +x. Biurko i lada okienka: przód = strona siedzącego / obsługi; lada recepcji i baru: przód = strona gościa
const WYPA=(()=>{
const k=(w,d,h,o={})=>({w,d,h,...o}),U={uz:1},W={wsuw:1};
const KATALOG={
fotel:k(.86,.86,.84,U),stolik:k(.8,.8,.44),lampa_stojaca:k(.44,.44,1.64),
// hol i recepcja
a_lada_front:k(3.6,.73,1.13,U),a_lada_naroznik:k(1.3,1.3,1.13),a_lada_bok:k(1.24,.73,1.13,U),a_lada_koniec:k(.3,.73,1.13),a_pulpit_recepcji:k(3.6,.45,.76,U),a_tablica_kluczy:k(2.04,.34,1.87,{wisi:1}),a_szafka_recepcji:k(1.92,.34,.85,U),
a_krzeslo_obrotowe:k(.52,.52,.88,W),a_lampka:k(.34,.34,.55),a_telefon:k(.25,.2,.17),a_ksiega:k(.52,.34,.06),a_dzwonek:k(.1,.1,.08),a_kartoteka:k(.3,.34,.2),a_zegar:k(.9,.07,.9,{wisi:1}),
a_wozek_bagazowy:k(.6,1.05,1.7,U),a_walizka:k(.6,.22,.46),a_pulpit_portiera:k(.6,.5,1.15,U),a_dywan_okragly:k(3.5,3.5,.02,{plaski:1}),a_wycieraczka:k(2.8,1.8,.02,{plaski:1}),a_popielnica:k(.26,.26,.62),a_stojak_gazety:k(.8,.36,1.45,U),a_lawka:k(1.8,.55,.8,U),a_donica:k(.5,.5,1.6),a_tablica_pieter:k(.8,.06,1.1,{wisi:1}),a_kabina_tel:k(.9,.9,2.2,U),
// zaplecze gości
a_lada_okienka:k(1.6,.5,1,U),a_hoker:k(.4,.4,.92,W),a_krzeslo:k(.46,.5,.82,W),a_wieszak_plaszcze:k(2.2,.6,1.85,U),a_wieszak_stojacy:k(.46,.46,1.75),a_regal_kiosk:k(1.8,.35,2,U),a_regal_mag:k(1.8,.5,1.9,U),
a_sedes:k(.38,.66,.8,U),a_umywalka:k(.56,.46,.86,U),a_lustro:k(.5,.03,.7,{wisi:1}),a_pisuar:k(.36,.34,.62,{wisi:1,uz:1}),a_kosz:k(.28,.28,.5),
a_lada_baru:k(1.2,.6,1.1,U),a_kredens_baru:k(1.4,.4,2.1,U),a_kanapa:k(2.2,.72,.86,U),a_stolik_bar:k(.6,.6,.6),a_puf:k(.42,.42,.44,W),a_kasa:k(.4,.42,.38),a_ekspres:k(.6,.42,.5),
a_stanowisko_fryz:k(1.2,.4,2),a_fotel_fryz:k(.68,.95,1.05,{uz:2}),a_myjka:k(.62,1.15,.95,{uz:2}),a_suszarka:k(.66,.8,1.55,U),
a_biurko:k(1.4,.7,.75,U),a_biurko_szefa:k(1.8,.85,.76,U),a_szafa_akt:k(1,.45,1.9,U),a_sejf:k(.8,.7,1.35,U),a_centrala:k(1.2,.6,1.45,U),a_maszyna:k(.4,.36,.18),a_lampa_biurkowa:k(.2,.32,.42),a_papiery:k(.3,.24,.05),
a_stolik_kaw:k(.8,.8,.75,{uz:2}),a_witryna:k(1.2,.6,1.3,U),
a_kuchnia:k(2.4,.8,.9,U),a_okap:k(2.6,1,1.29),a_garnek:k(.36,.3,.26),a_stol_rob:k(1.6,.65,.9,U),a_zlew:k(1.4,.65,1.1,U),a_lodowka:k(.8,.7,1.9,U),a_chlodnia:k(2.4,2.4,2.3,U),a_regal_spiz:k(1.2,.45,1.9,U),a_waga:k(.6,.8,1.1,U),a_skrzynki:k(.6,.4,.84),a_wozek_plat:k(.6,1,.95,U),
a_zsyp:k(.7,.5,3.3,U),a_zlew_gosp:k(.6,.5,.95,U),a_wozek_sprz:k(.5,.9,1.05,U),
// pierwsze piętro
a_podium:k(6.4,2.2,.15,{plaski:1}),a_stol_prez:k(4.2,.7,.76),a_mownica:k(.6,.5,1.15),a_ekran:k(3,.1,1.8,{wisi:1}),a_rzutnik:k(.55,.8,1.15,{uz:2}),
a_bilard:k(1.55,2.8,.82,{uz:2}),a_lampa_bilard:k(.5,1.9,1.64),a_stojak_kije:k(1,.12,1.6,{wisi:1,uz:1}),a_stol_brydz:k(.9,.9,.74,{uz:2}),a_komoda:k(.9,.42,.85,U),
a_regal_ksiazki:k(1,.35,2.1,U),a_stol_czyt:k(1.6,.9,.76,{uz:2}),a_kozetka:k(2,.7,.75,U),a_szafka_lek:k(.8,.4,1.7,U),a_waga_lek:k(.4,.55,1.45,U),a_stolik_zab:k(.6,.42,.85,U),
a_regal_posciel:k(1.2,.45,2,U),a_stos_krzesel:k(.5,.62,1.35),a_stos_stolow:k(1.8,.6,1.1,U)};
const m=(id,x,z,obr=0,y=0)=>({id,x:+x.toFixed(3),z:+z.toFixed(3),y,obr});
// krzesła dookoła stołu; r = odległość środka krzesła od środka stołu, S = strony (g od −z, d od +z, l od −x, p od +x)
const kr=(x,z,r,S='gdlp',id='a_krzeslo')=>[...S].map(s=>s==='g'?m(id,x,z-r,180):s==='d'?m(id,x,z+r,0):s==='l'?m(id,x-r,z,270):m(id,x+r,z,90));
const stol=(id,x,z,r,S)=>[m(id,x,z),...kr(x,z,r,S)];
// biurko z krzesłem: obr = strona siedzącego; na blacie lampka, telefon albo maszyna i papiery
const biuro=(x,z,o,{id='a_biurko',tel=1,masz=0,h=.75,d=.35}={})=>{ const a=o*Math.PI/180,p=(u,v)=>[x+u*Math.cos(a)+v*Math.sin(a),z-u*Math.sin(a)+v*Math.cos(a)],f=(i,u,v,q=0)=>m(i,...p(u,v),(o+q)%360,h); return [m(id,x,z,o),m('a_krzeslo_obrotowe',...p(0,-d-.3),(o+180)%360),f('a_lampa_biurkowa',.55,.12),...(tel?[f('a_telefon',-.5,.12)]:[]),...(masz?[f('a_maszyna',0,-.02)]:[f('a_papiery',.05,-.08)])]; };
const wc=(z,s)=>z.map(q=>m('a_sedes',.75,q,270));
const myc=(X,z,o)=>X.flatMap(x=>[m('a_umywalka',x,z+(o?.235:-.235),o),m('a_lustro',x,z+(o?.02:-.02),o,1.15)]);
const UKLAD={
0:[
 // przedsionek i hol
 m('a_wycieraczka',12.5,1.75),
 m('a_lada_front',15.465,8.8,90),m('a_lada_naroznik',15.75,6.35,0),m('a_lada_naroznik',15.75,11.25,90),m('a_lada_bok',17.02,6.065,0),m('a_lada_koniec',16.55,11.535,180),
 m('a_pulpit_recepcji',16.055,8.8,270),m('a_krzeslo_obrotowe',16.32,7.9,90),m('a_krzeslo_obrotowe',16.32,9.7,90),
 m('a_szafka_recepcji',17.475,8.8,90),m('a_tablica_kluczy',17.475,8.8,90,1.15),m('a_zegar',17.61,8.8,90,4.3),
 m('a_lampka',15.45,7.25,90,1.13),m('a_lampka',15.45,10.35,90,1.13),m('a_dzwonek',15.3,8.8,90,1.13),m('a_ksiega',15.42,8.1,90,1.13),m('a_telefon',15.4,9.6,90,1.13),
 m('a_telefon',16,7.35,270,.76),m('a_kartoteka',16,8.6,270,.76),m('a_kartoteka',16,9.0,270,.76),m('a_telefon',16,10.2,270,.76),
 m('a_dywan_okragly',10.4,8.8),m('stolik',10.4,8.8),m('fotel',9.3,7.75,225),m('fotel',11.5,7.75,135),m('fotel',9.3,9.85,315),m('fotel',11.5,9.85,45),m('lampa_stojaca',8.8,8.8),
 m('a_pulpit_portiera',10.35,3.95,270),m('a_wozek_bagazowy',9.1,.9,180),m('a_wozek_bagazowy',9.95,.9,180),m('a_lawka',15.55,.6,180),m('a_donica',7.75,.7),m('a_donica',17.25,.7),m('a_donica',17.3,5.2),m('a_donica',7.75,11.7),m('a_stojak_gazety',7.56,7.85,270),
 // pasaż i hol wind
 m('a_lawka',17.36,19.25,90),m('a_donica',17.35,20.42),m('a_lawka',17.36,21.58,90),m('a_lawka',7.65,21.3,270),
 ...[3.2,4.1,5].map(x=>m('a_kabina_tel',x,23.19,180)),m('a_donica',.72,26.2),m('a_lawka',7.35,29.4,0),m('a_donica',10.38,29.4),m('a_tablica_pieter',3.2,29.66,0,1.1),
 // szatnia
 m('a_lada_okienka',6.79,1.65,90),...[.65,2.3,3.95].flatMap(z=>[1.7,4].map(x=>m('a_wieszak_plaszcze',x,z,z>3?0:180))),m('a_krzeslo',6.7,.65,180),
 // kiosk
 m('a_lada_okienka',6.79,6.4,90),m('a_hoker',6.35,6.4,270),...[2.75,4.6].map(x=>m('a_regal_kiosk',x,4.66,180)),...[3.1,5.1].map(x=>m('a_regal_kiosk',x,7.14,0)),m('a_regal_mag',.66,5.9,270),m('a_skrzynki',1.5,4.75,180),m('a_kasa',6.75,7.06,90,1),
 // toalety: damska, męska
 ...wc([7.9,8.73,9.54,10.47,11.3,12.1]),...myc([3.2,4.1],7.475,180),m('a_kosz',4.55,7.68),m('a_puf',3.7,9.65),...myc([3.2,4.1],10.06,180),m('a_kosz',4.55,10.25),m('a_pisuar',3.1,12.35,0,.45),m('a_pisuar',3.9,12.35,0,.45),
 // bar nocny
 ...[14.2,15.4,16.6].map(z=>m('a_lada_baru',2.05,z,270)),m('a_kredens_baru',.61,14.7,270),m('a_kredens_baru',.61,16.1,270),...[13.96,14.68,15.4,16.12,16.84].map(z=>m('a_hoker',2.62,z,90)),m('a_kasa',1.95,16.8,90,1.1),
 m('a_kanapa',4.9,13.05,180),m('a_kanapa',4.9,17.95,0),...[4.15,5.65].flatMap(x=>[m('a_stolik_bar',x,13.76),m('a_puf',x,14.32),m('a_stolik_bar',x,17.24),m('a_puf',x,16.68)]),m('lampa_stojaca',6.6,13),m('lampa_stojaca',6.6,18),
 // fryzjer
 ...[1.9,3.6,5.3].flatMap(x=>[m('a_stanowisko_fryz',x,22.27,0),m('a_fotel_fryz',x,21.25,180)]),m('a_myjka',.99,19.3,270),m('a_suszarka',2.5,18.9,180),m('a_lawka',4.3,18.77,180),m('a_wieszak_stojacy',5.7,18.75),
 // wymiana walut i kasa pancerna
 m('a_lada_okienka',18.21,2.1,270),m('a_hoker',18.64,2.1,90),...biuro(20,.67,180),m('a_szafa_akt',21.26,1.8,90),m('a_szafa_akt',21.26,2.8,90),
 m('a_sejf',22.4,.67,180),m('a_sejf',23.3,.67,180),m('a_szafa_akt',24.2,.55,180),...biuro(24.43,2.5,90,{tel:0}),
 // biuro recepcji z centralą telefoniczną, kierownik zmiany
 m('a_centrala',21.7,6.09,180),m('a_krzeslo_obrotowe',21.7,6.75,0),...biuro(23.12,6.65,270,{masz:1}),m('a_szafa_akt',20.2,8.39,0),m('a_szafa_akt',21.2,8.39,0),m('a_wieszak_stojacy',18.3,8.3),
 ...biuro(22.85,10.75,270,{id:'a_biurko_szefa',h:.76,d:.42}),m('a_krzeslo',22.05,10.45,270),m('a_krzeslo',22.05,11.1,270),m('a_kanapa',20.05,9.15,180),m('a_szafa_akt',20.6,12.27,0),m('a_szafa_akt',21.6,12.27,0),m('a_wieszak_stojacy',18.3,12.2),
 // kawiarnia
 ...[21,23.6].flatMap(x=>[13.6,15.95,18.3].flatMap(z=>stol('a_stolik_kaw',x,z,.6))),...stol('a_stolik_kaw',18.4,18.2,.6,'gd'),m('a_donica',18.3,13.05),
 m('a_lada_baru',19.8,20.6,0),m('a_lada_baru',21,20.6,0),m('a_witryna',22.2,20.6,0),m('a_kredens_baru',20.1,22.29,0),m('a_kredens_baru',21.5,22.29,0),m('a_ekspres',19.6,20.68,180,1.1),m('a_kasa',21.2,20.65,180,1.1),
 // kuchnia
 m('a_kuchnia',21.1,24.95,0),m('a_okap',21.1,25,0,2.05),m('a_stol_rob',20.7,25.68,180),m('a_zlew',24.46,25.2,90),m('a_garnek',20.4,24.9,0,.9),m('a_garnek',21.5,24.75,0,.9),m('a_lodowka',18.4,23.06,180),m('a_lodowka',19.25,23.06,180),m('a_stol_rob',21.9,23.03,180),...[19.4,21.1,22.8].map(x=>m('a_stol_rob',x,27.58,0)),m('a_kosz',24.5,27.6),m('a_skrzynki',24.45,26.5,90),
 // spiżarnia z chłodnią, przyjęcie dostaw, korytarz
 m('a_chlodnia',23.58,29.35,90),...[19.6,20.85].flatMap(x=>[m('a_regal_spiz',x,30.39,0),m('a_regal_spiz',x,28.31,180)]),
 m('a_waga',19.4,31.25,180),m('a_skrzynki',20.5,31.05,180),m('a_skrzynki',21.2,31.05,180),m('a_regal_spiz',19.6,33.06,0),m('a_regal_spiz',20.85,33.06,0),...biuro(23.3,32.94,0),
 m('a_wozek_plat',14.9,30.9,180),m('a_skrzynki',14.75,29.1,270),m('a_skrzynki',14.75,29.75,270),
 // bagażownia, sprzątanie
 m('a_regal_mag',.66,31.1,270),m('a_regal_mag',4.2,33.04,0),m('a_regal_mag',6.05,33.04,0),m('a_regal_mag',7.74,32,90),...biuro(6.8,30.27,180,{tel:0}),m('a_wozek_bagazowy',2.6,30.6,0),m('a_walizka',3.45,30.1,180),
 m('a_zsyp',10.4,32.85,90),m('a_zlew_gosp',10.4,31.3,90),m('a_regal_spiz',8.43,31,270),m('a_wozek_sprz',8.5,32.8,0)],
1:[
 // sala konferencyjna
 m('a_podium',11.7,13.85),m('a_ekran',11.7,12.79,180,1.35),m('a_stol_prez',11.7,14.25,0,.15),...[-1.6,-.8,0,.8,1.6].map(d=>m('a_krzeslo',11.7+d,13.65,180,.15)),m('a_mownica',9,14.4,0,.15),
 ...[16.3,17.2,18.1,19,19.9,20.8].flatMap(z=>[0,1,2,3,4].flatMap(i=>[m('a_krzeslo',8.72+i*.54,z,0),m('a_krzeslo',12.52+i*.54,z,0)])),m('a_rzutnik',11.7,21.75,0),m('a_donica',8.5,22.15),m('a_donica',15.4,22.15),
 // bilard z barkiem
 m('a_bilard',3.4,3.05),m('a_lampa_bilard',3.4,3.05,0,1.7),m('a_bilard',3.4,7.2),m('a_lampa_bilard',3.4,7.2,0,1.7),m('a_stojak_kije',.47,5.1,270,.35),m('fotel',6.6,4.1,90),m('stolik',6.6,5.1),m('fotel',6.6,6.1,90),m('a_lawka',6.78,1.9,90),
 m('a_lada_baru',2.05,10.3,270),m('a_lada_baru',2.05,11.5,270),m('a_kredens_baru',.61,10.9,270),...[10.1,10.9,11.7].map(z=>m('a_hoker',2.62,z,90)),m('a_stolik_bar',5.1,10.3),m('a_puf',5.1,9.75),m('a_puf',5.1,10.85),
 // brydż
 ...[1.5,3.9].flatMap(x=>[13.65,16.35].flatMap(z=>stol('a_stol_brydz',x,z,.65))),m('a_komoda',.62,15,270),m('lampa_stojaca',5.55,13),
 // toalety
 ...wc([17.9,18.7,19.55,20.48,21.3,22.1]),...myc([3.4,4.3],17.475,180),m('a_kosz',4.8,17.67),...myc([3.4,4.3],20.06,180),m('a_kosz',4.8,20.25),m('a_pisuar',3.3,22.3,0,.45),m('a_pisuar',4.1,22.3,0,.45),
 // dyrektor
 ...biuro(22.3,2.1,0,{id:'a_biurko_szefa',h:.76,d:.42}),m('a_krzeslo',21.9,2.95,0),m('a_krzeslo',22.7,2.95,0),m('a_szafa_akt',18.14,1.4,270),m('a_szafa_akt',18.14,2.4,270),m('a_komoda',18.12,3.8,270),m('fotel',22.8,4.85,270),m('fotel',24.35,3.4,180),m('stolik',24.35,4.95),
 m('a_lawka',18.19,9.8,270),m('a_donica',18.2,6.1),
 // sekretariat, księgowość
 ...biuro(22.5,8,270,{masz:1}),...biuro(22.5,10.2,270,{masz:1}),m('a_szafa_akt',19.82,9.4,270),m('a_szafa_akt',19.82,10.4,270),m('a_krzeslo',22.3,6.05,180),m('a_krzeslo',22.9,6.05,180),m('a_wieszak_stojacy',24.4,6.15),
 ...biuro(22.5,13.4,90),...biuro(23.2,13.4,270,{tel:0}),m('a_szafa_akt',20.8,12.09,180),m('a_szafa_akt',20.8,14.53,0),
 // biblioteka
 ...[0,1,2,3,4,5].map(i=>m('a_regal_ksiazki',18.45+i,15.12,180)),...[0,1,2,3].map(i=>m('a_regal_ksiazki',18.45+i,20.73,0)),...[21,23.3].flatMap(x=>[m('a_stol_czyt',x,17.6),...[-.4,.4].flatMap(d=>kr(x+d,17.6,.65,'gd')),m('a_lampa_biurkowa',x,17.6,0,.76)]),...biuro(19.35,18.9,180,{tel:0}),m('fotel',22.75,20.4,0),m('lampa_stojaca',23.42,20.6),m('fotel',24.09,20.4,0),
 // lekarz i gabinet zabiegowy
 ...biuro(22.6,22.56,270),m('a_krzeslo',21.9,22.56,270),m('a_kozetka',20.1,21.45,180),m('a_waga_lek',18.35,21.4,180),m('a_szafka_lek',19.5,23.78,0),...myc([23.4],23.995,0),m('a_kosz',22.9,23.8),
 m('a_kozetka',21.3,26.7,0),m('a_stolik_zab',22.8,26.84,0),m('a_szafka_lek',23.7,26.86,0),m('a_umywalka',24.55,26.3,90),m('a_lustro',24.78,26.3,90,1.15),m('a_krzeslo',19.6,24.45,180),m('a_szafka_lek',19.4,26.86,0),
 // kierowniczka pięter z magazynem pościeli
 ...biuro(22.6,28.7,270),m('a_krzeslo',21.9,28.7,270),...[18.75,19.95,21.15].map(x=>m('a_regal_posciel',x,33.06,0)),m('a_regal_posciel',18.14,30.6,270),m('a_regal_posciel',18.14,31.8,270),m('a_stol_czyt',22.6,31.2),m('a_szafa_akt',20,27.47,180),
 // hol wind, kącik, magazyn krzeseł, pokojowe
 m('a_donica',.72,26.2),m('a_lawka',7.35,29.4,0),m('a_donica',10.38,29.4),m('a_lawka',10.4,22.99,180),m('a_lawka',13.4,22.99,180),m('a_tablica_pieter',3.2,29.66,0,1.1),
 m('fotel',14.97,29.8,270),m('stolik',14.97,30.75),m('fotel',14.97,31.7,270),
 ...[.72,1.32,1.92,2.52,3.12,3.72].flatMap(x=>[m('a_stos_krzesel',x,32.95,0),m('a_stos_krzesel',x,32.25,0)]),m('a_stos_stolow',7.68,32,90),
 m('a_zsyp',10.4,32.85,90),m('a_regal_posciel',8.43,30.9,270),m('a_wozek_sprz',8.5,32.8,0)]};
return {KATALOG,UKLAD};})();

/* mebel idzie za ścianką 8,1 -> 7,79 */;{const K=WYPA.KATALOG,U=WYPA.UKLAD;for(const n in U)U[n].forEach(m=>{if(m.z>29.9&&m.z<33.3&&m.x>7&&m.x<8.7){ if(/_wc$/.test(m.id)) m.x=7.19; else if(m.id==='c_umywalka'){ m.x=7.4; m.z=33.06; m.obr=0; } else if(m.x>7.6) m.x=+(m.x-.31).toFixed(3); } if(m.id==='b_plafon'&&m.x===7.3&&m.z===31.5) m.x=7.19; }); }