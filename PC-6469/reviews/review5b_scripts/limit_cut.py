"""Sensitivity of the limit table and of the merger extrapolation to the accuracy cut (uses limit_table.py of my copy of the folder)."""
import sys,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'reviews/review5b_scripts/work/solution/code'); import numpy as np, limit_table as lt, json
def rep(O2,L,lab):
    M=L[:1]
    for r in L[1:]:
        if r['kap']>1.02*M[-1]['kap']: M.append(r)
    V=[lt.merger(O2,A,n,p) for A in (L,M) for n in (4,6,8) if n<=len(A) for p in (1.5,1.75,2.,None)]; W=[v for v in V if 0<v[0]<L[0]['kap'] and v[3]<1.5e-2]
    print('   %-28s coldest kappa %.4f ratio %.4f | merger: %d of %d fits accepted'%(lab,L[0]['kap'],lt.ratio(L[0]['kap'],O2,L[0]['fI'],L[0]['Se'],L[0]['J2e'])[0],len(W),len(V)),('kappa* %.3f..%.3f  S/S* %.3f..%.3f, rms of accepted fits %.0e..%.0e'%(min(v[0] for v in W),max(v[0] for v in W),min(v[2] for v in W),max(v[2] for v in W),min(v[3] for v in W),max(v[3] for v in W)) if W else ''),' rejected: ',[(round(v[0],3),round(v[2],3),'%.0e'%v[3]) for v in V if v not in W][:4])
for O2 in (0.,.5,1.,1.1,1.2,1.25,1.3,1.5):
    L=lt.line(O2); a=[r for r in L if r['kerr']<1e-3]; b=[r for r in L if r['kerr']<1e-3 and r['xi2']<.1 and max(r.get('axes',[0]))<5e-3]; x=[max(r['axes']) for r in L if 'axes' in r]
    print('O2=%.2f: %d solutions; kerr<1e-3: %d; also xi2<0.1, axes<5e-3: %d;  max axes %.1e;  f direct/first law at the coldest: %+.1e'%(O2,len(L),len(a),len(b),max(x) if x else np.nan,L[0]['f']/L[0]['fI']-1))
    if O2<=1.2:
        rep(O2,L,'all (kerr<4e-3)')
        if len(a)>=4: rep(O2,a,'kerr<1e-3')
        if len(b)>=4: rep(O2,b,'standard cut of Sec. 6.2')
