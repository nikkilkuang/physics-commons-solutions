#!/usr/bin/env python3
"""Theorem 3(c): no Stokes line for |u|>4/3 and b>=b_c.  e=|u|^{-1/2}, p=2pi/b, w^2=1-e^2, Q=p^2 e^3, zeta=x+iy=r_+/L, m=|zeta|^2.
Part 1: exact algebra (sympy), including the resultant and Sturm counts.  Part 2: numerical test of the statements on a grid (numpy), with a control below b_c."""
import sympy as sp, numpy as np
ok=[]
def chk(n,E): r=bool(E) if isinstance(E,(bool,sp.logic.boolalg.BooleanAtom)) else sp.simplify(sp.expand(sp.together(E)))==0; ok.append(r); print(('PASS ' if r else 'FAIL ')+n)
e,p,w,m,X,Q,eta,k,s2,K,n,u,b=sp.symbols('e p w m X Q eta k s2 K n u b',positive=True); x,y,ph,Z=sp.symbols('x y phi Z',real=True); I=sp.I; pi=sp.pi
Pi=lambda z,w2=1-e**2: 4*p**2*z**2*(w2+e**3*(z-z**3))+(1-3*z**2)**2; third=sp.Rational(1,3)
# ---- saddle equation from geometry and from the lapse integrand (1)
z=sp.symbols('z'); L=1; R2=1/e; f=1-R2**2-(z-z**3)/R2; q=I*(1-3*z**2)/(2*p*z); sf=q/(I*e)                     # q=i e sqrt f(R2)
chk('temperature: 4 pi r_+ sqrt f(R2)/(1-3 zeta^2)=R1=2 pi R2/p',4*pi*z*sf/(1-3*z**2)-2*pi*R2/p); chk('q^2=1-e^2+e^3(zeta-zeta^3) <=> (2a)',(q**2-(1-e**2+e**3*(z-z**3)))*(-4*p**2*z**2)-Pi(z))
F=I*b*((3*u+4)*u*b*n**4-8*pi*I*(u+1)*n**3-6*u*b*n**2+8*pi*I*n-b)/(n**2*(u*b*n-2*pi*I)); N,D=sp.fraction(sp.together(sp.diff(F,n))); N=sp.Poly(sp.factor(N),n)
# exact link with (1): n=-i e v, u=-1/e^2, a=e p.  Then kappa F/K=-(b/(8e^3)) P/(v^2(v-a)) is real in v, and the horizon radius of the off-shell geometry is zeta=(1+v^2)/(2 e v (a-v))
v,a=sp.symbols('v a',positive=True); P4=(3-4*e**2)*v**4-4*a*(1-e**2)*v**3-6*v**2+4*a*v-1; Fs=-P4/(4*p*e**3*v**2*(v-a))                       # kappa F/(pi K), b=2pi/p
chk('(1) in these variables',sp.simplify((F/(8*pi*e**2)).subs({n:-I*e*v,u:-1/e**2}).subs(b,2*pi/p)-Fs.subs(a,e*p))); ze=((1+v**2)/(2*e*v*(a-v))).subs(a,e*p); Fs=Fs.subs(a,e*p)
Nv=sp.Poly(sp.numer(sp.together(sp.diff(Fs,v))),v); Nv=sp.Poly(sp.cancel(Nv.as_expr()/sp.gcd_terms(v)),v) if Nv.eval(0)==0 else Nv
rm=lambda E: sp.simplify(sp.rem(sp.Poly(sp.numer(sp.together(E)),v),Nv).as_expr()); chk(f'every zero of dF/dn solves (2a) (degree in n: {Nv.degree()})',rm(Pi(ze))); chk('critical value = zeta^2+(1-3zeta^2)/(p^2 e^3 zeta), i.e. (4a)',rm(Fs-ze**2-(1-3*ze**2)/(p**2*e**3*ze)))
import random; random.seed(3); w1=0
for _ in range(40):
    U,B=random.uniform(1.34,60),random.uniform(3.63,30); ee,pp=U**-.5,2*np.pi/B; r=np.roots([complex(c) for c in sp.Poly(N.as_expr().subs({u:-U,b:B}),n).all_coeffs()]); r=r[abs(r)>1e-9]
    fn=sp.lambdify(n,F.subs({u:-U,b:B})); a=sorted(set(np.round([U/8*fn(t) for t in r],7)),key=lambda t:(t.imag,t.real)); A=4*pp**2*ee**3; zz=np.roots([-A,9,A,4*pp**2*(1-ee**2)-6,0,1])
    c=sorted([np.pi*t*t-1j*(B/ee**3)*(1j*(1-3*t*t)/(2*pp*t)) for t in zz],key=lambda t:(t.imag,t.real)); w1=max(w1,max(abs(s-t)/(1+abs(t)) for s,t in zip(a,c))) if len(a)==5 else 9
