"""Does J1 at fixed E grow on both sides of the fold, as Lemma 5 requires?  Plain interpolation between the lines of constant Omega1 (Omega2=0), without the global fits of foldline.py and foldsat.py.
   At fixed w=kappa/Omega1 every line of constant Omega1 gives ln(E-J1) and ln E (cubic splines in ln kappa along the line); these values are interpolated in ln E (cubic spline through the lines), only where the
   two lines next to E differ by less than a factor GAP in E.  At fixed E, J1=E-(E-J1) grows where E-J1 falls.
usage: check_monotone.py"""
import sys,warnings; warnings.filterwarnings('ignore'); from tables6 import *; from scipy.interpolate import CubicSpline
def table(R,label,W,ES,gap):
    G={}; L={}
    for t in R:
        for r in R[t]:
            if r['O2']==0: G.setdefault(round(r['O1'],4),[]).append((np.log(r['kap']),np.log(r['delta']+r['J1']),np.log(r['delta']),r['ratio'],r['xi2'],r['S']))
    for o,q in G.items():
        q=sorted(q,key=lambda v:(round(v[0],4),v[4])); q=np.array([v for i,v in enumerate(q) if i==0 or round(v[0],4)>round(q[i-1][0],4)]); q=q[np.r_[True,np.diff(q[:,0])>4e-3]]
        if len(q)>=4 and q[-1,0]-q[0,0]>.1: L[o]=(q[0,0],q[-1,0],CubicSpline(q[:,0],q[:,1:4]))
    print(label+'\nlines used: '+', '.join('%.4g (kappa/Omega1 %.3f–%.3f)'%(o,np.exp(L[o][0])/o,np.exp(L[o][1])/o) for o in sorted(L))); T=np.full((len(ES),len(W),2),np.nan)
    for j,w in enumerate(W):
        p=np.array(sorted((*(L[o][2](np.log(w*o))),o) for o in L if L[o][0]<=np.log(w*o)<=L[o][1]))
        if len(p)<4 or (np.diff(p[:,0])<=0).any(): continue
        s=CubicSpline(p[:,0],p[:,1:3])
        for i,e in enumerate(ES):
            n=int(np.searchsorted(p[:,0],np.log(e)))
            if 0<n<len(p) and p[n,0]-p[n-1,0]<np.log(gap): T[i,j]=s(np.log(e))
    print('| E | κ/Ω₁ from | to | J₁ smallest at κ/Ω₁ | J₁ there | largest later decrease of J₁, cold side | hot side | S/S* at the fold | largest S/S* at this E |'); good=[]
    for i,e in enumerate(ES):
        m=np.isfinite(T[i,:,0]); k=np.where(m)[0]; c=np.split(k,np.where(np.diff(k)>1)[0]+1) if len(k) else [k]; k=max(c,key=len)          # longest interval of kappa/Omega1 without a gap
        if len(k)<8: print('| %g | not enough lines |'%e); continue
        J=e-np.exp(T[i,k,0]); a=int(J.argmin()); q=J[a::-1]; h=J[a:]; dc=(np.maximum.accumulate(q)-q).max()/J[a]; dh=(np.maximum.accumulate(h)-h).max()/J[a]; x=T[i,k,1]; edge=a in (0,len(k)-1)
        print('| %g | %.3f | %.3f | %.3f%s | %.5g | %.1e | %.1e | %.3f | %.3f |'%(e,W[k[0]],W[k[-1]],W[k[a]],' (end of the range)' if edge else '',J[a],dc,dh,x[a],x.max())); good.append((e,W[k[0]],W[k[a]],dc,dh,not edge))
    q=[v for v in good if v[5]]
    if q: print('%s: fold inside the range for E=%s; there J1 grows monotonically on both sides (decrease below 1e-5) for E=%s; coldest kappa/Omega1 %.2f–%.2f\n'%(label,', '.join('%g'%v[0] for v in q),', '.join('%g'%v[0] for v in q if max(v[3],v[4])<1e-5),min(v[1] for v in q),max(v[1] for v in q)))
if __name__=='__main__':
    R,_=ring_rows(); table({t:R[t] for t in R if t not in DS},'rings with one spin',np.exp(np.linspace(np.log(.45),np.log(1.9),300)),[.1,.2,.5,1,2,5,10,20,50,100,150,200,300],3.)
    T,_=sat_rows(); table({t:T[t] for t in T if t not in SDS},'black Saturns',np.exp(np.linspace(np.log(.8),np.log(2.2),300)),[.05,.1,.2,.35,.5,1,2,3.5,5,7,10,15,20,30],5.)
