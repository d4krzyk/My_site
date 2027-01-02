// RESZTA POKOI (wersja 4, 2026-12-26) według ZASADY.md. Układ lokalny pola: u od korytarza do okna, v od ściany przy drzwiach do ściany łazienki
const krz=(x,z,o)=>p('b_krzeslo',x,z,o);
const lam=(x,z,y)=>p('b_lampka',x,z,0,y);
const lazM=V=>{ p('b_wanna',.37,V-.82,270); umy(1.36,V,0); W('b_wc',1.98,V,0); p('b_dywanik',1.15,V-.95,90); W('b_recznik',.37,V,0,1.3); };
// jednoosobowy: płaszcz przy drzwiach, szafa po drodze, łóżko wzdłuż ściany łazienki, biurko i fotel przy oknie
const jeden=i=>pole(i,V=>{ lazM(V); W('b_wieszak',.95,0,180,1.6); W('b_lustro_d',1.85,0,180,.2); M5('b_szafa',3.5,0,180);
 G(2.25,V-.53,270,0,()=>M5('b_lozko1',0,0)); G(2.25,V-1.24,270,0,()=>M5('b_nocny',0,0)); lam(2.5,V-1.24,.5);
 M5('b_biurko',4.66,0,180); krz(4.66,.75,0); lam(4.28,.25,.75); p('b_telefon',5.04,.25,0,.75); W('b_lustro',4.66,0,180,1.2);
 M5('fotel',6.4,0,180); p('b_stolik_m',5.59,.33); lam(5.59,.33,.5); G(6.9,V-.42,90,0,()=>{ M5('b_szafka_tv',0,0); p('b_tv',0,-.28,0,.72); }); dyw(6.0,1.25,1.7,1.3); });
// dwuosobowy: dwa łóżka stopami do siebie wzdłuż jednej ściany, naprzeciw pośrodku telewizor, stolik na dwoje przy oknie
const dwoje=i=>pole(i,V=>{ lazM(V); W('b_wieszak',.95,0,180,1.6); W('b_lustro_d',1.85,0,180,.2); M5('b_szafa',3.47,0,180);
 for(const [u,o] of [[2.25,270],[6.9,90]]){ G(u,V-.53,o,0,()=>M5('b_lozko1',0,0)); G(u,V-1.24,o,0,()=>M5('b_nocny',0,0)); lam(u===2.25?2.5:6.65,V-1.24,.5); }
 G(4.35,0,180,0,()=>{ M5('b_szafka_tv',0,0); p('b_tv',0,-.28,0,.72); }); p('b_stol4',5.92,.5); krz(5.3,.5,270); krz(6.54,.5,90); p('b_dywan',4.57,1.38); });
const laz4=()=>{ p('b_wanna',18.27,21.91,270); W('b_wc',19.08,21.09,180); umy(19.72,21.09,180); p('b_dywanik',19.05,22.1); W('b_recznik',18.5,23.2,0,.95);
 W('b_wieszak',17.9,25.04,270,1.6); M5('b_puf',17.9,25.04,270); M5('b_szafa',18.48,27.06,0); M5('b_szafa',19.6,27.06,0); W('b_lustro_d',17.9,26.0,270,.2); zas(24.8,0,90,...OKN[4]); zas(24.8,0,90,...OKN[5]); };
// czteroosobowy, trzy łóżka: rodzice u góry, dzieci u dołu, telewizor między oknami, stół przy oknie
const cztery3=()=>{ laz4(); loz5(21.55,21.09,180); for(const x of [21.5,22.96]) M5('b_lozko1',x,27.06,0); M5('b_nocny',22.23,27.06,0); lam(22.23,26.82,.5);
 G(24.8,24.08,90,0,()=>{ M5('b_szafka_tv',0,0); p('b_tv',0,-.28,0,.72); }); p('b_stol4',23.86,22.1); for(const [x,z,o] of [[0,-.62,180],[0,.62,0],[-.62,0,270],[.62,0,90]]) krz(23.86+x,22.1+z,o); dyw(23.8,22.1,1.75,1.85); p('b_kwiat',24.3,26.55); };
