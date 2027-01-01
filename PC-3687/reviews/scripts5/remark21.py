"""Remark 2.1: 'exactly two branch points between that_{k-1} and that_k, at a distance of about 7*2^-k/k for large k'.  Own Newton for N_I=dN_I/ds=0 (Arb), own that_k from (2.14)."""
import os; os.environ["OMP_NUM_THREADS"]="1"
from flint import acb,arb,ctx
import mpmath as mp
ctx.dps=60
Q=acb(1)/4
def NI(s,t):
    w=s+t
    return ((s+acb(1)/2)*(t+acb(1)/2)+1)*Q.hypgeom_2f1(-s,-t,1-w,regularized=True)+acb(3)/4*Q.hypgeom_2f1(1-s,1-t,2-w,regularized=True)
h=acb(2)**-60
def Ns(s,t): return (NI(s+h,t)-NI(s-h,t))/(2*h)
def jac(s,t):
    f=NI(s,t); fs=Ns(s,t); ft=(NI(s,t+h)-NI(s,t-h))/(2*h); fss=(NI(s+h,t)-2*f+NI(s-h,t))/(h*h); fst=(Ns(s,t+h)-Ns(s,t-h))/(2*h)
    return f,fs,ft,fss,fst
def newton(s,t):
    s,t=acb(s),acb(t)
    for _ in range(40):
        f,fs,ft,fss,fst=jac(s,t); D=fs*fst-ft*fss
        ds=(f*fst-ft*fs)/D; dt=(fs*fs-f*fss)/D
        s=acb((s-ds).mid()); t=acb((t-dt).mid())
        if abs(complex(dt))<1e-22 and abs(complex(ds))<1e-15: break
    return complex(s).real,t
def that(k):
    mp.mp.dps=30
    F=lambda ta: 1+(k+1-ta+mp.mpf(1)/2)*ta-1/(k+1-ta)
    return mp.findroot(F,(-mp.mpf(1)/(k+1),-mp.mpf(1)/(k+1.5)))-mp.mpf(1)/2
tab={7:((7.435100,-0.6016868922),(7.755345,-0.5973722662)),8:((8.511647,-0.5933775091),(8.672453,-0.5911324029)),10:((10.556727,-0.5796330646),(10.602035,-0.5791059152)),12:((12.562644,-0.5691772871),(12.575594,-0.5690587790)),14:((14.559200,-0.5610440493),(14.562862,-0.5610175012)),16:((16.554051,-0.5545649645),(16.555073,-0.5545589873))}
for k in tab:
    r=[newton(*p) for p in tab[k]]; t1,t2=[float(x[1].real) for x in r]; a,b=float(that(k-1)),float(that(k))
    print("k=%2d t*=%.10f,%.10f s*=%.6f,%.6f  that_{k-1}=%.6f that_k=%.6f  both between: %s ; distance*k*2^k=%.3f"%(k,t1,t2,r[0][0],r[1][0],a,b,a<t1<b and a<t2<b,(t2-t1)*k*2**k))
