#!/usr/bin/env python3
"""amplitude of a slow term in the universal skewness of block averages: S_q(L) = S*_q [1 + a_qm x^ws + c_qm x^w + d_qm x^4 (prior)] , x = q/L; S*_q common to the models.
 prints a_qm/S*_q in units of (k1)^ws with k1 = 2 pi/L, i.e. S_q = S*_q [1 + A_qm (2 pi/L)^ws + ..]. usage: skewslow.py D models q-list minblock ws w [S|K] [prior sd of c, 0=free] [common] ; REDDIR as in skewq.py"""
import sys,numpy as np; sys.path.insert(0,'./src'); from skewjoint import data
D=int(sys.argv[1]); ms=sys.argv[2].split(','); qs=[int(x) for x in sys.argv[3].split(',')]; lb=float(sys.argv[4]); ws=float(sys.argv[5]); w=float(sys.argv[6]); what=sys.argv[7] if len(sys.argv)>7 else 'S'; pc=float(sys.argv[8]) if len(sys.argv)>8 else 0; com='common' in sys.argv
rows,y,C=data(D,ms,qs,lb,what); Ci=np.linalg.inv(C)
def go(slow):
    cols=[]; nm=[]; pr=[]
    for q in qs: cols.append([float(r[0]==q) for r in rows]); nm.append(('*',q,'')); pr.append(0)
    for q in qs:
        for m in ms:
            I=lambda p:[float(r[0]==q and r[1]==m)*(r[0]/r[2])**p for r in rows]
            cols.append(I(w)); nm.append(('w',q,m)); pr.append(1/pc**2 if pc else 0); cols.append(I(4)); nm.append(('4',q,m)); pr.append(1/25)
            if slow and not com: cols.append(I(ws)); nm.append(('s',q,m)); pr.append(0)
        if slow and com: cols.append([float(r[0]==q)*(r[0]/r[2])**ws for r in rows]); nm.append(('s',q,'all')); pr.append(0)
    A=np.array(cols).T; P=np.diag(pr); N=A.T@Ci@A+P; V=np.linalg.pinv(N,rcond=1e-13); b=V@(A.T@Ci@y); r=y-A@b; return b,V,r@Ci@r+(np.array(pr)*b*b).sum(),len(y)-sum(p==0 for p in pr),nm
b0,V0,c0,n0,_=go(False); b,V,c1,n1,nm=go(True); print(f'd={D} {ms} q={qs} blocks>={lb:g} {what}: chi2 without slow term {c0:.1f}/{n0}, with k^{ws}: {c1:.1f}/{n1}')
S={k[1]:b[i] for i,k in enumerate(nm) if k[0]=='*'}
for i,k in enumerate(nm):
    if k[0]=='s': f=(k[1]/(2*np.pi))**ws/S[k[1]]; print(f'   q={k[1]} m={k[2]:4s} S*={S[k[1]]:+.4f}  slow amplitude A = {b[i]*f:+.4f}({abs(f)*V[i,i]**.5:.4f})   (at L=64: {100*b[i]*f*(2*np.pi/64)**ws:+.2f} %)')
