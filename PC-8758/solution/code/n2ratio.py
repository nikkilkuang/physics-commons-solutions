#!/usr/bin/env python3
"""is the response of the skewness S_q relative to that of ln P the same for two evaporating models (one slow operator, universal ratio)?
 S fit as in rhojoint.py: S_q = S*_q + A_q beta x^ws + c_qm x^w + d_qm x^4, beta = rho (pure), rho + 1 (first evaporating model), rho + f (second). Result: f with error (rho and all other parameters free), to be compared with the ratio of the slow amplitudes in ln P (resp3.py).
 usage: n2ratio.py D pure ev1,ev2 q-list minblock ws w fP eP"""
import sys,numpy as np; sys.path.insert(0,'./src'); from skewjoint import data
D=int(sys.argv[1]); pu=sys.argv[2].split(','); ev=sys.argv[3].split(','); qs=[int(x) for x in sys.argv[4].split(',')]; lb=float(sys.argv[5]); ws=float(sys.argv[6]); w=float(sys.argv[7]); fP,eP=float(sys.argv[8]),float(sys.argv[9])
rows,y,C=data(D,pu+ev,qs,lb,'S',(8,12,16,24,32,48,64,96,128,192,256)); Q=sorted({(r[0],r[3]) for r in rows if r[1] in ev}); use=[i for i,r in enumerate(rows) if (r[0],r[3]) in Q]; rows=[rows[i] for i in use]; y=y[use]; Ci=np.linalg.inv(C[np.ix_(use,use)]); x=np.array([r[0]/r[2] for r in rows])
def chi(rho,f):
    b={m:rho for m in pu}; b[ev[0]]=rho+1
    if len(ev)>1: b[ev[1]]=rho+f
    beta=np.array([b[r[1]] for r in rows]); cols=[]; pr=[]
    for q,o in Q:
        I=np.array([float(r[0]==q and r[3]==o) for r in rows]); cols+=[I,I*beta*x**ws]; pr+=[0,0]
        for m in pu+ev:
            J=I*np.array([float(r[1]==m) for r in rows])
            if J.sum(): cols+=[J*x**w,J*x**4]; pr+=[0,1/25.]
    A=np.array(cols).T; pr=np.array(pr); N=A.T@Ci@A+np.diag(pr); c=np.linalg.pinv(N,rcond=1e-14)@(A.T@Ci@y); r=y-A@c; return r@Ci@r+(pr*c*c).sum(),A,c
R=np.arange(-1.6,1.601,.1); FF=np.arange(0.,4.001,.1); T=np.array([[chi(r,f)[0] for r in R] for f in FF]); g=np.exp(-(T-T.min())/2); pf=g.sum(1); pf/=pf.sum(); fm=(pf*FF).sum(); fs=((pf*(FF-fm)**2).sum())**.5; prr=g.sum(0); prr/=prr.sum(); rm=(prr*R).sum(); rs=((prr*(R-rm)**2).sum())**.5; i=np.unravel_index(T.argmin(),T.shape)
print(f'd={D} blocks>={lb:g} slow {ws} fast {w}: f = response of {ev[1]} / response of {ev[0]} in S_q: {fm:.2f}({fs:.2f}) (best {FF[i[0]]:.1f}); in ln P: {fP:.2f}({eP:.2f}); rho {rm:+.2f}({rs:.2f}); chi2min {T.min():.0f} for {len(y)} points; chi2(f=1)-min {T[int(np.argmin(abs(FF-1)))].min()-T.min():.1f}; chi2(f={fP:.2f})-min {T[int(np.argmin(abs(FF-fP)))].min()-T.min():.1f}')
