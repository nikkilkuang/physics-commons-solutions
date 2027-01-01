"""M_III near the accumulation point: for even n and t=3/2+y e^{i phi}: the two zeros next to s=n.  Check of |f'| r^{1/2} with r=distance to the nearest branch point (t*_n or its conjugate, radius of holomorphy <= r),
for t in the strip |Im t|<=0.1 -- uniform in n?  Also: the two branch points really exchange the two zeros (loop around t*_n)."""
from m3 import *
import cmath,math
h=acb(2)**-60
def newt(s,t):
    s=acb(s)
    for _ in range(60):
        f=Fn(s,t); fp=(Fn(s+h,t)-Fn(s-h,t))/(2*h); d=f/fp; s=acb((s-d).mid())
        if abs(complex(d))<1e-24: return s
    return None
def slope(s,t): return complex(-((Fn(s,t+h)-Fn(s,t-h))/(Fn(s+h,t)-Fn(s-h,t))))
def two(n,t,ts):      # both zeros next to n at t: from the local quadratic model started at the double zero
    s0,t0,_,_,ft,fss=ts; d=cmath.sqrt(-2*ft*(t-t0)/fss); r=[]
    for sg in (1,-1):
        z=newt(s0+sg*d,acb(t)); 
        if z is not None: r.append(z)
    return r
for n in (8,32,128,512,2048,8192):
    ts=None
    for y0 in (0.79/math.sqrt(n),1.0/math.sqrt(n)):
        r=dz(Fn,complex(n,-y0),complex(1.5,y0))
        if r and abs(r[1]-1.5)<2/math.sqrt(n): ts=r; break
    s0,t0=ts[0],ts[1]; mx=0; arg=None; mn=9
    for x in [k/200*0.3-0.15 for k in range(201)]:
        for y in (0,0.02,0.05,0.1, 0.5*t0.imag,0.9*t0.imag,1.1*t0.imag,2*t0.imag):
            t=complex(1.5+x,y)
            for z in two(n,t,ts):
                zc=complex(z)
                if abs(zc-n)>0.9: continue
                rr=min(1,abs(t-t0),abs(t-t0.conjugate())); q=abs(slope(z,acb(t)))*math.sqrt(rr)
                if q>mx: mx=q; arg=(t,zc)
    # loop around t0
    R=abs(t0-t0.conjugate())/4; z=two(n,t0+R,ts); a,b=z[0],z[1]; c=a; prev=t0+R
    for k in range(1,401):
        t=t0+R*cmath.exp(2j*math.pi*k/400); c=newt(complex(c)+slope(c,acb(prev))*(t-prev),acb(t)); prev=t
    print("n=%5d t*=%.7f%+.7fi  max |f'| r^(1/2) over the strip near 3/2: %.4f at t=%.4f%+.4fi ; loop around t* exchanges the two zeros: %s"%(n,t0.real,t0.imag,mx,arg[0].real,arg[0].imag,abs(complex(c)-complex(b))<1e-9 and abs(complex(a)-complex(b))>1e-6))
