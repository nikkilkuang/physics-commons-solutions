#!/usr/bin/env python3
"""Check C1 (high-precision numerics, Kerr): 
 (i)  with the Kinnersley tetrad in ingoing Kerr coordinates (v,r,th,ph*), the NP operator of the exact identity (check B1),
        P = (D-3eps+epsb-4rho-rhob)(Delta-4gamma+mu) - (del+pib-alphab-3beta-4tau)(delb-4alpha+pi) - 3 Psi2 ,
      satisfies   2 Sigma P psi = Delta^-2 T ( Delta^2 psi )   with T the s=+2 operator, eq. (3) of Millet arXiv:2302.06946;
 (ii) the horizon-regular stationary solutions  psi^M = p_m(r) 2Y_{2m}(th) e^{i m ph*}  of  T u = 0 :  p_m polynomial of degree 4,
        p_0 = Delta^2 ,   p_m ~ F(-4,1;-1+2 i a m/(r+-r-);(r+-r)/(r+-r-))   (Prop. 6.40 loc. cit.), leading coefficient normalised to 1;
 (iii) in the horizon-regular tetrad  l=(Delta/(r^2+a^2)) l^K the profile is  R_m = p_m/(r^2+a^2)^2 -> 1 at infinity; no other l=2 solution
        that is smooth at r=r+ ;  R_m(r) is printed for a few radii.
 (iv) spin -2 (used in Corollary F): the primed operator  P' = (Delta+3gamma-gammab+4mu+mub)(D+4eps-rho) - (delb-taub+betab+3alpha+4pi)(del-tau+4beta) - 3 Psi2
      satisfies  2 Sigma zeta^4 P'(zeta^-4 psi) = Delta^2 T_{-2}(Delta^-2 psi),  zeta = r - i a cos(th),  T_{-2} = eq. (3) with s=-2;
      the static part of T_{-2} separates in -2Y_{lm}.  (P' is P of (i) after the exchange (l,n,m)->(n,l,mb), i.e. kappa->-nu, sigma->-lambda,
      rho->-mu, eps->-gamma, tau->-pi, beta->-alpha and vice versa; this substitution is done by hand, not by the script.)"""
import mpmath as mp, sys
mp.mp.dps=50
M=mp.mpf(1)
ok=True
def setup(a):
    rp=M+mp.sqrt(M*M-a*a); rm=M-mp.sqrt(M*M-a*a); return rp,rm
def Y22(m,th):   # spin-weight 2, l=2 harmonics (unnormalised), convention eth-raising: sY ~ e^{i m ph}
    c,s=mp.cos(th),mp.sin(th)
    return {2:(1-c)**2, 1:s*(1-c), 0:s*s, -1:s*(1+c), -2:(1+c)**2}[m]
def pm(m,a):
    rp,rm=setup(a); d=rp-rm
    if m==0 or a==0: return lambda r: ((r-rp)*(r-rm))**2
    c=-1+2j*a*m/d
    co=[mp.rf(-4,k)*mp.rf(1,k)/(mp.rf(c,k)*mp.factorial(k)) for k in range(5)]
    lead=co[4]/d**4          # ((rp-r)/d)^4 = (r-rp)^4/d^4
    return lambda r: sum(co[k]*((rp-r)/d)**k for k in range(5))/lead
def T_millet(u,a,s=2):   # eq (3), acting on u(v,r,th,ph)
    def op(v,r,th,ph):
        D=lambda n: mp.diff(u,(v,r,th,ph),n)
        De=r*r-2*M*r+a*a; dDe=2*(r-M); st,ct=mp.sin(th),mp.cos(th)
        ur,urr=D((0,1,0,0)),D((0,2,0,0))
        e=-a*a*st**2*D((2,0,0,0))-2*a*D((1,0,0,1))-D((0,0,0,2))/st**2-(D((0,0,2,0))+ct/st*D((0,0,1,0)))
        e+=-(De*urr+(s+1)*dDe*ur)
        e+=-2*(a*a+r*r)*D((1,1,0,0))-2*a*D((0,1,0,1))+4*s*(r-M)*ur-2j*s*ct/st**2*D((0,0,0,1))
        e+=-2*((1-2*s)*r-1j*a*s*ct)*D((1,0,0,0))+(s*s*(ct/st)**2+s)*u(v,r,th,ph)
        return e
    return op
