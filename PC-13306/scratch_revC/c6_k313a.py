# (3.13a): k_ik^j -> k_ik in L^2(R), on the rough graphs of c3 (slopes 1/2-Hoelder on all scales), full line (tails included).
import numpy as np
from numpy.polynomial.legendre import leggauss
src=open('scratch_revC/c3_limits.py').read().split("from scipy.integrate import quad")[0]
exec(src)
psi_p=dpsi
def k_vals(al,Xp,g,i,k):
    # int psi'(X) K(X-X',F_i(X)-F_k(X')) dX, graded in X towards X'
    n=[];w=[]
    if abs(Xp)<R0+1e-9:
        for sg,L in ((1,R0-Xp),(-1,R0+Xp)):
            if L<=0: continue
            ed=[0.0];hh=1e-6
            while hh<L: ed.append(hh);hh*=2.0
            ed.append(L)
            for a,b in zip(ed[:-1],ed[1:]): n.append(Xp+sg*(.5*(b-a)*gx+.5*(a+b)));w.append(.5*(b-a)*gw)
        n=np.concatenate(n);w=np.concatenate(w)
    else: n,w=Xg,Wg
    if g is None: D=1.0*(i!=k)
    else: D=g.F(i,n)-g.F(k,np.array([Xp]))[0]
    v=((n-Xp)**2+D**2)**(-al)
    if abs(Xp)>=R0+1e-9:      # use int psi' = 0 exactly: subtract the value at X=0
        D0=1.0*(i!=k) if g is None else g.F(i,np.array([0.0]))[0]-g.F(k,np.array([Xp]))[0]
        r0=Xp**2+D0**2; r1=(n-Xp)**2+D**2
        v=r0**(-al)*np.expm1(-al*np.log1p((n*(n-2*Xp)+(D-D0)*(D+D0))/r0))
    return np.sum(w*psi_p(n)*v)
for al in (0.05,1/6):
    for delta in (1e-2,1e-4,1e-6,1e-8):
        g=G(delta,1.0); L=r/delta
        ed=np.concatenate([np.linspace(-6,6,25),6*1.8**np.arange(1,60)]); ed=np.concatenate([-ed[ed>6][::-1],ed]); ed=ed[np.abs(ed)<1e14]
        out=[]
        for (i,k) in ((0,0),(0,1),(1,0),(1,1)):
            s=0;t=0
            for a,b in zip(ed[:-1],ed[1:]):
                X=.5*(b-a)*gx+.5*(a+b);W=.5*(b-a)*gw
                lim=np.array([k_vals(al,x,None,i,k) for x in X]); kj=np.array([k_vals(al,x,g,i,k) if abs(x)<L else 0.0 for x in X])
                s+=np.sum(W*(kj-lim)**2);t+=np.sum(W*lim**2)
            out.append(np.sqrt(s/t))
        print(f"al={al:.3f} delta={delta:.0e}  ||k^j-k||/||k|| in L2(R) for (1,1),(1,2),(2,1),(2,2): "+" ".join(f"{o:.2e}" for o in out),flush=True)
