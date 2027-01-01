# Referee's own library (independent of the author's code): N_I, N_II, F, G with Arb balls (python-flint)
import flint
from flint import acb, arb, ctx, fmpq
ctx.dps = 40
def setdps(d): ctx.dps = d
def C(x,y=0): 
    return acb(x,y)
def q(p,r): return acb(fmpq(p,r))
def NA(s,t):
    w=s+t
    return q(1,4).hypgeom_2f1(-s,-t,1-w,regularized=True)
def NB(s,t):
    w=s+t
    return q(3,4)*q(1,4).hypgeom_2f1(1-s,1-t,2-w,regularized=True)
def NI(s,t):
    h=q(1,2)
    return ((s+h)*(t+h)+1)*NA(s,t)+NB(s,t)
def G(s,t): return NB(s,t)/NA(s,t)
def F(s,t):
    h=q(1,2)
    return (s+h)*(t+h)+1+G(s,t)
def beta(s):
    h=q(1,2)
    return h*((1-s*h).digamma()-(h-s*h).digamma())
def fnum(s):   # f(s)/Gamma(1-s) = U(1-s,7/2,1), entire
    return acb(1).hypgeom_u(1-s,q(7,2))
_fm=None
def fm():      # f(-1/2)
    a=q(3,2)
    return fnum(q(-1,2))*a.gamma()
def NII(s,t):
    h=q(1,2); w=s+t
    rs=(1-s).rgamma(); rt=(1-t).rgamma()
    return (s+h)*(t+h)*((1-w).rgamma()+q(1,4)*(beta(s)+beta(t))*rs*rt)+q(1,100)*(fnum(s)*rt+fnum(t)*rs-fm()*rs*rt)
def mid(z): return acb(z.real.mid(), z.imag.mid())
def cf(z): return complex(z)
# derivatives by central differences in high precision (step 10^-(dps/3))
def ds(fun,s,t,h=None):
    if h is None: h=acb(arb(10)**(-(ctx.dps//3)))
    return (fun(s+h,t)-fun(s-h,t))/(2*h)
def dt(fun,s,t,h=None):
    if h is None: h=acb(arb(10)**(-(ctx.dps//3)))
    return (fun(s,t+h)-fun(s,t-h))/(2*h)
def newton(fun,s,t,steps=60,tol=None):
    # Newton in s for fun(s,t)=0; returns midpoint
    if tol is None: tol=10.0**(-(ctx.dps*0.55))
    for _ in range(steps):
        f=fun(s,t); d=ds(fun,s,t)
        st=mid(f/d); s=mid(s-st)
        if abs(cf(st))<tol*max(1,abs(cf(s))): return s
    return None

# robust regularized 2F1(a,b;c;1/4)/Gamma(c) by direct series (works for c = -integer)
def reg2f1(a,b,c,z=None):
    if z is None: z=q(1,4)
    big=max(abs(complex(a)),abs(complex(b)),abs(complex(c)),1.0)
    N=int(2.2*ctx.dps/0.6+ 1.7*big)+30
    rg=[None]*(N+1)
    rg[N]=(c+N).rgamma()
    for n in range(N-1,-1,-1): rg[n]=(c+n)*rg[n+1]
    tot=acb(0); term=acb(1)
    for n in range(N+1):
        tot+=term*rg[n]
        term=term*(a+n)*(b+n)*z/(n+1)
    return tot
def _near_int(w):
    x=complex(w); return abs(x-round(x.real))<1e-9 if abs(x.real)<1e15 else False
def NA(s,t):
    w=s+t
    if _near_int(w): return reg2f1(-s,-t,1-w)
    return q(1,4).hypgeom_2f1(-s,-t,1-w,regularized=True)
def NB(s,t):
    w=s+t
    if _near_int(w): return q(3,4)*reg2f1(1-s,1-t,2-w)
    return q(3,4)*q(1,4).hypgeom_2f1(1-s,1-t,2-w,regularized=True)
