#!/usr/bin/env python3
"""Numbers and small lemmas quoted in Secs. 3-5 of solution.md that have no script of their own.
(a) Prop. 3: A=(r^2+a^2)/Xi_a at fixed k=2 pi J1/S obeys d ln A/d ln r = 2(A+1)/(2A+1-r^2) > 1, hence d ln S/d ln r > 1 at fixed J_i/S
(b) Sec. 4.3: S of the published M=10 rings and of the exact flat ring divided by the leading-order thin-ring value at the same (E,J)
(c) Sec. 5.2: closed form of the corner a -> -1, x -> infinity of the thin-Saturn scan
(d) Sec. 5.2, remark: the charges (E,J1,J2)=(11,5,5)
(e) Sec. 5.1: neutral ring thickness of the exchange ring <-> hole at the folds of the thin-Saturn family
Points (c),(e) follow suggestions of reviews/review2.md; the code is independent of the reviewer's."""
import numpy as np, sympy as sp, json, os, sys, warnings; warnings.filterwarnings('ignore'); H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from scipy.optimize import brentq
from gg_entropy import sstar_d, kerr, delta, _state
pi=np.pi
# (b)
def lead(E,J):
    u=brentq(lambda u:np.sqrt(u*(1+3*u)*(2+3*u))/(3*(1+u)**1.5)-J/E,1e-9,1e7); R=np.sqrt(u); mu=E/(3*pi*R*(1+u)**1.5); return R,2*mu*np.sqrt(1+u)/R,8*pi**2*mu*mu*R*np.sqrt(2+3*u)      # R, eps, S
