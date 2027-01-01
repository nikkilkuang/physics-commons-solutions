#!/usr/bin/env python3
"""slow amplitude of the models without evaporation from the skewness alone, rho = b_pure/Delta, as a function of the fast exponent w, and averaged over w. S fit as in rhojoint.py, several evaporating models share one operator (relative strengths -f=..).
 options: -x2=sd adds a term x^2 per q and model with this prior width; -x4=sd prior of the x^4 term (5)
 usage: rhoscan.py D pure ev q-list minblock ws w-list [-f=1,1.24] [-x2=sd] [-Ls=]"""
import sys,numpy as np; sys.path.insert(0,'./src'); from skewjoint import data
ar=[a for a in sys.argv[1:] if a[0]!='-']; op={a.split('=')[0]:a.split('=')[1] for a in sys.argv[1:] if a[0]=='-'}
D=int(ar[0]); pu=ar[1].split(','); ev=ar[2].split(','); qs=[int(x) for x in ar[3].split(',')]; lb=float(ar[4]); ws=float(ar[5]); WF=[float(x) for x in ar[6].split(',')]; f=[float(x) for x in op.get('-f',','.join(['1']*len(ev))).split(',')]; x2=float(op.get('-x2',0)); x4=float(op.get('-x4',5)); LS=int(op.get('-Ls',0))
rows,y,C=data(D,pu+ev,qs,lb,'S',tuple(l for l in (8,12,16,24,32,48,64,96,128,192,256) if l>=LS)); Q=sorted({(r[0],r[3]) for r in rows if r[1] in ev}); use=[i for i,r in enumerate(rows) if (r[0],r[3]) in Q]; rows=[rows[i] for i in use]; y=y[use]; Ci=np.linalg.inv(C[np.ix_(use,use)]); x=np.array([r[0]/r[2] for r in rows])
def chi(rho,w):
    b={m:rho for m in pu}; b.update({m:rho+g for m,g in zip(ev,f)}); beta=np.array([b[r[1]] for r in rows]); cols=[]; pr=[]
    for q,o in Q:
        I=np.array([float(r[0]==q and r[3]==o) for r in rows]); cols+=[I,I*beta*x**ws]; pr+=[0,0]
        for m in pu+ev:
            J=I*np.array([float(r[1]==m) for r in rows])
            if J.sum():
                cols+=[J*x**w,J*x**4]; pr+=[0,1/x4**2]
                if x2: cols.append(J*x**2); pr.append(1/x2**2)
    A=np.array(cols).T; pr=np.array(pr); N=A.T@Ci@A+np.diag(pr); c=np.linalg.pinv(N,rcond=1e-14)@(A.T@Ci@y); r=y-A@c; return r@Ci@r+(pr*c*c).sum()
R=np.arange(-2.,2.001,.05); T=np.array([[chi(r,w) for r in R] for w in WF]); i0=int(np.argmin(abs(R))); g=np.exp(-(T-T.min())/2)
def st(p): p=p/p.sum(); m=(p*R).sum(); return m,((p*(R-m)**2).sum())**.5
print(f'd={D} pure {pu} ev {ev} f={f} q={sorted({q for q,_ in Q})} blocks>={lb:g} slow {ws} x^2 prior {x2 or "none"} L>={LS or 8}: {len(y)} points')
for w,t in zip(WF,T): m,s=st(np.exp(-(t-t.min())/2)); print(f'  w={w:.2f}: rho {m:+.2f}({s:.2f}) chi2min {t.min():.1f} chi2(rho=0)-min {t[i0]-t.min():.1f}')
m,s=st(g.sum(0)); G=np.exp(-.5*((np.array(WF)-(1.39 if D==3 else 1.226 if D==2 else 1.5 if D==4 else 1.6))/.15)**2); m2,s2=st((g*G[:,None]).sum(0)); print(f'  averaged over w, flat: rho {m:+.2f}({s:.2f}); prior {1.39 if D==3 else 1.226 if D==2 else 1.5 if D==4 else 1.6}+-0.15: {m2:+.2f}({s2:.2f}); profile chi2(rho=0)-min {T[:,i0].min()-T.min():.1f}')
