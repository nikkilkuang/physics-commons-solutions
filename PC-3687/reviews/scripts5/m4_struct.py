"""M_IV: symmetry; N(n,t)=(-1)^n (n-1)! R_n(t)/Gamma(1-t) with R_n = P n a_n - 8 n^2 (t)_{n/2}/(n/2-1)! [n even] - 4 t^2 (t/2)_n/(n-1)!  (polynomials); no constant zeros (gcd of R_1,R_2);
degree; exact positivity of all coefficients in x=t-1/2 for n<=40 in ball arithmetic (constants with log 2); branch points next to (n,3/2)."""
from m4 import *
import m4, m3, time, sys
from flint import acb_poly, arb_poly
import random
random.seed(1)
def rnd(): return acb(random.uniform(-4,6),random.uniform(-3,3))
d=0
for _ in range(60):
    s,t=rnd(),rnd(); a,b=N(s,t),N(t,s); d=max(d,abs(complex((a-b)/(abs(a)+abs(b)))))
print("symmetry: max relative difference %.1e"%d)
L=arb(2).log(); c=arb(2); c1=-2*L-3*c; c0=1+3*L+9*c/4; e1,e2,e3=[arb(float(complex(CT[k]).real)) for k in (4,5,6)]
def an(nmax):
    a=[arb_poly([1]),arb_poly([0,2])]
    for n in range(1,nmax): a.append((arb_poly([0,2])*a[n]+a[n-1]*(n-1))*(arb(1)/(n+1)))
    return a
AN=an(60)
def poch(p,k):
    r=arb_poly([1])
    for j in range(k): r=r*(p+arb_poly([j]))
    return r
def fac(n): return arb(n+1).gamma()
def R(n):
    Pn=arb_poly([c0*n*n+e2*n+e3, c1*n*n+e1*n+e2, c*n*n+c1*n+c0]); T=arb_poly([0,1])
    r=Pn*AN[n]*n-arb_poly([0,0,4])*poch(T*(arb(1)/2),n)*(1/fac(n-1))
    if n%2==0: r=r-poch(T,n//2)*(arb(8*n*n)/fac(n//2-1))
    return r
dev=0
for n in range(1,13):
    for _ in range(4):
        t=acb(random.uniform(-3,5),random.uniform(-2,2)); r=R(n); v=sum((acb(r[k])*t**k for k in range(r.degree()+1)),acb(0))
        x=N(acb(n),t); y=(-1)**n*acb(n).gamma()*v*(1-t).rgamma(); dev=max(dev,abs(complex((x-y)/(abs(x)+abs(y)))))
print("N(n,t) against (-1)^n (n-1)! R_n(t)/Gamma(1-t), n<=12: %.1e"%dev)
bad=[]; degs=[]
for n in range(1,51):
    r=R(n); q=r(arb_poly([arb(1)/2,1])); degs.append(r.degree()-n)
    if not all(q[k]>0 for k in range(r.degree()+1)): bad.append(n)
print("degree of R_n minus n, n<=50:",sorted(set(degs)),"; n<=50 for which not all coefficients of R_n(1/2+x) are certified positive:",bad)
import mpmath as mp
mp.mp.dps=30
def roots(n):
    r=R(n); return mp.polyroots([mp.mpf(str(r[k].mid()).strip('[]').split(' ')[0]) if False else mp.mpf(float(r[k].mid())) for k in range(r.degree(),-1,-1)],maxsteps=400,extraprec=200)
r1,r2,r3=roots(1),roots(2),roots(3)
print("roots R_1:",[mp.nstr(z,6) for z in r1]); print("roots R_2:",[mp.nstr(z,6) for z in r2])
print("smallest distance between a root of R_1 and a root of R_2: %s"%mp.nstr(min(abs(a-b) for a in r1 for b in r2),5))
mt=0; am=None
import numpy as np
for t in np.linspace(0.5,20,19501):
    p=1-2*math.log(2)*(t-1.5)+2*(t-1.5)**2; k=1/(p*4**t/4-1)
    if k>mt: mt=k; am=t
print("kappa(t)=1/(p(t)4^t/4-1): max on [1/2,20] = %.12f at t=%.4f ; p2^t-4*2^-t>0: %s"%(mt,am,all((1-2*math.log(2)*(t-1.5)+2*(t-1.5)**2)*2**t-4*2**-t>0 for t in np.linspace(0.5,20,2001))))
for n in (2,4,8,16,32,64,128,256,512,1024):
    best=None
    for y0 in (0.8/math.sqrt(n),1.2/math.sqrt(n),0.5/math.sqrt(n),2.0/math.sqrt(n),3/math.sqrt(n)):
        for x0 in (0,-0.1,0.1):
            for sg in (-1,1):
                r=m3.dz(Fn,complex(n+x0,sg*y0*0.8),complex(1.5,y0))
                if r and abs(r[1]-1.5)<4/math.sqrt(n)+0.3 and abs(r[0]-n)<1.5 and abs(r[1].imag)>1e-6: best=r; break
            if best: break
        if best: break
    if best: s,t,f,fs,ft,fss=best; print("n=%4d  s*=%.6f%+.6fi  t*=%.8f%+.8fi  |t*-3/2|sqrt(n)=%.4f  |F|=%.0e |F_t|=%.2e |F_ss|=%.2e"%(n,s.real,s.imag,t.real,t.imag,abs(t-1.5)*math.sqrt(n),f,abs(ft),abs(fss)),flush=True)
    else: print(n,"not found",flush=True)
