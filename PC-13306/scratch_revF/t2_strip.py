# own check of p,q,a, k_*, s^2, thresholds, [HSZ] numbers (mpmath only)
from mpmath import mp, mpf, gamma, sin, cos, pi, sqrt, besselk, quad, quadosc, inf, log, exp, findroot, euler, diff
mp.dps=25
def p(al,x,k0=1): return 2*k0*gamma(1-2*al)*sin(pi*al)*x**(2*al-1)
def q(al,x,k0=1): return k0*2*sqrt(pi)/gamma(al)*(x/2)**(al-mpf(1)/2)*besselk(mpf(1)/2-al,x)
def a_num(al,k0=1):
    f=lambda X: X**(-2*al)-(1+X*X)**(-al)
    return 2*k0*(quad(f,[0,0.01,0.1,1,2,5,10])+quad(lambda t: f(1/t)/t**2,[0,0.001,0.01,0.1]))
def a_cl(al,k0=1):  # own derivation: int (|X|^{-2a}-(1+X^2)^{-a}) = lim (p-q) at xi->0
    # q = p*(1 - Gamma(1-nu)/Gamma(1+nu) (xi/2)^{2nu}+...), nu=1/2-al ; p (xi/2)^{2nu} -> const
    nu=mpf(1)/2-al
    return 2*k0*gamma(1-2*al)*sin(pi*al)*gamma(1-nu)/gamma(1+nu)*mpf(2)**(-2*nu)
for al in [mpf(1)/20,mpf(1)/10,mpf(1)/6,mpf('0.3'),mpf('0.45')]:
    A=a_num(al);B=a_cl(al)
    # p and q against direct Fourier quadrature of K0-K1 : int (K0-K1) cos = p-q
    f=lambda X: (X**(-2*al)-(1+X*X)**(-al))
    x=mpf('1.3')
    d=2*(quad(lambda X:f(X)*cos(x*X),[0,0.001,0.01,0.1,1])+quadosc(lambda X:f(X)*cos(x*X),[1,inf],omega=x))
    print('alpha',mp.nstr(al,6),'a num',mp.nstr(A,12),'closed',mp.nstr(B,12),' p-q: ',mp.nstr(d,12),mp.nstr(p(al,x)-q(al,x),12))
def s2(al,x,t1=1,t2=1,A=None):
    return t1*t2*q(al,x)**2-mpf(t1+t2)**2/4*(p(al,x)-A)**2
for al in [mpf(1)/6,mpf(1)/10,mpf(1)/20]:
    A=a_cl(al)
    kst=findroot(lambda x:p(al,x)-A,1.2)
    up=findroot(lambda x:s2(al,x,1,1,A),1.3)
    mx=findroot(lambda x:diff(lambda y:y*sqrt(s2(al,y,1,1,A)),x),1.0)
    print('alpha',mp.nstr(al,5),'k*',mp.nstr(kst,10),'q(k*)',mp.nstr(q(al,kst),8),'rate k* s',mp.nstr(kst*q(al,kst),8),' upper edge xi/2',mp.nstr(up/2,10),' max at xi/2',mp.nstr(mx/2,8),'max rate',mp.nstr(mx*sqrt(s2(al,mx,1,1,A)),8))
# Euler limit alpha->0 and SQG limit alpha->1/2 of the closed forms, evaluated numerically close to the limits
for al in [mpf(10)**-4,mpf(10)**-6]:
    A=a_cl(al); up=findroot(lambda x:s2(al,x,1,1,A)*x**2/A**2,1.27); print('al->0',mp.nstr(al,3),mp.nstr(up/2,10))
for e in [mpf(10)**-4,mpf(10)**-6]:
    al=mpf(1)/2-e; A=a_cl(al); up=findroot(lambda x:s2(al,x,1,1,A),1.42)
    mx=findroot(lambda x:diff(lambda y:y*sqrt(s2(al,y,1,1,A)),x),1.03)
    print('al->1/2',mp.nstr(e,3),mp.nstr(up/2,10),mp.nstr(mx/2,10))
# direct limits
print('Euler root e^{-4x}=(1-2x)^2:',mp.nstr(findroot(lambda x:exp(-4*x)-(1-2*x)**2,0.64),12))
D=lambda x: besselk(0,2*x)**2-(log(x)+euler)**2
r=findroot(D,0.7); print('SQG root (4.5):',mp.nstr(r,12),' max growth at',mp.nstr(findroot(lambda x:diff(lambda y:y*y*D(y),x),0.51),12))
