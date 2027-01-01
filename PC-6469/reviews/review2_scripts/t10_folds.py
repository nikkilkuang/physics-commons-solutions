"""T10: (a) exchange argument at the folds of the thin Saturn family (sign-free version);  (b) extremal holes: E(S0,J-eps e1) < E0-eps without heat capacity; min C_J;  (c) rank/regularity of charge maps"""
import numpy as np
from sat import *; np.seterr(all='ignore'); rng=np.random.default_rng(10)
def fam(rp,a,b,x,r0):
    g,d,w1,w2=omegas(rp,a,b,x); q=x+1+a*a+rp*rp-b*b*(rp*rp+a*a)*(1+rp*rp)/(rp*rp*(x+b*b)); d=(x-rp*rp)*q/g['X']**2; best=None
    for w in (w1,w2):
        r=ringq(g,d,a,w,r0); ok=(r['k2']>0)&(w>-1); r={k:np.where(ok,v,np.nan) for k,v in r.items()}; best=r if best is None else {k:np.where(np.isfinite(best[k]),best[k],r[k]) for k in r}
    return best
n=0; res=[]; nf=0
for t in range(1500):
    rp=10**rng.uniform(-2.5,1.7); a=rng.choice([-1,1])*(1-10**rng.uniform(-3,0))*rng.choice([1,.2]); b=(1-10**rng.uniform(-3,0))*rng.choice([0,1]); h=hole(rp,abs(a),b)
    if h['T']<=0 or h['O1']>1 or h['O2']>1: continue
    n+=1; x=rp*rp*(1+np.logspace(-2,7,4001)); r=fam(rp,a,b,x,1e-6*np.ones_like(x)); q=r['M']/r['J']; dq=np.diff(q); i=np.where(dq[1:]*dq[:-1]<0)[0]+1
    for j in i:
        nf+=1; Oc=np.sign(a)*h['O1']; dist=(np.sqrt(x[j])-rp)/np.sqrt(1+x[j]); R=np.sqrt(x[j])
        # per unit r0: M=M1 r0, S=S1 r0^2, T=T1/r0
        M1,J1,S1,T1=r['M'][j]/1e-6,r['J'][j]/1e-6,r['S'][j]/1e-12,r['T'][j]*1e-6
        r0c=T1/h['T']                              # ring as cold as the hole
        r0s=(M1-Oc*J1)/(2*S1*h['T'])               # ring for which the exchange is neutral at first order
        res.append((rp,a,b,x[j]/rp**2,r0c/min(dist,1),r0s/min(dist,1),r0s/r0c))
res=np.array(res); print('(a) holes with |Omega_c|<=1: %d, folds found: %d'%(n,nf)); k=res[:,4]<.3
print('    folds with T_r<T_c possible inside eps<0.3: %d ; neutral point r0*/r0(T_r=T_c): min %.3f max %.3g ; folds whose neutral point lies at eps<0.1 / <0.3: %d / %d of %d'%(k.sum(),res[:,6].min(),res[:,6].max(),(res[:,5]<.1).sum(),(res[:,5]<.3).sum(),nf))
print('    examples with the smallest neutral eps:'); 
for z in res[np.argsort(res[:,5])[:4]]: print('     r+=%.3g a=%.3f b=%.3f x/x+=%.3f eps(T_r=T_c)=%.3g eps(neutral)=%.3g'%tuple(z[:6]))
# (b)
m=20000; a=1-10**rng.uniform(-4,0,m); b=1-10**rng.uniform(-4,0,m); lo=np.full(m,-40.); hi=np.full(m,0.)
for _ in range(80): mid=.5*(lo+hi); T=hole(np.exp(mid),a,b)['T']; hi=np.where(T>0,mid,hi); lo=np.where(T>0,lo,mid)
h=hole(np.exp(hi),a,b); S0=h['S']; print('(b) extremal holes: min(|Omega_1|,|Omega_2|)-1 = %.2e'%(np.minimum(h['O1'],h['O2']).min()-1))
eps=1e-5*h['J1']; h2=hole(*hole_SJ(S0,h['J1']-eps,h['J2'])); dE=(h2['d']+h2['J1']+h2['J2'])-(h['d']+h['J1']+h['J2']); print('    [E(S0,J1-eps,J2)-(E0-eps)]/eps: max = %.3e, equals -(Omega_1-1): max dev %.1e'%((dE/eps+1).max(),np.abs((dE/eps+h['O1'])/h['O1']).max()))
e=1e-4; p=hole(*hole_SJ(S0*(1+e),h['J1'],h['J2'])); q=hole(*hole_SJ(S0*(1-e),h['J1'],h['J2'])); print('    min r+ dT/dlnS|_J at T=0 = %.3e'%((np.exp(hi)*(p['T']-q['T'])/(2*e)).min()))
