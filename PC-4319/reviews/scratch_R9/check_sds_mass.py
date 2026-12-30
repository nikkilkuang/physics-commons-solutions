"""Masood-ul-Alam and Yu (2015), p. 382: they conclude m=0 for the mass of Pi=G^4 g on (double of M) minus {q}, q on the horizon.
Test on Schwarzschild-de Sitter space itself, whose double is S^2 x S^1.
g = dr^2/V^2 + r^2 dw^2 = r^2 (ds^2+dw^2), ds=dr/(r V): conformal to the round cylinder of period L = 2*int dr/(r V).
Cylinder = R^3-{0} with |x|^-2 |dx|^2, deck group x -> e^(kL) x.  G_cyl(x)= sum_k |x|^(1/2)|y_k|^(1/2)/|x-y_k|, y_k=e^(kL) y.
Checks: (a) G_cyl is periodic, (b) (R-8 Delta)G=0 away from the images, (c) the constant term at y is sum_{k!=0} 1/(2 sinh(|k|L/2)) > 0."""
import sympy as sp, mpmath as mp
mp.mp.dps=30
def period(m,Lam=3):
    V2=lambda r: 1-2*m/r-Lam*r*r/3
    rts=sorted([mp.re(z) for z in mp.polyroots([-mp.mpf(Lam)/3,0,1,-2*m],maxsteps=200,extraprec=200) if abs(mp.im(z))<1e-15 and mp.re(z)>0])
    a,b=rts
    # substitution r=(a+b)/2-(b-a)/2 cos u removes both square-root singularities
    f=lambda u: (lambda r: (b-a)/2*mp.sin(u)/(r*mp.sqrt(V2(r))))((a+b)/2-(b-a)/2*mp.cos(u))
    return 2*mp.quad(f,[0,mp.pi/2,mp.pi]),a,b
def G(x,L,K=60):
    n=lambda v: mp.sqrt(sum(c*c for c in v)); y=(mp.mpf(1),mp.mpf(0),mp.mpf(0)); s=mp.mpf(0)
    for k in range(-K,K+1):
        yk=[mp.e**(k*L)*c for c in y]; s+=mp.sqrt(n(x))*mp.sqrt(n(yk))/n([p-q for p,q in zip(x,yk)])
    return s
for m in (mp.mpf('0.02'),mp.mpf('0.1'),mp.mpf('0.18')):
    L,a,b=period(m)
    x=(mp.mpf('1.3'),mp.mpf('0.4'),mp.mpf('-0.7')); xs=[mp.e**L*c for c in x]
    c0=2*mp.nsum(lambda k: 1/(2*mp.sinh(k*L/2)),[1,mp.inf])
    eps=mp.mpf('1e-6'); near=(1+eps,mp.mpf(0),mp.mpf(0)); num=G(near,L)-mp.sqrt(1+eps)/eps
    print('m=%s L=%s  periodic: %s  constant term at q: formula %s, numeric %s'%(mp.nstr(m,3),mp.nstr(L,8),mp.nstr(abs(G(x,L)-G(xs,L)),3),mp.nstr(c0,10),mp.nstr(num,10)))
# (b) symbolically for one term: in cylinder coordinates s=log|x|, angle a to y
s,a,t=sp.symbols('s a t',real=True)
g=sp.exp((s+t)/2)/sp.sqrt(sp.exp(2*s)+sp.exp(2*t)-2*sp.exp(s+t)*sp.cos(a))
lap=sp.diff(g,s,2)+sp.diff(sp.sin(a)*sp.diff(g,a),a)/sp.sin(a)
print('(R-8 Delta)G for one image, R=2:',sp.simplify(2*g-8*lap))
