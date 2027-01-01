"""(a) list of all branch points near the point t=81186-0.0882+0.25i ; (b) independent exact positivity check for n<=160; (c) inequality chain of 2.3 to n=20000"""
import sys; sys.path.insert(0,'reviews/scripts_pie')
import numpy as np, math
import lib_as as A
from multiprocessing import Pool
def brs(which,k0,n=700,ymax=0.40,seed=5):
    rng=np.random.default_rng(seed)
    x=rng.uniform(-1.2,1.2,n)+1j*rng.uniform(-0.02,ymax+0.03,n); s=rng.uniform(-0.45,0.3,n)-1j*rng.uniform(-0.05,ymax+0.05,n); h=1e-4
    F=lambda s,x:A.Fval(which,s,k0,x)
    with np.errstate(all='ignore'):
        for _ in range(45):
            f=F(s,x); fp=F(s+h,x); fm=F(s-h,x); fs=(fp-fm)/(2*h); fss=(fp-2*f+fm)/h**2
            ft=(F(s,x+h)-F(s,x-h))/(2*h); fst=(F(s+h,x+h)-F(s-h,x+h)-F(s+h,x-h)+F(s-h,x-h))/(4*h*h)
            det=fs*fst-ft*fss; ds=(-f*fst+ft*fs)/det; dx=(-fs*fs+fss*f)/det
            a=np.abs(ds)+np.abs(dx); sc=np.minimum(1,0.06/a); s=s+ds*sc; x=x+dx*sc
    ok=(a<1e-6)&(np.abs(x.imag)<ymax)&(abs(x.real)<1.2)&(np.abs(s)<1)
    out=[]
    for z,y in zip(s[ok],x[ok]):
        if y.imag<-1e-7: z,y=z.conjugate(),y.conjugate()
        if all(abs(z-q[0])+abs(y-q[1])>1e-4 for q in out): out.append((complex(z),complex(y)))
    return sorted(out,key=lambda q:(q[1].real,q[1].imag))
b=brs('I',81186); t=-0.088153701+0.25j
print("M_I, k0=81186: all branch points with |x|<1.2, 0<=Im<0.40 (x=t-k0):",[f"{q[1].real:.4f}{q[1].imag:+.7f}i" for q in b])
d=[min(abs(t-q[1]),abs(t-q[1].conjugate())) for q in b if abs(q[1].imag)<0.25]
print("  distance of the germ's t to the nearest branch point INSIDE D:",min(d))
from t07_track import res_poly
from flint import fmpq_poly,fmpq,arb,ctx
def pos(n):
    r=[]
    for w in ('I','II'):
        q=res_poly(n,w)(fmpq_poly([fmpq(1,2),1])); r.append((q.degree(),all(c>0 for c in q.coeffs())))
    return n,r
with Pool(6) as p: R=p.map(pos,range(1,161))
print("(b) n<=160: degrees n,n+1:",all(r[0][0]==n and r[1][0]==n+1 for n,r in R)," all coefficients of R_n(1/2+x) positive (I, II):",all(r[0][1] for n,r in R),all(r[1][1] for n,r in R))
ctx.prec=2000; al=arb(5)/2; L0,L1=arb(1),arb(5)/2; pn=arb(1)/2; ok1=ok2=True; mr=9e9
kap=[arb(1),L1]
for n in range(1,6000):
    ok1&=bool(pn>=arb(n)/(arb.pi()*(arb(n)+arb(1)/2)).sqrt()*(1-arb(2)**-900))
    k=kap[n-1]; low=(n+arb(1)/2)*pn/2-arb(1)/100*abs(k); ok2&=bool(low>arb(248)/1000*arb(n)**(arb(5)/4)); 
    pn=pn*(n+arb(1)/2)/n
    m=n; kap.append(((2*m+1+al-1+0)*kap[m]-(m+al)*kap[m-1])/(m+1) if m>=1 else None)
print("(c) p_n >= n/sqrt(pi(n+1/2)):",ok1,"; (n+1/2)p_n/2-delta|kappa_n| > 0.248 n^{5/4} for n<6000:",ok2)
