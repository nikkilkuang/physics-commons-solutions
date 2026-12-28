"""Proposition 5.2 and section 11.7: curvature invariants of the summed metrics with complex amplitude (no reflection symmetry).
From the four-dimensional metric (partial sum, exact first and second derivatives) the Weyl tensor is computed as a 6x6 matrix C on
2-forms, and I=(tr C^2 -+ i tr *C^2)/4, J=(tr C^3 -+ i tr *C^3)/12  (NP: I=Psi0Psi4-4Psi1Psi3+3Psi2^2, J=det; for
Schwarzschild C has the eigenvalues -2Psi2,Psi2,Psi2, Psi2=-M/r^3, each twice, in this sign convention).  Printed, for decreasing r:
 ratio1 = (I^3-27J^2) / [81 Psi2^4 E^2 n0^2(n0-1)^2/(16 B^2) (e^{2i theta} y)^2 r^{2 n0}],  y=(3.4) from the coefficients of order n0   (-> 1)
 ratio2 = -3 (J/I) / Psi2,  Psi2=-M/(rh-+iwx)^3, rh=1 (case N) or 1+r (case K)                                                       (-> 1)
 and r*(coefficient of dr^dx in dlog(I^3-27J^2)^d(J/I)) / (2 n0 d_x(J/I))                                                            (-> 1)
usage: check_invariants.py key case M K bits b1 b2"""
import sys, time, cmath, math
from nonsymmetric import *
from check_metric import metric
from flint import acb, arb_series
PAIR=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def weyl_invariants(S,K,tt,x):
    G=metric(S,K,tt,arb(x)); R=range(4); Z=arb(0); d1=(None,None,1,2); d2={(2,2):3,(2,3):4,(3,2):4,(3,3):5}
    r=arb(tt).root(S.n0); g=arb_mat([[G[a][b].c[0] for b in R] for a in R]); gi=g.inv(); det=g.det()
    dg=[[[Z if c<2 else G[a][b].c[d1[c]] for c in R] for b in R] for a in R]
    dd=lambda a,b,c,e: Z if (c<2 or e<2) else G[a][b].c[d2[c,e]]
    L=[[[(dg[a][b][c]+dg[a][c][b]-dg[b][c][a])/2 for c in R] for b in R] for a in R]
    U=[[[sum((gi[p,q]*L[q][b][c] for q in R),Z) for c in R] for b in R] for p in R]
    def W(a,b,c,e):
        t=(dd(a,e,b,c)+dd(b,c,a,e)-dd(a,c,b,e)-dd(b,e,a,c))/2+sum((L[p][b][c]*U[p][a][e]-L[p][b][e]*U[p][a][c] for p in R),Z)
        return t-S.lam/3*(g[a,c]*g[b,e]-g[a,e]*g[b,c])
    low=arb_mat([[W(a,b,c,e) for (c,e) in PAIR] for (a,b) in PAIR])
    met=arb_mat([[gi[a,c]*gi[b,e]-gi[a,e]*gi[b,c] for (c,e) in PAIR] for (a,b) in PAIR]); C=low*met      # C_{ab}^{cd}, a<b, c<d
    eps={(0,1,2,3):1,(0,2,1,3):-1,(0,3,1,2):1,(1,2,0,3):1,(1,3,0,2):-1,(2,3,0,1):1}; vol=(-det).sqrt()
    E=arb_mat([[vol*eps.get(p+q,0) for q in PAIR] for p in PAIR]); star=E*met                           # Hodge star on 2-forms
    C2=C*C; C3=C2*C; tr=lambda A: sum((A[i,i] for i in range(6)),Z); T2,T3,D2,D3=tr(C2),tr(C3),tr(star*C2),tr(star*C3)
    return acb(T2/4,-D2/4),acb(T3/12,-D3/12)
def master(S,k,n,x):
    """y of (3.4) from the coefficients of order k (weight n) at x"""
    M=S.M; x=arb(x); T,D,DD=cheb_table([x],2*M+2); c=S.c[k-1]; z=S.z; w=z.sqrt(); o=1-x*x; q=S.d; p0=o*(1+q*x*x); p1=-2*x*(1+q*x*x)+2*q*x*o
    ev=lambda i,Wt: sum((c[i*M+j]*Wt[0][S.te(j)] for j in range(M)),arb(0)); a,b,cc=(ev(i,T) for i in range(3))
    h=o*sum((c[3*M+j]*T[0][S.to(j)] for j in range(M)),arb(0)); G1=ev(1,D)+ev(2,D)/2; G2=ev(1,DD)+ev(2,DD)/2; B=1+z*x*x
    # ' = sqrt(p0/E) d/dx;  beta'-P' = sqrt(p0/E) (B_x/B - p0_x/(2p0))   (beta=log B, P=log(p0)/2)
    Gpp=(p0*G2+p1/2*G1)/S.E; drift=(2*z*x/B-p1/(2*p0))*p0/S.E*G1
    S1=n*(n-1)*(a-cc/2)-Gpp-drift; Theta_x=2*w/B; S2=n*(n-1)*h+Theta_x*p0/S.E*G1                          # Theta*G' = Theta_x-form
    th=(w*x).atan(); e=acb(0,-2*th).exp(); return e*acb(S1,S2)/(n*(n-1)),acb(0,2*th).exp()
