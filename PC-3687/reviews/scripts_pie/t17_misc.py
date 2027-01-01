import sys; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
import numpy as np, math
import lib_as as A
from multiprocessing import Pool
A.c1=2.1667j
# (1) strict reading: a real branch point on a real pole segment, certified by sign patterns with balls
ctx.prec=300
def signs(N,t,grid):
    out=[]
    for x in grid:
        v=N(acb(arb(x)),acb(arb(t))).real; out.append('+' if bool(v>0) else '-' if bool(v<0) else '?')
    return ''.join(out)
g=[-1.5+0.1*i for i in range(0,14)]
print("(1) certified signs of N_I(s,t), s=-1.5,-1.4,...,-0.2:  t=3.30:",signs(NI,3.30,g),"  t=3.45:",signs(NI,3.45,g))
def certified_no_zero(N,t,a,b,m):   # interval evaluation on small subintervals
    pos=True
    for i in range(m):
        lo=a+(b-a)*i/m; hi=a+(b-a)*(i+1)/m; x=arb((lo+hi)/2,(hi-lo)/2+1e-15)
        v=N(acb(x),acb(arb(t))).real
        if not (bool(v>0) or bool(v<0)): return False
    return True
print("    N_I(.,3.45) certified zero-free on [-1.5,-0.2] by interval arithmetic:",certified_no_zero(NI,3.45,-1.5,-0.2,4000))
# (2) Rouche condition of Step 4b on |s+1/2|=3/8, |Im t|<=1/2
print("(2) sup over |s+1/2|=3/8, |Im t|<=1/2, Re t in one period of  |(s+1/2)(3/eps)G(1+eps rho)| + |(s+1/2)p|   (must be < 3/8)")
th=np.linspace(0,2*np.pi,181); s=-0.5+0.375*np.exp(1j*th)
for k0 in (200,10**3,10**4,10**5,10**6,10**8,10**10,10**12,10**14,10**16):
    best=0
    for y in (0,0.25,0.5):
        for xr in np.linspace(0,2,41):
            x=np.full(s.shape,xr+1j*y); t=k0+x
            g1=np.abs((s+0.5)*(3/A.eps)*A.Gfac(s,k0,x)); 
            p=3*A.dl/(np.pi*A.eps)*np.exp(s*np.log(2))*(A.sinft(k0,x)+np.sin(np.pi*x)*(A.f_small(s)-A.fmh))/(t+0.5)
            best=max(best,(g1+np.abs(p)).max())
    print(f"     T={k0:.0e}: {best:.3f}")