// czteroosobowy z łóżkiem piętrowym: piętrowe wzdłuż ściany łazienki
const cztery2=()=>{ laz4(); M5('b_pietrowe',20.75,21.09,180); loz5(23.1,21.09,180); tv5(22.0,27.06,0); p('b_stol4',23.65,25.2); for(const [x,z,o] of [[0,-.62,180],[0,.62,0],[-.62,0,270],[.62,0,90]]) krz(23.65+x,25.2+z,o); dyw(23.65,25.2,2.1,2.1); };
const prawa4=w=>{ jeden(0); dwoje(1); nTrojka(); w?cztery2():cztery3(); dwoje(6); jeden(7); };
// apartamenty rodzinne: wejście i łazienka, rodzice, dzieci, dzień przy oknie, wszystko w jednym pokoju bez ścianek; telewizor pośrodku ściany naprzeciw łóżek i sofy
const rodz4=()=>{
 { const X=7.325,M=11.125; W('b_wanna',8.35,12.5,0); umy(X,10.1,270); W('b_wc',X,11.0,270); p('b_dywanik',8.45,11.45); W('b_recznik',9.45,11.6,90,.95);
  W('b_wieszak',9.55,11.4,270,1.6); M5('b_puf',9.55,11.4,270); W('b_lustro_d',M,10.5,90,.2); M5('b_szafa',M,8.1,90); M5('b_szafa',M,9.2,90);
  loz5(X,7.8,270); M5('b_lozko1',X,4.36,270); M5('b_lozko1',X,5.74,270); M5('b_nocny',X,5.05,270); lam(X+.25,5.05,.5);
  M5('b_sofa2',X,2.7,270); tv5(M,5.0,90); p('b_stolik_m',8.85,2.7); dyw(8.7,2.7,1.7,1.9);
  p('b_stol4',10.15,1.3); for(const [x,z,o] of [[0,-.62,180],[0,.62,0],[-.62,0,270],[.62,0,90]]) krz(10.15+x,1.3+z,o); }
 { const X=15.7,M=11.275; W('b_wanna',X,11.65,90); umy(14.45,10.05,180); W('b_wc',13.55,12.5,0); p('b_dywanik',14.6,11.65,90); W('b_recznik',14.5,12.5,0,.95);
  W('b_wieszak',12.9,11.7,90,1.6); M5('b_puf',12.9,11.7,90); W('b_lustro_d',M,10.6,270,.2); M5('b_szafa',M,8.3,270); M5('b_szafa',M,9.4,270);
  loz5(X,8.55,90); M5('b_lozko1',X,4.9,90); M5('b_lozko1',X,6.3,90); M5('b_nocny',X,5.6,90); lam(X-.25,5.6,.5);
  M5('b_sofa2',X,3.2,90); tv5(M,5.7,270); p('stolik',13.95,3.2); dyw(14.2,3.2,2.0,2.1);
  p('b_stol4',13.5,1.3); for(const [x,z,o] of [[0,-.62,180],[0,.62,0],[-.62,0,270],[.62,0,90]]) krz(13.5+x,1.3+z,o); }
 zas(0,.3,180,10.12,10.88); zas(0,.3,180,12.12,12.88); zas(0,.3,180,14.12,14.88); };
// front, trzy osoby: łóżka w rzędzie przy ścianie łazienki, telewizor na wprost nich na ścianie obok okna, stół przy oknie, biurko z boku
const przedF=()=>{ W('b_wieszak',5.27,11.45,270,1.6); M5('b_puf',5.27,11.45,270); M5('b_szafa',7.075,9.85,90); W('b_lustro_d',5.27,10.2,270,.2); zas(0,.3,180,3.8,7);
 p('b_stol_ok',5.5,1.4); krz(4.7,1.4,270); krz(6.3,1.4,90); krz(5.5,2.2,0); dyw(5.5,1.45,2.3,2.1); M5('b_biurko',7.075,3.9,90); krz(6.33,3.9,270); lam(6.82,4.25,.75); p('b_telefon',6.82,3.52,90,.75); };
const rzadF=(a,b,z)=>{ M5('b_lozko1',a,z,0); loz5(b,z,0); tv5((a-.475+b+.85)/2,.3,180); };
const frontA=()=>{ przedF(); rzadF(1.62,3.46,4.89); M5('b_szafa',7.075,8.75,90); M5('b_regal',7.075,7.6,90);
 W('b_wanna',2.85,6.22,270); W('b_wc',4.03,7.04,0); umy(4.72,7.04,0); p('b_dywanik',3.9,6.0,90); W('b_recznik',3.75,5.01,180,.95); };
const frontB=()=>{ przedF(); rzadF(2.0,3.84,5.19); M5('b_regal',7.075,8.7,90); M5('b_szafa',.95,7.04,0); p('b_kwiat',.8,.75);
 W('b_wanna',1.6,6.175,270); W('b_wc',3.2,7.04,0); umy(4.1,7.04,0); p('b_dywanik',2.65,6.17,90); W('b_recznik',2.75,5.31,180,.95); };
