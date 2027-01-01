"""Positive control (solution.md, 5.10): mean-field version with the cusp of the barrier rounded off, E(sigma) = (1-m(sigma))_+^{3/2}, m = sqrt(sigma^2+w^2)-w (w = 0: the model of 5.8).
The state of zero stress is then no longer exactly frozen for any s: both histories have k > 0 and the line of first-order transitions can end at a critical point.
For each (T,w): D*(rho) = argmax_D e_D(rho) (saddle point as in meanfield.py); bisection on ln rho at the largest jump of ln D*.  Ratio of the two activities -> 1: no transition.
usage: control_rounded.py out.json nproc T:w [T:w ...]   (T = inf allowed)"""
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, meanfield as mf
from scipy.optimize import minimize_scalar
J2=.22028
class OpW(mf.Op):
    def __init__(s,D,T,w):
        s.D=D; s.T=T; s.x,s.w,s.wl,A=mf.mesh(mf.edges(D)); m=np.sqrt(s.x**2+w*w)-w; v=1-np.clip(1-m,0,None)**1.5; s.pot=v if T is None else T*np.expm1(v/T); s.R=np.ones_like(v) if T is None else np.exp(v/T); s.S=-D*A/s.w[:,None]-np.diag(s.pot)
def phi(rho,D,T,w):
    o=OpW(D,T,w); f=lambda q:o.top(rho,np.exp(q))+2*np.exp(q)*D/J2; f0,k0,q0,_=o.top(rho,0.0,True)
    if 2*D/J2-q0>=0: return f0,0.0,o
    m=minimize_scalar(f,bounds=(np.log(1e-4),np.log(50/min(1,D**(2/3)))),method='bounded',options=dict(xatol=1e-4)); return (m.fun,np.exp(m.x),o) if m.fun<f0 else (f0,0.0,o)
def best(rho,T,w,lo=2e-6):
    hi=3. if T is None or T>.6 else 3*T*np.expm1(min(1/T,30)); L=np.linspace(np.log(lo),np.log(hi),34); v=np.array([phi(rho,np.exp(l),T,w)[0] for l in L]); I=[i for i in range(1,33) if v[i]>=v[i-1] and v[i]>=v[i+1]] or [int(np.argmax(v))]; o=[]
    for i in I: m=minimize_scalar(lambda l:-phi(rho,np.exp(l),T,w)[0],bounds=(L[max(0,i-1)],L[min(33,i+1)]),method='bounded',options=dict(xatol=1e-4)); o.append((-m.fun,np.exp(m.x)))
    return max(o),len(I)
def act(rho,D,T,w): f,lam,o=phi(rho,D,T,w); return o.top(rho,lam,True)[1]
def point(a):
    T,w=a; G=np.linspace(.35,2.2,20) if T is None else np.linspace(max(.35,.02-np.log(T)),max(2.2,1.2-np.log(T)),22);                 # s = ln T + ln rho > 0 only
    R=[(q,)+best(np.exp(q),T,w) for q in G]; d=[np.log(R[i][1][1]/R[i+1][1][1]) for i in range(len(R)-1)]; i=int(np.argmax(np.abs(d))); a,b=R[i],R[i+1]
    for _ in range(11):
        q=.5*(a[0]+b[0]); m=(q,)+best(np.exp(q),T,w)
        if abs(np.log(m[1][1]/a[1][1]))<abs(np.log(m[1][1]/b[1][1])): a=m
        else: b=m
    lT=np.log(T) if T else 0; ka,kb=(act(np.exp(q),r[1],T,w) for q,r in ((a[0],a[1]),(b[0],b[1]))); return dict(T=T,w=w,s=lT+.5*(a[0]+b[0]),e=.5*(a[1][0]+b[1][0]),D=(a[1][1],b[1][1]),kT=(float(ka),float(kb)),scan=[(float(q),float(r[0]),float(r[1]),n) for q,r,n in R])
if __name__=='__main__':
    from multiprocessing import Pool; J=[(None if x.split(':')[0]=='inf' else float(x.split(':')[0]),float(x.split(':')[1])) for x in sys.argv[3:]]; R=[]
    with Pool(int(sys.argv[2])) as p:
        for r in p.imap_unordered(point,J): R.append(r); print('T=%s w=%g: s=%.4f e=%.4f  T k/r0: %.4f | %.4f  D: %.3g | %.3g'%(r['T'],r['w'],r['s'],r['e'],r['kT'][0],r['kT'][1],*r['D']),flush=True); json.dump(R,open(sys.argv[1],'w'))
