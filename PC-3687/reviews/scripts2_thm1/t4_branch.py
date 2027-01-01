"""2.5 Step 4: solve N_I = d_s N_I = 0 for real (s*,t*) by my own Newton, order q (second derivative), and continue f_0
   from the real interval (-1/2,0) (start on the right of 1/2, inside D_I) through U_+ to t*+i eta; monodromy around t*."""
import numpy as np, cmath, math, time, sys
from mylib import *
t0=time.time()
setprec(110)
NI=NI_lib   # Arb's compiled 2F1; agrees with my series to 1e-54 (t1_formulas.py)
H=acb(2)**(-30)
def nN(s,t):
    v=NI(s,t)
    if (complex(s)+complex(t)).real>2: v=v*norm_factor(s,t)
    return v
def mid(z): return acb(z.real.mid(),z.imag.mid())
def newton(s,t,it=80,tol=1e-14,maxstep=0.2):
    s=acb(s);t=acb(t)
    for _ in range(it):
        a=nN(s+H,t);b=nN(s-H,t);m=nN(s,t);d=(a-b)/(2*H);ds=mid(m/d); x=float(abs(ds).mid())
        if x>maxstep: ds=ds*(maxstep/x)
        s=mid(s-ds)
        if x<tol: return s
    raise RuntimeError("newton")
def Ns(s,t):   # value and derivatives of N_I (unnormalised), central differences with 200 bit
    h=acb(2)**(-25)
    f=NI(s,t);sp=NI(s+h,t);sm=NI(s-h,t);tp=NI(s,t+h);tm=NI(s,t-h)
    pp=NI(s+h,t+h);pm=NI(s+h,t-h);mp=NI(s-h,t+h);mm=NI(s-h,t-h)
    return f,(sp-sm)/(2*h),(tp-tm)/(2*h),(sp-2*f+sm)/(h*h),(pp-pm-mp+mm)/(4*h*h)
def branch(s,t):
    s=acb(s);t=acb(t)
    for _ in range(60):
        f,fs,ft,fss,fst=Ns(s,t)
        det=fs*fst-ft*fss
        ds=(f*fst-ft*fs)/det; dt=(fs*fs-f*fss)/det
        s=mid(s-ds);t=mid(t-dt)
        if float(abs(ds).mid())+float(abs(dt).mid())<1e-16: break
    f,fs,ft,fss,fst=Ns(s,t)
    return s,t,complex(ft/fss),complex(fss/ft)
guess=[(6.929868,-0.6032033730),(7.435,-0.6017),(7.755345,-0.5973723),(8.51,-0.5934),(8.67,-0.5911),(9.55,-0.586),(9.62791,-0.5849267),(10.5567,-0.57963),(10.602,-0.579106),(12.5626,-0.569177),(12.5756,-0.569059)]
BP=[]
print("branch points (own Newton):   s*   t*   t''(s*)=-N_ss/N_t (nonzero => q=2)")
for g in guess:
    try:
        s,t,_,r=branch(*g); s_,t_=complex(s),complex(t)
        print("   %.10f  %.12f   %.5f  (imag parts %.1e %.1e)"%(s_.real,t_.real,-r.real,s_.imag,t_.imag)); BP.append((s_.real,t_.real,r.real))
    except Exception as e: print("   fail",g,e)
def cont(path,s):
    """continue the zero along the list of points (adaptive bisection), check no jump by halving steps"""
    t=path[0]; s=newton(s,t)
    for tn in path[1:]:
        stack=[tn]
        while stack:
            tt=stack[-1]
            try:
                sm=newton(s,(acb(t)+acb(tt))/2,it=12); s2=newton(sm,tt,it=12); s1=newton(s,tt,it=12)
                ok=float(abs(s2-s1).mid())<1e-10 and float(abs(s1-s).mid())<0.15*(1+0.02*float(abs(s).mid()))
            except RuntimeError: ok=False
            if ok: s=s1;t=tt;stack.pop()
            else:
                m=(complex(t)+complex(tt))/2
                if abs(complex(tt)-complex(t))<1e-13: raise RuntimeError("step")
                stack.append(m)
    return s
# start: the smallest zero at t=0.6 in D_I: scan from the left with sign changes
def smallest_zero(t):
    xs=np.arange(-3,1,0.02); v=[float(nN(acb(x),acb(t)).real.mid()) for x in xs]
    i=[i for i in range(len(xs)-1) if v[i]*v[i+1]<0][0]; return 0.5*(xs[i]+xs[i+1])
s=newton(smallest_zero(0.6),0.6); print("f_0(0.6)=",complex(s))
s=cont([0.6,0.4,0.2,0.0,-0.1,-0.2,-0.3,-0.35],s); print("f_0(-0.35)=",complex(s)," time",time.time()-t0)
s_start=s
for (ss,ts,rr) in BP:
    if ts>-0.5: continue
    r=-0.5-ts
    s0=cont([-0.35,-0.5+max(r,0.02)],s_start) if r<0.15 else s_start
    path=[-0.5+r*cmath.exp(1j*th) for th in np.linspace(0,math.pi*0.97,30)]
    s1=cont(path,s0)
    end=[]
    eta=abs(path[-1]-ts)
    p2=[path[-1]]+[ts+1j*e for e in np.geomspace(eta,1e-8,14)]
    s2=cont(p2,s1)
    print("   k~%.2f t*=%.9f: f_0 on the arc of radius %.4f ends at s=%s, at t*+1e-8 i: %s ; |s-s*|=%.3e (sqrt law sqrt(2 eta/|t''|) = %.3e)"%(ss,ts,r,np.round(complex(s1),4),np.round(complex(s2),6),abs(complex(s2)-ss),math.sqrt(2e-8/abs(rr))),flush=True)
# monodromy around t* starting from f_+ : one turn -> other zero, two turns -> same
for (ss,ts,rr) in BP:
    if not (7.6<ss<7.8 or 9.6<ss<9.7): continue
    rad=1e-4; a=cmath.sqrt(2*(1j*rad)/rr); a=a if a.imag>0 else -a
    s=newton(ss+a,ts+1j*rad); one=cont([ts+1j*rad*cmath.exp(1j*x) for x in np.linspace(0,2*math.pi,25)],s)
    two=cont([ts+1j*rad*cmath.exp(1j*x) for x in np.linspace(0,2*math.pi,25)],one)
    print("   monodromy at t*=%.7f: start %s, one turn %s, two turns %s"%(ts,np.round(complex(s),6),np.round(complex(one),6),np.round(complex(two),6)))
print("time",time.time()-t0)