def NPop(psi,a):
    def coeffs(r,th):
        st,ct=mp.sin(th),mp.cos(th); De=r*r-2*M*r+a*a; Sig=r*r+(a*ct)**2
        rho=-1/(r-1j*a*ct); rb=mp.conj(rho); be=-rb*ct/st/(2*mp.sqrt(2)); pi=1j*a*rho**2*st/mp.sqrt(2); tau=-1j*a*rho*rb*st/mp.sqrt(2)
        mu=rho**2*rb*De/2; ga=mu+rho*rb*(r-M)/2; al=pi-mp.conj(be); psi2=M*rho**3
        return dict(rho=rho,be=be,pi=pi,tau=tau,mu=mu,ga=ga,al=al,psi2=psi2,De=De,Sig=Sig,st=st,ct=ct)
    def l(F):
        return lambda v,r,th,ph: mp.diff(F,(v,r,th,ph),(0,1,0,0))+(2*(r*r+a*a)*mp.diff(F,(v,r,th,ph),(1,0,0,0))+2*a*mp.diff(F,(v,r,th,ph),(0,0,0,1)))/(r*r-2*M*r+a*a)
    def n(F): return lambda v,r,th,ph: -(r*r-2*M*r+a*a)/(2*(r*r+(a*mp.cos(th))**2))*mp.diff(F,(v,r,th,ph),(0,1,0,0))
    def mm(F,sg=1):  # m (sg=1) or mbar (sg=-1)
        return lambda v,r,th,ph: (sg*1j*a*mp.sin(th)*mp.diff(F,(v,r,th,ph),(1,0,0,0))+mp.diff(F,(v,r,th,ph),(0,0,1,0))+sg*1j/mp.sin(th)*mp.diff(F,(v,r,th,ph),(0,0,0,1)))/(mp.sqrt(2)*(r+sg*1j*a*mp.cos(th)))
    A=lambda v,r,th,ph: n(psi)(v,r,th,ph)+(lambda c:-4*c['ga']+c['mu'])(coeffs(r,th))*psi(v,r,th,ph)
    C=lambda v,r,th,ph: mm(psi,-1)(v,r,th,ph)+(lambda c:-4*c['al']+c['pi'])(coeffs(r,th))*psi(v,r,th,ph)
    def P(v,r,th,ph):
        c=coeffs(r,th); cj=mp.conj
        return l(A)(v,r,th,ph)+(-4*c['rho']-cj(c['rho']))*A(v,r,th,ph)-mm(C)(v,r,th,ph)-(cj(c['pi'])-cj(c['al'])-3*c['be']-4*c['tau'])*C(v,r,th,ph)-3*c['psi2']*psi(v,r,th,ph),c
    return P
# (i)
for a in (mp.mpf(0),mp.mpf('0.6'),mp.mpf('0.95')):
    test=lambda v,r,th,ph: mp.exp(-0.3j*v+1j*2*ph)*(1/r+r*mp.sin(th)**2/7+mp.cos(th)/r**2)*(1+v/5+v*v/9)
    De=lambda r: r*r-2*M*r+a*a
    for pt in ((mp.mpf('0.3'),mp.mpf('3.1'),mp.mpf('1.1'),mp.mpf('0.4')),(mp.mpf('-0.7'),mp.mpf('7.9'),mp.mpf('2.2'),mp.mpf('1.4'))):
        v,c=NPop(test,a)(*pt); u=lambda v_,r,th,ph: De(r)**2*test(v_,r,th,ph)
        lhs=2*c['Sig']*v; rhs=T_millet(u,a)(*pt)/De(pt[1])**2
        res=abs(lhs-rhs)/abs(rhs); good=res<mp.mpf(10)**-15; ok&=good
        print("a=%-5s operator identity at r=%s : relative residual %s %s"%(mp.nstr(a,3),mp.nstr(pt[1],3),mp.nstr(res,3),"OK" if good else "FAIL"))
# (ii),(iii)
for a in (mp.mpf(0),mp.mpf('0.6'),mp.mpf('0.95')):
    for m in (-2,-1,0,1,2):
        p=pm(m,a); u=lambda v,r,th,ph: p(r)*Y22(m,th)*mp.expj(m*ph)
        res=max(abs(T_millet(u,a)(mp.mpf(0),r,mp.mpf('1.2'),mp.mpf('0.5')))/abs(u(0,r,mp.mpf('1.2'),mp.mpf('0.5'))) for r in (mp.mpf('2.3'),mp.mpf('5.7')))
        good=res<mp.mpf(10)**-15; ok&=good
        R=lambda r: p(r)/(r*r+a*a)**2
        rp,_=setup(a)
        print("a=%-5s m=%+d residual %-9s R(r+)=%s R(3)=%s R(10)=%s R(1e6)=%s %s"%(mp.nstr(a,3),m,mp.nstr(res,2),mp.nstr(R(rp),4),mp.nstr(R(mp.mpf(3)),5),mp.nstr(R(mp.mpf(10)),5),mp.nstr(R(mp.mpf(10)**6),8),"OK" if good else "FAIL"))
