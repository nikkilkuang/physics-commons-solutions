# random sample of accepted leaves of outer.cpp: at random points inside, raw values (vector field) must respect the certified lower bounds
import sys, random
from raw import *
from check_outer import L1par, ypoint
random.seed(11); n=0;adm=0;viol=0;disc=0;outn=0;tight=1e9;minF=1e9;minG=1e9
for fn in sys.argv[1:]:
    for l in open(fn):
        v=[float(t) for t in l.split()]; mode=int(v[0]); D0,D1,p0,p1,x0,x1,f0,f1,a,b=v[1:11]; kind=int(v[11]); n+=1
        for _ in range(6):
            w=[random.random() if random.random()<.7 else random.choice([0.,1.]) for _ in range(5)]
            D=D0+w[0]*(D1-D0); p=p0+w[1]*(p1-p0); x=x0+w[2]*(x1-x0); f=f0+w[3]*(f1-f0); s=a+w[4]*(b-a)
            if D<=1e-4 or D>=1-1e-6 or p<1e-3 or x<=1e-6: continue
            c,kap,GL,RL=L1par(D); P=Par(kap,p); R=mpf(x)**2*mpf(p)**2 if mode==1 else mpf(x)**2*RL
            if not(P.G>GL and R<RL): continue
            if kind==2: s=0.3
            y=ypoint(P,R,mpf(f),mpf(s))
            if y is None: continue
            y,Z,wv=y
            if kind==2: viol+=1; print('DISCARDED BOX WITH POINT',l); continue
            u=wv/Z+1j*P.k
            if kind==1:
                outn+=1
                if abs(u)>=mpf('.3')*P.k: viol+=1; print('OUT BOX WITH |u|>=.3k',l)
                continue
            if abs(u)<mpf('.3')*P.k: continue
            fw,gw,*_=outerF(P,Z,wv); adm+=1; minF=min(minF,fw); minG=min(minG,gw)
            if fw<=0 or gw<=0 or fw<v[12]-1e-12 or gw<v[13]-1e-12: viol+=1; print('VIOLATION',l,fw,gw)
            if v[12]>0: tight=min(tight,fw-v[12])
        disc+= kind==2
print('leaves',n,'(discarded',disc,') admissible raw points',adm,'points in |u|<.3k leaves',outn,'violations',viol,'; smallest raw F,G met',mp.nstr(minF,4),mp.nstr(minG,4),'; smallest raw F - certified bound',mp.nstr(tight,3))
