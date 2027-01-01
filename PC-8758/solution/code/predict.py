#!/usr/bin/env python3
"""prediction test: fit all sizes below LX, predict ln P_n(LX) for the orbits measured at smaller sizes, compare with the data at LX (one number: mean deviation in the direction of a change of alpha, and chi2 of the prediction including its covariance).
 usage: predict.py D models Lmin kmax LX [L-list]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); Lm=int(sys.argv[3]); km=float(sys.argv[4]); LX=int(sys.argv[5]); SZ=[int(v) for v in sys.argv[6].split(',')] if len(sys.argv)>6 else [8,12,16,24,32,48,64,96,128,192,256]; SZ=[L for L in SZ if L<=LX]
X=Data(D,ms,SZ); R=X.select(kmax=km,Lmin=Lm); F=Fit(X,R); tr=F.L<LX; te=~tr; seen=set(F.oi[tr]); te&=np.array([o in seen for o in F.oi]); print(f'd={D} models {F.ms}: fit L={sorted(set(F.L[tr].astype(int)))} ({tr.sum()} points), prediction for L={LX}: {te.sum()} points, k<={km}')
print('| form | alpha from the smaller sizes | mean of data - prediction at L=%d | in errors | chi2 of the prediction |'%LX)
S=np.linalg.inv(F.Q); C=S@S.T # data covariance
for nm,T in (('protocol',['i2','i4~.05','cw','c4~.3','iw~.1']),('protocol + k^1 (.3)',['i2','i4~.05','cw','c4~.3','iw~.1','i1~.3']),('k^2 only',['i2','cw','c4~.3']),('k^w only',['iw','cw','c4~.3']),('k^1.07 only',['i1.07','cw','c4~.3']),('k^0.7 + k^4',['i0.7','i4~.05','cw','c4~.3'])):
    al=.95/D; sd=.015
    for it in range(4):
        w=2-2*al; _,names,pr=F.assemble(T,w); cols=np.linalg.solve(F.Q,F.assemble(T,w)[0]); npar=len(pr); g=np.where(pr>0,1/np.where(pr>0,pr,1)**2,0); g=np.concatenate([g,np.full(F.no,1e-6),np.full(F.no,1/sd**2)]) # s_n free, d_n random
        A=cols[tr]; Ci=np.linalg.inv(C[np.ix_(tr,tr)]); H=A.T@Ci@A+np.diag(g+1e-12); V=np.linalg.inv(H); p=V@(A.T@Ci@F.y[tr]); 
        if abs(p[0]-al)<1e-5: break
        al=float(np.clip(p[0],.05,.45))
    B=cols[te]; r=F.y[te]-B@p; K=C[np.ix_(te,te)]+B@V@B.T; Ki=np.linalg.inv(K); one=np.ones(te.sum()); c2=r@Ki@r; Cd=np.linalg.inv(C[np.ix_(te,te)]); wt=Cd@one/(one@Cd@one); m=wt@r; e=np.sqrt(wt@K@wt); print(f'| {nm} | {p[0]:.4f}({V[0,0]**.5:.4f}) | {m:+.4f}({e:.4f}) | {m/e:+.1f} | {c2:.0f}/{te.sum()} |',flush=True)
