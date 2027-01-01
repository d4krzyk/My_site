# Ściany wokół każdego miejsca: jedna gruba bryła z równą górą, a za nią ciemne zarysy sąsiednich pokoi.
# python3 sciany.py -> www/sciany.json: miejsce -> [góry ścian [x0,x1,z0,z1,h], ściany [oś,wsp,a,b,h,rodzaj], podłogi [x0,x1,z0,z1]] w cm (układ planu)
import json,math,numpy as np
W='www/'; R=json.load(open(W+'pokoje.json')); MI=json.load(open(W+'miejsca.json')); K=.025; KAT=40
HOL=[[7.35,14.30,.30,22.7],[14.30,17.65,.30,22.51],[.40,10.70,22.7,29.70],[10.68,14.30,22.7,26.775]]
FILARY=[[7.35,7.96,12.11,12.74],[17.04,17.65,12.11,12.74],[10.71,10.89,3.01,3.39],[14.11,14.29,3.01,3.39]]
PIETRA={k:[] for k in '01234567'}; F={'hol':HOL}
for m in MI:
    if m['k'] in PIETRA and not m['id'].startswith('winda'): PIETRA[m['k']].append(m['id']); F.setdefault(m['id'],R[m['id']]['F'] if m['id'] in R else None)
PIETRA['D']=[m['id'] for m in MI if m['k']=='D' and m['id'] in R and m['id']!='d_dach']; F.update({i:R[i]['F'] for i in PIETRA['D']})   # wnętrza na dachu: zwykłe, zamknięte pokoje; sam dach jest pod gołym niebem
for q in ('schody','p_schody_1','d_schody',*[f'f{i}_schody' for i in range(2,8)]): F[q]=[[10.9,14.3,27.0,33.3]]
X0,Z0,NX,NZ=-.6,-.6,int(26.4/K),int(35.4/K)
def rast(L):
    G=np.zeros((NZ,NX),bool)
    for a,b,c,d in L: G[round((c-Z0)/K):round((d-Z0)/K),round((a-X0)/K):round((b-X0)/K)]=True
    return G
def rozsz(G,n,os,kier=0):   # czy w n komórkach w daną stronę (0: obie) jest coś
    C=np.cumsum(G,axis=os); C=np.insert(C,0,0,axis=os); N=G.shape[os]; i=np.arange(N); lo=np.clip(i-(n if kier<=0 else 0),0,N); hi=np.clip(i+1+(n if kier>=0 else 0),0,N)
    return np.take(C,hi,axis=os)-np.take(C,lo,axis=os)>0
def zwin(A):   # siatka nierówna: łączy jednakowe wiersze i kolumny
    r=[0]+[i for i in range(1,A.shape[0]) if (A[i]!=A[i-1]).any()]+[A.shape[0]]; B=A[r[:-1]]; c=[0]+[i for i in range(1,A.shape[1]) if (B[:,i]!=B[:,i-1]).any()]+[A.shape[1]]; return B[:,c[:-1]],c,r
def prost(B,c,r,w):   # prostokąty z komórek o wartości w
    M=B==w; O=[]; M=M.copy()
    for j in range(M.shape[0]):
        for i in range(M.shape[1]):
            if not M[j,i]: continue
            e=i
            while e<M.shape[1] and M[j,e]: e+=1
            f=j+1
            while f<M.shape[0] and M[f,i:e].all(): f+=1
            M[j:f,i:e]=False; O.append([c[i],c[e],r[j],r[f]])
    return O
cm=lambda v,o:round((o+v*K)*100,1)
WSP={i:{o:sorted({(round(q['c']*100,2)) for q in R[i]['S'] if (q['s'] in 'we')==(o==0)}) for o in (0,1)} for i in R if 'S' in R[i]}   # dokładne linie ścian: 0 = współrzędne x, 1 = z
def linie(c,o0,os,i,L):   # linia siatki leży dokładnie na licu ściany: najpierw naszego pokoju, potem sąsiada; wspólna dla gór i czół, więc bryła nie ma szczelin
    O=[]
    for v in c:
        x=cm(v,o0); T=[w for w in WSP.get(i,{}).get(os,[]) if abs(w-x)<=5.1] or [w for j in L for w in WSP.get(j,{}).get(os,[]) if abs(w-x)<=2.6]; y=min(T,key=lambda w:abs(w-x)) if T else x
        O.append(max(y,O[-1]) if O else y)
    return O
