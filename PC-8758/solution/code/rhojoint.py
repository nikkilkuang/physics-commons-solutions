#!/usr/bin/env python3
"""alpha of the models without evaporation when the amplitude of the slow correction is measured, not assumed.
 One slow operator O with exponent ws. Amplitude in ln P_n: b_pure for all pure models (common), b_pure + Delta_m for the evaporating model m. Amplitude in S_q (and K_q): the same operator, so the ratio
 S_q-amplitude / P-amplitude = kappa_q is universal and is calibrated by the evaporating models.  rho = b_pure/Delta (Delta < 0 in the ln P of evaporation).
 chi2_S(rho): fit of S_q(m,L) = S*_q + A_q beta x^ws + c_qm x^w + d_qm x^4, beta = rho (pure), 1+rho (evap).  chi2_P(rho): protocol fit of ln P_n for the pure models with b_pure k^ws = rho*Delta*k^ws subtracted; alpha(rho).
 Result: alpha averaged over exp(-(chi2_S+chi2_P)/2) d rho; also each alone.
 usage: rhojoint.py D pure ev Delta q-list minblock ws w Lmin kmax [S|SK] [-pc=prior sd of c] [-red=dir for S] [-Ls=Lmin of the S fit] [-f=relative strengths of the evaporating models] [-wavg=mean,sd: average over the fast exponent of the S fit with a Gaussian weight] [-iw=prior width of the k^(2-2alpha) term in ln P, 0: free; default .1]
 VERSION saved at 19:08:50 UTC by the file time (an earlier header said 19:12, which was a guess and wrong) (fourth review, finding B1): chi2_P(rho) is taken at a FIXED exponent w = 2 - 2 alpha, self-consistent with the final alpha (as in all other fits). Before, w moved with rho and the determinant terms of the likelihood were missing, which biased b by about +0.05 at d=4.
 The last line gives the scan with moving w and the complete restricted likelihood (determinants included) as a check."""
import sys,os,numpy as np
ar=[a for a in sys.argv[1:] if a[0]!='-' or a[1:2].isdigit() or a[1:2]=='.']; op={a.split('=')[0]:a.split('=')[1] for a in sys.argv[1:] if a[0]=='-' and '=' in a}
D=int(ar[0]); pu=ar[1].split(','); ev=ar[2].split(','); Dl=float(ar[3]); qs=[int(x) for x in ar[4].split(',')]; lb=float(ar[5]); ws=float(ar[6]); w=float(ar[7]); Lm=int(ar[8]); km=float(ar[9]); what=ar[10] if len(ar)>10 else 'S'; pc=float(op.get('-pc',0)); LS=int(op.get('-Ls',0))
sys.path.insert(0,'./src')
old=os.environ.get('REDDIR')
if '-red' in op: os.environ['REDDIR']=op['-red']
from skewjoint import data
rows,y,C=data(D,pu+ev,qs,lb,what,tuple(L for L in (8,12,16,24,32,48,64,96,128,192,256) if L>=LS))
if old: os.environ['REDDIR']=old
else: os.environ.pop('REDDIR',None)
from gls import Data,Fit
Q=sorted({(r[0],r[3]) for r in rows if r[1] in ev}); use=[i for i,r in enumerate(rows) if (r[0],r[3]) in Q]; rows=[rows[i] for i in use]; y=y[use]; Ci=np.linalg.inv(C[np.ix_(use,use)])
FE=[float(v) for v in op['-f'].split(',')] if '-f' in op else [1.]*len(ev); WAV=[float(v) for v in op['-wavg'].split(',')] if '-wavg' in op else None
def chiS(rho,w=w):
    cols=[]; pr=[]; x=np.array([r[0]/r[2] for r in rows]); beta=np.array([rho+FE[ev.index(r[1])] if r[1] in ev else rho for r in rows])
    for q,o in Q:
        I=np.array([float(r[0]==q and r[3]==o) for r in rows]); cols+=[I,I*beta*x**ws]; pr+=[0,0]
        for m in pu+ev:
            J=I*np.array([float(r[1]==m) for r in rows])
            if J.sum(): cols+=[J*x**w,J*x**4]; pr+=[1/pc**2 if pc else 0,1/(5. if o=='S' else 10.)**2]
    A=np.array(cols).T; pr=np.array(pr); N=A.T@Ci@A+np.diag(pr); b=np.linalg.pinv(N,rcond=1e-14)@(A.T@Ci@y); r=y-A@b; return r@Ci@r+(pr*b*b).sum()
