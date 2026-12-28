# KARTY RZECZY: co człowiek z tym robi. Wymiary dla postaci 1,85 m (siedząc: kolano 0,50, łokieć nad siedziskiem 0,24; stojąc: łokieć 1,12, oczy 1,72, dłoń przy klamce 1,00)
import re
def kat(id):   # rodzaj z nazwy
    n=re.sub(r'_[ol]$','',id[2:])
    for k,w in (('hoker',r'hoker'),('dziecko',r'krzeselko|stolik_dz|teatrzyk|skrzynia$|regal_dz'),('siedzenie',r'^krzeslo(?!.*(stos))|^fotel(?!e|_fryz)|^sofa|^szezlong|^puf$|^taboret|^lawka(?!.*(sztang|gimn))|^kanapa|^lawa$'),
        ('stol',r'^stol(\d|_ok|_okragly|_jadalny|_nakryty|_szachowy|_karciany|_narad|_brydz|_czyt|_dach|_dl|_schron|_prez)|^biurko'),('lada',r'^lada(?!_et)|^bar$|^wydawka'),('blat_roboczy',r'^stol_(rob|r$|metal|roboczy|warszt|kroj)|^blat|^warsztat'),
        ('stolik',r'^stolik(_m|_bar|_lez)?$|^stoliczek'),('lozko',r'^lozko|^lozkoV|^pietrowe'),('regal',r'regal|szafa|witryna|kredens|barek|szafk|komoda|^szafki|lodowka|automat|fliper|chlodnia|umywalk|zlew|kuchenka|pralnica|suszarka$|magiel|centrala$|konsola|tv$|telewizor|okienka')):
        if re.search(w,n): return k
    return None
# rodzaj: (co mierzymy, od, do)
WYM={'siedzenie':('wysokość siedzenia',.40,.52),'hoker':('wysokość siedzenia',.66,.84),'stol':('wysokość blatu',.70,.79),'lada':('wysokość blatu',.88,1.16),'blat_roboczy':('wysokość blatu',.82,.96),'stolik':('wysokość blatu',.36,.62),'lozko':('wysokość materaca',.40,.66)}
PO_SKOSIE={'c_atlas','a_fotel_fryz'}
# co ma na co patrzeć (przód = -z modelu); wartości: 'siedzenie' (najbliższe krzesło), 'stol', 'sciana_tylem'
PATRZY=[(r'telefon|maszyna$|centrala_tel|kasa$',('krzeslo','fotel_biur','krzeslo_obrotowe'),1.3)]
# otwory, w których musi być widać głębię: model -> [(punkt przed otworem, kierunek, min głębokość albo tekstura głębi)]
# ruchome części: model -> [(linie w pliku albo nazwy, punkt osi, oś, [kąty])]
RUCH={'b_rower':[('koło',[515],(0,.37,-.27),(1,0,0))],'c_rower':[('koło',[562],(0,.385,-.25),(1,0,0))]}
# rzeczy zbudowane wprost w funkcji mebla (bez własnej funkcji): model -> [(linia, nazwa, ile części na sztukę)]
LINIE={'b_barek':[(348,'szklanka',1)],'b_wozek_sn':[(437,'szklanka',1,'toczone')],'b_lustro':[(174,'szklanka',1,'toczone')],'b_wannaV':[(165,'piana',1),(167,'poduszka',9)],
 'a_ksiega':[(188,'długopis',1)],'a_tablica_kluczy':[(157,'papier',1),((160,161),'klucz',4)],'a_stol_czyt':[(725,'książka',1,'warstwy')],'a_stos_stolow':[(774,'blat',1)],'b_wozek':[(479,'worek',1,'loft')],
 'g_ksiazka':[(441,'okulary',4),(442,'okulary',4)],'c_stos_krzesel':[((658,659,660),'krzesło',6)],'d_krzesla_stos':[((650,651),'krzesło',4)],'c_stoly_zlozone':[((668,669),'stół',3)],
 'c_kominek':[(679,'polano',3),(681,'płomień',1)],'c_toaletka':[(675,'słoik',1)],'c_warsztat':[(645,'młotek',2),(646,'klucz',1),(647,'piła',2),(648,'skrzynka',9)],
 'd_tablica_narz':[(464,'młotek',2),(465,'klucz',1),(466,'śrubokręt',2),(467,'piła',3)]}
# czego nie wolno w danym rodzaju pokoju (sens): wzorzec modelu -> pokoje, w których ma sens
SENS=[(r'warsztat|tablica_narz|wiertarka|stol_warszt|stojak_pretow',{'warsztat'}),(r'^c_regal_metal|^a_regal_mag|^d_regal$',{'kuchnia_b','przygotowalnia','cukiernia','schron','warsztat','pralnia','dyzurka','wezel','szwalnia'}),(r'lodowka|chlodnia',{'kuchnia_b','spizarnia','przygotowalnia','cukiernia','bar_k','bar','stolowka','dyzurka','personel','vip_salon','bufet_b','bar_w'}),(r'prysznic|natrysk|wanna|_wc$|sedes|a_pisuar',{'lazienka','vip_lazienka','laznia','szatnia_sport','toaleta','masaz','sauna'})]

# meble, w których otwór naprawdę musi mieć wnętrze (reszcie wystarczy malowana kratka); decyzja po obejrzeniu, 2026-12-27
GLEBIA=r'bilard|piec_cukierniczy|zsyp|suszarka$|klimatyzator|kanal|pion_went'
# rzeczy, które same są przedmiotem (stoją w pokoju na czymś), więc nie szuka się w nich innych
PRZEDM={'p_dzbanek','p_filizanka','p_patera','p_wazon','p_zegar','p_serweta','p_radio','p_lampka','p_lampa',*(f'p_ks{i}' for i in range(1,8))}
