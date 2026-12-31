# For every matched triple found: D_2 at the three radii, V_2, det(1,V_2,D_2), spread of U_n (n even)
import sys,re,glob
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from firstorder import *
mp.dps=30
d=int(sys.argv[1]); part=int(sys.argv[2]); T=[]
for f in glob.glob(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))+'/data/triples_d%d_*.txt'%d):
    for t in open(f):
        m=re.match(r'd=(\d) r=\(([\d.]+),([\d.]+),([\d.]+)\) lam=([\d.]+)',t)
        if m: T.append(tuple(float(m.group(i)) for i in range(2,6)))
T=sorted(set(T),key=lambda v:v[2]); T=T[part::4]
for v in T:
    x=polish(d,v); B=[Ball(d,x[j],x[3]) for j in range(3)]
    C=B[0].C(); A=B[0].A()
    D2=[b_.D(2) for b_ in B]; V2=[cp(d,2)*b_.Kp(2)/b_.G(3) for b_ in B]; U2=[cm(d,2)*b_.Km(2)/b_.G(1) for b_ in B]
    det2=ndet([[1,V2[j],D2[j]] for j in range(3)])
    U={n:[cm(d,n)*b_.Km(n)/b_.G(n-1) for b_ in B] for n in range(3,9)}
    s=lambda L:'('+','.join(mp.nstr(t,5) for t in L)+')'
    print('r=',s(x[:3]),'l=',mp.nstr(x[3],6),'A=',mp.nstr(A,5),'C=',mp.nstr(C,5),'D2',s(D2),'V2',s(V2),'U2',s(U2),'det(1,V2,D2)=',mp.nstr(det2,4),'U3',s(U[3]),'U4',s(U[4]),'U6',s(U[6]),flush=True)
