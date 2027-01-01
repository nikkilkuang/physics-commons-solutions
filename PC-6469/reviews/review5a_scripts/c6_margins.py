"""Lemma 4 margins, recomputed with own formulas from the stored (kappa,Omega,S,J,delta); coverage statements of 6.3-6.5."""
import json,numpy as np
pi=np.pi; D='scratch/review5/solution/data/'
def mar(r):
    T=r['kap']/(2*pi); W=r['delta']-T*r['S']
    if r['kap']>=2: k=r['kap']; x=(k-np.sqrt(k*k-4))/2; return W-pi/8*x*x
    return W-(1/pi-T)*r['S']-pi/8
R=json.load(open(D+'rows_rings.json'))['rows']; Q=json.load(open(D+'rows_saturns.json'))['rows']
rs=[r for t in R for r in R[t]]; ss=[r for t in Q for r in Q[t]]
print('max |m(own)-m(stored)|: rings %.1e, Saturns %.1e'%(max(abs(mar(r)-r['m']) for r in rs),max(abs(mar(r)-r['m']) for r in ss)))
def rep(n,L,f):
    h=[r for r in L if f(r)]
    if h: a=min(h,key=mar); print('%-58s n=%4d  max S/S*=%.4f  min m=%.4f (at kappa=%.3f O1=%.3f O2=%.2f), number with m<=0: %d'%(n,len(h),max(r['ratio'] for r in h),mar(a),a['kap'],a['O1'],a['O2'],sum(mar(r)<=0 for r in h)))
z=lambda r:r['O2']<1e-9
rep('Saturns O2=0, kappa>=2 O1',ss,lambda r:z(r) and r['kap']>=2*r['O1'])
rep('Saturns O2>0, kappa>=2 O1',ss,lambda r:not z(r) and r['kap']>=2*r['O1'])
rep('Saturns O2>0, kappa>=O1',ss,lambda r:not z(r) and r['kap']>=r['O1'])
rep('Saturns all, kappa>=2 O1',ss,lambda r:r['kap']>=2*r['O1'])
rep('Saturns all, kappa>=2 O1 (O2=0) or O1 (O2>0)',ss,lambda r:r['kap']>=(2 if z(r) else 1)*r['O1'])
rep('rings O2=0, kappa>=2 O1',rs,lambda r:z(r) and r['kap']>=2*r['O1'])
rep('rings O2>0, kappa>=O1',rs,lambda r:not z(r) and r['kap']>=r['O1'])
rep('rings O2=0, kappa>=O1',rs,lambda r:z(r) and r['kap']>=r['O1'])
rep('rings O2=0, kappa<2 O1',rs,lambda r:z(r) and r['kap']<2*r['O1'])
# one-spin rings near kappa=O1, e small
for o in (1.01,1.015,1.02,1.03,1.05,1.07,1.1):
    L=sorted([r for r in rs if z(r) and abs(r['O1']-o)<1e-4],key=lambda r:r['kap'])
    if len(L)>3:
        from scipy.interpolate import CubicSpline
        x=np.array([r['kap'] for r in L]); u=np.r_[True,np.diff(x)>1e-6]
        if x[0]<o<x[-1]: print('one spin, O1=%.3f: S/S* at kappa=O1: %.4f'%(o,CubicSpline(x[u],np.array([r['ratio'] for r in L])[u])(o)))
