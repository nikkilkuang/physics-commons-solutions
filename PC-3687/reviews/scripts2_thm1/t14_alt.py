"""Independent route to (c): f_+(hat t_k) is the REAL middle zero in I_k (d_sF<0 there), so f_+ sits in I_k at hat t_k and in I_{k+1} at hat t_{k+1};
   it cannot cross sigma_{k+1} (N_A=N_I=0 => N_B=0), so f_+ has singular points in (hat t_k, hat t_{k+1}).
   Test: continue f_0 from -1/2+r over the upper half circle to -1/2-r, r=|hat tau_k|, strict step control."""
import numpy as np, cmath, math, time, sys
src=open('t7_sheets.py').read().split("import sys\nfor r in")[0]; exec(src)
def that(k):
    g=lambda x: 1+(k+1.5-x)*x-1/(k+1-x); a,b=-2.0/k,0.0
    for _ in range(100):
        m=0.5*(a+b)
        if g(m)<0:a=m
        else:b=m
    return 0.5*(a+b)
def halfturn(s,r,eps):
    """as turn(), but from angle 0 to pi-eps"""
    th=0.0; end=math.pi-eps; dth=2*math.pi/48; z=s; vel=None
    while th<end-1e-15:
        h=min(dth,end-th)
        while True:
            t1=-0.5+r*cmath.exp(1j*(th+h)); th2=-0.5+r*cmath.exp(1j*(th+h/2))
            pred=z if vel is None else z+vel*h; predh=z if vel is None else z+vel*h/2
            a=newton(predh,th2); b=newton(2*a[0]-z,t1) if a else None; c=newton(pred,t1)
            if b and c and abs(b[0]-c[0])<1e-9 and abs(c[0]-pred)<0.004 and abs(a[0]-predh)<0.004: break
            h/=2
            if h<1e-10: raise RuntimeError("step at %g"%th)
        vel=(b[0]-a[0])/(h/2); z=b[0]; th+=h; dth=min(2*math.pi/48,h*1.5)
    return z
for k in [int(x) for x in sys.argv[1:]]:
    r=-that(k); S=k+1+r; z=halfturn(f0(r),r,1e-9)
    t=-0.5-r
    zz=newton(z.real,t); s=zz[0]
    na=lambda x: (Q.hypgeom_2f1(-acb(x),-acb(t),1-acb(x)-acb(t),regularized=True)*norm_factor(x,t)).real
    h=1e-6
    F=lambda x: complex(NI_lib(x,t)/Q.hypgeom_2f1(-acb(x),-acb(t),1-acb(x)-acb(t),regularized=True)).real
    print("k=%2d hat t=%.6f: f_+ -> %.8f %+.1ei ; w=s+t=%.4f in (k+1/4,k+3/4)=%s ; d_sF=%.4f<0   [%.0fs]"%(k,t,z.real,z.imag,s.real+t,k+0.25<s.real+t<k+0.75,(F(s.real+h)-F(s.real-h))/(2*h),time.time()-t0),flush=True)
