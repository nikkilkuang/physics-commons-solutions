"""5.1 'Local maxima': the neutral thickness r0* evaluated CONSISTENTLY within the leading-order formulas, i.e. including the response of M_r,J_r,S_r to the change of the hole, which enters dS/de at the
same order r0^2 as the kept term 2 S_r.  E=E_c+M_r, J1=J_c+J_r, J2=J2_c, S=S_c+S_r; M_r=r0 M1(x;r+,a,b), J_r=r0 J1, S_r=r0^2 S1 (chi=0).
At a fold of the fixed-hole family, (x,r0) give one direction only (that of r0), so the first-order change of S at fixed (E,J1,J2) vanishes iff D(r0)=det d(E,J1,J2,S)/d(r+,a,b,r0)=0
(b row/J2 column dropped for b=0).  D/D(small r0) -> 1 for r0 -> 0; the smallest root is eps*.  (A first version of this script bracketed a pole of dS/de instead of the zero; corrected, see r3_19 for 40 digits.)"""
import numpy as np, sys, time
from scipy.optimize import brentq
from r3_09_folds import fam
from r3_02_sstar import kerr
np.seterr(all='ignore'); pi=np.pi
def ring(r,a,b,x,root): O,M,J,S,T,lim=[v[0] for v in fam(r,a,b,1-abs(a),np.array([x]))[root]]; return O,M,J,S,lim
def tot(p,root):
    r,a,b,x,r0=p; E,Jc,J2,Sc,*_=kerr(r,a,b); O,M,J,S,lim=ring(r,a,b,x,root); return np.array([E+r0*M,Jc+r0*J,J2,Sc+r0*r0*S])
def parts(r,a,b,x,root):
    """d(E_c,Jc,J2,Sc)/d(r,a,b) and d(M1,J1,0,S1)/d(r,a,b)"""
    p=np.array([r,a,b]); H=[];G=[]
    for i,h in enumerate((1e-5*r,1e-5*max(r*r,abs(a)),1e-5*max(r*r,abs(b)))):
        d=np.zeros(3); d[i]=h; u,v=p+d,p-d; H.append((np.array(kerr(*u)[:4])-np.array(kerr(*v)[:4]))/(2*h)); a1,a2=ring(*u,x,root),ring(*v,x,root); G.append((np.array([a1[1],a1[2],0,a1[3]])-np.array([a2[1],a2[2],0,a2[3]]))/(2*h))
    return np.array(H),np.array(G)
def D(r0,H,G,R,useb):
    M=H+r0*G; M[:,3]=H[:,3]+r0*r0*G[:,3]; M=np.vstack([M,[R[1],R[2],0,2*r0*R[3]]]); 
    if not useb: M=M[[0,1,3]][:,[0,1,3]]
    s=np.abs(np.vstack([H,[R[1],R[2],0,1]])).max(1); s=s if useb else s[[0,1,3]]; return np.linalg.det(M/s[:,None])
def folds(r,a,b,n=4001):
    y0=r*r; x=y0*(1+np.logspace(-2,7,n)); out=[]
    for root in (0,1):
        f=fam(r,a,b,1-abs(a),x)[root]; q=f[1]/abs(f[2]); d=np.diff(q); i=np.where((d[1:]*d[:-1]<0)&(abs(d[1:])>1e-13*abs(q[1:-1])))[0]+1; out+= [(x[j],root) for j in i]
    return out
def neutral(r,a,b,x,root,emax=1.):
    R=ring(r,a,b,x,root); H,G=parts(r,a,b,x,root); u=b!=0; f=lambda e:D(e*R[4],H,G,R,u); g=np.concatenate([[1e-7],np.linspace(1e-3,emax,1000)]); v=np.array([f(z) for z in g]); k=np.where(v[1:]*v[:-1]<0)[0]; T=kerr(r,a,b); e0=(R[1]-T[5]*R[2])/(2*R[3]*T[4])/R[4]
    e=brentq(f,g[k[0]],g[k[0]+1]) if len(k) else np.nan; return e0,e,e*R[4]*R[1]/T[0],R[0],T[5],T[6]
if __name__=='__main__':
    for r,a,b in ((.01,0,0),(.03,0,0),(.1,0,0),(.2,0,0),(.3,0,0),(.5,0,0),(1,0,0),(2,0,0),(.2,.02,0),(.2,-.02,0),(.5,.2,.1)):
        for x,root in folds(r,a,b):
            if a==0 and root==0: continue
            z=neutral(r,a,b,x,root); print('r+=%.2f a=%+.3f b=%.2f x/r+^2=%.3f Omega_r=%+.3f: first-order formula %.3f | consistent eps*=%.4f with M_r/E_c=%.2f'%(r,a,b,x/r/r,z[3],z[0],z[1],z[2]))
    rng=np.random.default_rng(4); L=[]; nh=0       # fixed sample size (the first version stopped after 60 s: 753 or 861 holes, depending on machine load)
    while nh<800:
        r=10**rng.uniform(-2.5,1); cap=min(r*r,1)*.999; a=cap*rng.uniform()*rng.choice([-1,1]); b=cap*rng.uniform()*rng.choice([0,1]); nh+=1
        for x,root in folds(r,a,b,1501): L.append((r,a,b,x/r/r)+neutral(r,a,b,x,root))
    L=np.array(L); e=L[:,5]; ok=np.isfinite(e); w=L[:,6]
    print('%d random holes with |Omega_c|<=1, %d folds; root eps*<1 at %d of them, none below 1 at %d'%(nh,len(L),ok.sum(),(~ok).sum()))
    print('  quantiles of eps* (0,5,50,95,100%) where found:',np.round(np.quantile(e[ok],[0,.05,.5,.95,1]),4),' share of ALL folds with eps*<0.1: %.3f, with eps*<0.3: %.3f'%((e<.1).mean(),(e<.3).mean()))
    print('  M_r/E_c at eps*: quantiles (0,5,50%):',np.round(np.quantile(w[ok],[0,.05,.5]),3),' share <1: %.3f;  among eps*<0.1: min %.3f, share <1: %.3f'%((w[ok]<1).mean(),w[e<.1].min(),(w[e<.1]<1).mean()))
