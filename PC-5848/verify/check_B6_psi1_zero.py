#!/usr/bin/env python3
"""Check B6: the homogeneous form of the exact Teukolsky identity used in Section 7.  On an algebraically general exact vacuum metric (Kasner,
generic position-dependent tetrad of check B1) the null rotation about n
      l -> l + bb m + b mb + |b|^2 n ,   m -> m + b n ,   n -> n ,
with b(p) the root of  Psi1 + 3 b Psi2 + 3 b^2 Psi3 + b^3 Psi4 = 0  that is continued from a fixed starting value, gives a tetrad with Psi1 = 0; in it
      [ D1 A - B1 C - 3 Psi2 + 3 (sigma lambda - kappa nu) ] Psi0 = 0
must hold exactly, and Psi0 must be Psi0 + 4 b Psi1 + 6 b^2 Psi2 + 4 b^3 Psi3 + b^4 Psi4 of the old tetrad.  Conventions as in check B1."""
import mpmath as mp, sys
import check_B1_np_equations as B
mp.mp.dps=70; cj=mp.conj
old=B.tetrad; cache={}
def poly(p):                                 # Weyl scalars in the old tetrad
    new=B.tetrad; B.tetrad=old
    try: return B.psi(p)
    finally: B.tetrad=new
p0=[mp.mpf(13)/10,mp.mpf(2)/5,mp.mpf(-3)/7,mp.mpf(5)/9]
W0=poly(p0); roots=mp.polyroots([W0[4],3*W0[3],3*W0[2],W0[1]],maxsteps=200,extraprec=200); start=min(roots,key=abs)
def bval(p):
    p=tuple(p)
    if p not in cache:
        W=poly(p); b=start
        for _ in range(12):
            f=W[1]+3*b*W[2]+3*b*b*W[3]+b**3*W[4]; b-=f/(3*W[2]+6*b*W[3]+3*b*b*W[4])
        cache[p]=b
    return cache[p]
def newtet(p):
    l,n,m,mb=old(p); b=bval(p)
    return ([l[k]+cj(b)*m[k]+b*mb[k]+b*cj(b)*n[k] for k in range(4)],n,[m[k]+b*n[k] for k in range(4)],[mb[k]+cj(b)*n[k] for k in range(4)])
B.tetrad=newtet; B.spin.c={}
s=B.spin(p0); W=B.psi(p0); b=bval(p0); L,N,M,MB=0,1,2,3
ok=abs(W[1])<mp.mpf(10)**-55; print("roots b:",[mp.nstr(r,6) for r in roots],"; |Psi1| after rotation:",mp.nstr(abs(W[1]),3))
v=abs(W[0]-(W0[0]+4*b*W0[1]+6*b**2*W0[2]+4*b**3*W0[3]+b**4*W0[4])); ok&=v<mp.mpf(10)**-55; print("transformation of Psi0: residual",mp.nstr(v,3),"; |Psi0| =",mp.nstr(abs(W[0]),6))
def op(v,coef,F): return lambda p: B.dird(v,F,p)+coef(B.spin(p))*F(p)
A=op(N,lambda s:-4*s['gamma']+s['mu'],B.P_(0)); C=op(MB,lambda s:-4*s['alpha']+s['pi'],B.P_(0))
D1=lambda s:-3*s['eps']+cj(s['eps'])-4*s['rho']-cj(s['rho']); B1=lambda s:cj(s['pi'])-cj(s['alpha'])-3*s['beta']-4*s['tau']
t1,t2=op(L,D1,A)(p0),op(M,B1,C)(p0); r=t1-t2-3*W[2]*W[0]+3*(s['sigma']*s['lam']-s['kappa']*s['nu'])*W[0]
big=max(abs(t1),abs(t2),abs(3*W[2]*W[0])); ok&=abs(r)<big*mp.mpf(10)**-22 and big>mp.mpf(10)**-3
print("homogeneous equation: residual %s, largest single term %s"%(mp.nstr(abs(r),3),mp.nstr(big,4)))
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
