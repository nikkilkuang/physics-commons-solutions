"""Referee's own first-law integration along stored runs: dPhi=-S dkappa/2pi-J1 dOmega1-J2 dOmega2 on straight legs in (log kappa,log(Omega1-1),Omega2).
Integrand itself is interpolated (Akima / cubic / PCHIP), not log S as in the reviewed code.  Comparison of increments with theirs for every run, and test of
the start value with the flat Smarr relation Phi=(TS+Omega.J)/2 *(1+O(1/Omega1^2))."""
import json,numpy as np,os,collections
from scipy.interpolate import CubicSpline,PchipInterpolator,Akima1DInterpolator
pi=np.pi; D='scratch/review5/solution/data/'
rows={n:json.load(open(D+'rows_%s.json'%n))['rows'] for n in ('rings','saturns')}
P=lambda r:np.array([np.log(r['kap']),np.log(r['O1']-1),r['O2']])
def raw(t):
    L=[json.loads(l) for l in open(D+t+'.jsonl')]; out=[]
    for r in L:
        if out and np.abs(P(r)-P(out[-1])).max()<1e-9: out[-1]=r
        else: out.append(r)
    return out
def legs(X):
    out=[]; i=0
    while i<len(X)-1:
        j=i+1; d=X[j]-X[i]; d=d/np.linalg.norm(d)
        while j+1<len(X):
            e=X[j+1]-X[j]; n=np.linalg.norm(e)
            if n<1e-12 or np.abs(e/n-d).max()>1e-5: break
            j+=1
        out.append((i,j)); i=j
    return out
def integ(L,kind='cubic'):
    X=np.array([P(r) for r in L]); Phi=np.zeros(len(L))
    for i,j in legs(X):
        s=np.linalg.norm(X[i:j+1]-X[i],axis=1); d=(X[j]-X[i])/s[-1]; g=np.array([-(r['S']*r['kap']/(2*pi)*d[0]+r['J1']*(r['O1']-1)*d[1]+r['J2']*d[2]) for r in L[i:j+1]])
        # integrate log-smooth integrand: scale out the leading exponential behaviour by integrating in s with spline of g
        if len(s)==2: inc=np.array([0,(g[0]+g[1])/2*s[1]])
        else:
            f=CubicSpline(s,g) if kind=='cubic' else PchipInterpolator(s,g) if kind=='pchip' else Akima1DInterpolator(s,g); F=f.antiderivative(); inc=F(s)-F(0)
        Phi[i:j+1]=Phi[i]+inc
    return Phi
if __name__=='__main__':
    for n in rows:
        dev=[]; dev2=[]
        for t,R in rows[n].items():
            if len(R)<3: continue
            th=np.array([r['Phi'] for r in R]); a=integ(R,'cubic'); b=integ(R,'pchip'); e=np.abs(a-a[0]-(th-th[0]))/np.abs(th); e2=np.abs(b-b[0]-(th-th[0]))/np.abs(th); dev.append((e.max(),t)); dev2.append((e2.max(),t))
        dev.sort(reverse=True); dev2.sort(reverse=True); print(n,'runs',len(dev),'| increments of Phi along the run, own cubic vs theirs, relative to Phi: median of the run maxima %.1e, worst'%np.median([d[0] for d in dev]),[(t,'%.1e'%e) for e,t in dev[:6]]); print('     pchip: median %.1e, worst'%np.median([d[0] for d in dev2]),[(t,'%.1e'%e) for e,t in dev2[:6]])
    # start value: Phi/((TS+Omega J)/2) -> 1 for Omega1 -> infinity
    for n in rows:
        A=[r for t in rows[n] for r in rows[n][t] if r['O2']==0 and r['O1']>2.2]; y=np.array([r['Phi']/((r['kap']*r['S']/(2*pi)+r['O1']*r['J1'])/2)-1 for r in A]); e=np.array([1/r['O1']**2 for r in A]); w=np.array([r['kap']/r['O1'] for r in A])
        print(n,'flat Smarr test: %d small solutions'%len(A))
        for lo,hi in ((.5,1.0),(1.0,1.4),(1.4,1.8),(1.8,2.5),(2.5,4.),(4.,7.)):
            m=(w>=lo)&(w<hi)
            if m.sum()<4: continue
            B=np.c_[np.ones(m.sum()),e[m],e[m]**2] if m.sum()>6 else np.c_[np.ones(m.sum()),e[m]]; c,res,_,_=np.linalg.lstsq(B,y[m],rcond=None); print('   kappa/Omega1 in [%.1f,%.1f): %3d sol, 1/Omega1^2 %.3f..%.3f, Phi/((TS+OJ)/2)-1 = %s, intercept %.4f slope %.3f'%(lo,hi,m.sum(),e[m].min(),e[m].max(),np.array2string(np.sort(y[m])[[0,-1]],precision=4),c[0],c[1]))