def kerr_pole(S,n):
    """coefficients of order T^n, T=e^s, of b at the poles and of a, for Kerr-(A)dS: a=log(Delta/(E e^{2s}))/2, b=log((rh^2+z)/(1+z))-2a"""
    ctx.cap=n+3; z,lam,E=S.z,S.lam,S.E; R=arb_series([0,1]); u=arb_series([1,-4*lam/(3*E),-lam/(3*E)]); q=1/u.sqrt()   # Delta=E R^2 u, R=rh-1
    lg=arb_series(q.coeffs()[1:]).integral(); T=R*lg.exp(); inv=T.reversion(); a=u.log()/2-lg
    b=(((1+R)**2+z)/(1+z)).log()-2*a; return b(inv)[n],a(inv)[n]
if __name__=='__main__':
    key,case=sys.argv[1:3]; M,K,bits=map(int,sys.argv[3:6]); b1,b2=arb(sys.argv[6]),arb(sys.argv[7]); z0,l,n0=RES[key]; ctx.prec=bits; t0=time.time()
    z=find_resonance(arb(z0),l,n0,max(M,48),bits); S=Full(z,n0 if case=='N' else 1,M,K); base=None
    if case=='N': S.resonant2(1,b1,b2,False)
    else:                                                               # b1, b2 are the deviations from the Kerr value bK of b_{n0} at the poles
        bK,aK=kerr_pole(S,n0); base=Full(z,1,M,n0); base.seed(); S.seed()
        for k in range(2,n0): base.step(k)
        base.resonant2(n0,bK,bK); print('Kerr coefficient of order n0 recovered: max|a-a_Kerr| = %.1e'%max(float(abs(base.value(n0,x,'a')-aK)) for x in ('-1','-0.4','0.3','1')))
    for k in range(2,K+1):
        if case=='K' and k==n0: S.resonant2(k,bK+b1,bK+b2)
        else: S.step(k)
    w=z.sqrt(); Mass=(1+z)**2/(3+z); k0=1 if case=='N' else n0
    print('z_{%s} case %s b(1)=%s b(-1)=%s'%(key,case,sys.argv[6],sys.argv[7]))
    for x in ('-0.6','0.15','0.7'):
        y,ph=master(S,k0,n0,x)
        if base is not None: y=y-master(base,n0,n0,x)[0]
        B=1+z*arb(x)**2
        for r in ('0.04','0.02','0.01'):
            r=arb(r); tt=r**S.n0; I,J=weyl_invariants(S,K,tt,x); rh=1+r if case=='K' else arb(1); D=I**3-27*J**2
            P2=[-Mass/acb(rh,s*w*arb(x))**3 for s in (1,-1)]; i=0 if abs(-3*J/I/P2[0]-1)<abs(-3*J/I/P2[1]-1) else 1; P=P2[i]
            lead=81*P**4*S.E**2*n0**2*(n0-1)**2/(16*B*B)*r**(2*n0); q1=[D/(lead*u*u) for u in (ph*y,(ph*y).conjugate())]; q1=min(q1,key=lambda u: abs(complex(u)-1))
            h=arb('1e-12'); sh=lambda rr,xx: (lambda IJ: (IJ[0]**3-27*IJ[1]**2,IJ[1]/IJ[0]))(weyl_invariants(S,K,rr**S.n0,xx))
            (D1,f1),(D2,f2)=sh(r*(1+h),arb(x)),sh(r*(1-h),arb(x)); (D3,f3),(D4,f4)=sh(r,arb(x)+h),sh(r,arb(x)-h)
            Ls=(D1-D2)/(2*h*D); fs=(f1-f2)/(2*h); Lx=(D3-D4)/(2*h*D); fx=(f3-f4)/(2*h); wedge=(Ls*fx-Lx*fs)/(2*n0*fx)
            c=lambda u: '%.6f%+.6fi'%(complex(u).real,complex(u).imag)
            print('  x=%5s r=%s  ratio1 %s  ratio2 %s  wedge %s'%(x,r.str(3,radius=False),c(q1),c(-3*J/I/P),c(wedge)),flush=True)
    print('(%.0fs)'%(time.time()-t0))
