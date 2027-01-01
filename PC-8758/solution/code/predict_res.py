#!/usr/bin/env python3
"""residuals of the prediction for the largest size, orbit by orbit (see predict.py). usage: predict_res.py D models Lmin kmax LX"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); LX=int(sys.argv[5]); SZ=[L for L in [8,12,16,24,32,48,64,96,128,192,256] if L<=LX]
X=Data(D,ms,SZ); R=X.select(kmax=km,Lmin=Lm); F=Fit(X,R); tr=F.L<LX; te=~tr; seen=set(F.oi[tr]); te&=np.array([o in seen for o in F.oi])
for q in X.sets:
    if q[1]==LX: B,W=X.sets[q][1:]; print(q,'blocks',B.shape,'records',W.sum())
S=np.linalg.inv(F.Q); C=S@S.T; T=['i2','i4~.05','cw','c4~.3','iw~.1']; al=.2038; w=2-2*al; sd=.015
_,names,pr=F.assemble(T,w); cols=np.linalg.solve(F.Q,F.assemble(T,w)[0]); g=np.where(pr>0,1/np.where(pr>0,pr,1)**2,0); g=np.concatenate([g,np.full(F.no,1e-6),np.full(F.no,1/sd**2)])
A=cols[tr]; Ci=np.linalg.inv(C[np.ix_(tr,tr)]); V=np.linalg.inv(A.T@Ci@A+np.diag(g+1e-12)); p=V@(A.T@Ci@F.y[tr]); B=cols[te]; r=F.y[te]-B@p; K=C[np.ix_(te,te)]+B@V@B.T; e=np.sqrt(np.diag(K)); ed=np.sqrt(np.diag(C)[te]); it=np.where(te)[0]
print('diag chi2 (errors only of the diagonal)',(r**2/np.diag(K)).sum(),te.sum())
o=np.argsort(-np.abs(r/e))
print('orbit n2 k residual err err_data ratio K4')
for j in o[:16]: i=it[j]; n=X.orbs[F.R[i][2]]; print(n,sum(v*v for v in n),f'{F.k[i]:.3f} {r[j]:+.4f} {e[j]:.4f} {ed[j]:.4f} {r[j]/e[j]:+.2f} {F.K4[i]:+.3f}')
ev,U=np.linalg.eigh(K); z=U.T@r/np.sqrt(ev); o=np.argsort(-z**2); print('eigen-directions with the largest chi2 (value, eigenvalue^.5):',[(round(float(z[j]),1),round(float(ev[j]**.5),5)) for j in o[:12]]); print('chi2 from the smallest quarter of eigenvalues',(z[:len(z)//4]**2).sum(),len(z)//4,' second',(z[len(z)//4:len(z)//2]**2).sum(),' third',(z[len(z)//2:3*len(z)//4]**2).sum(),' largest',(z[3*len(z)//4:]**2).sum())
