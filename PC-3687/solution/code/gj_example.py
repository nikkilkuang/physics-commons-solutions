"""The two examples in [GJ, Sec. 7] for a violation of Assumption 1 (Remark 2.2).
 7.2: M = G(-s)G(-t)/G(-s-t) + G(1/2-s)G(1/2-t)/G(1-s-t);  f_1 -> -infinity for t -> 1/2-.
      M = 0 <=> R = -1, R = G(1/2-s)G(1/2-t) / (G(-s)G(-t)(-s-t)); double zero <=> also psi(-s)-psi(1/2-s)-1/(s+t) = 0.
 7.1: M = h(s)+h(t), h(x) = sum_i 1/(x-i^2) = (pi q cot(pi q)-1)/(2x), q = sqrt(x);  f_1 -> -infinity at the zero t_1 of h in (1,4).
 Printed: square-root branch points t* of f_1 that accumulate at the point of divergence; f_1 followed from the real axis below this point
 to s* (path: an arc), and around this point to the real axis above it, where [GJ] call f_1 "stuck" at infinity."""
import os; os.environ["OMP_NUM_THREADS"]="1"
import mpmath as mp
from multiprocessing import Pool
h=mp.mpf(1)/2
def lR(s,t): return mp.loggamma(h-s)+mp.loggamma(h-t)-mp.loggamma(-s)-mp.loggamma(-t)-mp.log(-s-t)
def E72(s,t):
    R=mp.exp(lR(s,t)); return 1+R, R*(mp.digamma(-s)-mp.digamma(h-s)-1/(s+t)), R*(mp.digamma(-t)-mp.digamma(h-t)-1/(s+t))
def hh(x):
    q=mp.sqrt(x); c=mp.cot(mp.pi*q); H=(mp.pi*q*c-1)/(2*x)
    return H, mp.pi/(4*q*x)*(c-mp.pi*q*(1+c*c))-H/x
def E71(s,t): a,b=hh(s),hh(t); return a[0]+b[0],a[1],b[1]
def follow(E,path,s):                                    # continuation of the zero s of E(.,path(0)) to path(1); the step in s is limited by |E_s/E_ss| (distance to a double zero)
    x=mp.mpf(0); dx=mp.mpf(1)/100; t=path(x)
    while x<1:
        e=E(s,t); d=mp.mpf(10)**(-6)*(1+abs(s)); ess=(E(s+d,t)[1]-E(s-d,t)[1])/(2*d); lim=abs(e[1]/ess)/8
        while True:
            xn=min(mp.mpf(1),x+dx); tn=path(xn); y=s-e[2]/e[1]*(tn-t)
            if abs(y-s)<lim:
                y0=y
                for _ in range(30):
                    f=E(y,tn); st=f[0]/f[1]; y-=st
                    if abs(st)<mp.mpf(10)**(-17)*(1+abs(y)): break
                if abs(y-y0)<lim/3: break
            dx/=2
        x,t,s=xn,tn,y; dx*=mp.mpf(3)/2
    return s
def bp72(k):
    s=mp.mpc(k+0.25,mp.log(8*mp.pi*k)/(2*mp.pi))
    s=mp.findroot(lambda s:4*mp.pi*s-mp.sin(2*mp.pi*s),s); eps=mp.tan(mp.pi*s)/mp.sqrt(s)/(2*mp.sqrt(mp.pi))
    r=mp.findroot(lambda s,t:(E72(s,t)[0],mp.digamma(-s)-mp.digamma(h-s)-1/(s+t)),(s,h-eps)); return r[0],r[1]
def t1():                                                # Newton from 2.0457
    x=mp.mpf("2.0457")
    for _ in range(8): e=hh(x); x-=e[0]/e[1]
    return x
