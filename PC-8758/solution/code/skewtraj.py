#!/usr/bin/env python3
"""Do the pure models lie on the same slow trajectory as a model with evaporation? Universal skewness and kurtosis of block averages (no alpha):
   X_qm(L) = X*_q + A_q beta_m x^ws + c_qm x^w + d_qm x^4 (prior sd 5, 10 for K),  x = q/L ;  beta = rho + 1 for the evaporating model(s), rho for all pure models (one slow operator, amplitude ratio rho = b_pure/(b_ev - b_pure)).
 chi2 as a function of rho; rho = 0: pure models have no slow term (S2); S1 needs rho = .18/b with b = b_ev - b_pure < 0 measured in ln P.
 usage: skewtraj.py D pure-models ev-model q-list minblock ws w [S|K|SK] [-Lmin=] [-pc=prior sd of c] [-two: free rho per pure model]"""
import sys,numpy as np; sys.path.insert(0,'./src'); from skewjoint import data
ar=[a for a in sys.argv[1:] if a[0]!='-']; op={a.split('=')[0]:(a.split('=')+['1'])[1] for a in sys.argv[1:] if a[0]=='-'}
D=int(ar[0]); pu=ar[1].split(','); ev=ar[2].split(','); qs=[int(x) for x in ar[3].split(',')]; lb=float(ar[4]); ws=float(ar[5]); w=float(ar[6]); what=ar[7] if len(ar)>7 else 'S'; Lm=int(op.get('-Lmin',0)); pc=float(op.get('-pc',0))
rows,y,C=data(D,pu+ev,qs,lb,what,tuple(L for L in (8,12,16,24,32,48,64,96,128,192,256) if L>=Lm)); Ci=np.linalg.inv(C)
Q=sorted({(r[0],r[3]) for r in rows if r[1] in ev})
use=[i for i,r in enumerate(rows) if (r[0],r[3]) in Q]; rows=[rows[i] for i in use]; y=y[use]; Ci=np.linalg.inv(C[np.ix_(use,use)])
def go(rho,slow=True):
    cols=[]; nm=[]; pr=[]
    for q,o in Q:
        I=np.array([float(r[0]==q and r[3]==o) for r in rows]); x=np.array([r[0]/r[2] for r in rows]); cols.append(I); nm.append(('*',q,o)); pr.append(0)
        if slow:
            beta=np.array([1+rho if r[1] in ev else rho for r in rows]); cols.append(I*beta*x**ws); nm.append(('A',q,o)); pr.append(0)
        for m in pu+ev:
            J=I*np.array([float(r[1]==m) for r in rows])
            if J.sum()==0: continue
            cols.append(J*x**w); nm.append(('c',q,o,m)); pr.append(1/pc**2 if pc else 0); cols.append(J*x**4); nm.append(('d',q,o,m)); pr.append(1/(5. if o=='S' else 10.)**2)
    A=np.array(cols).T; N=A.T@Ci@A+np.diag(pr); V=np.linalg.pinv(N,rcond=1e-14); b=V@(A.T@Ci@y); r=y-A@b; return (r@Ci@r)+(np.array(pr)*b*b).sum(),b,V,nm,len(y)-sum(p==0 for p in pr)
c0,_,_,_,n0=go(0,False); print(f'd={D} pure {pu}, ev {ev}, q={[q for q,o in Q]}, blocks >= {lb:g}, {what}, slow k^{ws}: without any slow term chi2 {c0:.1f}/{n0}')
R=np.arange(-1.5,1.01,.05); v=np.array([go(r)[0] for r in R]); i=int(v.argmin()); ok=R[v<v[i]+1]; ok2=R[v<v[i]+4]
c,b,V,nm,nd=go(R[i]); print(f'  best rho {R[i]:+.2f}, 1 sigma [{ok.min():+.2f},{ok.max():+.2f}], 2 sigma [{ok2.min():+.2f},{ok2.max():+.2f}], chi2 {c:.1f}/{nd-1};  chi2-min at rho = 0: {go(0)[0]-c:+.1f}, -0.2: {go(-.2)[0]-c:+.1f}, -0.4: {go(-.4)[0]-c:+.1f}, +0.4: {go(.4)[0]-c:+.1f}, -1 (pure with, ev without): {go(-1.)[0]-c:+.1f}')
for rh in (0,R[i]):
    c,b,V,nm,nd=go(rh); S={k[1:]:b[j] for j,k in enumerate(nm) if k[0]=='*'}; print(f'  rho={rh:+.2f}: '+'  '.join(f"{k[2]}{k[1]}: X* {S[k[1:]]:+.4f} r_q {b[j]*(k[1]/2/np.pi)**ws/S[k[1:]]:+.3f}({abs((k[1]/2/np.pi)**ws/S[k[1:]])*V[j,j]**.5:.3f})" for j,k in enumerate(nm) if k[0]=='A'))
