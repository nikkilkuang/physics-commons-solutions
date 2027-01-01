import sys,json,numpy as np
sys.path.insert(0,'scratch/r9a/run/code')
from gg_entropy import sstar_d
D='scratch/review9/solution/data/'; z=lambda r:r['xi2']*min(1.,r['S']**(2/3))
for n in ('rings','saturns'):
    Q=json.load(open(D+'rows_%s.json'%n))['rows']; A=[dict(r,t=t) for t in Q for r in Q[t] if z(r)<.01]
    g=lambda k:np.array([r[k] for r in A]); S,J1,J2,P,d=[g(x) for x in ('S','J1','J2','Phi','delta')]; h=1e-3*abs(P)
    f=P*(sstar_d(d+h,J1,J2)-sstar_d(d-h,J1,J2))/(2*h)/g('Sst'); r=S/g('Sst'); i=int(np.argmax(f*r)); print(n,'factor %.3f-%.3f; largest factor*ratio %.4f at %s %.3f %.4f %.2f (ratio %.3f)'%(f.min(),f.max(),(f*r)[i],A[i]['t'],A[i]['kap'],A[i]['O1'],A[i]['O2'],r[i]))
    for e in (.01,.05,.1,.2): print('   Phi lower by %g %%: largest S/S* %.4f, largest change %.4f'%(100*e,(S/sstar_d(d-e*P,J1,J2)).max(),(S/sstar_d(d-e*P,J1,J2)-r).max()))
    E=d+J1+J2; j=int(np.argmax(r)); print('   at the largest ratio: E %.2f Phi %.4f Phi/E %.4f; (1-y)Phi/E with y=.271: %.4f'%(E[j],P[j],P[j]/E[j],.729*P[j]/E[j]))
    nn=sum(1 for q in A if q['O2']==0); print('   solutions with O2=0:',nn)
