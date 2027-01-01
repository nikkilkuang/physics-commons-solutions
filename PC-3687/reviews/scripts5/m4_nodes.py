"""M_IV next to (s,t)=(n,3/2), n even: precision grows with n.  For each n: the branch point t*_n; loop around it exchanges the two zeros; max of |f'| r^{1/2} (r=distance to the nearest of t*_n, conj, capped by 1)
over the strip |Im t|<=0.1, |Re t-3/2|<=0.15.   usage: m4_nodes.py n1 n2 ..."""
import sys,cmath,math,time
from m4 import *
import m4
from multiprocessing import Pool
def setp(n): ctx.dps=45+int(0.62*n); m4.CT=m4.consts()
def work(n):
    setp(n); h=acb(2)**-60; H=acb(2)**-50
    F=Fn
    def dz(s,t):
        s,t=acb(s),acb(t)
        for _ in range(40):
            f=F(s,t); a=F(s+H,t); b=F(s-H,t); fs=(a-b)/(2*H); fss=(a-2*f+b)/(H*H); u=F(s,t+H); v=F(s,t-H); ft=(u-v)/(2*H)
            fst=(F(s+H,t+H)-F(s-H,t+H)-F(s+H,t-H)+F(s-H,t-H))/(4*H*H); D=fs*fst-ft*fss; ds=(f*fst-ft*fs)/D; dt=(fs*fs-f*fss)/D
            s=acb((s-ds).mid()); t=acb((t-dt).mid())
            if abs(complex(dt))<1e-22 and abs(complex(ds))<1e-20: return complex(s),complex(t),complex(ft),complex(fss)
        return None
    best=None
    for y0 in (2.2,2.0,2.4,1.8):
        for q in (2.2,1.8,2.6):
            r=dz(complex(n+0.5/n,-q/math.sqrt(n)),complex(1.5,y0/math.sqrt(n)))
            if r and abs(r[1]-1.5)<3.5/math.sqrt(n) and abs(r[0]-n)<1 and r[1].imag>0: best=r; break
        if best: break
    if not best: return n,None
    s0,t0,ft,fss=best
    def newt(s,t):
        s=acb(s)
        for _ in range(60):
            f=F(s,t); d=f*(2*h)/(F(s+h,t)-F(s-h,t)); s=acb((s-d).mid())
            if abs(complex(d))<1e-20: return s
        return None
    def slope(s,t): return complex(-((F(s,t+h)-F(s,t-h))/(F(s+h,t)-F(s-h,t))))
    def two(t):
        d=cmath.sqrt(-2*ft*(t-t0)/fss); r=[]
        for sg in (1,-1):
            z=newt(s0+sg*d,acb(t))
            if z is not None: r.append(z)
        return r
    mx=0; arg=None; w=0.15; nx=24 if n<200 else 12
    ys=[0,0.05,0.1,0.5*t0.imag,0.9*t0.imag,1.1*t0.imag,2*t0.imag]
    for i in range(nx+1):
        for y in ys:
            if y>0.3: continue
            t=complex(1.5-w+2*w*i/nx,y)
            for z in two(t):
                zc=complex(z)
                if abs(zc-n)>0.9: continue
                rr=min(1,abs(t-t0),abs(t-t0.conjugate())); q=abs(slope(z,acb(t)))*math.sqrt(rr)
                if q>mx: mx=q; arg=(t,zc)
    R=abs(t0.imag)/2; z=two(t0+R); a,b=complex(z[0]),complex(z[1]); c=z[0]; prev=t0+R; K=60
    for k in range(1,K+1):
        t=t0+R*cmath.exp(2j*math.pi*k/K); c=newt(complex(c)+slope(c,acb(prev))*(t-prev),acb(t)); prev=t
    return n,s0,t0,mx,arg,abs(complex(c)-b)<1e-9 and abs(a-b)>1e-6
if __name__=="__main__":
    t0=time.time(); setp(40); x=acb(3.3,1.2); y=acb(2.7,0.05)
    for _ in range(200): N(x,y)
    print("time per evaluation of N at moderate arguments: %.0f us"%((time.time()-t0)/200*1e6))
    with Pool(6) as p:
        for r in p.imap(work,[int(a) for a in sys.argv[1:]],chunksize=1):
            if r[1] is None: print(r[0],"not found"); continue
            n,s,t,mx,arg,ok=r
            print("n=%5d  s*-n=%.6f%+.6fi  t*=%.7f%+.7fi  |t*-3/2|sqrt(n)=%.4f ; max |f'|r^(1/2)=%.4f at t=%.4f%+.4fi ; loop exchanges the two zeros: %s"%(n,s.real-n,s.imag,t.real,t.imag,abs(t-1.5)*math.sqrt(n),mx,arg[0].real,arg[0].imag,ok),flush=True)
