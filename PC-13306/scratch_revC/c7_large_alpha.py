# (3.13b,c) for alpha >= 1/4 on the rough graphs of c3 (supports the optional remark that Section 3 needs only alpha < 1/2).
# First version reused the mesh of c3 (first panel [0,1e-6]); for |X|^{-0.8} that panel carries (1e-6)^0.2/0.2=0.32 and is badly integrated, which gave a
# spurious error 0.4 in Lambda_2. Here: panels graded down to 1e-60 (|X|^{-2al} integrable singularity resolved), and for i=k, |X-X'|<1e-3 the difference
# F_i(X)-F_i(X') is replaced by F_i'(X)(X-X') (relative error delta^{1/2}|X-X'|^{1/2}; avoids cancellation in double precision).
import numpy as np
src=open('scratch_revC/c3_limits.py').read().split("for al in (0.05,0.1,1/6):")[0]
exec(src)
def offs(L):
    ed=[0.0];h=1e-60
    while h<L: ed.append(h); h*=(4.0 if h<1e-8 else 1.8)
    ed.append(L); ed=np.array(ed); a,b=ed[:-1,None],ed[1:,None]
    return (.5*(b-a)*gx+.5*(a+b)).ravel(),(.5*(b-a)*gw+0*a).ravel()
def run2(al,th,delta,rel):
    g=G(delta,rel); L=r/delta; dp=dpsi(Xg); Q=np.zeros((2,2)); Lam=np.zeros((2,len(Xg)))
    def parts(X):
        s=[];
        for sg,Lx in ((1,L-X),(-1,L+X)):
            o,w=offs(Lx); s.append((sg*o,w))
        return np.concatenate([q[0] for q in s]),np.concatenate([q[1] for q in s])
    o0,w0=parts(0.0)
    def Dd(i,k,X,o):      # F_i(X)-F_k(X+o)
        Fi=g.F(i,np.array([X]))[0]; d=Fi-g.F(k,X+o)
        if i==k: m=np.abs(o)<1e-3; d[m]=-g.Fp(i,np.array([X]))[0]*o[m]
        return d
    base=[(o0*o0+Dd(0,k,0.0,o0)**2)**(-al) for k in (0,1)]
    for j,X in enumerate(Xg):
        o,w=parts(X)
        for i in (0,1):
            for k in (0,1):
                D=Dd(i,k,X,o); r2=o*o+D*D
                dpk=g.Fp(k,X+o)-g.Fp(i,np.array([X]))[0]
                q=-2*al*D*r2**(-al-1)*dpk**2; q[~np.isfinite(q)]=0.0
                Q[i,k]+=Wg[j]*dp[j]*delta**-0.5*np.sum(w*q)
                Lam[i,j]+=sig[k]*th[k]*(np.sum(w*r2**(-al))-np.sum(w0*base[k]))
    return Q,Lam
import mpmath as mp
for al in (1/6,0.25,0.4,0.45):
    a=float(-mp.sqrt(mp.pi)*mp.gamma(al-0.5)/mp.gamma(al)); th=(1.3,0.7)
    print(f"alpha {al:.4f}: target lambda1=0, lambda2={(th[0]+th[1])*a:.6f}")
    for delta in (1e-2,1e-4,1e-6,1e-8,1e-10):
        Q,Lam=run2(al,th,delta,1.0)
        print(f"  delta={delta:.0e} max|int psi' Q_ik|={np.abs(Q).max():.2e} sup|Lam1|={np.abs(Lam[0]).max():.2e} sup|Lam2-l2|={np.abs(Lam[1]-(th[0]+th[1])*a).max():.2e}",flush=True)
