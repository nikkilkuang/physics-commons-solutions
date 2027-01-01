"""Point-by-point comparison with arXiv:2401.14830 (values read from the vector figures: src/epsdata.py -> data/lit/chatelain_figs.json) and with Table II of cond-mat/0607747.
Their fugacity is exp(mu1/T): ln xi=mu1/T_c(xi) is solved on our line.  Their order parameters N,P (horizontal minus vertical) are the polarization: y_h=2-x_p, y_t=2-4x_p (AT)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,math,numpy as np
from atdata import DATA,XIALL
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
MU=(-10.,-4.,-2.,-1.,-.4,-.2,0.,.16,.26,.28,.3,.32,.34,.36,.38)      # their chemical potentials, caption of the figure Fig11.eps of the arXiv source (13th figure of the paper); all figure numbers here are the file names of the arXiv source (two lower than the number in the paper).  The positions read from the figure are rounded to the plot grid (step .0025) and are only used to check the assignment
def line():
    """T_c(xi) and x_p(xi) from the reference fits, cubic splines in sqrt(xi); KT end: x_p=1/2 at xi=0 (assumed), T_c(0) from ends7.py; points where the asymptotic x_p is not determined (error >.003: xi=3.5) are not used for x_p"""
    r=[]
    for x in XIALL:
        q=json.load(open(os.path.join(DATA,f'record7/xi_{x:g}.json')))['ref']; r.append((x,q['Tc'],q['xp'][0],q['xp'][1]))
    r=np.array(r); T0=json.load(open(os.path.join(DATA,'record7/ends.json')))['Tc0']['1,x,x^2,x^3,x^4'][0]
    T=CubicSpline(np.sqrt(np.r_[0.,r[:,0]]),np.r_[T0,r[:,1]]); g=r[r[:,3]<.003]; X=CubicSpline(np.sqrt(np.r_[0.,g[:,0]]),np.r_[.5,g[:,2]]); return r,(lambda x:float(T(math.sqrt(x)))),(lambda x:float(X(math.sqrt(x)))),T0
if __name__=='__main__':
    r,T,X,T0=line(); R=json.load(open(os.path.join(DATA,'lit/chatelain_figs.json'))); print('T_c(xi->0) extrapolated: %.4f'%T0)
    F12=R['Fig12']['symbols']; red=[(x,y) for c,t,x,y in F12 if c[0]==1 and x>-10.5 and not(-9.2<x<-8.5)]; gre=[(x,y) for c,t,x,y in F12 if c[1]==1 and not(-9.2<x<-8.5)]
    S=[(tuple(c),t,x,y) for c,t,x,y in R['Fig14']['symbols']]; E=[(tuple(c),x,a,b) for c,x,a,b in R['Fig14']['errors']]; S6=[(tuple(c),t,x,y) for c,t,x,y in R['Fig16']['symbols']]; E6=[(tuple(c),x,a,b) for c,x,a,b in R['Fig16']['errors']]
    S17=[(tuple(c),t,x,y) for c,t,x,y in R['Fig17']['symbols']]
    print('| mu1 | xi | T_c here | T_c CTMRG (dmu/du) | x_p here | x_p=2-y_h CTMRG: N,dmu  P,dmu  N,du  P,du | (2-4x_p)/(2-x_p) here | y_t/y_h CTMRG (same order) |')
    assert len(red)==len(gre)==len(MU) and all(abs(a[0]-m)<.0026 and abs(b[0]-m)<.0026 for a,b,m in zip(red,gre,MU))
    for i,((_,tr),m) in enumerate(zip(red,MU)):
        f=lambda lx: lx-m/T(math.exp(lx)); lx=brentq(f,math.log(1e-9),math.log(3.5)) if f(math.log(1e-9))*f(math.log(3.5))<0 else None
        if lx is None: print('mu1',m,'beyond the last fitted point'); continue
        xi=math.exp(lx); tc=T(xi); xp=X(xi); tg=gre[i][1]; yh=[]
        # Fig 17 lists the points of each set in the order of increasing mu1 (14 of the 15 chemical potentials); identify through T_c in Fig 14
        o=[];o2=[]
        for col,ty,tt in (((1.,0.,0.),'x',tr),((1.,0.,0.),'+',tr),((0.,0.,1.),'x',tg),((0.,0.,1.),'+',tg)):
            c=[(abs(x-tt),x,y) for c_,t_,x,y in S if c_==col and t_==ty and abs(x-tt)<4e-3]
            if c:                       # y_t/y_h from Fig 17: same y_h
                d=min(c); yy=2/(1+d[2]); k=min((abs(y-yy),x) for c_,t_,x,y in S17 if c_==col and t_==ty); o.append('%.3f'%(2-yy)); o2.append('%.3f'%k[1] if k[0]<2e-3 else '–')
            else:                       # not in Fig 14: y_t/y_h at this T_c from Fig 16, y_h from Fig 17 at the same y_t/y_h
                k=[(abs(x-tt),y) for c_,t_,x,y in S6 if c_==col and t_==ty and abs(x-tt)<4e-3]; k=min(k) if k else None; m_=min((abs(x-k[1]),y,x) for c_,t_,x,y in S17 if c_==col and t_==ty) if k else (1,0,0); o.append('%.3f'%(2-m_[1]) if m_[0]<5e-4 else '–'); o2.append('%.3f'%m_[2] if m_[0]<5e-4 else '–')
        print(f"| {m:.2f} | {xi:.4g} | {tc:.5f} | {tr:.4f} / {tg:.4f} | {xp:.4f} | {'  '.join(o)} | {(2-4*xp)/(2-xp):.3f} | {'  '.join(o2)} |")
