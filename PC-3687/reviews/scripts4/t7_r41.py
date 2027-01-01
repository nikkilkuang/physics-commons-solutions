# Remark 4.1: real branch points for large even k; own formula Phi = 4G+E from (3.4)
import sys; sys.path.insert(0,'reviews/scripts4')
from rlib import *
import math, cmath
setdps(60)
h=q(1,2); pi=acb.pi(); FM=fm()
def Gfun(s,t): return ((1-s).lgamma()+(s+t).lgamma()-t.lgamma()).exp()*((s+t)*pi).sin()/pi
def E_(s,t):
    st=(pi*t).sin()
    r0=st/pi*(beta(s)-beta(1-t))
    fs=fnum(s)*(1-s).gamma()
    # sin(pi t) f(t) = pi*U(1-t,7/2,1)/Gamma(t)
    sf=pi*fnum(t)*(-(t.lgamma())).exp()
    p=(st*(fs-FM)+sf)/(25*pi*(s+h)*(t+h))
    return 1+r0+p
def Phi(s,t): return 4*Gfun(s,t)+E_(s,t)
def chk():
    import random
    random.seed(2); m=0
    for _ in range(10):
        s=acb(random.uniform(-1,.8),random.uniform(-1,1)); t=acb(random.uniform(.6,6),random.uniform(-.3,.3))
        a=NII(s,t); b=(s+h)*(t+h)*t.gamma()/(4*(1-s).gamma())*Phi(s,t)
        m=max(m,abs(complex((a-b)/a)))
    print('identity (3.4) max rel. error',m)
e=acb(arb(10)**(-18))
def der(s,t):
    P=Phi
    f0=P(s,t); fp=P(s+e,t); fm_=P(s-e,t); gp=P(s,t+e); gm=P(s,t-e)
    fpp=P(s+e,t+e); fpm=P(s+e,t-e); fmp=P(s-e,t+e); fmm=P(s-e,t-e)
    return f0,(fp-fm_)/(2*e),(gp-gm)/(2*e),(fp-2*f0+fm_)/(e*e),(fpp-fpm-fmp+fmm)/(4*e*e)
def newton2(s,t):
    for i in range(60):
        f,fs,ft,fss,fst=der(s,t); det=fs*fst-ft*fss
        a=(f*fst-ft*fs)/det; b=(fs*fs-f*fss)/det
        s=mid(s-a); t=mid(t-b)
        if abs(complex(a*acb(10)**25))<1 and abs(complex(b*acb(10)**25))<1: return s,t
    return None
def tofs(s,k):
    t=acb(k)-s
    for _ in range(60): t=mid(acb(k)-s-1/t.log())
    return t
if __name__=='__main__':
    chk()
    import rlib
    for k in [int(x) for x in sys.argv[1:]]:
        setdps(90+int(1.3*math.sqrt(k))); globals()["FM"]=fm(); globals()["pi"]=acb.pi()
        g=lambda s: Phi(s,tofs(s,k)).real
        s0=acb(0); s1=q(1,4)
        v0,v1=g(s0),g(s1)
        E0=complex(E_(s0,tofs(s0,k))).real; E1=complex(E_(s1,tofs(s1,k))).real
        G0=complex(4*Gfun(s0,tofs(s0,k))).real; G1=complex(4*Gfun(s1,tofs(s1,k))).real
        t0=tofs(s1,k); pred=-4/math.pi*math.gamma(.75)*complex(t0).real**.25*math.sin(math.pi/math.log(complex(t0).real))
        line='k=%d: s=0: 4G=%.4f E=%.4f sum %+.4f | s=1/4: 4G=%.4f (asympt %.4f) E=%.4f sum %+.4f'%(k,G0,E0,complex(v0).real,G1,pred,E1,complex(v1).real)
        print(line)
        if k%2==0 and v0>0 and v1<0:
            a,b=s0,s1
            for _ in range(90):
                m=mid((a+b)*h)
                if g(m)>0: a=m
                else: b=m
            sk=mid((a+b)*h); tk=tofs(sk,k)
            r=newton2(sk,tk)
            if r is None: print('   newton2 failed'); continue
            ss,tt=r; L=tt.log(); Lk=tk.log()
            om=(ss+tt-k)*Lk
            # f' near t*: go to t*-d with d=1e-6,1e-8 : simple real zeros?
            print('   s_k=%.6f t_k=%.6f -> double zero s*=%s t*=%.10f, |Im t*|=%.1e, omega*=%.6f, t* in (k-1,k): %s, theta*=%.5f'%(complex(sk).real,complex(tk).real,('%.6f'%complex(ss).real),complex(tt).real,abs(complex(tt).imag),complex(om).real,k-1<complex(tt).real<k,complex((tt-tk)*Lk).real))
            for d in (1e-4,1e-6,1e-8):
                out=[]
                for sg in (1,-1):
                    f,fs,ft,fss,fst=der(ss,tt)
                    # local: Phi ~ ft*(t-t*) + fss/2 (s-s*)^2
                    root=(2*ft*acb(d)/fss).sqrt()
                    for side in (-1,1):
                        pass
                    tq=tt-acb(d); s=mid(ss+sg*root)
                    for _ in range(40):
                        F0,Fs,Ft,_a,_b=der(s,tq); stp=mid(F0/Fs); s=mid(s-stp)
                        if abs(complex(stp*acb(10)**28))<1: break
                    F0,Fs,Ft,_a,_b=der(s,tq); fp=-Ft/Fs
                    out.append((complex(s),complex(fp)))
                print('     t=t*-%.0e: zeros %s  f\' = %s, f\'*sqrt(d)=%s'%(d,['%.6f%+.1ei'%(o[0].real,o[0].imag) for o in out],['%.3e'%o[1].real for o in out],['%.4f'%(o[1].real*math.sqrt(d)) for o in out]))