print(f'  five critical values of kappa F/K from (1) and from (2a),(4a), 40 random (|u|,b): relative difference {w1:.1e}'); ok.append(w1<1e-5)
# ---- location of the roots
chk('imaginary axis: Im = -4 p^2 e^3 eta^3(1+eta^2)',sp.im(sp.expand(Pi(I*eta)))+4*p**2*e**3*eta**3*(1+eta**2)); chk('(2a) at zeta=0 is 1',Pi(sp.Integer(0))-1)
g0=1-e**2-2*e**3/(3*sp.sqrt(3)); chk('1-e^2-2e^3/(3 sqrt3)=0 at e=sqrt3/2',g0.subs(e,sp.sqrt(3)/2)); chk('min of x-x^3 for x<0 is -2/(3 sqrt3)',(Z-Z**3+2/(3*sp.sqrt(3)))-(Z+1/sp.sqrt(3))**2*(2/sp.sqrt(3)-Z))
C,S=sp.symbols('C S',real=True); u1=sp.expand((Pi(C+I*S)*(C-I*S)**2)); red=lambda E: sp.expand(sp.rem(sp.expand(E),S**2+C**2-1,S)); rr,ii=red(sp.re(u1)),red(sp.im(u1))
chk('|zeta|=1: Im(zeta^-2 (2a)) = 8 sin(2 cos-Q cos2phi)',red(ii-8*S*(2*C-p**2*e**3*(2*C**2-1)))); chk('|zeta|=1: Re = 4[p^2(1-e^2)+2 Q sin sin2phi+cos^2-4 sin^2]',red(rr-4*(p**2*(1-e**2)+2*p**2*e**3*S*2*S*C+C**2-4*S**2)))
chk('second quadrant: 4(1-k^2)(1+2k^2/(1-2k^2))-k^2=4(1-k^2)/(1-2k^2)-k^2',4*(1-k**2)*(1+2*k**2/(1-2*k**2))-k**2-(4*(1-k**2)/(1-2*k**2)-k**2)); chk('Q<=3(sqrt3/2)^3<2',(3*(sp.sqrt(3)/2)**3<2)==True)
# ---- U=0
zt=x+I*y; mm=x**2+y**2; qq=I*(1-3*zt**2)/(2*p*zt); Rq,Iq=y*(3*mm+1)/(2*p*mm),x*(1-3*mm)/(2*p*mm); chk('Re q, Im q',qq-Rq-I*Iq); re,im=x*(1-x**2+3*y**2),y*(1-3*x**2+y**2); chk('zeta-zeta^3',zt-zt**3-re-I*im)
chk('(4b): real part with w=Re q-p e^3 x y',Rq**2-Iq**2-(Rq-p*e**3*x*y)**2-e**3*re+x**2*((1-3*mm)**2/(4*p**2*mm**2)+e**3*x*(1-mm)/mm+p**2*e**6*y**2))
chk('imaginary part',2*Rq*Iq-e**3*im-y*(x*(1-9*mm**2)/(2*p**2*mm**2)-e**3*(1+mm-4*x**2)))
W=1+m-4*m*X; xi=sp.sqrt(m*X); Q1=xi*(9*m**2-1)/(2*m**2*W); V=(3*m-1)*(W**2+X*(1-X)*(3*m+1)**2)-2*(1-m)*(3*m+1)*X*W; Y=(1-X)**3*(1+m)**2*(3*m+1)**2/(4*m*W**2)
chk('p^2*(4b) at zeta_- = (3m-1)V/(4m^2W^2)',(3*m-1)**2/(4*m**2)-Q1*xi*(1-m)/m+Q1**2*m*(1-X)-(3*m-1)*V/(4*m**2*W**2)); chk('p^2 w^2=Y',m*(1-X)*((3*m+1)/(2*m)+Q1*xi)**2-Y)
G=48*X*(9*m**2-1)**2*W**4-(12*m*W**2-(1-X)**3*(1+m)**2*(3*m+1)**2)**3; chk('3Q^2-(3-Y)^3=G/(64 m^3 W^6)',3*Q1**2-(3-Y)**3-G/(64*m**3*W**6))
PV,PG=sp.Poly(sp.expand(V),X),sp.Poly(sp.expand(G),X); R=sp.Poly(sp.resultant(PG,PV),m); mult=0
while R.eval(third)==0: R=sp.quo(R,sp.Poly(3*m-1,m)); mult+=1
nr=R.count_roots(third,1); disc=sp.Poly(sp.cancel(sp.discriminant(PV.as_expr(),X)/(1-m)),m); nd=disc.count_roots(third,1); chk(f'resultant of G and V (degree {R.degree()} after removing (3m-1)^{mult}) has no root in [1/3,1]',nr==0)
chk('discriminant of V in X has exactly one root in (1/3,1), positive at 1/3, negative at 1: the curve V=0 is connected',nd==1 and disc.eval(third)>0 and disc.eval(1)<0)
v0=sp.Poly(V.subs(m,sp.Rational(2,5)),X); iv=[a for a,_ in v0.intervals(eps=sp.Rational(1,10**12))]; g=sp.Poly(sp.expand(G.subs(m,sp.Rational(2,5))),X)
chk('G>0 at both points of the curve with m=2/5',len(iv)==2 and all(g.count_roots(a,c)==0 and g.eval(a)>0 and g.eval(c)>0 for a,c in iv))
# ---- weights
chk('(2b): Re kappa F/(pi K)=(1-m)(3x^2+y^2)/(1+3m)',(x**2-y**2+2*mm*(1-3*x**2+y**2)/(3*mm+1))-(1-mm)*(3*x**2+y**2)/(1+3*mm)); chk('   with Im q from the imaginary part: 2 Im q/(p e^3)=2m(1-3x^2+y^2)/(3m+1)',2*(e**3*im/(2*Rq))/(p*e**3)-2*mm*(1-3*x**2+y**2)/(3*mm+1))
zz,Az=sp.symbols('zz Az',positive=True); chk('fifth saddle, Re=0: 4p^2w^2=(3-1/z^2)(z^2-3)',sp.solve(sp.Eq(Az*(zz**5-zz**3),(3*zz**2-1)**2+4*k*zz**2),k)[0].subs(Az,4*(3*zz**2-1)/zz**3)*4-(3-1/zz**2)*(zz**2-3))
t=sp.symbols('t'); chk('   e^6(3+9(1-e^2)/2)<(8/9)^2 for e^2<=1/2',(sp.Rational(1,8)*(3+sp.Rational(9,4))<sp.Rational(64,81))==True and sp.Poly(sp.diff(t**3*(3+sp.Rational(9,2)*(1-t)),t),t).count_roots(sp.Rational(1,10**6),sp.Rational(1,2))==0)
print(f'SUMMARY exact: {sum(ok)} of {len(ok)} checks passed')
# ---- Part 2
def roots(ee,pp): A=4*pp*pp*ee**3; return np.roots([-A,9,A,4*pp*pp*(1-ee*ee)-6,0,1])
def info(ee,pp):
    r=roots(ee,pp); A=4*pp*pp*ee**3; g=np.pi*(r*r+4/A*(1/r-3*r)); up=np.where(r.imag>1e-10*abs(r))[0]; five=np.argmin(abs(r.imag)); th=2*np.pi/pp*np.sqrt(1-ee*ee)/ee**3; i=max(up,key=lambda j:r[j].real); j=min(up,key=lambda j:r[j].real); return r,g,up,five,th,i,j
