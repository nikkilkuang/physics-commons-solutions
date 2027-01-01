# Step 1 regime: Re s large (10^2..10^7), t in D' ; exact equation (3.5) with my T_+- quadrature
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np, warnings
warnings.filterwarnings('ignore')
from scipy.special import loggamma, psi
from tminus import that_minus, that_plus
import lib2
from flint import ctx, acb
ctx.prec=200
FMH=complex(lib2.f(-lib2.HALF)).real
def SF(S0,sp):       # sin(pi s) f(s), s=S0+sp, S0 even
    s=S0+sp; rs=np.sqrt(s)
    return (np.sqrt(np.pi*np.e)*s/2j*(np.exp(-1j*np.pi*sp+2j*rs)*that_minus(s)-np.exp(1j*np.pi*sp-2j*rs)*that_plus(s)))[0]
def b1m(x): return 0.5*(psi((1+x)/2)-psi(x/2))   # beta(1-x)
def H(S0,sp,t,cache={}):
    s=S0+sp; w=sp+t
    if t not in cache:
        T=lib2.A(t); cache[t]=(complex((T*acb.pi()).sin()*lib2.f(T)), complex((T*acb.pi()).sin()*lib2.beta(T)))
    sft,sbt=cache[t]; ss=np.sin(np.pi*sp); st=np.sin(np.pi*t)
    B=np.exp(loggamma(t)+ (-(t)*np.log(s)-(s+t-0.5)*np.log1p(t/s)+t-(1/12)*(1/(s+t)-1/s)))
    br=(st*(np.pi-ss*b1m(s))+ss*sbt)/4+(st*SF(S0,sp)+ss*sft-FMH*ss*st)/(100*(s+0.5)*(t+0.5))
    return np.sin(np.pi*w)+B/np.pi*br, B
# sanity against flint
s0=40;sp=0.3+0.2j;t=0.7+0.1j
ex=lib2.N2(lib2.A(s0+sp),lib2.A(t))*acb.pi()*(lib2.A(s0+sp)+lib2.A(t)).rgamma()/((lib2.A(s0+sp)+lib2.HALF)*(lib2.A(t)+lib2.HALF))
print("sanity |H-exact|: %.1e"%abs(H(s0,sp,t)[0]-complex(ex)))
rng=np.random.default_rng(1)
for L in (2,3,4,5,6,7):
    mw=0; mf=0; n=0
    for _ in range(25):
        S0=2*int(10**L*rng.uniform(.5,1)); T=rng.choice([0.4376,0.5,0.75,1.3,3.2]); t=complex(T,rng.uniform(-5/16,5/16))
        for k in (0,1):
            sp=k-t
            for it in range(40):
                h=1e-5; f0=H(S0,sp,t)[0]; d=f0*2*h/(H(S0,sp+h,t)[0]-H(S0,sp-h,t)[0]); 
                if abs(d)>.1: d*=.1/abs(d)
                sp-=d
                if abs(d)<1e-11: break
            e=1e-5; ps=H(S0,sp+e,t)[0]-H(S0,sp-e,t)[0]; pt=H(S0,sp,t+e)[0]-H(S0,sp,t-e)[0]; v=-pt/ps
            mw=max(mw,abs(sp+t-k)); mf=max(mf,abs(v+1)); n+=1
    print("Re s~10^%d: %d zeros, max|w-k|=%.4f, max|f'+1|=%.4f, |s|^-7/16=%.4f"%(L,n,mw,mf,10**(-7*L/16)),flush=True)
