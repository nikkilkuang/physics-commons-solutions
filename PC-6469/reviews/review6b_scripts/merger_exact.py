"""gap to the exact membrane curve at the same kappa (what the text describes): f-f_K(kappa)=C x^p, Se_K(kappa)-Se=2 pi C p x^(p-1); possible only for Omega2<=1 (for 1.1 and 1.15 no membrane exists at the kappa of the strings)"""
import sys; sys.path.insert(0,'reviews/review6b_scripts'); sys.argv=['x','scratch/review6/solution/data']; from merger_own import *
from scipy.optimize import least_squares,brentq
def at(k,o):
    g=np.linspace(.05,.9995,4000); v=np.array([mem(r,o,1)[0]-k if mem(r,o,1) else np.nan for r in g]); i=np.where(v[:-1]*v[1:]<0)[0]; r=brentq(lambda r:mem(r,o,1)[0]-k,g[i[0]],g[i[0]+1]); return mem(r,o,1)+(r,)
for o in (0.,.5,1.):
    res=[]
    for km in (4e-3,2e-3):
        k,S,f,fd,ke,Je=data(o,km); m_=k<(.95 if o==1 else 9); k,S,f=k[m_],S[m_],f[m_]; fK=np.array([at(x,o)[1] for x in k]); SK=np.array([at(x,o)[2] for x in k])
        for n in (5,7,9):
            for drop in (0,1,2):
                for p in (1.5,1.75,2.,None):
                    kk,g,h=k[drop:drop+n],(f-fK)[drop:drop+n],(SK-S)[drop:drop+n]
                    if len(kk)<n: continue
                    def fun(z):
                        P=p or z[2]; x=kk-z[0]
                        if (x<=0).any(): return np.full(2*n,10.)
                        C=np.exp(z[1]); return np.r_[(C*x**P-g)/f[drop:drop+n],(2*pi*C*P*x**(P-1)-h)/S[drop:drop+n]]
                    b=min((least_squares(fun,[kk[0]-d,-1.]+([] if p else [1.7]),bounds=([.05,-12]+([] if p else [1.15]),[kk[0]-1e-6,6]+([] if p else [2.5]))) for d in (.02,.06,.12)),key=lambda s:s.cost); q=at(b.x[0],o); res.append((b.x[0],2*q[-1]/(1+q[-1]**2),np.sqrt(2*b.cost/(2*n)),p or b.x[2],p is None))
    R=np.array(res); ok=R[:,2]<1e-2; F=ok&(R[:,4]==1); print('Omega2=%.1f: %d fits rms<1e-2: kappa* %.3f..%.3f ratio %.3f..%.3f median %.3f; free p: kappa* %.3f..%.3f ratio %.3f..%.3f p %.2f..%.2f rms %.0e..%.0e'%(o,ok.sum(),R[ok,0].min(),R[ok,0].max(),R[ok,1].min(),R[ok,1].max(),np.median(R[ok,1]),R[F,0].min(),R[F,0].max(),R[F,1].min(),R[F,1].max(),R[F,3].min(),R[F,3].max(),R[F,2].min(),R[F,2].max()))
import json
for t,o in (('LT125',1.25),('Z13',1.3),('Z15j',1.5)):
    L=sorted([r for r in map(json.loads,open(D+'/'+t+'.jsonl')) if abs(r['O2']-o)<1e-6],key=lambda r:r['kap'])[:8]; print(t,'direct ratio:',' '.join('%.4f:%.4f(k%.0e)'%(r['kap'],r['ratio'],r['kerr']) for r in L))
