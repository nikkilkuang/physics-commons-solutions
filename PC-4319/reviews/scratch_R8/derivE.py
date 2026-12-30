# first derivatives of E: Lemma 5.2(b),(c) for j=1 (needed for the Hoelder norm in (d)), by central differences in long double
import sys; sys.path.insert(0,'reviews/scratch_R8')
from glued import *
rng=np.random.default_rng(5)
def dirs(n):
    v=rng.normal(size=(n,3)); return (v/np.sqrt((v**2).sum(1))[:,None]).astype(LD)
def Ev(S,x):
    X,rr,U,W,Ui,Wi,Hs=S.metric(x); return S.E(U,W)
def dE(S,x,h):
    s=0
    for i in range(3):
        e=np.zeros(3,LD); e[i]=1
        a=Ev(S,x+h[:,None]*e); b=Ev(S,x-h[:,None]*e)
        s=np.maximum(s,np.maximum(np.abs(a[0]-b[0]),np.abs(a[1]-b[1]).max((-1,-2)))/(2*h))
    return s
print('config m s | sup |dE| r1^2/D on the annulus | sup w|dE|/(m(D/w^2+1/w)) outside')
for name in ('gon3','octa'):
    for m in (1e-9,1e-12,1e-15):
        for s in (0.5,2.0):
            S=Setup(name,m,s)
            if 4*S.r1>S.beta*S.D: continue
            q=S.q[0]; r=S.r1*(1+rng.random(3000).astype(LD)); x=q+r[:,None]*dirs(3000)
            A=(dE(S,x,r*LD(1e-4))*S.r1**2/S.D).max()
            lr=np.exp(rng.uniform(np.log(float(2.01*S.r1)),np.log(1.2),20000)).astype(LD); x=q+lr[:,None]*dirs(20000)
            R=np.sqrt((x**2).sum(1)); dd=np.stack([np.sqrt(((x-qq)**2).sum(-1)) for qq in S.q]).min(0); ok=(R<0.999)&(dd>2.01*S.r1); x=x[ok]; w=np.minimum(1,S.m+dd[ok])
            B=(w*dE(S,x,w*LD(1e-4))/(S.m*(S.D/w**2+1/w))).max()
            print('%-5s %6.0e %3.1f | %9.2f | %9.2f'%(name,m,s,float(A),float(B)))
