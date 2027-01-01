import sys,json,numpy as np
sys.path.insert(0,'scratch/r9a/run/code')
from gg_entropy import sstar_d
D='scratch/review9/solution/data/'; z=lambda r:r['xi2']*min(1.,r['S']**(2/3))
for n in ('rings','saturns'):
    Q=json.load(open(D+'rows_%s.json'%n))['rows']; A=[dict(r,t=t) for t in Q for r in Q[t] if z(r)<.01]
    g=lambda k:np.array([r[k] for r in A]); S,J1,J2,P,d,k,O1,O2=[g(x) for x in ('S','J1','J2','Phi','delta','kap','O1','O2')]
    d2=P+k/(2*np.pi)*S+(O1-1)*J1+(O2-1)*J2; print(n,len(A),'delta consistent %.1e'%np.abs(d2/d-1).max(),'min Phi/delta %.3f'%(P/d).min())
    lo=np.log(d)-8; hi=np.log(d)
    for _ in range(26):
        m=(lo+hi)/2; up=sstar_d(np.exp(m),J1,J2)>S; hi=np.where(up,m,hi); lo=np.where(up,lo,m)
    y=1-(d-np.exp((lo+hi)/2))/P; i=np.argsort(-y)
    print('  largest y:',[(A[j]['t'],round(k[j],4),round(O1[j],4),round(O2[j],2),round(S[j]/A[j]['Sst'],4),round(float(y[j]),4)) for j in i[:14]]); print('  smallest %.3f; number with y<0: %d; largest with O2=0: %.3f'%(y.min(),(y<0).sum(),y[O2==0].max()))
    r=S/g('Sst'); print('  rank correlation breaks: max y among ratio<.7: %.3f; lowest-ratio solution with y>0: %.3f; largest ratio with y<0: %.3f'%(y[r<.7].max(),r[y>0].min() if (y>0).any() else 0,r[y<0].max()))
