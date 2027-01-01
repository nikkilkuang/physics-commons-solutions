"""Interval-arithmetic proof of the two numerical inputs of Theorem 5 (solution.md, Section 5.9):  P = 2 kappa_loc/J^2 < 12^(-2/3)  and  gamma < S0.
Operator A(b,kappa) = d^2/dx^2 - |x| + b int dx' exp(-kappa (x-x')^2) on even functions, top eigenvalue E(b,kappa);  f(b,kappa) = E(b,kappa)+2 kappa/J^2;  b_loc = largest b with min_kappa f <= 0, kappa_loc = the minimiser there.
Trial function u = sum_i v_i exp(-a_i x^2): every inner product is a finite sum of closed forms, evaluated with Arb balls (python-flint, 200 bits).
 (1) Temple-Lehmann:  E <= eta+(|Au|^2-eta^2)/(eta-mu),  mu = second even eigenvalue of d^2-|x|  +  b sqrt(pi/kappa)  (Weyl)         -> f(b_-,kappa~) <= 0, so b_loc >= b_-
 (2) Rayleigh:  E(b_-,kappa) >= <u,A(b_-,kappa)u>, so f(b_-,.) > 0 at kappa_0 < kappa~ < kappa_1.  E is convex in kappa (sup over positive functions of convex functions), so f(b_-,.) > 0 outside (kappa_0,kappa_1);
     f increases with b, hence f(b_loc,.) > 0 there, i.e. kappa_0 < kappa_loc < kappa_1
 (3) Rayleigh with b_+:  f(b_+,kappa) > 0 for all kappa in [kappa_0,kappa_1] (subdivision, mean-value form)  -> b_loc <= b_+
 (4) distance |phi-u| from the residual and the gap, then |x(phi-u)| and |phi''-u''|, then S0 >= <x^2>/4 and gamma = (3/4)(|phi''|^2-P^2).
usage: python3 mf_certify.py [--new]       (needs: pip install --user python-flint; --new: compute the trial function again)"""
import sys,os,json
import numpy as np
from scipy.linalg import eigh
from flint import arb,ctx,fmpq
ctx.prec=200; J2=arb(fmpq(22028,100000)); PI=arb.pi()
def fl(a,b,k):                                                              # floating point: choose u (minimal residual)
    a=np.asarray(a); c=a[:,None]+a[None]; sp=np.sqrt(np.pi); I0=lambda c:sp*c**-.5; I2=lambda c:.5*sp*c**-1.5; I4=lambda c:.75*sp*c**-2.5
    H=-2*np.outer(a,a)*sp*c**-1.5-1/c+b*np.pi/np.sqrt(np.outer(a,a)+k*c); ak=a*k/(a+k); f=np.sqrt(np.pi/(a+k)); p=4*a*a; q=-2*a; d=a[:,None]+ak[None]
    G=np.outer(p,p)*I4(c)+(np.outer(p,q)+np.outer(q,p))*I2(c)+np.outer(q,q)*I0(c)+I2(c)-(p[:,None]+p[None])/c**2-(q[:,None]+q[None])/c; C=b*f[None]*(p[:,None]*I2(d)+q[:,None]*I0(d)-1/d)
    AA=G+C+C.T+b*b*np.outer(f,f)*I0(ak[:,None]+ak[None]); S=I0(c); eta=eigh(H,S,eigvals_only=True)[-1]; v=eigh(AA-2*eta*H+eta**2*S,S)[1][:,0]; return v*np.sign(v.sum())
class Trial:
    def __init__(s,a,v):
        s.a=[arb(float(x)) for x in a]; s.v=[arb(float(x)) for x in v]; n=len(a); s.R=range(n); s.I0=lambda c:(PI/c).sqrt(); s.I2=lambda c:PI.sqrt()/(2*c*c.sqrt()); s.I4=lambda c:3*PI.sqrt()/(4*c*c*c.sqrt())
        s.N=s.q2(lambda i,j,c:s.I0(c)); s.D=s.q2(lambda i,j,c:4*s.a[i]*s.a[j]*s.I2(c))/s.N; s.m1=s.q2(lambda i,j,c:1/c)/s.N; s.x2=s.q2(lambda i,j,c:s.I2(c))/s.N
        s.dd=s.q2(lambda i,j,c:16*s.a[i]**2*s.a[j]**2*s.I4(c)-8*s.a[i]*s.a[j]*c*s.I2(c)+4*s.a[i]*s.a[j]*s.I0(c))/s.N      # |u''|^2 with u''=sum v_i (4a_i^2 x^2-2a_i) e_i
    def q2(s,g): return sum((s.v[i]*s.v[j]*g(i,j,s.a[i]+s.a[j]) for i in s.R for j in s.R),arb(0))
    def K(s,k): return s.q2(lambda i,j,c:PI/(s.a[i]*s.a[j]+k*c).sqrt())/s.N
    def dK(s,k): return -s.q2(lambda i,j,c:PI*c/(2*(s.a[i]*s.a[j]+k*c)**arb(1.5)))/s.N
    def eta(s,b,k): return -s.D-s.m1+b*s.K(k)
    def Au2(s,b,k):                                                         # |A u|^2 / |u|^2
        ak=[x*k/(x+k) for x in s.a]; f=[(PI/(x+k)).sqrt() for x in s.a]; p=[4*x*x for x in s.a]; q=[-2*x for x in s.a]
        G=s.q2(lambda i,j,c:p[i]*p[j]*s.I4(c)+(p[i]*q[j]+q[i]*p[j])*s.I2(c)+q[i]*q[j]*s.I0(c)+s.I2(c)-(p[i]+p[j])/c**2-(q[i]+q[j])/c)
        C=s.q2(lambda i,j,c:2*b*f[j]*(p[i]*s.I2(s.a[i]+ak[j])+q[i]*s.I0(s.a[i]+ak[j])-1/(s.a[i]+ak[j]))); Q=s.q2(lambda i,j,c:b*b*f[i]*f[j]*s.I0(ak[i]+ak[j])); return (G+C+Q)/s.N
