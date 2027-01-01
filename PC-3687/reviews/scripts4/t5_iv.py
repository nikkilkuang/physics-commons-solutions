# 6.3(iv): all zeros of N_II(.,-1/2+tau) in a large rectangle
#   = regions |s-(2/pi)sqrt s - k|<1/8 (large k)  U  -zeta(log tau+2 pi i j)^2  U finitely many small ones.
import sys; sys.path.insert(0,'reviews/scripts4')
from rlib import *
import cmath, math
setdps(60)
h=q(1,2)
FM=fm()
E=acb(arb(10)**(-20))
def N2(s,t):
    w=s+t
    rs=(1-s).rgamma(); rt=(1-t).rgamma()
    return (s+h)*(t+h)*((1-w).rgamma()+q(1,4)*(beta(s)+beta(t))*rs*rt)+q(1,100)*(fnum(s)*rt+fnum(t)*rs-FM*rs*rt)
def nw(s,t,maxstep=0.3):
    for i in range(80):
        f=N2(s,t); d=(N2(s+E,t)-N2(s-E,t))/(2*E); st=mid(f/d)
        a=abs(complex(st))
        if a!=a: return None
        if a>maxstep: st=mid(st*maxstep/a)
        s=mid(s-st)
        if abs(complex(st*acb(10)**25))<1: return s
    return None
def K0(s,t):
    V=(1-s).gamma()*(1-t).gamma()*(1-s-t).rgamma()
    return (s+h)*(V+q(1,4)*(beta(s)+beta(t)))+(fnum(t)*(1-t).gamma()-FM)/(100*(t+h))
sq=(acb.pi()*acb(1).exp()).sqrt()
def om1(z,t):
    s=-z*z
    f=fnum(s)*(1-s).gamma()
    return (f/(sq*z*z*(-2*z).exp()))/(K0(s,t)/(-q(1,4)*z*z*beta(t)))
def zeta_of(lam,t):
    c=(sq/(25*beta(t))).log()
    z=mid(h*(-lam+c))
    if complex(z).real<0.6: return None
    for it in range(400):
        zn=mid(h*(-lam+c+om1(z,t).log()))
        dz=abs(complex((zn-z)*acb(10)**25)); z=zn
        if dz<1: return z
    return None
def windcount(t,pts,maxd=0.6):
    tot=0.0; n=0
    def val(z): return N2(acb(z.real,z.imag),t)
    for a,b in zip(pts,pts[1:]+pts[:1]):
        z=a; f=val(z); d=(b-a); L=abs(d); u=0.0; step=0.25/L
        while u<1:
            st=min(step,1-u)
            while True:
                f2=val(a+d*(u+st)); dphi=cmath.phase(complex(f2/f))
                if abs(dphi)<maxd: break
                st/=2
                if st<1e-12: raise RuntimeError('contour too close to a zero')
            tot+=dphi; f=f2; u+=st; n+=1
            step=min(2*st,0.5/L)
    return tot/(2*math.pi),n
def run(tau,xl,xr,yh):
    tau_=acb(tau.real,tau.imag); t=-h+tau_
    found=[]
    def add(s,tag):
        z=complex(s)
        if not (xl<z.real<xr and abs(z.imag)<yh): return
        for y,_ in found:
            if abs(y-z)<1e-8: return
        found.append((z,tag))
    bmiss=[];resid=0;rez=[]
    lam0=tau_.log()
    for j in range(-40,41):
        z=zeta_of(lam0+2*acb.pi()*acb(0,1)*j,t)
        if z is None: bmiss.append(j); continue
        s=mid(-z*z)
        # residual as Newton step of M_II ~ N2*Gamma(1-s)
        f=N2(s,t); d=(N2(s+E,t)-N2(s-E,t))/(2*E); resid=max(resid,abs(complex(f/d)))
        rez.append(complex(z).real); add(s,'b%d'%j)
    far=[];kmax=0
    for k in range(1,int(xr)+3):
        x=float(k)+1
        for _ in range(50): x=k+2/math.pi*math.sqrt(x)
        for d0 in (0,-.25,.25,-.5,.5):
            s=nw(acb(x+d0),t)
            if s is not None: add(s,'a')
    import random
    random.seed(5)
    for _ in range(40):
        s=nw(acb(random.uniform(-4,6),random.uniform(-4,4)),t)
        if s is not None: add(s,'c')
    lat=[]
    for z,tag in found:
        if tag=='a':
            u=z-2/math.pi*cmath.sqrt(z); k=round(u.real); lat.append((k,abs(u-k)))
    lat.sort()
    pts=[complex(xl,-yh),complex(xr,-yh),complex(xr,yh),complex(xl,yh)]
    w,n=windcount(t,pts)
    print('tau=%.3e%+.3ei'%(tau.real,tau.imag),' zeros found',len(found),' argument principle %.4f'%w)
    print('   (b): j with zero in box:',sorted(int(x[1][1:]) for x in found if x[1][0]=='b'),' no conv.:',bmiss,' max Newton residual %.1e'%resid,' Re zeta in [%.3f,%.3f]'%(min(rez),max(rez)),' ½log1/|tau|=%.3f'%(0.5*math.log(1/abs(tau))))
    ks=[k for k,_ in lat]; big=[k for k,d in lat if d>=.125]
    print('   (a): k-values',ks[:4],'..',ks[-3:],' all distinct for k>5:',len([k for k in ks if k>5])==len(set(k for k in ks if k>5)),' largest k with |u-k|>=1/8:',max(big) if big else None)
    print('   others:',[(round(z.real,3),round(z.imag,3)) for z,tag in found if tag=='c'],flush=True)
if __name__=='__main__':
    a=sys.argv[1]
    if a=='1': run(complex(1e-3),-30,60.37,75); run(1e-3*cmath.exp(2.2j),-30,60.37,75)
    if a=='2': run(1e-3*cmath.exp(3.1j),-30,60.37,75); run(complex(1e-6),-80,60.37,95)
    if a=='3': run(1e-3*cmath.exp(-1.2j),-30,60.37,75); run(1e-6*cmath.exp(2.9j),-80,60.37,95)
    if a=='4': run(complex(1e-10),-190,80.37,150); 
    if a=='5': run(complex(1e-15),-330,60.37,200); 
