#!/usr/bin/env python3
"""forecast for skewtraj.py: error of rho when run sets are added or improved. Fake sets copy the relative covariance of an existing set (same q) with a factor on the errors; data are replaced by the model with rho=-.4 (truth).
 usage: skewfc.py D pure ev q-list minblock ws w S|SK 'model:L:from_model:from_L:factor,...' [...]"""
import sys,numpy as np; sys.path.insert(0,'./src'); from skewjoint import data
TR=float(([x[4:] for x in sys.argv if x[:4]=='-tr=']+['-.4'])[0]); RR=float(([x[3:] for x in sys.argv if x[:3]=='-r=']+['.18'])[0]); a=[x for x in sys.argv[1:] if x[:3]!='-r=' and x[:4]!='-tr=']; D=int(a[0]); pu=a[1].split(','); ev=a[2].split(','); qs=[int(x) for x in a[3].split(',')]; lb=float(a[4]); ws=float(a[5]); w=float(a[6]); what=a[7]
rows0,y0,C0=data(D,pu+ev,qs,lb,what)
def build(spec):
    rows=list(rows0); Cs=C0.copy(); 
    for s in [x for x in spec.split(',') if x]:
        m,L,fm,fL,f=s.split(':'); L=int(L); fL=int(fL); f=float(f); ix=[i for i,r in enumerate(rows0) if r[1]==fm and r[2]==fL and L%r[0]==0 and L/r[0]>=lb]; blk=C0[np.ix_(ix,ix)]*f*f
        old=[i for i,r in enumerate(rows) if r[1]==m and r[2]==L]
        keep=[i for i in range(len(rows)) if i not in old]; Cs=Cs[np.ix_(keep,keep)]; rows=[rows[i] for i in keep]
        n=len(rows); N=np.zeros((n+len(ix),)*2); N[:n,:n]=Cs; N[n:,n:]=blk; Cs=N; rows+=[(rows0[i][0],m,L,rows0[i][3]) for i in ix]
    return rows,Cs
def err(spec,ph,wfast=(w,),free2=False):
    rows,C=build(spec); evs=[e for e in dict.fromkeys(r[1] for r in rows) if 'e' in e]; pus=[e for e in dict.fromkeys(r[1] for r in rows) if 'e' not in e]; Q=sorted({(r[0],r[3]) for r in rows if r[1] in evs}); u=[i for i,r in enumerate(rows) if (r[0],r[3]) in Q]; rows=[rows[i] for i in u]; Ci=np.linalg.inv(C[np.ix_(u,u)])
    x=np.array([r[0]/r[2] for r in rows]); cols=[]; pr=[]; tr=TR; drho=np.zeros(len(rows)); rA={}
    for q,o in Q:
        I=np.array([float(r[0]==q and r[3]==o) for r in rows]); cols.append(I); pr.append(0); S=-.52 if o=='S' else .8; r_=RR*S*(2*np.pi/q)**ws; r_=r_ if o=='S' else 2*r_
        for j,e in enumerate(evs): # own strength per ev model: first fixed (defines rho), others free
            Ie=I*np.array([float(r[1]==e) for r in rows]);
        bet=np.array([1+tr if r[1] in evs else tr for r in rows]); cols.append(I*bet*x**ws); pr.append(0); drho+=r_*I*x**ws
        for m in pus+evs:
            J=I*np.array([float(r[1]==m) for r in rows])
            if J.sum()==0: continue
            for p in wfast: cols.append(J*x**p); pr.append(0)
            if free2: cols.append(J*x**2); pr.append(1/.5**2)
            cols.append(J*x**4); pr.append(1/(5. if o=='S' else 10.)**2)
    A=np.array([drho]+cols).T; F=A.T@Ci@A+np.diag([0]+pr); sc=np.sqrt(np.diag(F)); return (np.linalg.pinv(F/np.outer(sc,sc),rcond=1e-13)/np.outer(sc,sc))[0,0]**.5
for spec in a[8:]: print(f"  {spec or 'present data':75s} error of rho {err(spec,0):.3f};  with an x^2 term (prior .5) {err(spec,0,free2=True):.3f}")
