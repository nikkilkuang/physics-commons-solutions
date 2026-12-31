# Lemma 2/3: for random parameters of the normal form (principal part + 12 monomials) check
# number of complex zeros (=10), index sum of the real ones (=-2), and size N of real zeros for rho=1
import numpy as np
from numpy.polynomial import polynomial as Po
rng=np.random.default_rng(1)
def res(Pc,Qc):
    # P=P0+P1 y+P2 y^2 , Q likewise; coefficient arrays in x (ascending). resultant w.r.t. y
    a0,a1,a2=Pc; b0,b1,b2=Qc
    m=Po.polymul; s=Po.polysub; ad=Po.polyadd
    # Res = (a2 b0 - a0 b2)^2 - (a2 b1 - a1 b2)(a1 b0 - a0 b1)
    u=s(m(a2,b0),m(a0,b2)); v=s(m(a2,b1),m(a1,b2)); w=s(m(a1,b0),m(a0,b1))
    return s(m(u,u),m(v,w))
bad=0;maxN=0;hist={}
for trial in range(4000):
    c=np.sort(rng.uniform(-2,2,3)); 
    if min(np.diff(c))<0.3: continue
    l=rng.uniform(0.5,4,3)
    L=l.sum(); p1=-(l[0]*(c[1]+c[2])+l[1]*(c[0]+c[2])+l[2]*(c[0]+c[1])); p2=l[0]*c[1]*c[2]+l[1]*c[0]*c[2]+l[2]*c[0]*c[1]
    q0=2*(c*l).sum(); q1=-2*(c[0]*l[0]*(c[1]+c[2])+c[1]*l[1]*(c[0]+c[2])+c[2]*l[2]*(c[0]+c[1])); q2=2*c.prod()*L
    # family: all 15 lower monomials allowed (more general than normal form)
    w=rng.normal(size=15); wt=np.array([3,2,1,1,2,1, 4,3,2,1,0,2,1,0,0]);  # not used exactly; normalise by hand
    al=rng.normal(size=15)
    Pc=[np.array([al[0],al[1],al[2],al[3],p2]),np.array([al[4],al[5],p1]),np.array([L])]
    Qc=[np.array([al[6],al[7],al[8],al[9],al[10],q2]),np.array([al[11],al[12],al[13],q1]),np.array([al[14],q0])]
    r=res(Pc,Qc); r=np.trim_zeros(r,'b')
    rt=Po.polyroots(r)
    real=rt[abs(rt.imag)<1e-7].real
    idx=0;n=0;Nm=0
    for x in real:
        px=[Po.polyval(x,k) for k in Pc]; qx=[Po.polyval(x,k) for k in Qc]
        A=qx[2]*px[1]-px[2]*qx[1]; B=qx[2]*px[0]-px[2]*qx[0]
        y=-B/A
        Px=sum(Po.polyval(x,Po.polyder(Pc[k]))*y**k for k in range(3)) ; Py=px[1]+2*px[2]*y
        Qx=sum(Po.polyval(x,Po.polyder(Qc[k]))*y**k for k in range(3)); Qy=qx[1]+2*qx[2]*y
        J=Px*Qy-Py*Qx; idx+=np.sign(J); n+=1; Nm=max(Nm,(x**4+y*y)**.25)
    hist[(len(rt),n,int(idx))]=hist.get((len(rt),n,int(idx)),0)+1
    if idx!=-2 or len(rt)!=10: bad+=1
print('exceptions',bad); print(hist)
