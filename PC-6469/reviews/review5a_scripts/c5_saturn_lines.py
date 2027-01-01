import json,numpy as np,collections
D='scratch/review5/solution/data/'
R=json.load(open(D+'rows_saturns.json'))['rows']
A=[dict(r,tag=t) for t in R for r in R[t]]
print('keys',list(A[0]))
G=collections.defaultdict(list)
for r in A: G[(round(r['O1'],4),round(r['O2'],3))].append(r)
print('exact Omega1 values of the Saturn lines:')
n_cold=0;n_all=0
for k in sorted(G,key=lambda z:(z[1],-z[0])):
    L=sorted(G[k],key=lambda r:r['kap'])
    if len(L)<4 or L[-1]['kap']/L[0]['kap']<1.25: continue
    i=int(np.argmax([r['ratio'] for r in L])); cold=L[i]['kap']<L[0]['kap']*1.02; n_all+=1; n_cold+=cold
    slope=(L[0]['ratio']-L[1]['ratio'])/np.log(L[1]['kap']/L[0]['kap']) if len(L)>1 else np.nan
    print('O1=%.4f O2=%.3f n=%2d kappa %.3f..%.3f kappa/O1 at coldest %.3f  max ratio %.4f at kappa=%.3f E=%.3g %s  d ratio/dln(1/kappa) at the cold end=%.3f'%(k+(len(L),L[0]['kap'],L[-1]['kap'],L[0]['kap']/k[0],L[i]['ratio'],L[i]['kap'],L[i]['delta']+L[i]['J1']+L[i]['J2'],'COLDEST' if cold else 'interior',slope)))
print('lines whose largest ratio sits at the coldest solution: %d of %d'%(n_cold,n_all))
s0=[r for r in A if r['O2']<1e-9]; s2=[r for r in A if r['O2']>1e-9]; print(len(s0),len(s2))
for lab,S in(('O2=0',s0),('O2>0',s2)):
    m=max(S,key=lambda r:r['ratio']); print(lab,'max',m['ratio'],m['kap'],m['O1'],m['O2'],m['delta']+m['J1']+m['J2'])
    h=[r for r in S if r['kap']>=2*r['O1']]; print('   kappa>=2 O1: n=%d max ratio %.4f min m %.4f'%(len(h),max([r['ratio'] for r in h],default=0),min([r['m'] for r in h],default=0)))
    h=[r for r in S if r['kap']<2*r['O1']]; print('   kappa<2 O1: n=%d  min m %.4f'%(len(h),min([r['m'] for r in h],default=0)))
    J=[r for r in S if r['O1']<1.2]; print('   Omega1 values<1.2:',sorted({round(r['O1'],4) for r in J}))
for k0 in (1.6,3.0):
    for o in (1.4,1.2,1.12,1.075,1.07,1.055,1.05):
        L=sorted([r for r in s0 if abs(r['O1']-o)<1e-3],key=lambda r:r['kap'])
        if len(L)>2 and L[0]['kap']<k0<L[-1]['kap']:
            from scipy.interpolate import CubicSpline
            x=np.array([np.log(r['kap']) for r in L]); u=np.r_[True,np.diff(x)>1e-9]; J=np.exp(CubicSpline(x[u],np.log([r['J1'] for r in L])[u])(np.log(k0))); print('kappa=%.1f O1=%.3f: J1=%.4f  e^2J1=%.4f  (with e=0.07/0.05 instead: %.4f)'%(k0,o,J,(o-1)**2*J,(0.07 if abs(o-1.075)<1e-6 else .05 if abs(o-1.055)<1e-6 else o-1)**2*J))
