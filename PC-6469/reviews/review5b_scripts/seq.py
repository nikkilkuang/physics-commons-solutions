"""largest S/S* on lines of constant Omega1 as a function of e=Omega1-1, extrapolated to e=0 with different powers of e; X-runs listed"""
import json,numpy as np
D='scratch/review5/solution/data/'; z=json.load(open(D+'rows_rings.json'))['rows']; A=[dict(r,tag=t) for t in z for r in z[t]]
for o2,lines in ((0.,(1.2,1.15,1.1,1.07,1.05,1.03,1.02)),(1.,(1.2,1.15,1.1,1.07,1.05,1.03)),(1.2,(1.2,1.15,1.1,1.07,1.05,1.03))):
    P=[]
    for o in lines:
        L=sorted([r for r in A if abs(r['O1']-o)<1e-4 and abs(r['O2']-o2)<1e-3],key=lambda r:r['kap']); k=np.array([r['kap'] for r in L]); q=np.array([r['ratio'] for r in L]); i=int(np.argmax(q)); j=[m for m in range(len(k)) if abs(np.log(k[m]/k[i]))<.12]; 
        if len(set(np.round(k[j],4)))>=4: c=np.polyfit(np.log(k[j]/k[i]),q[j],3 if len(j)>5 else 2); x=np.linspace(np.log(k[j].min()/k[i]),np.log(k[j].max()/k[i]),2001); v=np.polyval(c,x); m=v.max(); km=k[i]*np.exp(x[v.argmax()])
        else: m,km=q[i],k[i]
        P.append((o-1,m,km,q[i],k[0],q[0]))
    P=np.array(P); print('\nO2=%.1f'%o2); [print('   e=%.4f: max (local fit) %.4f at kappa %.4f; largest stored %.4f; coldest stored kappa %.4f ratio %.4f'%tuple(p)) for p in P]
    for p in (.5,.6,.75,1.):
        for n in (4,5):
            if len(P)>=n: c=np.polyfit(P[-n:,0]**p,P[-n:,1],2); print('      quadratic in e^%.2f through the %d smallest e: e->0: %.3f  (rms %.0e)'%(p,n,c[-1],np.sqrt(np.mean((np.polyval(c,P[-n:,0]**p)-P[-n:,1])**2))))
    X=[r for r in A if r['tag'][0] in 'XA' and abs(r['O2']-o2)<1e-3 and r['O1']<1.0305 and r['ratio']>.66]; X=sorted(X,key=lambda r:-r['O1']); print('   transversal runs:'); [print('      %-5s kap %.4f O1 %.4f ratio %.4f z %.1e kerr %.1e n %s'%(r['tag'],r['kap'],r['O1'],r['ratio'],r['xi2']*min(1,r['S']**(2/3)),r['kerr'],r['n'])) for r in X if r['O1']<1.0295 or r['tag'][0]=='X']