def show(n,x): print('  %-46s %s'%(n,x.str(8)))
if __name__=='__main__':
    kt=arb(fmpq(19462,10**6)); ok=[]; f_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data','mf_certify_trial.json')
    if '--new' in sys.argv: a=[float('%.4g'%x) for x in np.geomspace(.008,60,18)]; json.dump(dict(a=a,v=[float('%.5g'%x) for x in fl(a,.157373,.019462)]),open(f_,'w'))      # the proof does not depend on how u was found
    tr=json.load(open(f_)); a=tr['a']; u=Trial(a,tr['v']); print('trial function: %d Gaussians, data/mf_certify_trial.json'%len(a))
    z1,z2=-arb.airy_ai_zero(1,1),-arb.airy_ai_zero(2,1); show('even eigenvalues of -d^2+|x| (zeros of Ai\')',z1); show('',z2)
    # (1) lower end of b_loc
    bm=arb(fmpq(1573680,10**7)); mu=-z2+bm*(PI/kt).sqrt(); e=u.eta(bm,kt); r2=u.Au2(bm,kt)-e*e; E=e+r2/(e-mu); show('b_-',bm); show('eta (Rayleigh quotient)',e); show('residual |Au-eta u|',r2.sqrt()); show('mu (rest of the even spectrum is below)',mu); show('upper bound of E(b_-,k~)+2k~/J^2',E+2*kt/J2); ok.append(bool(E+2*kt/J2<0 and e>mu))
    # (2) bracket of kappa_loc
    L=lambda b,k:u.eta(b,k)+2*k/J2; dL=lambda b,k:b*u.dK(k)+2/J2; k0,k1=arb(fmpq(188,10**4)),arb(fmpq(202,10**4))
    for k in (k0,k1): show('<u,A u>+2 kappa/J^2 at b_-, kappa = %s'%k.str(5,radius=False),L(bm,k))
    ok.append(bool(L(bm,k0)>0 and L(bm,k1)>0 and k0<kt and kt<k1)); Pm,PM=2*k0/J2,2*k1/J2; show('=> P = 2 kappa_loc/J^2 <',PM); show('12^(-2/3)',arb(12)**(arb(-2)/3)); ok.append(bool(PM<arb(12)**(arb(-2)/3)))
    # (3) upper end of b_loc
    bp=arb(fmpq(1573780,10**7)); n=70; mn=None
    for i in range(n):
        m=arb(fmpq(188*2*n+14*(2*i+1),2*n*10**4)); h=arb(0,float(arb(fmpq(14,2*n*10**4)))*(1+1e-9)); val=L(bp,m)+dL(bp,m+h)*h; mn=val if mn is None or val.lower()<mn.lower() else mn
    show('b_+',bp); show('smallest <u,A u>+2 kappa/J^2 at b_+ (enclosure)',mn); ok.append(bool(mn>0))
    # (4) distance of phi and u.  phi: eigenfunction at (b_loc,kappa_loc), normalised, <phi,u> > 0
    dk=max(kt-k0,k1-kt,key=float); nK=(PI/k0).sqrt(); bb=bp
    et=u.eta(bm,kt); R=(u.Au2(bm,kt)-et*et).sqrt()+max(abs(et+Pm),abs(et+PM),key=float)+(bp-bm)*nK+bb*dk*PI.sqrt()/(2*k0*k0.sqrt())      # |(A(b_loc,kappa_loc)+P)u| <= R
    gap=z2-PM-bb*nK; si=R/gap; d=2*(si.asin()/2).sin(); show('|(A+P)u| <=',R); show('spectral gap >=',gap); show('|phi-u| <=',d)
    Me=R+(PM+bb*nK)*d; e0=(d**3*Me).sqrt(); w=(Me*Me+2*e0).sqrt(); show('|x(phi-u)|, |phi\'\'-u\'\'| <=',w)
    X=u.x2.sqrt()-w; Q=u.dd.sqrt()+w; S0=X*X/4; ga=(Q*Q-Pm*Pm)*3/4; show('S0 >= <x^2>/4 >=',S0); show('gamma <=',ga); ok.append(bool(X>0 and S0>ga)); show('(values for u: <x^2>, |u\'\'|^2)',u.x2); show('',u.dd)
    ok.append(bool(e>mu)); print('ALL INEQUALITIES CERTIFIED' if all(ok) else 'NOT CERTIFIED',ok); sys.exit(0 if all(ok) else 1)      # last entry: hypothesis eta > mu of Temple-Lehmann
