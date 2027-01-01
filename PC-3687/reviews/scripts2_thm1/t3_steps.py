"""2.5: Step 1 (argument count for t in U_+), Step 2 (f_0 on (-1/2,0)), Step 3 (sign pattern, number of zeros in I_k),
   Step 4 (branch points, continuation of f_0 through the upper half disc, monodromy)."""
import numpy as np, cmath, math, random, time, sys
from mylib import *
t0=time.time()
setprec(160)
def nN(s,t):
    v=NI(acb(s),acb(t))
    if (complex(s)+complex(t)).real>2: v=v*norm_factor(s,t)
    return v
def Fv(s,t):
    s=acb(s);t=acb(t); return (s+acb(0.5))*(t+acb(0.5))+1+NB(s,t)/NA(s,t)
def newton(s,t,it=60,tol=1e-13):
    """zero of N_I(.,t) near s, derivative by complex difference (Arb precision is 160 bit)"""
    s=acb(s);t=acb(t);h=acb(2)**(-40)
    for _ in range(it):
        a=nN(s+h,t);b=nN(s-h,t);m=nN(s,t); d=(a-b)/(2*h); ds=m/d
        s=acb((s-ds).real.mid(),(s-ds).imag.mid())
        if float(abs(ds).mid())<tol: return complex(s),True
    return complex(s),False
# ---------- Step 1
random.seed(11)
def count_upper(t,R=None):
    """argument principle for F on the half disc |s|<R, Im s>0, F=N_I/N_A; adaptive steps so that |d arg|<0.6"""
    tau=t+0.5
    R=R or 12+3/abs(tau)+3/t.imag/abs(tau)
    R=min(R,400)
    def path(u):   # u in [0,2): [-R,R], then arc
        if u<=1: return complex(-R+2*R*u,0)
        return R*cmath.exp(1j*math.pi*(u-1))
    tot=0;u=0;f0=complex(Fv(path(0),t));du=1e-3;nev=1
    minre=1e9
    while u<2-1e-15:
        un=min(2,u+du); 
        if u<1<un: un=1
        f1=complex(Fv(path(un),t));nev+=1
        da=cmath.phase(f1/f0)
        if abs(da)>0.5 and du>1e-9: du/=2; continue
        tot+=da;u=un;f0=f1
        if u<=1 and abs(f1.imag)<0.05*abs(f1): minre=min(minre,f1.real)
        if abs(da)<0.2: du*=1.5
        du=min(du,0.02)
    return tot/(2*math.pi),nev,minre
bad=0;mn=1e9;N=0
while N<30:
    r=0.5*math.sqrt(random.random())*0.999; th=math.pi*random.uniform(0.02,0.98); t=complex(-0.5+r*math.cos(th),r*math.sin(th))
    if t.imag<0.02: continue
    c1,nev,m=count_upper(t); N+=1; mn=min(mn,m)
    if abs(c1-1)>1e-6: bad+=1; print("   count",t,c1)
print("Step 1: %d random t in U_+ (Im t>0.02): number of zeros of F in the half disc = 1 in all but %d cases; min Re F where |Im F|<0.05|F| on the real axis: %.3f"%(N,bad,mn))
print("time",time.time()-t0,flush=True)
# ---------- Step 2: f_0 on (-1/2,0)
def f0_real(tau):
    a=-1/tau-0.5-3; b=-1/tau-0.5   # F increasing; bracket
    f=lambda s: float(Fv(s,-0.5+tau).real.mid())
    a=-0.5-1/tau-3/tau*0.999 if tau<1 else a
    fa,fb=f(a),f(b); assert fa<0<fb,(tau,a,b,fa,fb)
    for _ in range(80):
        m=0.5*(a+b)
        if f(m)<0: a=m
        else: b=m
    return 0.5*(a+b)
print("Step 2: tau, f_0, tau*f_0, bound -1/2-1/tau")
for tau in (0.4,0.2,0.1,0.05,0.02,0.01,0.001):
    z=f0_real(tau); print("   %.3f  %.10f  %.6f  %.6f"%(tau,z,z*tau,-0.5-1/tau))
# ---------- Step 3
def sigma(k,t):
    f=lambda s: float((NA(s,t)*norm_factor(s,t)).real.mid()); a,b=k-t-0.125,k-t+0.125
    fa,fb=f(a),f(b); assert fa*fb<0,(k,t)
    for _ in range(60):
        m=0.5*(a+b);fm=f(m)
        if fa*fm<=0:b=m
        else:a=m;fa=fm
    return 0.5*(a+b)
def zeros_in(k,t,n=400):
    a,b=sigma(k,t),sigma(k+1,t); d=b-a
    # geometric refinement towards the ends
    x=np.concatenate([a+d*2.0**(-np.arange(45,2,-0.5)),np.linspace(a+0.19*d,b-0.19*d,n),b-d*2.0**(-np.arange(2.5,45,0.5))])
    v=[float(Fv(s,t).real.mid()) for s in x]
    return [0.5*(x[i]+x[i+1]) for i in range(len(x)-1) if v[i]*v[i+1]<0],v[0],v[-1]
def that(k):
    # 1+(S+1/2) tau - 1/S = 0, S=k+1-tau, tau in (-2/k,0)
    g=lambda x: 1+(k+1.5-x)*x-1/(k+1-x)
    a,b=-2.0/k,0.0
    assert g(a)<0<g(b)
    for _ in range(80):
        m=0.5*(a+b)
        if g(m)<0:a=m
        else:b=m
    return 0.5*(a+b)
print("Step 3: k, hat tau, F(S-1/4), F(S+1/4), -+1/(4S), zeros in I_k at hat t_k, at -1/2, at -1/2-0.3*|hat tau|")
for k in (3,4,5,6,7,8,10,12,16,24):
    ta=that(k);S=k+1-ta;th=-0.5+ta
    zz,l,r=zeros_in(k,th); z1,l1,r1=zeros_in(k,-0.5)
    print("   k=%2d  hat tau=%.6f  F-=%.5f F+=%.5f 1/(4S)=%.5f   #=%d (ends %.1e %.1e)   #(-1/2)=%d"%(k,ta,float(Fv(S-0.25,th).real.mid()),float(Fv(S+0.25,th).real.mid()),1/(4*S),len(zz),l,r,len(z1)))
print("time",time.time()-t0,flush=True)
