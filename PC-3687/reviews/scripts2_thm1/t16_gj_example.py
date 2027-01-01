"""What kind of non-isolated singularity does [GJ]'s own example of a violation of Assumption 1 have?
   [GJ, 'Sum of Veneziano-type amplitudes']: M = G(-s)G(-t)/G(-s-t) + G(1/2-s)G(1/2-t)/G(1-s-t); f_1 -> -oo like -1/(4 pi eps^2) for t=1/2-eps, eps->0+.
   Large |s| analysis: zeros are sin pi(s+t)=0 or tan(pi s) = kappa sqrt(s), kappa ~ 2 sqrt(pi) eps.  Double zeros: 4 pi s = sin 2 pi s,
   kappa_k = tan(pi s_k)/sqrt(s_k) -> 0.  Test: solve M=d_sM=0 exactly near these starting values."""
import cmath, math, time
from flint import acb, arb, ctx
t0=time.time(); ctx.prec=220
h2=acb(1)/2
def M(s,t):
    return (-t).gamma()*(-s).gamma()*(-s-t).rgamma()+(h2-t).gamma()*(h2-s).gamma()*(1-s-t).rgamma()
def mid(z): return acb(z.real.mid(),z.imag.mid())
def jets(s,t):
    h=acb(2)**(-45)
    f=M(s,t);sp=M(s+h,t);sm=M(s-h,t);tp=M(s,t+h);tm=M(s,t-h);pp=M(s+h,t+h);pm=M(s+h,t-h);mp=M(s-h,t+h);mm=M(s-h,t-h)
    return f,(sp-sm)/(2*h),(tp-tm)/(2*h),(sp-2*f+sm)/(h*h),(pp-pm-mp+mm)/(4*h*h)
def branch(s,t):
    s=acb(s);t=acb(t)
    for _ in range(80):
        f,fs,ft,fss,fst=jets(s,t);det=fs*fst-ft*fss
        ds=(f*fst-ft*fs)/det;dt=(fs*fs-f*fss)/det
        m=float(abs(ds).mid()); 
        if m>0.3: ds=ds*(0.3/m);dt=dt*(0.3/m)
        s=mid(s-ds);t=mid(t-dt)
        if float(abs(ds).mid())+float(abs(dt).mid())<1e-22: return complex(s),complex(t),complex(ft/fss)
    return None
print("k   start s_k            branch point s*, t*            |t*-1/2|   arg(1/2-t*)/pi   sqrt(s*)|t*-1/2| (-> 1/(2 sqrt(pi))=%.4f)"%(1/(2*math.sqrt(math.pi))))
for k in (2,3,4,6,8,12,16,24,32,48,64,100):
    s=complex(k+0.25,math.log(8*math.pi*k)/(2*math.pi))
    for _ in range(50):
        g=4*math.pi*s-cmath.sin(2*math.pi*s); s-=g/(4*math.pi-2*math.pi*cmath.cos(2*math.pi*s))
    kap=cmath.tan(math.pi*s)/cmath.sqrt(s); eps=kap/(2*math.sqrt(math.pi))
    r=branch(s,0.5-eps)
    if r is None: print(k,"no convergence"); continue
    e=0.5-r[1]; print("%3d %-26s %s  %s  %.5f  %+.4f   %.4f"%(k,"%.4f%+.4fi"%(s.real,s.imag),"%.6f%+.6fi"%(r[0].real,r[0].imag),"%.7f%+.7fi"%(r[1].real,r[1].imag),abs(e),cmath.phase(e)/math.pi,abs(cmath.sqrt(r[0]))*abs(e)))
# is it f_1?  continue f_1 from t=1/2-r (real, negative zero) along the arc |t-1/2|=r towards the branch point with k=8
def newton(s,t,it=30):
    s=acb(s);t=acb(t);h=acb(2)**(-45)
    for _ in range(it):
        m=M(s,t);d=(M(s+h,t)-M(s-h,t))/(2*h);ds=mid(m/d);x=float(abs(ds).mid())
        if x>0.3: ds=ds*(0.3/x)
        s=mid(s-ds)
        if x<1e-15: return complex(s)
    return None
for k in (4,8,16):
    s=complex(k+0.25,math.log(8*math.pi*k)/(2*math.pi))
    for _ in range(50):
        g=4*math.pi*s-cmath.sin(2*math.pi*s); s-=g/(4*math.pi-2*math.pi*cmath.cos(2*math.pi*s))
    r=branch(s,0.5-cmath.tan(math.pi*s)/cmath.sqrt(s)/(2*math.sqrt(math.pi))); ss,ts,q=r; e=0.5-ts; rad=abs(e); ph=cmath.phase(e)
    z=newton(-1/(4*math.pi*rad*rad),0.5-rad) or None
    # real start: scan the negative axis for the sign change
    a=-6/(4*math.pi*rad*rad)-3; xs=[a+(-0.05-a)*i/600 for i in range(601)]; v=[complex(M(acb(x),acb(0.5-rad))).real for x in xs]
    i=[i for i in range(600) if v[i]*v[i+1]<0]; z=newton(0.5*(xs[i[0]]+xs[i[0]+1]),0.5-rad); z0=z
    n=4000; ok=True; prev=z
    for j in range(1,n+1):
        th=ph*j/n; tt=0.5-rad*cmath.exp(1j*th)
        if j==n: tt=ts+1e-7*cmath.exp(1j*cmath.phase(-e*1j*(1 if ph>0 else -1)))*(1 if ph>0 else 1)
        zn=newton(z+(z-prev),tt); 
        if zn is None or abs(zn-z)>0.2: ok=False
        prev,z=z,zn
    print("k=%d: f_1(1/2-%.4f)=%.5f, continued on the arc to t*: s=%.6f%+.6fi, |s-s*|=%.1e, no jump: %s"%(k,rad,z0.real,z.real,z.imag,abs(z-ss),ok))
print("time",time.time()-t0)
