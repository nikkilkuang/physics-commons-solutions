# high-precision confirmation (exact N_II, flint) of some branch points in D_II, incl. non-real ones; monodromy
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
from lib2 import *
import cmath, math
ctx.prec=260
h=acb(10)**(-18)
def mid(z): return acb(z.real.mid(),z.imag.mid())
def N(s,t): return N2(s,t)
def Ns(s,t): return (N(s+h,t)-N(s-h,t))/(2*h)
def Nss(s,t): return (N(s+h,t)-2*N(s,t)+N(s-h,t))/(h*h)
def Nt(s,t): return (N(s,t+h)-N(s,t-h))/(2*h)
def Nst(s,t): return (Ns(s,t+h)-Ns(s,t-h))/(2*h)
def bp(s,t):
    s=A(s);t=A(t)
    for _ in range(12):
        f0,f1=N(s,t),Ns(s,t); a,b,c,d=f1,Nt(s,t),Nss(s,t),Nst(s,t); D=a*d-b*c
        ds=(d*f0-b*f1)/D; dt=(-c*f0+a*f1)/D; s=mid(s-ds); t=mid(t-dt)
        if abs(complex(ds))+abs(complex(dt))<1e-30: break
    return s,t
def newton(s,t):
    for _ in range(30):
        d=N(s,t)/Ns(s,t); s=mid(s-d)
        if abs(complex(d))<1e-25: break
    return s
for (s0,t0) in [(-0.3852,1.5595),(-0.3643,3.7853),(-0.276-0.071j,3.8601+0.0137j),(-0.422+0.085j,5.9417+0.1721j),(0.0561,39.7562),(-0.514-0.370j,2.0450+0.3056j)]:
    s,t=bp(s0,t0); q=abs(complex(Nt(s,t)/Nss(s,t)/2))**.5
    # monodromy: small circle around t*, radius 0.004
    R=0.004; t1=mid(t+R); s1=newton(mid(s+(-2*Nt(s,t)*R/Nss(s,t)).sqrt()),t1); st=s1; res=[complex(s1)]
    z=s1
    for k in range(1,2*48+1):
        tt=mid(t+R*(acb(0,1)*acb.pi()*2*k/48).exp()); z=newton(z,tt)
        if k%48==0: res.append(complex(z))
    print("s*=%s t*=%s |N_ss|/|N_t| ok, c=%.3f; one turn: |ds|=%.4f, two turns: |ds|=%.1e"%(complex(s).__format__('.6f'),complex(t).__format__('.6f'),q,abs(res[1]-res[0]),abs(res[2]-res[0])))
