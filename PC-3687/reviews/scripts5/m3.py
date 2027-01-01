"""M_III: numerator, derivatives, double zeros next to (s,t)=(n even, 3/2)."""
import os; os.environ["OMP_NUM_THREADS"]="1"
from flint import acb,arb,ctx
import cmath,math
ctx.dps=50
H=acb(1)/2; L2=acb(2).log(); C=acb(1)/2; C1=-L2-3*C; C0=1+3*L2/2+9*C/4; Q0=acb(2).sqrt(); E1,E2,E3=acb(4),acb(1),acb(0)
def P(s,t): return C*s*s*t*t+C1*(s*s*t+s*t*t)+C0*(s*s+t*t)+E1*s*t+E2*(s+t)+E3
def gr(s):                       # Gamma(1-s/2)/Gamma(1-s) = 2^{-s} ... entire: duplication Gamma(1-s)=2^{-s} pi^{-1/2} Gamma((1-s)/2) Gamma(1-s/2)
    return acb(2)**s*acb.pi().sqrt()*((1-s)/2).rgamma()
def N(s,t):
    return P(s,t)*(1-s-t).rgamma()-Q0*(s*s*gr(s)*(1-s/2-t).rgamma()+t*t*gr(t)*(1-s-t/2).rgamma())
def Fn(s,t):                     # normalised for Re s>0 large: N*pi/Gamma(w)/s^2
    return N(s,t)*(s+t).rgamma()*acb.pi()/(s*s)
def jac(F,s,t,h):
    f=F(s,t); a=F(s+h,t); b=F(s-h,t); fs=(a-b)/(2*h); fss=(a-2*f+b)/(h*h); u=F(s,t+h); v=F(s,t-h); ft=(u-v)/(2*h)
    fst=(F(s+h,t+h)-F(s-h,t+h)-F(s+h,t-h)+F(s-h,t-h))/(4*h*h); return f,fs,ft,fss,fst
def dz(F,s,t,h=acb(2)**-50):     # Newton for F=F_s=0
    s,t=acb(s),acb(t)
    for _ in range(80):
        f,fs,ft,fss,fst=jac(F,s,t,h); D=fs*fst-ft*fss; ds=(f*fst-ft*fs)/D; dt=(fs*fs-f*fss)/D
        s=acb((s-ds).mid()); t=acb((t-dt).mid())
        if abs(complex(dt))<1e-24 and abs(complex(ds))<1e-22: break
    else: return None
    f,fs,ft,fss,fst=jac(F,s,t,h); return complex(s),complex(t),abs(complex(f)),abs(complex(fs)),complex(ft),complex(fss)
if __name__=="__main__":
    # sanity: N(m,3/2)>0?, zeros at integer t
    for n in (2,4,8,16,32,64,128,256,512,1024):
        best=None
        for y0 in (2.0/math.sqrt(n),1.2/math.sqrt(n),3/math.sqrt(n)):
            for x0 in (0,-0.1,0.1):
                r=dz(Fn,complex(n+x0,-y0*0.6),complex(1.5,y0))
                if r and abs(r[1]-1.5)<4/math.sqrt(n)+0.3 and abs(r[0]-n)<1.5: best=r; break
            if best: break
        if best: s,t,f,fs,ft,fss=best; print("n=%4d  s*=%.6f%+.6fi  t*=%.8f%+.8fi  |t*-3/2|=%.5f  |t*-3/2|sqrt(n)=%.4f  |F|=%.0e |F_t|=%.2e |F_ss|=%.2e"%(n,s.real,s.imag,t.real,t.imag,abs(t-1.5),abs(t-1.5)*math.sqrt(n),f,abs(ft),abs(fss)))
        else: print(n,"not found")