# (iv)
def NPop4(psi,a):
    X=lambda F,n,pt: mp.diff(F,pt,n)
    def co(r,th):
        st,ct=mp.sin(th),mp.cos(th); De=r*r-2*M*r+a*a; rho=-1/(r-1j*a*ct); rb=mp.conj(rho); be=-rb*ct/st/(2*mp.sqrt(2)); pi=1j*a*rho**2*st/mp.sqrt(2); tau=-1j*a*rho*rb*st/mp.sqrt(2)
        mu=rho**2*rb*De/2; ga=mu+rho*rb*(r-M)/2; al=pi-mp.conj(be); return rho,be,pi,tau,mu,ga,al,M*rho**3,De,r*r+(a*ct)**2
    l=lambda F: lambda v,r,th,ph: X(F,(0,1,0,0),(v,r,th,ph))+(2*(r*r+a*a)*X(F,(1,0,0,0),(v,r,th,ph))+2*a*X(F,(0,0,0,1),(v,r,th,ph)))/(r*r-2*M*r+a*a)
    n=lambda F: lambda v,r,th,ph: -(r*r-2*M*r+a*a)/(2*(r*r+(a*mp.cos(th))**2))*X(F,(0,1,0,0),(v,r,th,ph))
    mm=lambda F,sg: lambda v,r,th,ph: (sg*1j*a*mp.sin(th)*X(F,(1,0,0,0),(v,r,th,ph))+X(F,(0,0,1,0),(v,r,th,ph))+sg*1j/mp.sin(th)*X(F,(0,0,0,1),(v,r,th,ph)))/(mp.sqrt(2)*(r+sg*1j*a*mp.cos(th)))
    A=lambda v,r,th,ph: l(psi)(v,r,th,ph)-co(r,th)[0]*psi(v,r,th,ph)
    C=lambda v,r,th,ph: mm(psi,1)(v,r,th,ph)+(4*co(r,th)[1]-co(r,th)[3])*psi(v,r,th,ph)
    def P(v,r,th,ph):
        rho,be,pi,tau,mu,ga,al,p2,De,Sig=co(r,th); cj=mp.conj
        return n(A)(v,r,th,ph)+(3*ga-cj(ga)+4*mu+cj(mu))*A(v,r,th,ph)-mm(C,-1)(v,r,th,ph)-(-cj(tau)+cj(be)+3*al+4*pi)*C(v,r,th,ph)-3*p2*psi(v,r,th,ph),De,Sig
    return P
for a in (mp.mpf(0),mp.mpf('0.6'),mp.mpf('0.95')):
    test=lambda v,r,th,ph: mp.exp(-0.3j*v+1j*2*ph)*(1/r+r*mp.sin(th)**2/7+mp.cos(th)/r**2)*(1+v/5+v*v/9)
    ze=lambda r,th: r-1j*a*mp.cos(th)
    for pt in ((mp.mpf('0.3'),mp.mpf('3.1'),mp.mpf('1.1'),mp.mpf('0.4')),(mp.mpf('-0.7'),mp.mpf('7.9'),mp.mpf('2.2'),mp.mpf('1.4'))):
        val,De,Sig=NPop4(lambda v,r,th,ph: test(v,r,th,ph)/ze(r,th)**4,a)(*pt); lhs=2*Sig*ze(pt[1],pt[2])**4*val
        rhs=T_millet(lambda v,r,th,ph: test(v,r,th,ph)/(r*r-2*M*r+a*a)**2,a,s=-2)(*pt)*De**2; res=abs(lhs-rhs)/abs(rhs); good=res<mp.mpf(10)**-15; ok&=good
        print("spin -2: a=%-5s operator identity at r=%s : relative residual %s %s"%(mp.nstr(a,3),mp.nstr(pt[1],3),mp.nstr(res,3),"OK" if good else "FAIL"))
    # static, separated: for y(r) Y(th) e^{im ph} with Y = -2Y_{2m}, T_{-2} gives (radial expression) * Y: ratio T u/Y must not depend on theta
    for m in (1,2):
        Y=lambda th: Y22(-m,th)            # -2Y_{2m} ~ conj parity partner of 2Y_{2,-m}
        y=lambda r: 1/(r+1)+r/5
        q=[T_millet(lambda v,r,th,ph: y(r)*Y(th)*mp.expj(m*ph),a,s=-2)(mp.mpf(0),mp.mpf('3.3'),t,mp.mpf('0.5'))/Y(t) for t in (mp.mpf('0.7'),mp.mpf('1.9'))]
        res=abs(q[0]-q[1])/abs(q[0]); good=res<mp.mpf(10)**-15; ok&=good
        print("spin -2: a=%-5s m=%d static operator separates in -2Y_{2m}: theta-dependence %s %s"%(mp.nstr(a,3),m,mp.nstr(res,3),"OK" if good else "FAIL"))
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