// tył od lewej, dwie osoby: łóżko bokiem do dwóch okien, stolik na dwoje przy oknie
const tylA=()=>{ W('b_wanna',.4,6.18,270); W('b_wc',1.6,5.01,180); umy(2.2,5.01,180); p('b_dywanik',1.4,6.2,90); W('b_recznik',.8,5.01,180,1.2);
 loz5(3.77,7.16,180); tv5(3.77,12.5,0); W('b_wieszak',2.5,12.5,0,1.6); M5('b_puf',2.5,12.5,0); M5('b_szafa',5.12,11.2,90); W('b_lustro_d',5.12,10.3,90,.2);
 p('b_stol4',1.15,9.3); krz(1.15,8.68,180); krz(1.15,9.92,0); dyw(1.2,9.3,1.5,2.0); zas(.4,0,270,7.2,8.8); zas(.4,0,270,10.2,11.8); };
// lewa strona
const lewa4=()=>{
 W('b_prysznic',9.43,14.3,180); umy(7.85,14.3,180); W('b_wc',8.5,14.3,180); W('b_recznik',9.9,15.6,90,.95);
 W('b_wieszak',8.95,17.725,0,1.6); M5('b_puf',8.95,17.725,0); M5('b_szafa',4.04,17.725,0); W('b_lustro_d',7.0,17.725,0,.2);
 loz5(5.95,14.3,180); M5('b_sofa2',2.8,14.3,180); p('stolik',2.73,16.0); tv5(2.6,17.725,0); dyw(2.8,15.95,2.2,1.9);
 p('b_stol4',1.03,15.7); krz(1.03,15.08,180); krz(1.03,16.32,0); zas(.4,0,270,14.9,16.5);
 W('b_wanna',9.9,21.68,90); W('b_wc',8.75,22.475,0); umy(8.05,22.475,0); p('b_dywanik',8.85,21.4,90); W('b_recznik',9.2,20.45,180,.95);
 W('b_wieszak',9.3,20.35,0,1.6); M5('b_puf',9.3,20.35,0); M5('b_szafa',5.6,22.475,0); M5('b_szafa',6.7,22.475,0); W('b_lustro_d',7.25,21.3,90,.2);
 loz5(5.25,17.875,180); M5('b_lozko1',3.45,17.875,180); tv5(4.35,22.475,0);
 p('b_stol_ok',1.55,19.8); krz(1.55,19.0,180); krz(1.55,20.6,0); krz(2.35,19.8,90); dyw(1.6,19.8,2.2,2.2); p('b_kwiat',.95,21.9); zas(.4,0,270,17.9,19.5); };
// wykusz od frontu, część wspólna: wejście, łazienka, pokój telewizyjny bez okna, salon z całym wykuszem
const przodW=v=>{ W('b_wieszak',15.05,12.5,0,1.6); M5('b_puf',15.05,12.5,0); M5('b_szafa',13.4,11.0,270); W('b_lustro_d',15.7,9.4,90,.2); M5('b_szafa',8.7,10.35,0); if(!v) M5('b_szafa',9.85,10.35,0);
 W(v?'b_wannaV':'b_wanna',v?9.6:10.7,v?11.48:11.65,270); umy(11.95,12.5,0); W('b_wc',12.85,12.5,0); W('b_recznik',v?11.1:11.0,10.45,180,.95); p('b_dywanik',v?11.1:11.75,11.45,90); v?W('b_regal_p',7.325,11.2,270):W('b_regal_p',9.85,10.45,180);
 tv5(.4,2.55,270); p('b_sofa3',3.95,2.55,90); p('stolik',2.2,2.55); p('fotel',2.2,4.1,0); dyw(2.3,2.55,2.4,2.6); p('b_konsola',4.6,2.55,270); lam(4.6,2.55,.78); M5('b_regal',5.2,.3,180); M5('b_regal',6.35,.3,180);
 p('b_sofa3',12.5,-.55,0); p('b_fotel_ob',10.75,-1.75,270); p('b_fotel_ob',14.25,-1.75,90); p('stolik',12.5,-1.8); dyw(12.5,-1.6,3.0,1.7); p('b_kwiat',8.85,-.6); p('b_kwiat',16.15,-.6);
 p('b_stol4',15.2,3.3); for(const [x,z,o] of [[0,-.62,180],[0,.62,0],[-.62,0,270],[.62,0,90]]) krz(15.2+x,3.3+z,o); dyw(15.2,3.3,2.3,2.3); };
