"""Lemma 4.3 of solution.md: the exchange along ONE trajectory is a total time derivative up to small terms.  Checked in two independent ways.
Pi = int int_{r~>r(t)} q~ f~ dz~,  E = int int_{r~>r(t)} eps~ f~ dz~ = M_ADM - m(t,r(t)),  calF = int int_{r~>r(t)} F~ f~ dz~ (F: smooth force in (3.6)),
B = e^{mu-lam}[ m/(r(r-2m)) - L/(r(r^2+L)) ],  thh = theta + Pi/r,  beta = (1/2) ln((r-2m)/(r-2M_ADM)) - ln(cosh thh/cosh theta).
(4.6)  theta' = -B - (Pi'-calF)/r ,   (ln eps)' = E'/(r-2m) - (u/r)(Pi'-calF)
(4.7)  thh' = -B + calF/r - Pi r'/r^2 ,   (ln eps - beta)' = r' E/((r-2m)(r-2M_ADM)) + (tanh thh - tanh theta) thh' + u (calF/r - Pi r'/r^2)
Part 1 (sympy): (4.6) => (4.7), exactly.
Part 2 (numerics): random smooth f(r,w,L) at one time.  theta', eps' come from the characteristic system (1.1)-(1.3); Pi', E' are computed as
  int (d q~/dt) f~ dz~ over r~>r with the FULL force of (1.1) (no use of antisymmetry or of (3.5),(3.6)) + flux through the moving sphere.
  Also tested for r > 2.05 M_ADM: the bounds (4.11): |Pi|/r <= E/(r-2M_ADM), |F| <= s(r) eps, F <= eps/r, s = max{2M_ADM/(r(r-2M_ADM)), 1/r}."""
import numpy as np, sympy as sp
from scipy.integrate import cumulative_simpson, simpson
def symbolic():
    r,E,Pi,F,B,MA,rd,Ed,Pd,T,U=sp.symbols('r E Pi F B M_A rd Ed Pd T U')           # T=tanh(thh), U=tanh(theta)=u; d = time derivative
    m=MA-E; a=sp.log((r-2*m)/(r-2*MA))/2
    thd=-B-(Pd-F)/r; dle=Ed/(r-2*m)-U/r*(Pd-F)                                     # (4.6)
    thhd=thd+Pd/r-Pi*rd/r**2; betad=sp.diff(a,r)*rd+sp.diff(a,E)*Ed-(T*thhd-U*thd)
    ok1=sp.simplify(thhd-(-B+F/r-Pi*rd/r**2))==0
    ok2=sp.simplify(dle-betad-(rd*E/((r-2*m)*(r-2*MA))+(T-U)*thhd+U*(F/r-Pi*rd/r**2)))==0
    print("part 1 (symbolic): (4.7) first equation",ok1,"  second equation",ok2,flush=True)
