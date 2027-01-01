#!/usr/bin/env python3
"""Thin helical rings (string along n1 d_phi1+n2 d_phi2 at fixed radii R1,R2 in AdS5; cf. arXiv:1012.5081) at leading order: equilibrium, first law, charges.
 (a) both |Omega_i|<=1 never occurs; (b) E-|J1|-|J2|>0; (c) S/S*_K at small thickness; (d) hole with Omega_1=Omega_2=1 plus a light helical ring approaches S*_K from below in the rank-4 region;
 (e) with the restriction |Omega_i|=n_i Omega of arXiv:1012.5081 there is no equilibrium for n1!=n2."""
import numpy as np, sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scipy.optimize import fsolve
from gg_entropy import kerr, sstar_d
pi=np.pi
def F(T,O,R,n):
    """free energy (= T S): sqrt(-det h)|K|/(8T) for a closed string of parameter length 2 pi"""
    K2=1+R@R-(O*O)@(R*R); z2=(n*n)@(R*R); Kz=(O*n)@(R*R); return np.sqrt((Kz**2+K2*z2)*K2)/(8*T) if K2>0 else np.nan
def grad(f,x,h=1e-5): return np.array([(8*(f(x+h*e)-f(x-h*e))-(f(x+2*h*e)-f(x-2*h*e)))/(12*h) for e in np.eye(len(x))])
def equilibrium(R,n,O0):
    f=lambda O:grad(lambda q:np.log(F(1.,O,np.exp(q),n)),np.log(R)); O,info,ok,_=fsolve(f,O0,full_output=True,xtol=1e-13); return O if ok==1 and np.abs(f(O)).max()<1e-8 else None
def charges(T,R,n,O): P=F(T,O,R,n); J=-grad(lambda o:F(T,o,R,n),O); return 2*P+O@J,J[0],J[1],P/T
def main():
    rng=np.random.default_rng(3); cnt=0; mn=9.; worst=0; md=9.
    while cnt<400:
        n=np.array([(1,1),(1,2),(1,3),(2,3),(1,-1),(1,-2)][rng.integers(6)],float); R=10**rng.uniform(-1.5,1.5,2); O=equilibrium(R,n,rng.choice([-1,1],2)*(1+rng.uniform(0,1.5,2)/np.minimum(R,1.)))
        if O is None: continue
        T0=1/(4*pi); E,J1,J2,S=charges(T0,R,n,O)
        if not S>0: continue
        cnt+=1; mn=min(mn,np.abs(O).max()); r0=np.sqrt(1+R@R-(O*O)@(R*R))/(4*pi*1.)                             # r0=|K|/(4 pi T)
        T=np.sqrt(1+R@R-(O*O)@(R*R))/(4*pi*.1*min(1.,*(R/np.sqrt(1+R*R)))); E,J1,J2,S=charges(T,R,n,O); d=E-abs(J1)-abs(J2); md=min(md,d/E*(1+R@R)); worst=max(worst,S/float(sstar_d(np.array([d]),np.array([abs(J1)]),np.array([abs(J2)]))[0]))
    print('%d helical equilibria: smallest max(|Omega_1|,|Omega_2|) = %.6f;  min of (E-|J1|-|J2|)(1+R1^2+R2^2)/E = %.3f;  largest S/S*_K at thickness 0.1: %.3f'%(cnt,mn,md,worst)); assert mn>1 and md>0 and worst<1
    # first law under variation of (R1,R2,T)
    n=np.array([1.,2.])
    def eqm(R):
        for c1 in (-.33,-.1,.2,.5):
            for c2 in (.65,.4,.9): 
                O=equilibrium(R,n,np.array([1+c1/R[0]**2,-1-c2/R[1]**2]))
                if O is not None: return O
    def full(x): R=np.exp(x[:2]); O=eqm(R); return np.array(charges(np.exp(x[2]),R,n,O)),O
    x=np.log(np.array([10.,10.,300.])); q,O=full(x); print('n=(1,2), R1=R2=10: Omega =',O); h=1e-4
    for i in range(3): e=np.eye(3)[i]; dq=(full(x+h*e)[0]-full(x-h*e)[0])/(2*h); print('   first law defect, direction %d: %.1e (relative)'%(i,abs(dq[0]-np.exp(x[2])*dq[3]-O[0]*dq[1]-O[1]*dq[2])/abs(dq[0])))
    Q=np.array([11.,5.,5.]); Ss=float(sstar_d(np.array([1.]),np.array([5.]),np.array([5.]))[0]); print('total charges (11,5,5): S*_K=%.5f'%Ss)
    for R2 in (5.,10.,20.):
        def eq(z):
            a=1/(1+np.exp(-z[0])); T=np.exp(z[1]); R=np.array([np.exp(z[2]),R2]); O=eqm(R); E,J1,J2,S=charges(T,R,n,O); h=np.array(kerr(np.sqrt(a),a,a)); return np.array([h[0]+E,h[1]+abs(J1),h[2]+abs(J2)])-Q,h[3]+S,h[3],T,O,R
        z=fsolve(lambda z:eq(z)[0],[np.log(.38/.62),np.log(200*(R2/5)**4),np.log(R2)],xtol=1e-12); v=eq(z); K=np.sqrt(1+v[5]@v[5]-(v[4]**2)@(v[5]**2)); print('   R=%4.0f: hole a=%.4f, ring r0=%.1e, charge defect %.0e, (S_c+S_r)/S*_K = %.4f'%(R2,1/(1+np.exp(-z[0])),K/(4*pi*v[3]),np.abs(v[0]).max(),v[1]/Ss)); assert v[1]<Ss
    # (e) with the restriction |Omega_i|=n_i Omega of arXiv:1012.5081 there is no equilibrium for n1!=n2
    import sympy as sp
    x1,x2,w=sp.symbols('x1 x2 w',positive=True); n1,n2=sp.symbols('n1 n2',positive=True); A=1+x1+x2; B=n1**2*x1+n2**2*x2; K2=A-w**2*B; Kz=w*B; FF=(Kz**2+K2*B)*K2                      # x_i=R_i^2, (8 T F)^2
    assert sp.simplify(FF-A*B*K2)==0; L=sp.log(A*B*K2)/2; d=(n2**2*sp.diff(L,x1)-n1**2*sp.diff(L,x2))/(n2**2-n1**2)                                                                     # derivative along R0^2=A at fixed B
    assert sp.simplify(d-(1/A+1/K2)/2)==0; print('|Omega_i|=n_i Omega, n1!=n2: d ln F/d R0^2 at fixed n1^2 R1^2+n2^2 R2^2 is (1/R0^2+1/|K|^2)/2 > 0, so there is no equilibrium (sympy)')
    print('ALL CHECKS PASSED')
if __name__=='__main__': main()
