"""STEP X9 (rigorous, except the table of the window function).  The derivative of the threshold function, Dd(h_*)F, for explicit perturbations F(r) of the data.
Dd(h_*)F=psi_*(F o r_*)/scale, where P_*f=psi_*(f) Eh_* is the Riesz projection of S_* for the growing mode and scale the normalisation of e(S) in manifold_A.npz (section 8.1).
Method.  psi_a(f)=sum_{n<Nc} w_n f_n (f=sum f_n e_n on D, w=approximate left eigenvector of S_c, |w|_2=1), |psi_a|<=sqrt2.  With rho=psi_a o (S_B+lam),
    |rho|<=sqrt2 (|S_c^T w+lam w|_2+eps),   psi_B-psi_a/psi_a(E1)=-(1/psi_a(E1)) rho o T,  T=reduced resolvent of S_B at -lam, |T|<=Rb (contour |z+100.15|=60).
The change from S_B to S_* is bounded as in correction.py.  r=sigma_*(0) xi, xi=x_*(0,eta).
usage: transversality.py bgqH.txt background_cert.json mode.txt evolve.npz existence.json eigenmode.json correction.json manifold_A.npz out.json"""
import sys,json,os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np,fc,slices as sl,certify_background as cb,spectrum as sp; from fc import *
INF=1+1e-9; up_=lambda x:float(arb(x).upper())*INF
def main(a):
    J=json.load(open(a[2])); ex=json.load(open(a[5])); em=json.load(open(a[6])); co=json.load(open(a[7])); sc=float(np.load(a[8])['scale']); s=sp.Spec(a[4]); Nc=s.Nc; lam=100.15346556405219; assert abs(arb(co['lam'])-lam)<1e-13
    # left eigenvector (inverse iteration) and its verified residual
    w=np.random.default_rng(1).standard_normal(Nc)
    for _ in range(4): w=np.linalg.solve(s.Sc.T+(lam+1e-7)*np.eye(Nc),w); w/=np.linalg.norm(w)
    w/=np.linalg.norm(w)*(1+1e-12); res=(np.linalg.norm(s.Sc.T@w+lam*w)+sp.gam(Nc)*(sp.fro(s.Sc)+lam))*INF; rho=np.sqrt(2)*(res+s.eps)*INF
    # growing mode at S=0
    flint.ctx.prec=256; semi=tuple(int(v) for v in np.load(a[4])['semi']); L=open(a[3]).read().split('\n'); M,N0,*_=map(int,L[0].split()); E_=cb.dft(arb_mat([[arb(t).mid() for t in l.split()] for l in L[2:2+N0]]),M,N0,1)
    sl.init(a[1],tuple(J['semi']),320,256); ch=sl.coshn(400,fc.rho_of(fc.X.bb,semi)); f0=sl.functions(arb(0)); E0=sl.slice_(E_,arb(0)); H=f0['H']; x=sl.eta_(f0['a0'])
    def psia(p):
        """psi_a(p), sup norm of p on D (balls)"""
        c=[v*h for v,h in zip(p.c,ch)]; e=arb(p.e); return sum((v*float(t) for v,t in zip(c,w)),arb(0))+arb(0,up_(2*e)),up_(sum((abs(v) for v in c),arb(0))+e)
    pE,nE=psia(E0); Rb=co['Rb']*(1+1e-6); Gam=ex['Gamma']; d=2*np.pi*Gam*lam*em['rho']*INF; e10=60/59.9*Rb*d*INF; pE=pE+arb(0,2*e10); assert not pE.contains(0)
    chi=up_((arb(rho)+2*(co['dlam']+1e-13))*Rb/abs(pE)); Rp=(1+Rb*Gam)/40.1*INF; Rs=Rp/(1-Rp*ex['dS'])*INF; e0=float(abs(sl.at0(E0)).lower())-1e-9; dP=60*Rs*ex['dS']*Rp*INF; e21=60/59.9*1.001*Rs*ex['dS']*nE*INF
    print('left eigenvector: residual %.2e, |rho|<=%.2e; psi_a(E0)=%s; |psi_B-psi_a/psi_a(E1)|<=%.2e'%(res,rho,pE.str(10),chi)); out={}
    def Lam(p): v,n=psia(p); v=v/pE; v=v+arb(0,chi*n); return (v+arb(0,up_((dP*n+up_(abs(v))*e21)/(e0-e21))))/sc
    x2=x*x; one=sl.P1([arb(1)]); fam=[('h_* (amplitude of the scalar field)',H),('1 (symmetry, must be 0)',one),('xi',x),('xi^2',x2),('xi^3',x2*x),('xi^4',x2*x2)]
    for nm,p in fam: v=Lam(p); out[nm]=v.str(12); print('Dd(h_*)F for F = %-38s: %s   %s'%(nm,v.str(12),'sign certified' if not v.contains(0) else ''))
    v=Lam(H); assert v<0; print('increasing the amplitude of h_* decreases d (side of trapped spheres): OK')
    # window function (float, not rigorous): Dd(h_*)F=int_0^1 W(xi/xi_1) dF/d(xi/xi_1),  W=K(eta) from Legendre moments of f=F o r_*
    P=np.polynomial; b=1.05; chf=np.array([float(v.mid()) for v in ch[:Nc]]); wt=w*chf/float(pE.mid())/sc; deg=110; K=np.zeros(deg+1)
    for n in range(deg+1): c=np.zeros(n+1); c[n]=1; t=P.chebyshev.chebint(P.legendre.Legendre(c).convert(kind=P.Chebyshev).coef,lbnd=-1)*b/2; K[n]=(2*n+1)/b*(t@wt[:len(t)])
    et=np.linspace(0,1.05,22); xf=np.array([float(v.mid()) for v in x.c]); xi=P.chebyshev.chebval(2*et/b-1,xf); x1=P.chebyshev.chebval(2/b-1,xf); W=P.legendre.legval(2*et/b-1,K); print('window function (not rigorous), last Legendre coefficients %.1e\n r/r_*: '%abs(K[-5:]).max()+' '.join('%.3f'%v for v in xi/x1)+'\n W    : '+' '.join('%.3f'%v for v in W)); out['window']=dict(r=(xi/x1).tolist(),W=W.tolist(),legendre=K.tolist())
    # consistency: int K f' for f=H_*
    e2=np.linspace(0,1.05,4001); fh=P.chebyshev.chebval(2*e2/b-1,np.array([float(v.mid()) for v in H.c])); print(' int W dh_* = %.6f'%np.sum((P.legendre.legval((e2[1:]+e2[:-1])/b-1,K))*np.diff(fh))); json.dump(out,open(a[9],'w'),indent=1)
if __name__=='__main__': main(sys.argv)