cnt=bad=0; mr=0; f5=[]; lo=[9e9,9e9]; dm=9e9
for ee in np.concatenate([np.linspace(.02,.3,60),np.linspace(.3,np.sqrt(3)/2-1e-6,140)]):
    for pp in np.linspace(.05,np.sqrt(3),120):
        r,g,up,five,th,i,j=info(ee,pp); cnt+=1; a,c=r[i],r[j]; mod=lambda z: np.pi*(1-abs(z)**2)*(3*z.real**2+z.imag**2)/(1+3*abs(z)**2)
        good=len(up)==2 and a.real>0>c.real and abs(a)<1 and abs(c)<1 and r[five].real>1 and g[i].imag<-th<g[j].imag<0; bad+=not good; mr=max(mr,abs(g[i].real-mod(a)),abs(g[j].real-mod(c))) if ee>.2 and pp>.2 else mr
        lo=[min(lo[0],(-th-g[i].imag)*3/(2*np.pi/pp)),min(lo[1],(g[j].imag+th)*3/(2*np.pi/pp))]
        if ee*ee<=.5: f5.append(g[five].real)
        dm=min(dm,(mod(c)-mod(a))/ee**3)
print(f'  grid of {cnt} points, 0.02<=e<sqrt3/2, b_c<=b<=126: statement violated at {bad}; margins (threshold units) {lo[0]:.2e}, {lo[1]:.2e}; formula for Re kappa F: max error {mr:.1e}; fifth saddle for |u|>=2: max Re kappa F/K = {max(f5):.3f}')
print(f'  weight of N_- minus weight of N_+: min of (Re kappa F(N_-)-Re kappa F(N_+))/(K e^3) over the grid = {dm:.2e} (>0: N_- is larger at finite |u|)'); ld=0
import mpmath as mp; mp.mp.dps=40
for B in (3.7,4,5,10,50):                                                             # 40 digits: differences of order e^3 between terms of order e^-3
    ee=mp.mpf(1)/100; pp=2*mp.pi/B; A=4*pp**2*ee**3; r=mp.polyroots([-A,9,A,4*pp**2*(1-ee**2)-6,0,1],maxsteps=300,extraprec=200); up=sorted([t for t in r if t.imag>1e-20],key=lambda t:t.real)
    g=[mp.pi*(t*t+4/A*(1/t-3*t)) for t in up]; tt=pp/3; zz0=mp.sqrt(mp.mpf(1)/3-tt**2)+1j*tt; zz0-=zz0**3; ld=max(ld,float(abs((g[0].real-g[1].real)/ee**3/(mp.mpf(B)/2*zz0.real*zz0.imag)-1)))
