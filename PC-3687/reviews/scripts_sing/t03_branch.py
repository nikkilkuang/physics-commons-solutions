"""Branch points of M_I near Re t=0 (exact entire numerator, 2F1 form) and exchange of zeros n,n+1 by a loop inside |t-t*|<r"""
import cmath, math, time, sys
from core import *
from multiprocessing import Pool
def prec_for(n): return 400+int(6*n)
def newton_s(s,t,F=N1,it=40):
    s=A_(s);t=A_(t)
    for _ in range(it):
        v=mid(F(s,t)); d=mid(dds(F,s,t)); st=mid(v/d); s=mid(s-st)
        if float(abs(st).mid())<1e-25: return s
    return None
def crit(s,t,F=N1,it=60):
    """solve F=0, dF/ds=0 by 2d Newton"""
    s=A_(s);t=A_(t); h=acb(2)**(-ctx.prec//5)
    for _ in range(it):
        f0=F(s,t); fp=F(s+h,t); fm=F(s-h,t)
        fs=(fp-fm)/(2*h); fss=(fp-2*f0+fm)/(h*h)
        gp=F(s,t+h); gm=F(s,t-h); ft=(gp-gm)/(2*h)
        fst=(F(s+h,t+h)-F(s+h,t-h)-F(s-h,t+h)+F(s-h,t-h))/(4*h*h)
        # [fs ft; fss fst][ds dt]=-[f0 fs]
        D=fs*fst-ft*fss
        ds=(-f0*fst+ft*fs)/D; dt=(-fs*fs+fss*f0)/D
        s=mid(s+ds); t=mid(t+dt)
        if float(abs(ds).mid())+float(abs(dt).mid())<1e-25: return s,t
    return None
import mpmath as mp
def Alog(t):  # log A(t), principal near Re t=0
    return mp.log(mp.pi/12)-t*mp.log(2)-mp.loggamma(1-t)
def t0_pred(n,k,ts):
    L=mp.log(n+0.5)
    f=lambda t: Alog(t)-t*L-1j*mp.pi*(n%2+2*k)
    try: return mp.findroot(f,mp.mpc(ts))
    except Exception: return None
def run(arg):
    ts,r,n=arg
    ctx.prec=prec_for(n)
    out=[]
    L=math.log(n+0.5)
    # all k with |t0-ts|<r/2
    kc=int(round(-(ts.imag*L)/(2*math.pi)))
    cnt=0; res=[]
    for k in range(kc-12,kc+13):
        t0=t0_pred(n,k,ts)
        if t0 is None: continue
        t0=complex(t0)
        if abs(t0-ts)>=r/2: continue
        cnt+=1
        w0=n+0.5
        c0=crit(acb(w0)-A_(t0),A_(t0))
        if c0 is None: res.append((k,t0,None)); continue
        s1,t1=c0; w1=c(s1+t1); t1c=c(t1)
        res.append((k,t0,t1c,w1))
    if not res: return (ts,n,0,None)
    # choose the one nearest to ts for the monodromy test
    res2=[x for x in res if x[2] is not None]
    best=min(res2,key=lambda x:abs(x[2]-ts))
    k,t0,tb,wb=best
    # path: start in Omega_r: ts-direction: t = tb + X/L, X from r/3*L ... to small, circle around tb, back
    X0=r/3; rad=min(0.4/L, 0.2*abs(X0))
    path=[tb+X0+(rad-X0)*j/60 for j in range(61)]
    path+=[tb+rad*cmath.exp(2j*math.pi*j/80) for j in range(1,81)]
    path+=[tb+rad+(X0-rad)*j/60 for j in range(1,61)]
    assert all(abs(p-ts)<r for p in path)
    def follow(w_start,path):
        s=newton_s(acb(w_start)-A_(path[0]),path[0]); s0=c(s)+path[0]
        prev=None
        for a,b in zip(path[:-1],path[1:]):
            # Euler predictor with substeps chosen from |ds/dt|
            sub=1
            tt=A_(a); S=s
            d=c(-(ddt(N1,S,tt)/dds(N1,S,tt)))
            sub=max(1,int(abs(d)*abs(b-a)/0.05)+1)
            for q in range(sub):
                t_new=A_(a+(b-a)*(q+1)/sub); dt=t_new-tt
                d=-(ddt(N1,S,tt)/dds(N1,S,tt))
                g=mid(S+d*dt)
                S2=newton_s(g,t_new)
                assert S2 is not None and float(abs(S2-g).mid())<0.1,(n,a,b,S2)
                S=S2; tt=t_new
            s=S
        return s0,c(s)+path[-1]
    a0,a1=follow(n+0.0,path); b0,b1=follow(n+1.0,path)
    return (ts,n,len(res),dict(tpred=t0,tn=tb,wn=wb,dist=abs(tb-ts),wstart=(a0,b0),wend=(a1,b1),startRe=path[0].real,allt=[x[2] for x in res]))
if __name__=="__main__":
    t0=time.time()
    jobs=[]
    for ts in [0j,0.7j,2j,-5j]:
        for n in [30,31,100,101,300]:
            jobs.append((ts,0.25,n))
    with Pool(6) as p:
        for R in p.imap(run,jobs):
            ts,n,m,d=R
            if d is None: print("t*=",ts,"n=",n,"no predicted point in |t-t*|<r/2"); continue
            print(f"t*={ts} n={n}: #branch pts in |t-t*|<r/2: {m} (pred. rL/2pi={0.25*math.log(n+.5)/2/math.pi:.2f}); t_n={d['tn']:.6f} (pred {d['tpred']:.4f}) |t_n-t*|={d['dist']:.4f}  w_n-n={d['wn']-n:.4f}")
            print(f"     start zeros w-n: {d['wstart'][0]-n:.4f}, {d['wstart'][1]-n:.4f}  -> after loop: {d['wend'][0]-n:.4f}, {d['wend'][1]-n:.4f}   (start Re t={d['startRe']:.4f}, r/4={0.25/4})")
    print("time",time.time()-t0)
