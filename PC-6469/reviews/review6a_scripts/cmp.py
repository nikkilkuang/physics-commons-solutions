import json,sys,numpy as np
sys.path.insert(0,'scratch/review6/solution/code')
from limit_table import LINES,line,ratio
R=json.load(open('scratch/review6/solution/data/rows_rings.json'))['rows']
rows=[r for t in R for r in R[t]]
print(len(rows), list(rows[0].keys()) if isinstance(rows[0],dict) else rows[0])
lim={}
for O2 in LINES:
    L=line(O2); k=np.array([r['kap'] for r in L]); q=np.array([ratio(r['kap'],O2,r['fI'],r['Se'],r['J2e'])[0] for r in L]); lim[O2]=(k,q)
out={}
for r in rows:
    for O2,(k,q) in lim.items():
        if abs(r['O2']-O2)<1e-6 and k.min()<=r['kap']<=k.max() and r['O1']<1.055:
            l=np.interp(r['kap'],k,q); out.setdefault((O2,round(r['O1'],3)),[]).append((r['kap'],r['ratio'],l,r['ratio']-l))
for key in sorted(out):
    v=sorted(out[key]); d=[x[3] for x in v]
    if len(v)>=3 or key[1]<1.021: print(key,len(v),'kappa %.3f..%.3f'%(v[0][0],v[-1][0]),'ring-limit: coldest %+.4f (ring %.4f limit %.4f), min %+.4f max %+.4f'%(v[0][3],v[0][1],v[0][2],min(d),max(d)))
print('--- maxima of Sec 6.4 "Toward Omega1=1" against the limit at equal kappa')
from limit_table import membranes
for O2 in (0.0,1.0,1.1,1.15,1.2,1.25,1.3,1.5):
    k,q=lim[O2]
    for lo,hi in ((1.0100,1.0172),(1.0172,1.0235),(1.0295,1.0305),(1.0495,1.0505),(1.0995,1.1005)):
        c=[r for r in rows if abs(r['O2']-O2)<1e-6 and lo<=r['O1']<=hi]
        if not c: continue
        r=max(c,key=lambda r:r['ratio']); kk=r['kap']
        if kk>=k.min(): l=('string %.4f'%np.interp(kk,k,q))
        else:
            m=membranes(kk,O2); l='below coldest string (kappa %.3f, %.4f); membranes '%(k.min(),q[np.argmin(k)])+' '.join('%.3f'%(2*x[0]/(1+x[0]**2)) for x in m)
        print('O2=%.2f O1=%.4f: max ring ratio %.4f at kappa=%.3f (kerr %.1e) | limit at this kappa: %s'%(O2,r['O1'],r['ratio'],kk,r['kerr'],l))
