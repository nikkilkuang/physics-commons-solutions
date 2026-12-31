"""Lower edge xi_lo of the unstable band (s^2=0) by root finding in multiprecision, n0 = 3/xi_lo (mean gap 3/n^2, k=n);
and uniform bound of the flow for th1*th2<0 over all xi (conserved form |th1||W1|^2+|th2||W2|^2)."""
import mpmath as mp, numpy as np
from sec5_equal_fun import sym
mp.mp.dps=40
for al in (mp.mpf(1)/20,mp.mpf(1)/10,mp.mpf(1)/6):
    for r in (2,3,mp.mpf('1.1'),mp.mpf('1.01'),mp.mpf('1.001')):
        F=lambda k:(lambda a,p,q: r*q*q-(1+r)**2*(p-a)**2/4)(*sym(k,al))
        ks=[mp.mpf(10)**(-6+mp.mpf(i)/50) for i in range(301)]; lo=None
        for u,v in zip(ks,ks[1:]):
            if F(u)<0<F(v): lo=mp.findroot(F,(u,v),solver='anderson'); break
        print(f"al={float(al):.3f} th=(1,{mp.nstr(r,5)}): xi_lo={mp.nstr(lo,6)}  stable in the authors' regime iff n > {mp.nstr(3/lo,5)}")
from sec5_linear_fun import Amat
for al in (0.05,0.1,1/6):
    for t1,t2 in ((1,-1),(1,-2),(3,-1)):
        m=0
        for k in np.geomspace(1e-4,30,300):
            w,V=np.linalg.eig(Amat(k,al,t1,t2)); assert abs(w.imag).max()<1e-9; Vi=np.linalg.inv(V)
            for t in np.linspace(0,2*np.pi/abs(w[0]-w[1]),200): m=max(m,np.linalg.norm((V*np.exp(-1j*w*t))@Vi,2))
        print(f"al={al:.3f} th=({t1},{t2}): sup over xi,t of flow norm {m:.4f}; bound sqrt(max|th|/min|th|)={np.sqrt(max(abs(t1),abs(t2))/min(abs(t1),abs(t2))):.4f}")