const sypF=id=>{ G(3.0,4.9,180,0,()=>{ M5(id,0,0); for(const i of [-1,1]){ const u=i*(KATALOG[id].w/2+.25); M5('b_nocny',u,0); lam(u,-.24,.5); } }); M5('b_komoda',3.0,8.88,0); W('b_lustro',3.0,8.88,0,1.15); dyw(3.0,6.75,2.7,1.8); M5('b_szafa',6.2,4.9,180); M5('fotel',.4,7.75,270); p('b_stolik_m',.7,6.85); zas(.4,0,270,7.2,8.8); zas(.4,0,270,10.2,11.8); };
const rodzinaW=()=>{ przodW(0); sypF('b_lozko2'); M5('b_konsola',17.7,3.3,90); W('b_lustro',17.7,3.3,90,1.15);
 // kącik zabaw przy ścianie salonu
 M5('b_regal',8.4,7.525,0); M5('b_regal',9.6,7.525,0); dyw(9.0,5.7,2.6,2.0); p('b_puf',8.4,5.3); p('b_puf',9.6,5.9);
 // dzieci
 M5('b_lozko1',3.0,12.5,0); M5('b_lozko1',4.4,12.5,0); M5('b_nocny',3.7,12.5,0); lam(3.7,12.26,.5); M5('b_szafa',6.1,12.5,0); M5('b_biurko',1.5,9.02,180); krz(1.5,9.77,0); lam(1.15,9.27,.75); dyw(1.45,11.45,1.8,1.5); };
const vipW=()=>{ przodW(1); sypF('b_lozkoV'); M5('b_barek',17.7,3.3,90); p('b_fortepian',9.3,2.2,270); p('b_taboret_f',10.55,2.2,90); p('fotel',8.0,5.6,270); p('fotel',10.0,5.6,90); p('b_stolik_m',9.0,5.6); lam(9.0,5.6,.5); dyw(9.0,5.6,2.2,1.6); M5('b_regal',8.4,7.525,0); M5('b_regal',9.6,7.525,0);
 M5('b_biurkoD',2.6,9.02,180); p('b_fotel_biur',2.6,10.4,0); lam(2.0,9.4,.75); p('b_telefon',3.2,9.4,0,.75); for(const x of [2.0,3.15,4.3]) M5('b_regal',x,12.5,0); M5('fotel',6.0,12.5,0); p('b_stolik_m',5.2,12.2); lam(5.2,12.2,.5); };
// hol: jedna grupa do czekania, odsunięta od ścian, fotele lekko zwrócone do siebie
const hol4=(f,b,d)=>()=>{ wspolne(f,b); L=L.filter(q=>q.id!=='b_chodnik'&&!(q.x<8&&q.z>22.6&&q.z<27)&&!(q.id==='b_kwiat'&&q.x>15.8&&q.z<4)).map(q=>q.z>29.9&&q.z<33.3&&q.x>7.6&&q.x<8.7?{...q,x:q.x-.31}:q);
 if(f){ p('b_sofa3',5.3,23.4,180); p('b_fotel_ob',3.75,24.65,235); p('b_fotel_ob',6.85,24.65,125); p('stolik',5.3,24.7); p('c_dywan_okr',5.3,24.4); p('lampa_stojaca',3.75,23.35); p('b_kwiat',9.6,23.35); M5('b_konsola',.4,24.6,270); W('b_lustro',.4,24.6,270,1.15); }
 else { p('b_sofa3',2.75,29.0,0); p('fotel',1.25,27.45,250); p('fotel',4.25,27.45,110); p('stolik',2.75,27.7); p('c_dywan_okr',2.75,27.75); p('lampa_stojaca',1.2,29.1); p('b_kwiat',10.3,28.4); M5('b_konsola',.4,26.0,270); W('b_lustro',.4,26.0,270,1.15); p('b_kwiat',9.4,23.1); }
 if(!b&&!d){ p('b_fotel_ob',1.0,13.4,300); } };
Object.assign(NOWE,{A:nowy(hol4(0,0,1),()=>prawa4(0),nNarozny,rodz4,frontA,tylA,lewa4),B:nowy(hol4(0,1),()=>prawa4(1),nNarozny,rodz4,nWykusz),C:nowy(hol4(1,0),()=>prawa4(0),()=>nNarozny(1),lewa4,rodzinaW),V:nowy(hol4(1,0),()=>prawa4(1),()=>nNarozny(1),lewa4,vipW)});
NOWE.T=nowy(nTrojka,nNarozny); NOWE.U=nowy(nWykusz);
