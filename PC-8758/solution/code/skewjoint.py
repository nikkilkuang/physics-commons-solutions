#!/usr/bin/env python3
"""skewness/kurtosis of block averages, joint fit of several q with the full covariance (same run -> correlated q), universal S*_q, terms a_{q,m} x^p with x = q/L.
 forms are compared by chi2; usage: skewjoint.py D models q-list minblock 'form;form;...' [S|K|SK], form = comma list of p or p~sd (prior width)"""
import sys,numpy as np
sys.path.insert(0,'./src'); from skewq import load,jk
def data(D,ms,qs,lb,what='S',Ls=(8,12,16,24,32,48,64,96,128,192,256)):
    rows=[]; y=[]; Cb=[]
    for m in ms:
        for L in Ls:
            d=load(D,m,L)
            if d is None: continue
            c,B,W=d; Q=[q for q in qs if f'b{q}_2' in c and L%q==0 and L/q>=lb]
            if not Q: continue
            X=B[:,[c[f'b{q}_{j}'] for q in Q for j in (2,3,4)]]
            def fun(a):
                a=a.reshape(-1,3); o=[]
                for r in a:
                    if 'S' in what: o.append(r[1]/r[0]**1.5)
                    if 'K' in what: o.append(r[2]/r[0]**2-3)
                return np.array(o)
            f,e,J=jk(X,W,fun); n=len(B); R=np.corrcoef(J.T) if len(f)>1 else np.ones((1,1)); R=.9*R+.1*np.eye(len(f)) if len(f)>1 else R
            y+=list(f); Cb.append(np.outer(e,e)*R); rows+=[(q,m,L,w) for q in Q for w in what]
    n=len(y); C=np.zeros((n,n)); i=0
    for b in Cb: k=len(b); C[i:i+k,i:i+k]=b; i+=k
    return rows,np.array(y),C
def fit(rows,y,C,form,common=True):
    Ci=np.linalg.inv(C); cols=[]; nm=[]; pr=[]
    for k in sorted({(r[0],r[3]) for r in rows}): cols.append([float((r[0],r[3])==k) for r in rows]); nm.append(('*',)+k); pr.append(0)
    for t in form.split(','):
        p,_,sd=t.partition('~'); p=float(p)
        for k in sorted({(r[0],r[1],r[3]) for r in rows}): cols.append([float((r[0],r[1],r[3])==k)*(r[0]/r[2])**p for r in rows]); nm.append((p,)+k); pr.append(1/float(sd)**2 if sd else 0)
    A=np.array(cols).T; pr=np.array(pr); N=A.T@Ci@A+np.diag(pr); V=np.linalg.pinv(N,rcond=1e-13); b=V@(A.T@Ci@y); r=y-A@b; c2=r@Ci@r+(pr*b**2).sum(); return b,V,c2,len(y)-(pr==0).sum(),nm
if __name__=='__main__':
    D=int(sys.argv[1]); ms=sys.argv[2].split(','); qs=[int(x) for x in sys.argv[3].split(',')]; lb=float(sys.argv[4]); what=sys.argv[6] if len(sys.argv)>6 else 'S'; rows,y,C=data(D,ms,qs,lb,what)
    print(f'd={D} models {ms} q={qs} block >= {lb:g} {what}: {len(y)} numbers')
    g=lambda p,ex='': fit(rows,y,C,f'{p}'+ex)[2]
    for ex in ('',',4~5'):
        P=np.arange(.3,3.5,.05); v=np.array([g(round(p,3),ex) for p in P]); i=v.argmin(); ok=P[v<v[i]+1]; ok2=P[v<v[i]+4]; b,V,c2,nf,nm=fit(rows,y,C,f'{P[i]:.3f}'+ex); print(f'  free power{ex}: p={P[i]:.2f}  1 sigma [{ok.min():.2f},{ok.max():.2f}]  2 sigma [{ok2.min():.2f},{ok2.max():.2f}]  chi2 {c2:.1f}/{nf-1}')
    for form in sys.argv[5].split(';'):
        b,V,c2,nf,nm=fit(rows,y,C,form); print(f'  {form:18s} chi2 {c2:7.1f}/{nf:<3d}','  '.join(f'{k[2]}*{k[1]} {b[i]:+.4f}({1e4*V[i,i]**.5:.0f})' for i,k in enumerate(nm) if k[0]=='*'))
