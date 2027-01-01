import sys,json,numpy as np
sys.path.insert(0,'scratch/r9a/run/code')
from gg_entropy import sstar_d
D='scratch/review9/solution/data/'; z=lambda r:r['xi2']*min(1.,r['S']**(2/3))
for n in ('rings','saturns'):
    Q=json.load(open(D+'rows_%s.json'%n))['rows']; A=[dict(r,t=t) for t in Q for r in Q[t] if z(r)<.01]
    g=lambda k:np.array([r[k] for r in A]); S,J1,J2,P,d=[g(x) for x in ('S','J1','J2','Phi','delta')]; lo=np.log(d)-8; hi=np.log(d)
    for _ in range(22):
        m=(lo+hi)/2; up=sstar_d(np.exp(m),J1,J2)>S; hi=np.where(up,m,hi); lo=np.where(up,lo,m)
    dE=d-np.exp((lo+hi)/2); E=d+J1+J2; i=np.argsort(dE/E)[:5]; print(n,'smallest relative change of E that gives S=S*:',[(A[j]['t'],round(A[j]['kap'],4),round(A[j]['O1'],4),round(A[j]['O2'],2),round(E[j],1),round(S[j]/A[j]['Sst'],3),round(dE[j]/E[j],4),round(dE[j]/d[j],3)) for j in i]); print('   smallest relative to delta %.3f'%(dE/d).min())
