"""An explicit admissible finite beginning for (b): z^0 locally f1=-|x|^{1.6}, f2=f1+g0, g0>=0 with infinitely many contact points
(g0 = sum_m c_m l_m^{3/2} eta((x-3^-m)/l_m), l_m=3^-m/6, c_m=1/(m+1)), contact accumulating at 0. High precision (mpmath)."""
import mpmath as mp
mp.mp.dps=60
eps1=mp.mpf('0.05'); eps2=mp.mpf('0.25')
def bmp(t): return mp.e**(1-1/(1-t*t)) if abs(t)<1 else mp.mpf(0)
def bmp2(t): return mp.diff(bmp,t,2) if abs(t)<mp.mpf('0.999') else mp.mpf(0)
def g0(x):
    if x<=0: return mp.mpf(0)
    m0=int(mp.nint(-mp.log(x)/mp.log(3))); s=mp.mpf(0)
    for m in (m0-1,m0,m0+1):
        if m>=1: l=mp.mpf(3)**(-m)/6; s+=mp.mpf(1)/(m+1)*l**1.5*bmp((x-mp.mpf(3)**(-m))/l)
    return s
def g0pp(x):
    m0=int(mp.nint(-mp.log(x)/mp.log(3))); s=mp.mpf(0)
    for m in (m0-1,m0,m0+1):
        if m>=1: l=mp.mpf(3)**(-m)/6; s+=mp.mpf(1)/(m+1)*l**(-0.5)*bmp2((x-mp.mpf(3)**(-m))/l)
    return s
g=lambda x: g0(x)+eps1*x*x
f1pp=lambda x: -mp.mpf('1.6')*mp.mpf('0.6')*abs(x)**(-mp.mpf('0.4'))
# candidates: on a contact point's neighbourhood, on the flank of a g0-bump, on its top
xs=[mp.mpf(3)**(-m)*(1+s/mp.mpf(6)) for m,s in ((12,mp.mpf('0.0')),(25,mp.mpf('0.6')),(60,mp.mpf('-0.9')),(150,mp.mpf('0.3')),(400,mp.mpf('0.8')))]
nphi=mp.sqrt(mp.quad(lambda t: bmp2(t)**2,mp.linspace(-1,1,21)))
print("k  x_k        delta_k     4 d^(2/3)/x   min_window g/d   (H2) min gap/d   gap(x_k)/d-1   (H3) R=20: |d^.5 f1''|  |d^.5 (f2#)''|   next supp disjoint?")
prev=None
for k,x in enumerate(xs,1):
    b=mp.mpf(2)**(-k)*eps2; d=g(x); w=d**(mp.mpf(2)/3); hs=[w*mp.mpf(i)/200 for i in range(-200,201)]
    mw=min(g(x+h) for h in hs)/d; gap=lambda y: g(y)+b*d**1.5*bmp((y-x)/d)
    mg=min(gap(x+h) for h in hs+[d*mp.mpf(i)/50 for i in range(-50,51)])/d
    R=20; q=lambda F: mp.sqrt(d*mp.quad(lambda X: F(x+d*X)**2, mp.linspace(-R,R,9)))
    n1=q(f1pp); n2=q(lambda y: f1pp(y)+g0pp(y)+2*eps1)
    ok = prev is None or (5*x/4<3*prev/4 and x<=prev/4)
    print(f"{k}  {mp.nstr(x,3):>9} {mp.nstr(d,3):>10}   {mp.nstr(4*w/x,4):>8}    {mp.nstr(mw,4):>7}        {mp.nstr(mg,4):>7}       {mp.nstr(gap(x)/d-1,3):>9}      {mp.nstr(n1,3):>9}      {mp.nstr(n2,3):>9}      {ok}   vs b_k||phi''||={mp.nstr(b*nphi,4)}")
    prev=x
print("curvature of bump k: b_k d_k^{-1/2} max|phi''| ->", [mp.nstr(mp.mpf(2)**(-k)*eps2*g(x)**(-mp.mpf(1)/2),3) for k,x in enumerate(xs,1)])