if __name__=='__main__':
    # (a)
    r,a,b=sp.symbols('r a b',positive=True); A=(r**2+a**2)/(1-a**2); k=a*(1+r**2)/(r*(1-a**2)); assert sp.simplify(A**2-(r**2-1)*A-r**2*(1+k**2))==0
    m=(r**2+a**2)*(r**2+b**2)*(1+r**2)/(2*r**2); S=sp.pi**2*(r**2+a**2)*(r**2+b**2)/(2*r*(1-a**2)*(1-b**2)); J1=sp.pi*a*m/(2*(1-a**2)**2*(1-b**2)); assert sp.simplify(2*sp.pi*J1/S-k)==0
    dA=sp.diff(A,r)-sp.diff(A,a)*sp.diff(k,r)/sp.diff(k,a); assert sp.simplify(r*dA/A-2*(A+1)/(2*A+1-r**2))==0 and sp.simplify(A-r**2-a**2*(1+r**2)/(1-a**2))==0
    print('(a) d ln A/d ln r = 2(A+1)/(2A+1-r^2), A >= r^2: verified; so d ln S/d ln r = (>1)+(>1)-1 > 1')
    D=((7.4119,17.412),(7.4324,16.713),(7.4472,16.240),(7.4673,15.338),(7.5424,11.692),(7.4181,17.247),(7.4984,15.227),(7.6116,12.801),(7.7541,10.247),(7.9054,8.167)); print('(b) published M=10 rings:  J  R  eps  S/S_lead')
    for J,Ah in D: R,e,s=lead(10,J); print('      %.4f  %.3f  %.3f  %.3f'%(J,R,e,Ah/4/s))
    nu=sp.symbols('nu',positive=True); print('    flat ring: (1+nu) sqrt(1-nu^2) at eps=nu/(1+nu)^3:',', '.join('%.3f at eps=%.4f'%((1+n)*np.sqrt(1-n*n),e) for e in (.03,.1,4/27*(1-1e-12)) for n in [brentq(lambda n:n/(1+n)**3-e,1e-9,.5)]))
    # (c) lambda=2m/(x(1+a)^2) fixed, X^2=x/(2(1+a)) -> infinity:  D^2 = X^4, N=1-lam-2 w X^2 with lam ~ 1/X^2, w=Omega-1
    y,L,w,r0,s=sp.symbols('y L w r0 s',positive=True); N=1-L/y-2*w*y; W=sp.solve(sp.diff(y**2*N,y),w)[0]; lam=sp.symbols('lam',positive=True); N0=sp.simplify(N.subs(w,W).subs(L,lam*y)); assert sp.simplify(N0-(1-2*lam)/3)==0
    n=N0; T=sp.sqrt(n)/(4*sp.pi*r0); F=y*sp.sqrt(n)/(8*T); Jr=y*y/(8*T*sp.sqrt(n)); dr=2*F+W.subs(L,lam*y)*Jr; g=sp.simplify((sp.pi*dr/(F/T)).subs(lam,(1-s**2)/2)); assert sp.simplify(g-sp.sqrt(3)/16*(3*s+1/s)/r0)==0
    print('(c) |K|^2=(1-2 lam)/3, S*/S_r = (sqrt3/16)(3s+1/s)/r0 with s^2=1-2 lam; minimum %s at lam=1/3'%sp.simplify(g.subs(s,1/sp.sqrt(3))))
    from scan_thin_saturn import saturns, NAMES
    ix={q:i for i,q in enumerate(NAMES)}
    for l in (.05,.2,1/3,.45):
        x=1e10; e=1e-5; o=np.ones(1)
        for _ in range(100): e=np.sqrt(2*2*(1+(1-e)**2)*1/2/(x*l))                          # r+=1,b=0: m=(1+a^2)
        for i,R in saturns(o,-o,e*o,o,o,(x-1)*o,.1*o,0*o,o):
            if len(R): print('    lam=%.3f: |K|^2 %.5f (%.5f), gain %.4f (%.4f), S_c/S_r %.0e, E_c/M_r %.0e'%(l,R[0,ix['N']],(1-2*l)/3,R[0,ix['gain']],np.sqrt(3)/16*(3*np.sqrt(1-2*l)+1/np.sqrt(1-2*l))/.1-1,R[0,ix['Sc']]/R[0,ix['Sr']],kerr(1.,-(1-e),0.,e,1.)[0]/R[0,ix['Mr']]))
    # (d)
    st,ph,_=sstar_d(1.,5.,5.,True); L=np.linspace(-3,8,1201)[:,None]; J=np.concatenate([[0],10**np.linspace(-6,3,400)])[None,:]; SS,JJ=[q.copy() for q in np.broadcast_arrays(np.exp(L),J)]; rr,ea,eb=_state(SS,JJ,np.full(SS.shape,5.)); a_,b_=1-ea,1-eb; Tt=rr*(1+rr**2)*(1/(rr**2+a_**2)+1/(rr**2+b_**2))-1/rr
    print('(d) (E,J1,J2)=(11,5,5): S*=%.4f, phase of rank %d; smallest E-|J1|-|J2| of a hole with J2=5: %.3f > 1, so no single hole can carry all of J2'%(st[0],2*ph[0],np.where(Tt>=0,delta(rr,ea,eb),np.inf).min()))
    # (e) per unit thickness: M_r=M1 r0, J_r=J1 r0, S_r=S1 r0^2.  First-order gain of r0->(1-e)r0 with the charges given to the hole: e[(M_r-Oc J_r)/T_c-2S_r], zero only at r0*=(M1-Oc J1)/(2 S1 T_c)
    rng=np.random.default_rng(12); nh=nf=cold=0; best=(9,)
    while nh<700:
        rp=10**rng.uniform(-2.5,1.7); aa=rng.choice([-1,1])*(1-10**rng.uniform(-3,0))*rng.choice([1,.2]); bb=(1-10**rng.uniform(-3,0))*rng.choice([0,1]); _,_,_,_,Tc,O1,O2=kerr(rp,aa,bb)
        if Tc<=0 or abs(O1)>1 or abs(O2)>1: continue
        nh+=1; xs=rp*rp*(1+np.logspace(-2,7,4001)); Xa=1-aa*aa; y0=rp*rp; mm=(y0+aa*aa)*(y0+bb*bb)*(1+y0)/(2*y0); c=2*mm/(xs+bb*bb); c1=-c/(xs+bb*bb); op=1+aa
        L2,L2x,Lp,Lpx,pp,ppx=-1+c/op**2,c1/op**2,(xs+aa*aa)/Xa-c*aa/(Xa*op),1/Xa-c1*aa/(Xa*op),(xs+aa*aa)/Xa+c*aa*aa/Xa**2,1/Xa+c1*aa*aa/Xa**2
        B0=bb*bb*(y0+aa*aa)*(1+y0)/y0; q=xs+1+aa*aa+y0-B0/(xs+bb*bb); D2=(xs-y0)*q/Xa**2; D2x=(q+(xs-y0)*(1+B0/(xs+bb*bb)**2))/Xa**2; AA,BB,CC=D2x*pp+D2*ppx,D2x*Lp+D2*Lpx,D2x*L2+D2*L2x; disc=BB*BB-AA*CC; sq=np.sqrt(np.maximum(disc,0))
        for ww in (np.where(BB>0,-CC/(BB+sq),(-BB+sq)/AA),np.where(BB>0,(-BB-sq)/AA,-CC/(BB-sq))):
            Nn=-(L2+2*ww*Lp+ww*ww*pp); ok=(disc>0)&(D2>0)&(Nn>0)&(1+ww>0); D_=np.sqrt(D2); F1=pi*D_/2; J1_=pi*D_*(Lp+ww*pp)/(2*Nn); M1=2*F1+(1+ww)*J1_; S1=2*pi**2*D_/np.sqrt(Nn); T1=np.sqrt(Nn)/(4*pi); f=np.where(ok,M1/J1_,np.nan); d=np.diff(f); j=np.where(d[1:]*d[:-1]<0)[0]+1
            for i in j:
                nf+=1; R=np.sqrt(pp[i]); lim=min(1,R/np.sqrt(1+R*R),(np.sqrt(xs[i])-rp)/np.sqrt(1+xs[i])); rs=(M1[i]-O1*J1_[i])/(2*S1[i]*Tc)/lim; cold+=T1[i]/Tc/lim<.3; best=min(best,(rs,rp,aa,bb,xs[i]/y0))
    print('(e) %d holes with |Omega_c|<=1, %d folds; rings colder than the hole exist inside eps<0.3 at %d of them; smallest neutral thickness eps* = %.2f (r+=%.3g a=%.3f b=%.3f x/r+^2=%.2f)'%((nh,nf,cold)+best)); assert best[0]>.3
    print('ALL CHECKS PASSED')
