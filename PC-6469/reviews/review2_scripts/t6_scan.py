"""T6: own scan of thin Saturns; min gain at fixed eps by random search + local refinement; corner limit 3/(8 r0)-1; folds; local-maxima exchange"""
import numpy as np, sys, time
from sat import *; from vecstar import vstar; np.seterr(all='ignore')
def gain(rp,sa,la,sb,lb,ly,eps,chi=0.):
    ea=np.exp(la); a=sa*(-np.expm1(la)); eb=np.exp(lb); b=-np.expm1(lb); y0=rp*rp; x=y0*(1+np.exp(ly)); h=hole(rp,np.abs(a),b,ea,eb); g,d,w1,w2=omegas(rp,a,b,x,ea); best=np.full(rp.shape,np.inf); info=[None,None]
    d=(x-y0)*(x+1+a*a+y0-b*b*(y0+a*a)*(1+y0)/(y0*(x+b*b)))/g['X']**2
    R=np.sqrt(g['Y']+g['lam']*a*a); dist=(np.sqrt(x)-rp)/np.sqrt(1+x); r0=eps*np.minimum(np.minimum(R/np.sqrt(1+R*R),1),dist)
    J1c=sa*h['J1']
    for n,w in enumerate((w1,w2)):
        r=ringq(g,d,a,w,r0,chi); ok=(h['T']>0)&(r['k2']>0)&(w>-1); J=r['J']; MmJ=np.where(J>0,r['MmJ'],r['M']+J)         # M-|J|
        t=J1c+J; dt=h['d']+MmJ-np.abs(r['J2'])*0+np.where(J1c*J<0,2*np.minimum(np.abs(J1c),np.abs(J)),0)                    # E-|J1|-|J2|, J2r=chi part below
        J2t=h['J2']+sb*r['J2']; dt=dt+r['J2']*0+(np.abs(h['J2'])-np.abs(J2t)); S,ph=np.full(rp.shape,np.nan),0; i=np.where(ok&(dt>0))[0]
        if len(i): S[i]=vstar(dt[i],t[i],J2t[i])[0]
        q=(S-h['S']-r['S'])/r['S']; q=np.where(np.isfinite(q),q,np.inf); best=np.fmin(best,q); info[n]=(w,r,h,ok,q,r0,R)
    return best,info
if __name__=='__main__':
    rng=np.random.default_rng(6); t=time.time(); n=12000
    rp=10**rng.uniform(-3,2,n); sa=rng.choice([-1,1],n); la=np.where(rng.uniform(size=n)<.5,np.log(10**rng.uniform(-5,0,n)),np.log1p(-10**rng.uniform(-3,0,n)*.999)); lb=np.where(rng.uniform(size=n)<.4,0.,np.log(10**rng.uniform(-5,0,n))); ly=np.log(10**rng.uniform(-3,8,n)); eps=10**rng.uniform(-3,np.log10(.3),n); chi=np.where(rng.uniform(size=n)<.6,0,rng.uniform(0,1,n)); sb=rng.choice([-1,1],n)
    b,info=gain(rp,sa,la,sb,lb,ly,eps,chi); k=np.isfinite(b); print('random scan: %d Saturns, violations %d, min gain %.3f'%(k.sum(),(b[k]<=0).sum(),b[k].min()),' by eps bins',[(lo,hi,round(float(b[k&(eps>=lo)&(eps<hi)].min()),3)) for lo,hi in ((0,.01),(.01,.03),(.03,.1),(.1,.2),(.2,.3))],'%.0fs'%(time.time()-t))
    hot=0;cold=0;bad=0;exact=0
    for w,r,h,ok,q,r0,R in info:
        O1c=sa*h['O1']; s=ok&(np.abs(h['O1'])<=1)&(np.abs(h['O2'])<=1); dS=(r['M']-O1c*r['J'])/h['T']-2*r['S']; c=r['T']>=h['T']; hot+=(s&c).sum(); cold+=(s&~c).sum(); bad+=(s&c&(dS<=0)).sum(); exact+=(s&~c&(dS<0)).sum()
    print('local maxima: |Omega_c|<=1: T_r>=T_c: %d (dS<=0: %d); T_r<T_c: %d, of these with dS<0, i.e. the REVERSED exchange hole->ring raises S: %d'%(hot,bad,cold,exact))
