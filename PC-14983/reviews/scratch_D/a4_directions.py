# random test of the direction/monotonicity statements of 2.2 (index -2 at p and q)
import numpy as np
from numpy.polynomial import polynomial as Pl
rng=np.random.default_rng(0)
def index_quadratic(P2,Q2): # P2(t)=coeffs of x^2,xy,y^2
    th=np.linspace(0,2*np.pi,4001); x,y=np.cos(th),np.sin(th)
    p=P2[0]*x*x+P2[1]*x*y+P2[2]*y*y; q=Q2[0]*x*x+Q2[1]*x*y+Q2[2]*y*y
    a=np.unwrap(np.arctan2(q,p)); return int(round((a[-1]-a[0])/(2*np.pi)))
n=0;bad=0;seen={}
while n<20000:
    c=np.sort(rng.uniform(-2,2,3))
    if min(c[1]-c[0],c[2]-c[1])<0.15: continue
    l=rng.uniform(0.2,4,3); L=l.sum(); d=10**rng.uniform(-3,-0.5); 
    G=np.zeros(3);H=np.zeros(3)
    for i in range(3):
        j,k=[m for m in range(3) if m!=i]; q=np.array([c[j]*c[k],-(c[j]+c[k]),1.0]); G+=l[i]*q; H+=2*c[i]*l[i]*q
    S=rng.normal(size=3)*10**rng.uniform(-3,0.5)*1.0
    # S near the double eye value plus random
    S0=-d*H/2
    S=S0+S*rng.choice([d,1.0])
    Gp=G+d*0.05*rng.normal(size=3); Gq=G+d*0.05*rng.normal(size=3); Sq=S+d*H+d*d*0.05*rng.normal(size=3)
    # p: field (d^2x^2 Gp(c), d^2x^2 S(c)), c=-y/(dx): P2 coefficients in x^2,xy,y^2
    Pp=[d*d*Gp[0],-d*Gp[1],Gp[2]]; Qp=[d*d*S[0],-d*S[1],S[2]]
    Pq=[d*d*Gq[0],d*Gq[1],Gq[2]]; Qq=[d*d*Sq[0],d*Sq[1],Sq[2]]
    ip=index_quadratic(Pp,Qp); iq=index_quadratic(Pq,Qq)
    seen[(ip,iq)]=seen.get((ip,iq),0)+1
    n+=1
    if ip!=-2 or iq!=-2: continue
    np_=Pl.polyadd(S,d*Pl.polymulx(Gp)); nq=Pl.polysub(Sq,d*Pl.polymulx(Gq))
    r=np.sort_complex(Pl.polyroots(np_)); s=np.sort_complex(Pl.polyroots(nq))
    if abs(r.imag).max()>1e-9*max(1,abs(r).max()) or abs(s.imag).max()>1e-9*max(1,abs(s).max()): bad+=1; continue
    r=np.sort(r.real); s=np.sort(s.real)
    gp=np.sort(Pl.polyroots(Gp).real); gq=np.sort(Pl.polyroots(Gq).real)
    ok=r[0]<gp[0]<r[1]<gp[1]<r[2] and s[0]<gq[0]<s[1]<gq[1]<s[2]
    ok=ok and np.all(np.sign(Pl.polyval(r,Gp))==[1,-1,1]) and np.all(np.sign(Pl.polyval(s,Gq))==[1,-1,1])
    vp=Pl.polyval(c,np_); vq=Pl.polyval(c,nq)
    if c[0]<gp[0]<c[1]<gp[1]<c[2] and c[0]<gq[0]<c[1]<gq[1]<c[2]:
        ok=ok and ((vp[0]>0)==(r[0]<c[0])) and ((vp[1]>0)==(r[1]>c[1])) and ((vp[2]>0)==(r[2]<c[2]))
        ok=ok and ((vq[0]>0)==(s[0]>c[0])) and ((vq[1]>0)==(s[1]<c[1])) and ((vq[2]>0)==(s[2]>c[2]))
        ok=ok and all(r[j]<c[i] for i in range(3) for j in range(i)) and all(r[j]>c[i] for i in range(3) for j in range(i+1,3))
        ok=ok and all(s[j]<c[i] for i in range(3) for j in range(i)) and all(s[j]>c[i] for i in range(3) for j in range(i+1,3))
    if not ok: bad+=1
print("index statistics",seen,"bad",bad)