X=Data(D,pu,[8,12,16,24,32,48,64,96,128,192,256]); F=Fit(X,X.select(kmax=km,Lmin=Lm)); IW=op.get('-iw','.1'); T=['i2','i4~.05','cw','c4~.3','iw'+('' if float(IW)==0 else '~'+IW),'q~.3','h~.3']; y0=F.yw.copy(); s0=F.run(T,sds=(.0025,.005,.0075,.01,.015,.02,.03,.04,.05,.07))['sd']
def P(rho,w='auto'): F.yw=y0-F.Q@(rho*Dl*F.k**ws); o=F.run(T,w=w,sds=(s0,)); return o['alpha'],o['err'],o['c2'] if w!='auto' else o['reml']
R=np.arange(-2.,2.001,.1); cs=np.array([chiS(r) for r in R]) if not WAV else (lambda G,T:(lambda m:m-2*np.log((G[:,None]*np.exp(-(T-m)/2)).sum(0)/G.sum()))(T.min()))(np.exp(-.5*((np.arange(WAV[0]-2*WAV[1],WAV[0]+2.01*WAV[1],WAV[1]/2)-WAV[0])/WAV[1])**2),np.array([[chiS(r,v) for r in R] for v in np.arange(WAV[0]-2*WAV[1],WAV[0]+2.01*WAV[1],WAV[1]/2)]))
def post(c):
    g=np.exp(-(c-c.min())/2); g/=g.sum(); rm=(g*R).sum(); rs=((g*(R-rm)**2).sum())**.5; am=(g*a).sum(); return rm,rs,am,((g*((a-am)**2+e**2)).sum())**.5
def scan(w): global a,e; q=np.array([P(r,w) for r in R]); a,e=q[:,0],q[:,1]; return q[:,2]
al=F.run(T,sds=(s0,))['alpha']
for _ in range(6): # self-consistent exponent for the final alpha (skewness and powers)
    wp=2-2*al; cp=scan(wp); n=post(cs+cp)[2]; done=abs(n-al)<2e-5; al=n
    if done: break
i0=int(np.argmin(abs(R))); print(f'd={D} pure {pu} ev {ev} Delta={Dl} {what} q={sorted({q for q,_ in Q})} blocks>={lb:g} slow k^{ws} fast x^{w} Lmin {Lm} kmax {km} iw {IW} w {wp:.4f}: alpha(rho=0) {a[i0]:.4f}({e[i0]:.4f}), slope d alpha/d rho {(a[-1]-a[0])/(R[-1]-R[0]):+.4f}')
for n,c in (('S only',cs),('P only',cp),('S and P',cs+cp)): r=post(c); print(f'  {n:8s} rho {r[0]:+.2f}({r[1]:.2f})  b_pure {r[0]*Dl:+.3f}({abs(r[1]*Dl):.3f})  alpha {r[2]:.4f}({r[3]:.4f})  chi2(rho=0)-min {c[i0]-c.min():.1f}  chi2min {c.min():.0f}')
ca=scan('auto'); r=post(cs+ca); print(f'  moving w, full likelihood: rho {r[0]:+.2f}({r[1]:.2f})  b_pure {r[0]*Dl:+.3f}({abs(r[1]*Dl):.3f})  alpha {r[2]:.4f}({r[3]:.4f})')
