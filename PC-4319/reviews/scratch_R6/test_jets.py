import numpy as np, mpmath as mp, own_glued_onehole as o
mp.mp.dps=40
def chi(t): return mp.mpf(1) if t<=1 else (mp.mpf(0) if t>=2 else 1/(1+mp.exp(1/(2-t)-1/(t-1))))
def ab(p,m):
    ca=chi(p/mp.sqrt(m)); c0=chi(2*p); H=1/(2*p); Phi=1+p*p/4; N0=(1-p*p/4)/Phi
    ai=((1-m*H)/(1+m*H))**2; bi=(1+m*H)**4; ps=1+m*c0*H; ph=1-m*c0*H
    return ca*ai+(1-ca)*(N0*ph/ps)**2, ca*bi+(1-ca)*ps**4/Phi**2
def ref(p,m):
    r=lambda q: q*mp.sqrt(ab(q,m)[1]); dr=lambda q: mp.diff(r,q); a=lambda q: ab(q,m)[0]; F=lambda q: dr(q)**2/ab(q,m)[1]
    a1=lambda q: mp.diff(a,q)/dr(q); F1=lambda q: mp.diff(F,q)/dr(q)
    return [r(p),a(p),a1(p),mp.diff(a1,p)/dr(p),F(p),F1(p),mp.diff(F1,p)/dr(p)]
for m in (1e-3,1e-5):
    for p in (1.3*np.sqrt(m),1.7*np.sqrt(m),0.1,0.7,0.9,1.5):
        v=o.jet_all(np.array([p]),m); w=ref(mp.mpf(p),mp.mpf(m)); print(m,round(p,5),'max rel. error of the 7 jets: %.1e'%max(float(abs((v[i][0]-w[i])/(abs(w[i])+mp.mpf(1e-12)))) for i in range(7)))
