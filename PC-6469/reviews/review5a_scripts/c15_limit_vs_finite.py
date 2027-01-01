"""S/S* at equal (kappa,Omega2): finite Omega1 against the limit string.  Is the supremum approached from below or from above?"""
import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'scratch/review5/solution/code')
import json,numpy as np, limit_table as lt
D='scratch/review5/solution/data/'
R=json.load(open(D+'rows_rings.json'))['rows']; A=[r for t in R for r in R[t]]
for O2 in (0.,1.,1.1,1.2):
    L=lt.line(O2); k=np.array([r['kap'] for r in L]); q=np.array([lt.ratio(r['kap'],O2,r['fI'],r['Se'],r['J2e'])[0] for r in L])
    print('Omega2=%.2f limit string: coldest kappa %.4f ratio %.4f; slope dq/dkappa there %.3f (3 coldest), linear to kappa=0: %.3f'%(O2,k[0],q[0],np.polyfit(k[:3],q[:3],1)[0],np.polyval(np.polyfit(k[:3],q[:3],1),0)))
    for r in sorted([r for r in A if abs(r['O2']-O2)<1e-9 and r['O1']<1.055],key=lambda r:(round(r['O1'],3),r['kap'])):
        if r['kap']<1.6*k[0]+.03 or (O2==0 and r['kap']<1.0):
            li=np.interp(r['kap'],k,q) if r['kap']>=k[0] else np.nan
            print('   O1=%.4f kappa=%.4f E=%.4g S/S*=%.4f   limit string at this kappa: %s'%(r['O1'],r['kap'],r['E'] if 'E' in r else np.nan,r['ratio'],'%.4f'%li if li==li else '(colder than the limit line)'))
