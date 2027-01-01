#!/usr/bin/env python3
"""CAS check of the thin-ring (blackfold) potential in an arbitrary Kerr-AdS5 background.

Metric: Hawking-Hunter-Taylor form of Kerr-AdS5 (unit AdS radius), coordinates rotating at
infinity; phi_nonrot = phi + a t, psi_nonrot = psi + b t.
A ring lies in plane 1 (theta = pi/2, where the psi-circle has zero size).
Checks:
 (0) the metric solves R_ab = -4 g_ab (numerically at random points, high precision)
 (1) -det h_(t,phi) = p(x)/Xi_a^2,  p = (x+a^2)(1+x) - 2 m x/(x+b^2),  x=r^2
 (2) -|d_t + Omega d_phi|^2 = (alpha^2-v^2) x + alpha^2(1+a^2) + 2 a alpha v - 2 m alpha^2/(x+b^2)
     with w = Omega - a, v = w/Xi_a, alpha = 1 - a v
 (3) p(x) = (x-x_+) q(x), q = x+1+a^2+x_+ - b^2 (x_+ + a^2)(1+x_+)/(x_+ (x+b^2))
 (4) alpha^2 - v^2 >= 0  <=>  |Omega| <= 1
"""
import sympy as sp, mpmath as mp, random
r,th,t,ph,ps=sp.symbols('r theta t phi psi',real=True)
a,b,m,Om,xp=sp.symbols('a b m Omega x_p',positive=True)
Xa,Xb=1-a**2,1-b**2
Dl=(r**2+a**2)*(r**2+b**2)*(1+r**2)/r**2-2*m
Dth=1-a**2*sp.cos(th)**2-b**2*sp.sin(th)**2
rho2=r**2+a**2*sp.cos(th)**2+b**2*sp.sin(th)**2
X=(t,ph,ps,r,th); n=5
def form(ct,cph,cps): return sp.Matrix([ct,cph,cps,0,0])
e0=form(1,-a*sp.sin(th)**2/Xa,-b*sp.cos(th)**2/Xb)
e1=form(a,-(r**2+a**2)/Xa,0); e2=form(b,0,-(r**2+b**2)/Xb)
e3=form(a*b,-b*(r**2+a**2)*sp.sin(th)**2/Xa,-a*(r**2+b**2)*sp.cos(th)**2/Xb)
g=-Dl/rho2*e0*e0.T+Dth*sp.sin(th)**2/rho2*e1*e1.T+Dth*sp.cos(th)**2/rho2*e2*e2.T+(1+r**2)/(r**2*rho2)*e3*e3.T
g[3,3]+=rho2/Dl; g[4,4]+=rho2/Dth
# (0) Einstein equation at random points, by high-precision numerical differentiation of the metric
mp.mp.dps=60
def ricci_num(pt,par):
    gl=sp.lambdify((r,th),g.subs(par),'mpmath')
    G=lambda R,TH: mp.matrix(gl(R,TH))
    h=mp.mpf(10)**-12
    def d(f,i,R,TH):   # 6th order central difference
        c=[(1,mp.mpf(3)/4),(2,-mp.mpf(3)/20),(3,mp.mpf(1)/60)]
        s=None
        for k,w in c:
            P=f(R+k*h*(i==3),TH+k*h*(i==4)); M=f(R-k*h*(i==3),TH-k*h*(i==4))
            s=(P-M)*w if s is None else s+(P-M)*w
        return s/h
    def Gam(R,TH):
        gi=G(R,TH)**-1; dg={3:d(G,3,R,TH),4:d(G,4,R,TH)}
        out=mp.matrix(25,5)
        for A in range(5):
            for B in range(5):
                for C in range(5):
                    s=mp.mpf(0)
                    for D in range(5):
                        s+=gi[A,D]*((dg[B][D,C] if B>2 else 0)+(dg[C][D,B] if C>2 else 0)-(dg[D][B,C] if D>2 else 0))
                    out[5*A+B,C]=s/2
        return out
    R,TH=pt; Ga=Gam(R,TH); dGa={i:d(Gam,i,R,TH) for i in (3,4)}
    Ric=mp.matrix(5,5)
    for B in range(5):
        for C in range(5):
            s=mp.mpf(0)
            for A in range(5):
                if A>2: s+=dGa[A][5*A+B,C]
                if C>2: s-=dGa[C][5*A+B,A]
                for D in range(5):
                    s+=Ga[5*A+A,D]*Ga[5*D+B,C]-Ga[5*A+C,D]*Ga[5*D+B,A]
            Ric[B,C]=s
    return Ric,G(R,TH)
random.seed(1)
par={a:sp.Rational(3,10),b:sp.Rational(1,2),m:sp.Rational(7,5)}
Ric,G0=ricci_num((mp.mpf('1.7'),mp.mpf('0.8')),par)
err=max(abs(Ric[i,j]+4*G0[i,j]) for i in range(5) for j in range(5)); print('(0) max|R_ab+4g_ab| =',mp.nstr(err,5)); assert err<1e-20
# equatorial plane
h=sp.simplify(g.subs(th,sp.pi/2)[:2,:2]); x=sp.symbols('x',positive=True); hx=h.subs(r,sp.sqrt(x))
p=(x+a**2)*(1+x)-2*m*x/(x+b**2)
c1=sp.simplify(-hx.det()-p/Xa**2); print('(1)',c1); assert c1==0
w=Om-a; v=w/Xa; al=1-a*v; K=sp.Matrix([1,w])
N=al**2*(x+1+a**2-2*m/(x+b**2))+2*a*al*v-v**2*x
c2=sp.simplify(-(K.T*hx*K)[0]-N); print('(2)',c2); assert c2==0
assert sp.simplify(N-(1+(1-Om**2)*(x+a**2)/Xa-2*m*(1-a*Om)**2/(Xa**2*(x+b**2))))==0; print('(2b) N = 1+(1-Omega^2)(x+a^2)/Xi_a-2m(1-a Omega)^2/(Xi_a^2(x+b^2)) : ok')
mp_=(xp+a**2)*(xp+b**2)*(1+xp)/(2*xp)
q=x+1+a**2+xp-b**2*(xp+a**2)*(1+xp)/(xp*(x+b**2))
c3=sp.simplify(p.subs(m,mp_)-(x-xp)*q); print('(3)',c3); assert c3==0
c4=sp.factor(sp.simplify((al**2-v**2)*Xa)); print('(4) (alpha^2-v^2) * Xi_a =',c4,' = 1-Omega^2 ?', sp.simplify(c4-(1-Om**2))); assert sp.simplify(c4-(1-Om**2))==0
# horizon generator of the hole: Omega_a = a(1+x_+)/(x_+ + a^2)
print('N at horizon with Omega_ring=Omega_hole:',sp.simplify(N.subs(m,mp_).subs(Om,a*(1+xp)/(xp+a**2)).subs(x,xp)))
print('ALL CHECKS PASSED')
