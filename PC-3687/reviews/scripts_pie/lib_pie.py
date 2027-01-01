"""Independent evaluation of the entire numerators N_I, N_II (referee's own code).
N_I  : from the defining series (2.1)  N_I = 1/Gamma(1-w) - eps*j(s,t)      (no use of Lemma 1)
N_II : (s+1/2)(t+1/2)N_I + del*( e(s)/Gamma(1-t) + e(t)/Gamma(1-s) - f(-1/2)/(Gamma(1-s)Gamma(1-t)) ), e=f/Gamma(1-s) from Kummer series
All with python-flint acb balls."""
from flint import acb, arb, ctx, fmpq
EPS=fmpq(1,4); DEL=fmpq(1,100)
def C(z):
    if isinstance(z,acb): return z
    if isinstance(z,complex): return acb(arb(z.real),arb(z.imag))
    return acb(z)
def j_series(s,t,kmax=None):
    """ 1/2 sum_k (-1/2)^k (1-s)_k (1-t)_k / Gamma(2k+2-w) """
    s=C(s); t=C(t); w=s+t
    a=1-s; b=1-t
    if kmax is None:
        m=float(abs(s).upper())+float(abs(t).upper())
        kmax=int(2*m+ctx.prec/2.5+40)
    # reciprocal gammas downward: 1/Gamma(z)=z(z+1)/Gamma(z+2)
    z=2*kmax+2-w
    rg=z.rgamma()
    r=[None]*(kmax+1); r[kmax]=rg
    for k in range(kmax-1,-1,-1):
        z=2*k+2-w
        r[k]=z*(z+1)*r[k+1]
    p=acb(1)/2; S=acb(0)
    for k in range(kmax+1):
        S+=p*r[k]
        p=p*(a+k)*(b+k)*fmpq(-1,2)
    # crude tail: last term
    return S, abs(p*r[kmax])
def NI(s,t,kmax=None):
    s=C(s);t=C(t)
    j,tail=j_series(s,t,kmax)
    return (1-s-t).rgamma()-EPS*j
def e_fun(s):
    """ f(s)/Gamma(1-s) = U(1-s,7/2,1) (entire) through Kummer 1F1's """
    s=C(s)
    a=1-s; b=acb(fmpq(7,2)); one=acb(1)
    A=(1-b).gamma()*(a-b+1).rgamma()*one.hypgeom_1f1(a,b)
    B=(b-1).gamma()*a.rgamma()*one.hypgeom_1f1(a-b+1,2-b)
    return A+B
_fm=[None,None]
def fmhalf():
    if _fm[0]!=ctx.prec:
        s=acb(fmpq(-1,2)); _fm[1]=e_fun(s)*(1-s).gamma(); _fm[0]=ctx.prec
    return _fm[1]
def f_fun(s):
    s=C(s); return e_fun(s)*(1-s).gamma()
def NII(s,t,kmax=None):
    s=C(s);t=C(t); h=fmpq(1,2)
    rs=(1-s).rgamma(); rt=(1-t).rgamma()
    return (s+h)*(t+h)*NI(s,t,kmax)+DEL*(e_fun(s)*rt+e_fun(t)*rs-fmhalf()*rs*rt)