print(f'  leading term (b/2)Re(z-z^3)Im(z-z^3) at |u|=10^4, b=3.7..50: relative deviation {ld:.1e}')
from scipy.optimize import brentq
def wgt(U,s): r,g,up,five,th,i,j=info(U**-.5,2*np.pi/(s*2*np.pi/np.sqrt(3))); return g[five].real,g[j].real,g[i].real,0.                            # fifth, N_-, N_+, 0;  b=s b_c
c1=[brentq(lambda U: wgt(U,1.000001)[0]-wgt(U,1.000001)[q],1.3335,3) for q in (1,2,3)]; c2=[brentq(lambda s: wgt(1.333334,s)[0]-wgt(1.333334,s)[q],1.00001,1.5) for q in (1,2,3)]
gr=[(U,s,wgt(U,s)) for U in np.concatenate([np.linspace(1.3335,3,90),np.geomspace(3,300,30)]) for s in np.concatenate([np.linspace(1.0001,1.6,61),np.geomspace(1.6,100,20)])]; hv=np.array([(U,s) for U,s,q in gr if q[0]>q[2]]).max(0); ps=np.array([(U,s) for U,s,q in gr if q[0]>0]).max(0)
print('  fifth saddle: at b=b_c its weight equals that of N_-, that of N_+, and 0 at |u| = %.4f, %.4f, %.4f; for |u|->4/3 at b/b_c = %.4f, %.4f, %.4f'%tuple(c1+c2)); fs=hv[0]<=c1[1]+1e-6 and hv[1]<=c2[1]+1e-3 and ps[0]<=c1[2]+1e-6 and ps[1]<=c2[2]+1e-3
print('  fifth saddle: on a grid of %d points it is heavier than N_+ only for |u|<=%.3f, b<=%.3f b_c and has positive weight only for |u|<=%.3f, b<=%.3f b_c'%((len(gr),)+tuple(hv)+tuple(ps)))
def flipped(ee): r,g,up,five,th,i,j=info(ee,2*np.pi/(.9*2*np.pi/np.sqrt(3)*np.sqrt(1-ee*ee))); return not(g[i].imag<-th<g[j].imag)
ctl=sum(flipped(ee) for ee in np.linspace(.05,.6,50)); print(f'  control, b=0.9 b_c sqrt(1-1/|u|) (below the wall (3)): ordering violated at {ctl} of 50 points')
print('SUMMARY numeric:', 'ok' if bad==0 and mr<1e-6 and max(f5)<0 and ctl==50 and dm>0 and ld<.02 and fs else 'FAIL')
