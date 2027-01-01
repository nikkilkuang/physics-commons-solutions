# ALL zeros of N_II(.,t) with Re s<=x1 for T~100..1500 by a quadtree argument principle; compare f' with the limits
# of the Claim: chi not real: f' -> -log(chi-1)/(log(chi-1)-log chi).
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np, warnings, time
warnings.filterwarnings('ignore')
import fast
from fast import *
_fs=fast.fs
def fs2(s):
    s=np.asarray(s,dtype=complex); out=np.zeros_like(s); m=np.sqrt(-s).real<20
    if m.any(): out[m]=_fs(s[m])
    return out
fast.fs=fs2
from t4_scan import TD,newton,speeds,branch_near
def count(F,x0,x1,y0,y1,step):
    m=lambda a,b: np.linspace(a,b,max(3,int(abs(b-a)/step)+2))
    B=np.concatenate((m(x0,x1)+1j*y0, x1+1j*m(y0,y1)[1:], m(x1,x0)[1:]+1j*y1, x0+1j*m(y1,y0)[1:]))
    z=F(B); d=np.angle(z[1:]/z[:-1]); return d.sum()/(2*np.pi), np.abs(d).max()
def solve(td,x0,x1,y0,y1,T):
    out=[];stack=[(x0,x1,y0,y1)];flag=0; total=None
    while stack:
        a,b,c,d=stack.pop(); L=max(b-a,d-c)
        st=0.02 if min(abs(complex(a,c)),abs(complex(b,c)),abs(complex(a,d)),abs(complex(b,d)))<8 or L<2 else 0.12
        n,mx=count(td.Phi,a,b,c,d,min(st,L/20))
        if mx>1.6:
            n,mx=count(td.Phi,a,b,c,d,min(st,L/20)/6)
            if mx>1.6: flag+=1
        k=int(round(n))
        if total is None: total=k
        if k==0: continue
        if k==1 and L<0.6:
            z,e=newton(td.Phi,complex((a+b)/2,(c+d)/2))
            if a-1e-9<=z.real<=b+1e-9 and c-1e-9<=z.imag<=d+1e-9 and e<1e-8: out.append(z); continue
        if L<1e-5: out+= [complex((a+b)/2,(c+d)/2)]*k; continue
        r=0.4871
        if b-a>=d-c: m_=a+r*(b-a); stack+=[(a,m_,c,d),(m_,b,c,d)]
        else: m_=c+r*(d-c); stack+=[(a,b,c,m_),(a,b,m_,d)]
    return np.array(out),total,flag
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]))
    for T0 in [int(x) for x in sys.argv[2].split(',')]:
        t0=time.time()
        tp=complex(rng.uniform(-1,1),rng.uniform(-5/16,5/16)); td=TD(T0,tp); T=T0+tp.real
        ss,tot,fl=solve(td,-1.3*T-5,0.2613,-0.8*T-5,0.8*T+5,T)
        sp=speeds(ss,T0,tp,td)
        # compare with limit
        t=td.td.t; chi=(1-ss)/t
        lo=lambda c: -np.log(c-1)/(np.log(c-1)-np.log(c))
        conj=(ss+0).imag<0   # Im w<0 -> conjugate situation
        lim=np.where((ss+tp).imag>=0, lo(chi), np.conj(lo(np.conj(chi))))
        far=np.minimum(np.abs(chi),np.abs(chi-1))>0.1
        err=np.abs(sp-lim)
        print("t=%d%+.4f%+.4fi: %d zeros found, boundary count %d, flags %d, max|f'|=%.4f; zeros with |chi|,|chi-1|>.1: %d, max|f'-limit|=%.4f; |s| max %.1f; time %.0fs"%(T0,tp.real,tp.imag,len(ss),tot,fl,np.abs(sp).max(),far.sum(),err[far].max() if far.any() else -1,np.abs(ss).max(),time.time()-t0))
        near1=np.abs(chi-1)<0.1
        if near1.any(): print("     near chi=1: %d zeros, |f'+1| max %.3f"%(near1.sum(),np.abs(sp[near1]+1).max()))
        j=np.argsort(-np.abs(sp))[:4]; print("     fastest:",["s=%.3f%+.3fi f'=%.3f%+.3fi"%(ss[i].real,ss[i].imag,sp[i].real,sp[i].imag) for i in j],flush=True)