def numeric(seed,scale):
    rng=np.random.default_rng(seed); Mp=1.0; e=np.exp
    xw,ww=np.polynomial.legendre.leggauss(40); nr=1601; R=np.linspace(2.5,14,nr)
    W,wW=9*xw,9*ww; Lg,wL=30+30*xw,30*ww; WW,LL=np.meshgrid(W,Lg,indexing='ij'); QW=np.outer(wW,wL)
    F=np.zeros((nr,40,40)); r_=R[:,None,None]
    for _ in range(5):
        r0,sr,w0,sw,l0,sl,a=rng.uniform(3.5,11),rng.uniform(.5,1.),rng.uniform(-3,3),rng.uniform(.9,1.5),rng.uniform(5,40),rng.uniform(4,8),scale*10**rng.uniform(-5.5,-4)
        F+=a*np.exp(-((R-r0)/sr)**2)[:,None,None]*np.exp(-((WW-w0)/sw)**2-((LL-l0)/sl)**2)
    V=np.sqrt(1+WW**2+LL/r_**2); c=np.pi/R**2; s2=lambda g:np.sum(QW*g*F,(1,2))
    rho,p,j=c*s2(V),c*s2(WW**2/V),c*s2(WW)
    m=Mp+cumulative_simpson(4*np.pi*R**2*rho,x=R,initial=0); MA=m[-1]; x=1-2*m/R; lam=-.5*np.log(x); mup=(m/R**2+4*np.pi*R*p)/x
    C=cumulative_simpson(mup,x=R,initial=0); mu=.5*np.log(1-2*MA/R[-1])-(C[-1]-C); lamp=(4*np.pi*R*rho-m/R**2)/x; lamt=-4*np.pi*R*e(lam+mu)*j
    X=lambda a:a[:,None,None]; ex=e(mu-lam)
    wdot=-X(lamt)*WW-X(ex*mup)*V+X(ex)*LL/(r_**3*V); rdot=X(ex)*WW/V; ld=X(lamt)+X(lamp)*rdot
    eps=X(e(-lam))*V; S=-X(e(mu+2*lam)*m/R**2)*(V+WW**2/V)+X(e(mu))*LL/(r_**3*V)
    d=4*np.pi**2*e(lam); Iq,Ie,IS,Iqd,Ied=[d*s2(g) for g in (X(e(lam))*WW,eps,S,X(e(lam))*(ld*WW+wdot),X(e(-lam))*((WW*wdot-LL/r_**3*rdot)/V-ld*V))]
    sr=np.maximum(2*MA/(R*(R-2*MA)),1/R); ok=R>2.05*MA; bS=np.max((np.abs(S)/(X(sr)*eps))[ok]); bP=np.max((S/(eps/r_))[ok]); out=[]
    for i in 2*rng.integers(60,650,40):                                    # even index: Simpson on both sides
        w0,L0=2*rng.normal(),rng.uniform(0,50); r=R[i]; v0=np.sqrt(1+w0*w0+L0/r**2); u=w0/v0; N=np.sqrt(1+L0/r**2); rd=ex[i]*u
        wd=-lamt[i]*w0-ex[i]*mup[i]*v0+ex[i]*L0/(r**3*v0); thd=(wd/N+w0*L0/(r**3*N**3)*rd)/np.sqrt(1+(w0/N)**2)
        dle=(w0*wd-L0/r**3*rd)/v0**2-(lamt[i]+lamp[i]*rd); tail=lambda g:simpson(g[i:],x=R[i:])
        flux=lambda g:4*np.pi**2*e(mu[i])*np.sum(QW*g*(WW/V[i]-u)*F[i])         # 4 pi^2 e^{mu-lam} (u~-u) f~ dq~ dL~
        Pi,E,F0=tail(Iq),tail(Ie),tail(IS); Pd=tail(Iqd)+flux(e(lam[i])*WW); Ed=tail(Ied)+flux(eps[i]); B=ex[i]*(m[i]/(r*(r-2*m[i]))-L0/(r*(r*r+L0)))
        out.append([abs(thd+B+(Pd-F0)/r),abs(dle-Ed/(r-2*m[i])+u/r*(Pd-F0)),abs((Pd-F0)/r),abs(Ed/(r-2*m[i])),abs(E-MA+m[i]),abs(Pi)/r*(r-2*MA)/E if r>2.05*MA else 0])
    o=np.max(out,0)
    print(f"part 2 seed {seed}: M_ADM-M'={MA-1:.4f}; residuals of (4.6) {o[0]:.0e}, {o[1]:.0e} (exchange terms up to {o[2]:.1e}, {o[3]:.1e}); |E-(M_ADM-m)| {o[4]:.0e}; (4.11): |Pi|(r-2M_ADM)/(rE) <= {o[5]:.3f}, |F|/(s eps) <= {bS:.3f}, r F/eps <= {bP:.3f}",flush=True)
if __name__=='__main__':
    symbolic()
    for s in range(1,5): numeric(s,1.)              # heavy matter: the identity is exact, not a small-mass expansion
    for s in range(5,11): numeric(s,.05)           # light matter, as in the application
