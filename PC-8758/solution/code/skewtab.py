#!/usr/bin/env python3
"""markdown table for the size dependence of the skewness S_q and kurtosis K_q of block-averaged heights (section 9f): exponent p of one power x^p, x = q/L, common to all models and q (amplitudes free);
 with an additional quartic term (prior width 5); chi2 of fixed powers. Second kind of rows: differences between a model with evaporation and the pure model (no constant).
 usage: skewtab.py D models q-list blocks(comma list of minimal block sizes) [ev:pure ...] ; REDDIR as in skewq.py"""
import sys,numpy as np
sys.path.insert(0,'./src'); from skewjoint import data,fit
D=int(sys.argv[1]); ms=sys.argv[2].split(','); qs=[int(x) for x in sys.argv[3].split(',')]; lbs=[float(x) for x in sys.argv[4].split(',')]; pairs=[a.split(':') for a in sys.argv[5:]]; w={2:1.226,3:1.373}.get(D,2-2/D); P=np.arange(.05,4.01,.025)
def dfit(rows,y,C,form):
    Ci=np.linalg.inv(C); cols=[]; pr=[]
    for t in form.split(','):
        p,_,sd=t.partition('~'); p=float(p)
        for k in sorted({(r[0],r[1],r[3]) for r in rows}): cols.append([float((r[0],r[1],r[3])==k)*(r[0]/r[2])**p for r in rows]); pr.append(1/float(sd)**2 if sd else 0)
    A=np.array(cols).T; pr=np.array(pr); V=np.linalg.pinv(A.T@Ci@A+np.diag(pr),rcond=1e-13); b=V@(A.T@Ci@y); r=y-A@b; return b,V,r@Ci@r+(pr*b**2).sum(),len(y)-(pr==0).sum(),None
def rng(F,rows,y,C,ex=''):
    v=np.array([F(rows,y,C,f'{p:.3f}'+ex)[2] for p in P]); i=v.argmin(); ok=P[v<v[i]+1]; nf=F(rows,y,C,f'{P[i]:.3f}'+ex)[3]-1; return f'{P[i]:.2f} ({ok.min():.2f}-{ok.max():.2f})',f'{v[i]:.1f}/{nf}'
fx=[f'{w:g}','1.07',f'{2/D:g}']
print(f'| data | quantity | blocks | exponent p, one power | chi2/ndf | p with a quartic term | chi2/ndf | chi2 at p = {w:g}; 1.07; {2/D:g} (one power) | the same with a quartic term |'); print('|---|---|---|---|---|---|---|---|---|')
for what,nm in (('S','skewness'),('K','kurtosis')):
    for lb in lbs:
        rows,y,C=data(D,ms,qs,lb,what); a,b=rng(fit,rows,y,C); c,d=rng(fit,rows,y,C,',4~5' if what=='S' else ',4~10'); q4=',4~5' if what=='S' else ',4~10'
        print(f'| d={D}, m={",".join(ms)}, L={min(r[2] for r in rows)}-{max(r[2] for r in rows)} | {nm} | >= {lb:g} | {a} | {b} | {c} | {d} | '+'; '.join(f'{fit(rows,y,C,p)[2]:.0f}' for p in fx)+' | '+'; '.join(f'{fit(rows,y,C,p+q4)[2]:.0f}' for p in fx)+' |')
    if pairs:
        for lb in lbs:
            R=[];Y=[];E=[]
            for ev,pu in pairs:
                r1,y1,C1=data(D,[ev],qs,lb,what); r0,y0,C0=data(D,[pu],qs,lb,what); k=[(a[0],a[2]) for a in r1]; k0=[(a[0],a[2]) for a in r0]; I=[i for i,x in enumerate(k) if x in k0]; J=[k0.index(k[i]) for i in I]
                R+=[r1[i] for i in I]; Y+=list(y1[I]-y0[J]); E.append(C1[np.ix_(I,I)]+C0[np.ix_(J,J)])
            n=len(Y); C=np.zeros((n,n)); i=0
            for e in E: C[i:i+len(e),i:i+len(e)]=e; i+=len(e)
            Y=np.array(Y); a,b=rng(dfit,R,Y,C); c,d=rng(dfit,R,Y,C,q4)
            print(f'| d={D}, change by evaporation ({", ".join(p[0] for p in pairs)}), L={min(r[2] for r in R)}-{max(r[2] for r in R)} | {nm} | >= {lb:g} | {a} | {b} | {c} | {d} | '+'; '.join(f'{dfit(R,Y,C,p)[2]:.0f}' for p in fx)+' | '+'; '.join(f'{dfit(R,Y,C,p+q4)[2]:.0f}' for p in fx)+' |')
