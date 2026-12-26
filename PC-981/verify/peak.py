"""STEP X8 (rigorous).  Peak curvature on the dispersing side: for every S0 the largest value of |h_r(u,0)| at the box ends of stage N (lower bound from the polynomials
and the error majorants of fate.py) is compared with the bound |h_r(u,0)|<=Nm/L0, L0=kappa r_b, valid after the last cone (dispersal.py).  R(u,0)=-h_r(u,0)^2/2.
All values in units 1/sigma(t=0).   usage: peak.py fate_pos.pkl manifold_Npos.npz dispersal.json out.json"""
import sys,json,pickle,numpy as np
from numpy.polynomial import chebyshev as C
a=sys.argv; res=pickle.load(open(a[1],'rb'))['res']; N=np.load(a[2]); D=json.load(open(a[3])); assert D['ok']; box=N['box']; mu=float(N['mu']); out=[]
for v in res:
    assert v['ok']; best=0.
    for ib,lg in zip(v['boxes'],v['log']):
        a_,b_,t0,t1=box[ib][:4]; assert abs(lg[0]-t1)<1e-9; q,H=N['q_%d'%ib].sum(0),N['H_%d'%ib].sum(0); n,m=np.arange(q.shape[1]),np.arange(H.shape[1])*1.; q0=q@((-1.)**n); z0=H@(-(-1.)**m*m*m*2/1.05); T=np.arange(len(q0)); w=2*(np.array([v["lo"],v["hi"]])-a_)/(b_-a_)-1; wm,h=w.mean(),(w[1]-w[0])/2*(1+1e-9); ev=lambda c,tot:(C.chebval(wm,c),h*(abs(c)*np.arange(len(c))**2).sum()+1e-11*tot)      # |T_l'|<=l^2; 1e-11*(sum of all absolute values): rounding
        (qv,qr),(zv,zr)=ev(q0,abs(q).sum()),ev(z0,(abs(H)@(m*m*2/1.05)).sum()); lo=(abs(zv)-zr-lg[3])/(qv+qr+lg[1]); best=max(best,lo*np.exp(mu*t1)*(1-1e-12))
    later=D['Nm']/(D['kappa']*v['fin']['xb'][0])*np.exp(mu*v['t_end'])*(1+1e-12); out.append((best,later,best/later))
o=np.array(out); ok=bool((o[:,2]>1).all()); print('%d S0-cells: max of |h_r(u,0)| up to the last cone >= %.3f; afterwards <= %.3f; smallest ratio %.3f  %s'%(len(o),o[:,0].min(),o[:,1].max(),o[:,2].min(),'OK' if ok else 'FAILS')); json.dump(dict(ok=ok,peak=float(o[:,0].min()),later=float(o[:,1].max()),ratio=float(o[:,2].min())),open(a[4],'w'),indent=1)
