"""continuation utilities (referee code): follow a zero s(t) of F(s,t)=0 along a polygonal t-path with adaptive step"""
from core import *
def solve(F,s,t,it=30,tol=1e-18):
    s=mid(A_(s)); t=A_(t); h=acb(2)**(-ctx.prec//4)
    for k in range(it):
        v=mid(F(s,t)); d=mid((F(s+h,t)-v)/h); st=mid(v/d); s=mid(s-st)
        if float(abs(st).mid())<tol: return s,d
    return None,None
def follow(F,s0,path,maxds=0.08,maxdt=None,record=None):
    """path: list of python complex; returns final s (acb). Step control: predicted |ds|<maxds and predictor error <0.25*maxds"""
    s,_=solve(F,s0,path[0]); assert s is not None
    h=acb(2)**(-ctx.prec//4); n=0
    for a,b in zip(path[:-1],path[1:]):
        x=0.0; dx=1.0
        while x<1-1e-13:
            t=A_(a+(b-a)*x); v=mid(F(s,t))
            fs=mid((F(s+h,t)-v)/h); ft=mid((F(s,t+h)-v)/h); d=mid(-ft/fs)
            dd=abs(c(d))*abs(b-a)
            dx=min(1-x,dx*1.6,maxds/max(dd,1e-30), (maxdt/abs(b-a)) if maxdt else 1.0)
            while True:
                t2=a+(b-a)*(x+dx); g=mid(s+d*A_((b-a)*dx)); s2,_=solve(F,g,t2)
                if s2 is not None and float(abs(s2-g).mid())<0.2*maxds: break
                dx*=0.5
                assert dx>1e-10,("step underflow",a,b,x,c(s))
            s=s2; x+=dx; n+=1
            if record is not None: record.append((t2,c(s)))
    return s
def crit(F,s,t,it=60,tol=1e-20):
    s=mid(A_(s)); t=mid(A_(t)); h=acb(2)**(-ctx.prec//5)
    for _ in range(it):
        f0=F(s,t); fp=F(s+h,t); fm=F(s-h,t)
        fs=(fp-fm)/(2*h); fss=(fp-2*f0+fm)/(h*h)
        ft=(F(s,t+h)-F(s,t-h))/(2*h)
        fst=(F(s+h,t+h)-F(s+h,t-h)-F(s-h,t+h)+F(s-h,t-h))/(4*h*h)
        D=fs*fst-ft*fss
        ds=(-f0*fst+ft*fs)/D; dt=(-fs*fs+fss*f0)/D
        s=mid(s+ds); t=mid(t+dt)
        if float(abs(ds).mid())+float(abs(dt).mid())<tol: return s,t
    return None
