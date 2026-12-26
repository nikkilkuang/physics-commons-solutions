"""Independent check of the residual bounds F8 (not part of the proof).  At random points the residual  LY-mu N(Y)  of the stored polynomials (stage A: |A|=A1 complex; stage N)
is evaluated in extended precision; the functionals x, Hbar, g, gbar, kappa of (q,H) are computed here by composite Gauss-Legendre quadrature (manifold_residual.py never forms them:
it bounds the defects of stored polynomials for p,g,kappa).  Printed: largest |residual|/(certified bound) for (q,H,H_eta); must be <=1.
usage: verify_residuals.py mA.npz resA.json mN.npz resN.json number_of_points [seed]"""
import sys,json,numpy as np
from numpy.polynomial import chebyshev as C, legendre as L
a=sys.argv; ld=np.longdouble; B0=1.05; rng=np.random.default_rng(int(a[6]) if len(a)>6 else 1); npt=int(a[5]); K=20; NP=40
def glnodes(K):                                                   # Gauss-Legendre nodes in long double (Newton), weights, cumulative integration matrix
    t=L.leggauss(K)[0].astype(ld)
    def P(n,t):
        p0,p1=np.ones_like(t),t
        for k in range(1,n): p0,p1=p1,((2*k+1)*t*p1-k*p0)/(k+1)
        return (p0,p1) if n>0 else (0*t,p0)
    for _ in range(4): p0,p1=P(K,t); d=K*(t*p1-p0)/(t*t-1); t=t-p1/d
    p0,p1=P(K,t); d=K*(t*p1-p0)/(t*t-1); w=2/((1-t*t)*d*d); Pn=[P(n,t)[1] for n in range(K+1)]; Q=sum(np.outer((Pn[n+1]-Pn[n-1])/2 if n else (t+1)/2,Pn[n]*w) for n in range(K)); return t,w,Q   # int_-1^t f = sum_n (n+1/2) <f,P_n> int_-1^t P_n
t,w,Q=glnodes(K); assert abs(Q@(t**7+t**6)-(t**8-1)/8-(t**7+1)/7).max()<1e-17
ed=np.sort(np.append(np.linspace(0,B0,NP),1.)).astype(ld); hh=np.diff(ed)/2; eta=(ed[:-1,None]+ed[1:,None])/2+hh[:,None]*t[None,:]; i1=int(np.argmin(abs(ed-1)))
def cum(f): tot=(f*w).sum(1)*hh; l=np.concatenate([[0*tot[0]],np.cumsum(tot)]); return l[:-1,None]+hh[:,None]*(f@Q.T),l       # values at the nodes, values at the panel ends
def residual(cq,cH,cqt,cHt,mu,gaugeA):
    z=2*eta/ld(B0)-1; ev=lambda c:C.chebval(z,c); d=lambda c:C.chebder(c)*(2/ld(B0)); q,H=ev(cq),ev(cH); qe,He,Hee,qt,Ht,Zt=ev(d(cq)),ev(d(cH)),ev(d(d(cH))),ev(cqt),ev(cHt),ev(d(cHt))
    x,xe=cum(q); hb=cum(H*q)[0]/x; Ps=H-hb; lg,_=cum(Ps*Ps*q/x); g=np.exp(lg); m,me=cum(g*q); gb=m/x; k=(g-gb)/(2*x); B=2*C.chebval(ld(-1),cq); lg1=(lambda f:(np.cumsum((f*w).sum(1)*hh))[i1-1])(Ps*Ps*q/x); k1=(np.exp(lg1)-me[i1]/xe[i1])/(2*xe[i1]) if gaugeA else 0; p=Ps/x
    return qt+mu*(eta-1)*qe+mu*B*(k-k1)*q, Ht+mu*(eta-1)*He-mu*B*k*Ps, Zt+mu*(eta-1)*Hee-mu*((B*k-1)*He+B*q*p*(x*p*p*g/2-3*k))
def line(nm,o): o=np.array(o); print('%s: %d random points (times 820 labels): largest |residual|/bound: q %.3f  H %.3f  H_eta %.3f;   median of the maxima %.3f %.3f %.3f   %s'%(nm,len(o),*o.max(0),*np.median(o,0),'OK' if o.max()<=1 else 'FAIL'))
d=np.load(a[1]); R=json.load(open(a[2])); mu,nu,A1,P=ld(float(d['mu'])),ld(float(d['nu'])),float(d['A1']),int(d['P']); LS=2*np.pi/P; o=[]
for _ in range(npt):
    i=int(rng.integers(P)); s=ld(rng.uniform(-1,1)); c=[d['%s%d'%(k,i)].astype(ld) for k in 'qH']; ph=np.exp(1j*ld(rng.uniform(0,2*np.pi)))*ld(rng.choice([1.,1.,.7])); f=[]
    for c_ in c: M=np.arange(c_.shape[0]); pw=ph**M; T=C.chebvander(np.array([s]),c_.shape[1]-1)[0]; Td=np.array([C.chebval(s,C.chebder(np.eye(c_.shape[1],dtype=ld)[l])) if l else ld(0) for l in range(c_.shape[1])])*2/ld(LS); f.append((np.tensordot(pw,np.tensordot(c_,T,(1,0)),1),np.tensordot(pw*nu*M,np.tensordot(c_,T,(1,0)),1)+np.tensordot(pw,np.tensordot(c_,Td,(1,0)),1)))
    r=residual(f[0][0],f[1][0],f[0][1],f[1][1],mu,True); o.append([float(abs(v).max())/R[str(i)][k] for v,k in zip(r,('eps_q','eps_H','eps_z'))])
line('stage A',o)
d=np.load(a[3]); R=json.load(open(a[4])); mu=ld(float(d['mu'])); box=d['box']; o=[]
for _ in range(npt):
    i=int(rng.integers(len(box))); s,tt=ld(rng.uniform(-1,1)),ld(rng.uniform(-1,1)); Lt=box[i][3]-box[i][2]; f=[]
    for k in 'qH': c_=d['%s_%d'%(k,i)].astype(ld); T=C.chebvander(np.array([s]),c_.shape[1]-1)[0]; c2=np.tensordot(c_,T,(1,0)); f.append((C.chebval(tt,c2),C.chebval(tt,C.chebder(c2,axis=0))*2/ld(Lt)))
    r=residual(f[0][0],f[1][0],f[0][1],f[1][1],mu,False); o.append([float(abs(v).max())/R[str(i)][k] for v,k in zip(r,('eps_q','eps_H','eps_z'))])
line('stage N',o)