OUT={}
for k,L in PIETRA.items():
    RA={i:rast(F[i]) for i in L}; ALL=np.zeros((NZ,NX),bool)
    for g in RA.values(): ALL|=g
    r=int((.30 if k in '0D' else .20)/K+.01);   # na piętrach mur ma wszędzie tę samą grubość, bez uskoków przy szybach
    WS=rozsz(rozsz(ALL,r,0),r,1)&~ALL
    for i in L:
        T=RA[i]; h=2.60 if i=='hol' else R[i]['o']['h']; n=int(h/math.tan(math.radians(KAT))/K); obok=rozsz(T,int((.31 if i=='hol' else .21)/K),1)
        niska=WS&rozsz(T,n,0,1)&~obok; pelna=WS&~niska
        for os_ in (0,1):   # bez wąskich uskoków na końcach ścian
            e=~rozsz(~pelna,2,os_); o2=rozsz(e,2,os_)&pelna; niska|=pelna&~o2; pelna=o2
        A=np.zeros((NZ,NX),np.int8); A[ALL]=3; A[T]=4; A[niska]=1; A[pelna]=2   # 0 nic, 1 niska, 2 pełna, 3 sąsiad, 4 tu jesteśmy
        B,c,q=zwin(A); c,q=linie(c,X0,0,i,L),linie(q,Z0,1,i,L); kx,kz=[x for x in range(B.shape[1]) if c[x+1]-c[x]>.3],[j for j in range(B.shape[0]) if q[j+1]-q[j]>.3]; B=B[np.ix_(kz,kx)]; c,q=[c[x] for x in kx]+[c[-1]],[q[j] for j in kz]+[q[-1]]   # linie, które się pokryły, nie zostawiają pustych pasków
        G=[[a,b,e,f,w] for w in (1,2) for a,b,e,f in prost(B,c,q,w)]; P=[[a,b,e,f] for a,b,e,f in prost(B,c,q,3)]; S=[]
        if i!='hol':   # mury różnej grubości na jednej linii: węższy dociąga się do szerszego, bez uskoków po kilka centymetrów
            for _ in range(3):
                for g in G:
                    for f_ in G:
                        if g is f_ or g[4]!=2 or f_[4]!=2: continue
                        for p_,q_ in ((0,2),(2,0)):
                            if g[q_]<=f_[q_+1]+.1 and f_[q_]<=g[q_+1]+.1 and g[p_]<=f_[p_+1]+.1 and f_[p_]<=g[p_+1]+.1:
                                if 0<g[p_]-f_[p_]<9: g[p_]=f_[p_]
                                if 0<f_[p_+1]-g[p_+1]<9: g[p_+1]=f_[p_+1]
        if i=='hol':   # góra bocznych ścian jest od razu szersza o 5 cm na całej długości (przykrywa ramy przejść), a nie poszerzana osobnym pasem: pas kończył się za wcześnie i robił schodek
            for g in G:
                if g[4]==2 and g[1]==735 and(g[3]>2000 or g[2]==0): g[1]=740
                if g[4]==2 and g[0]==1765 and(g[3]>2000 or g[2]==0): g[0]=1760
        if i=='hol': G+=[[a*100,b*100,e*100,f*100,2] for a,b,e,f in FILARY]+[]+[[*x,*z_,2] for x,Z_ in (((735,748),((425,487),(855,917),(1759,1821))),((1752,1765),((425,487),(1759,1821)))) for z_ in Z_]   # góra ściany przykrywa też bordowe ramy przejść i pilastry, inaczej ich ucięte brzegi wystawały ząbkami
        J,I=B.shape
        def dod(os,w,a,b,kier,rod):
            if S and S[-1][0]==os and S[-1][1]==w and S[-1][3]==a and S[-1][4]==kier and S[-1][5]==rod: S[-1][3]=b
            else: S.append([os,w,a,b,kier,rod])
        for j in range(1,J):
            for x in range(I):
                if B[j,x]==2 and B[j-1,x]!=2 and B[j-1,x]!=4: dod(0,q[j],c[x],c[x+1],-1,int(B[j-1,x]==3))
        for x in range(I):
            for j in range(J):
                for s in (-1,1):
                    y=x+s
                    if B[j,x]==2 and 0<=y<I and B[j,y]!=2 and B[j,y]!=4: S.append([1,c[x+(s>0)],q[j],q[j+1],s,int(B[j,y]==3)])
        S2=[]
        for s in sorted(S,key=lambda s:(s[0],s[1],s[4],s[5],s[2])):
            if S2 and S2[-1][:2]==s[:2] and S2[-1][4:]==s[4:] and S2[-1][3]==s[2]: S2[-1][3]=s[3]
            else: S2.append(list(s))
        def otw(s):   # ciemna ściana sąsiada nie może zasłaniać przejścia: w otworze drzwi jej nie ma
            C=[(s[2],s[3])]
            for m in MI:
                if m['id']!=i: continue
                for e in m['w']:
                    o=0 if abs(e['n'][1])>.5 else 1; c_,q_=(e['p'][1],e['p'][0]) if o==0 else (e['p'][0],e['p'][1])
                    if e.get('id') or o!=s[0] or abs(c_*100-s[1])>45: continue
                    p0,p1=round(q_*100-e['sz']*50,1),round(q_*100+e['sz']*50,1); C=[t for a_,b_ in C for t in ([(a_,b_)] if p1<=a_ or p0>=b_ else [(a_,p0),(p1,b_)]) if t[1]-t[0]>1]
            r_=[[s[0],s[1],a_,b_,s[4],s[5]] for a_,b_ in C]
            if s[0]==1:   # od zewnątrz ściana jest cała: otwór zasłania łata widoczna tylko z tej strony, inaczej widać tył drzwi i dywan za nimi
                x_=s[2]
                for a_,b_ in C+[(s[3],s[3])]:
                    if a_-x_>1: r_.append([1,s[1],x_,a_,s[4],4])
                    x_=b_
            return r_
        S2=[t for s in S2 for t in otw(s)]
        if i=='hol':   # podkład tuż za licem ścian holu: zasłania włosowate szczeliny między trójkątami; nad otworami zaczyna się wyżej
            OT=[(0 if q['s'] in 'ns' else 1,q['c'],h_[0],h_[1]) for r_ in L if r_ in R for q in R[r_]['S'] for h_ in q['h']]+[(0 if abs(e['n'][1])>.5 else 1,e['p'][1] if abs(e['n'][1])>.5 else e['p'][0],(e['p'][0] if abs(e['n'][1])>.5 else e['p'][1])-e['sz']/2-.1,(e['p'][0] if abs(e['n'][1])>.5 else e['p'][1])+e['sz']/2+.1) for m in MI if m['id']=='hol' for e in m['w']]
            def pod(os,w,a,b,kier):
                C=[(a,b)]; w0=w/100
                for o,c_,x0,x1 in OT:
                    if o==os and abs(c_-w0)<.45: C=[t for p,r1 in C for t in ([(p,r1)] if x1*100<=p or x0*100>=r1 else [(p,x0*100),(x1*100,r1)]) if t[1]-t[0]>1]
                g=C[:]; S2.append([os,w-kier*2.5,a,b,kier,3]); S2.extend([os,w-kier*2.5,round(p,1),round(r1,1),kier,2] for p,r1 in g)
            for j in range(1,J):
                for x in range(I):
                    if B[j,x]==2 and B[j-1,x]==4: pod(0,q[j],c[x],c[x+1],-1)
            for x in range(1,I-1):
                for j in range(J):
                    for s_ in (-1,1):
                        if B[j,x]==2 and B[j,x+s_]==4: pod(1,c[x+(s_>0)],q[j],q[j+1],s_)
        if i=='hol': S2.append([0,2272,1430,1766,-1,2])
        OUT[i]=[round(h*100),G,S2,P]
json.dump(OUT,open(W+'sciany.json','w'),separators=(',',':')); print({k:(len(v[1]),len(v[2]),len(v[3])) for k,v in OUT.items()}); import os; print(os.path.getsize(W+'sciany.json')//1024,'KB')
