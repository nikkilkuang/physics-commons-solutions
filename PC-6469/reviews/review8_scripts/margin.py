# by what factor x must Phi be multiplied (x<1) so that S*(x Phi)=S ?  exact, not first order; all used solutions; and the record ring test at Omega2=1.2
import sys,json,numpy as np
sys.path.insert(0,'scratch/r8/run/solution/code')
from gg_entropy import sstar_d
D='scratch/review8/solution/data/'
for name in ('rings','saturns'):
    d=json.load(open(D+'rows_%s.json'%name))['rows']; A=[(t,r) for t in d for r in d[t] if r['xi2']*min(1.,r['S']**(2/3))<.01]
    q=lambda n:np.array([r[n] for t,r in A]); Phi,de,J1,J2,S,Sst=map(q,('Phi','delta','J1','J2','S','Sst'))
    lo=np.full(len(A),-3.); hi=np.ones(len(A))            # S*(delta+(x-1)Phi)
    f=lambda x:np.nan_to_num(sstar_d(np.maximum(de+(x-1)*Phi,1e-12),J1,J2),nan=0.)
    for _ in range(40):
        m=(lo+hi)/2; up=f(m)>S; hi=np.where(up,m,hi); lo=np.where(up,lo,m)
    x=(lo+hi)/2; i=np.argsort(-x)[:8]; print(name,'Phi must be too large by a relative amount 1-x before S>S*: smallest 1-x = %.3f'%(1-x.max()), ' at x=%.3f'%x.max())
    for k in i: t,r=A[k]; print('   %-6s k=%.3f O1=%.4f O2=%.2f ratio %.4f x=%.3f'%(t,r['kap'],r['O1'],r['O2'],r['ratio'],x[k]))
