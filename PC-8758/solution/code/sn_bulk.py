#!/usr/bin/env python3
"""finite-size functions s_n of the primary fit compared with the bulk power law: t_n = s_n + (d+2 alpha) ln|n| (constant for a bulk spectrum S ~ k^-(d+2 alpha)). usage: sn_bulk.py D models kmax Lmin [L-list]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data,Fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); km=float(sys.argv[3]); Lm=int(sys.argv[4]); SZ=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [8,12,16,24,32,48,64,96,128,192]
X=Data(D,ms,SZ); R=X.select(kmax=km,Lmin=Lm); F=Fit(X,R); PT=['i2','i4~.05','cw','c4~.3','iw~.1']; o=F.run(PT); a=o['alpha']; Aw,nm,pr=F.assemble(PT,o['w']); F0=Aw.T@Aw; p,c,c2,r=F.solve(Aw,F0,Aw.T@F.yw,float(F.yw@F.yw),pr,o['sd']); import scipy.linalg as sl
C=sl.cho_solve(c,np.eye(len(p))); np_=len(pr); T=np.zeros((F.no,len(p))); n2=X.n2[F.u]
for i in range(F.no): T[i,np_+i]=1; T[i,0]=np.log(n2[i])   # d/d alpha of (d+2 alpha) ln|n| = 2 ln|n| = ln n2
t=T@p+D*np.log(n2)/2; V=T@C@T.T; ref=np.argmax(n2>=9) if (n2>=9).any() else 0; big=[i for i in range(F.no) if n2[i]>=12]; w=np.zeros(F.no); w[big]=1/len(big); t0=w@t; M=np.eye(F.no)-w; e=np.sqrt(np.diag(M@V@M.T)); print(f'alpha={a:.4f}; t_n relative to the mean over |n|^2>=12')
for i in np.argsort(n2,kind='stable'): print(f"  |n|={np.sqrt(n2[i]):.3f} {''.join(map(str,X.orbs[F.u[i]]))} K4={X.K4[F.u[i]]:+.3f} t={t[i]-t0:+.4f}({e[i]:.4f})")