def bp71(k):                                             # h'(s)=0 near sqrt(s)=k+3/4+i log(4 pi (k+3/4))/(2 pi), then h(t)=-h(s)
    q=mp.mpc(k+0.75,mp.log(4*mp.pi*(k+0.75))/(2*mp.pi)); q=mp.findroot(lambda z:hh(z*z)[1]*z*z*mp.sin(mp.pi*z)**2,q); s=q*q; T=t1()
    return s, mp.findroot(lambda x:hh(x)[0]+hh(s)[0],T-hh(s)[0]/hh(T)[1])
def start(ex,r):                                         # the real zero f_1(c-r): Newton for a function that is nearly linear in 1/sqrt(-s)
    E,t,z=(E72,h-r,-1/(4*mp.pi*r**2)) if ex==72 else (E71,t1()-r,-(mp.pi/2/hh(t1()-r)[0])**2)
    for _ in range(12): e=E(z,t); z-=e[0]/e[1]
    z=mp.re(z); assert abs(E(z,t)[0])<mp.mpf(10)**(-15) and z<0; return z
def branch(a):
    ex,k=a; mp.mp.dps=25; s,t=(bp72 if ex==72 else bp71)(k); E=E72 if ex==72 else E71; c=h if ex==72 else t1(); rad=abs(t-c)
    d=mp.mpf(10)**(-6); ess=(E(s+d,t)[1]-E(s-d,t)[1])/(2*d); et=E(s,t)[2]                                       # both non-zero: square-root branch point
    lim=rad*mp.sqrt(abs(s))
    out="7.%d k=%4d s*=%s t*=%s |t*-c|=%s |t*-c||s*|^(1/2)=%s |E_ss|=%s |E_t|=%s"%(ex-70,k,mp.nstr(s,8),mp.nstr(t,8),mp.nstr(rad,4),mp.nstr(lim,6),mp.nstr(abs(ess),3),mp.nstr(abs(et),3))
    if k<=16:
        ph=mp.arg((c-t)); z=follow(E,lambda x:c-rad*mp.expj(ph*x)*(1-mp.mpf(10)**(-10)*x),start(ex,rad)); out+=" | f_1 on the arc: |s-s*|/|s*|=%s"%mp.nstr(abs(z-s)/abs(s),2)
    return out
def beyond(a):
    ex,r,sg,ends=a; mp.mp.dps=20; E=E72 if ex==72 else E71; c=h if ex==72 else t1(); s0=start(ex,mp.mpf(r))
    s1=follow(E,lambda x:c-mp.mpf(r)*mp.expj(-sg*mp.pi*x),s0); f=[mp.chop(follow(E,lambda x:c+mp.mpf(r)+(mp.mpf(e)-c-mp.mpf(r))*x,s1),1e-12) for e in ends]
    return "7.%d beyond t=%s: r=%s, %s half circle: f_1(c-r)=%s -> f_1(c+r)=%s; on the real axis "%(ex-70,mp.nstr(c,8),r,"upper" if sg>0 else "lower",mp.nstr(s0,8),mp.nstr(mp.chop(s1,1e-12),8))+", ".join("f_1(%s)=%s"%(e,mp.nstr(v,8)) for e,v in zip(ends,f))
if __name__=="__main__":
    print("c = 1/2 (7.2), c = t_1 =",mp.nstr(t1(),10),"(7.1); limits of |t*-c||s*|^(1/2): 1/(2 sqrt(pi)) =",mp.nstr(1/(2*mp.sqrt(mp.pi)),6),", pi/(2|h'(t_1)|) =",mp.nstr(mp.pi/2/abs(hh(t1())[1]),6))
    with Pool(12) as p:
        a=p.map_async(branch,[(72,k) for k in (2,4,8,16,32,64,128,1000)]+[(71,k) for k in (1,2,4,8,16,64,256)],chunksize=1)
        b=p.map_async(beyond,[(72,r,sg,("0.52","0.75","0.97")) for r in ("0.17","0.12","0.0871") for sg in (1,-1)]+[(71,r,sg,("2.06","3.0","3.9")) for r in ("0.25","0.12") for sg in (1,-1)],chunksize=1)
        for r in a.get()+b.get(): print(r,flush=True)
