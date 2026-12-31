# uniqueness of the zero of Delta for |e|<=1 (smooth family, d=0.02 and 0.05), and nondegeneracy of Lemma 5 uniformly in |e|<=1 (and far beyond)
import sys; sys.argv=['x']
exec(open('reviews/scratch_A/s8_smooth.py').read().split("if __name__=='__main__':")[0])
from multiprocessing import Pool
from scipy.special import beta as Beta
z00=np.array([-0.064453125,0,0.515625,0,-0.05419921875,0,0.21875,0,0,-3.4375,0,0,-0.5,-0.015625,0])
k_th=np.array([-1/np.polyval(Gp0,c0[i])*4**(Lt/l0[i])*Beta(Lt/l0[i],Lt/l0[i]) for i in range(3)])
def cont(dv,e):
    z=z00
    for s in np.linspace(0,1,int(4+4*np.linalg.norm(e)))[1:]: z,res=solve15(dv,s*e,z)
    return z,res
def job(a):
    seed,dv=a; rng=np.random.default_rng(seed); e=rng.uniform(-1,1,3); e0=e.copy()
    z,res=cont(dv,e); ok=True
    for it in range(60):
        D=Delta((dv,z[:12],*z[12:]))
        if not np.all(np.isfinite(D)): return (dv,e0,None,None)
        if np.max(np.abs(D))<1e-9: break
        st=D/k_th; n=np.max(np.abs(st)); 
        if n>0.3: st*=0.3/n
        e=e-st; z,res=solve15(dv,e,z)
    return (dv,e0,e,np.max(np.abs(D)))
def sv(seed):
    rng=np.random.default_rng(seed); m=[]
    for R in (1.0,10.0):
        e=rng.normal(size=3); e*=R*rng.uniform()/np.linalg.norm(e); z,res=cont(0.0,e)
        J=np.array([(eqs(z+1e-6*v,0.0,e)-eqs(z-1e-6*v,0.0,e))/2e-6 for v in np.eye(15)]).T
        m.append((np.linalg.det(J),res))
    return m
if __name__=='__main__':
    with Pool(60) as p:
        R=p.map(job,[(s,dv) for dv in (0.02,0.05) for s in range(30)],chunksize=1)
        S=p.map(sv,range(60),chunksize=1)
    for dv in (0.02,0.05):
        E=np.array([r[2] for r in R if r[0]==dv and r[2] is not None and r[3]<1e-8]); 
        print('d=%.2f: %d of 30 random starts |e|_inf<=1 converged; limits spread %.1e; e_T='%(dv,len(E),np.max(np.abs(E-E[0]))),E[0])
    S=np.array(S); print('det of the 15x15 matrix at d=0 for |e|<=1: min %.6g max %.6g ; for |e|<=10: min %.6g max %.6g ; residuals %.0e'%(S[:,0,0].min(),S[:,0,0].max(),S[:,1,0].min(),S[:,1,0].max(),S[:,:,1].max()))
