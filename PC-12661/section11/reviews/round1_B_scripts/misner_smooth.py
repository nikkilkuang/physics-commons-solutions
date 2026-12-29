import sys; sys.dont_write_bytecode=True; sys.path.insert(0,'/tmp/refB')
import numpy as np, misner_cross as M
# C^infinity profiles: xi=1 for X<=0, xi(1)=0, linear for X>=d;  eta0=0 for X<=0, =1 for X>=e+d
def st(x):
    x=np.clip(x,0,1); out=np.zeros_like(x); i=(x>0)&(x<1); a=np.exp(-1/x[i]); b=np.exp(-1/(1-x[i])); out[i]=a/(a+b); out[x>=1]=1; return out
G=np.linspace(0,1,200001); d,e=0.04,0.12
p1=st(G/d); c1=np.concatenate([[0],np.cumsum((p1[1:]+p1[:-1])/2*np.diff(G))]); n1=c1[-1]
p2=st(G/d)*(1-st((G-e)/d)); c2=np.concatenate([[0],np.cumsum((p2[1:]+p2[:-1])/2*np.diff(G))]); n2=c2[-1]
def prof(X):
    Y=np.clip(X,0,1); ins=(X>0)&(X<1)
    return 1-np.interp(Y,G,c1)/n1, np.where(ins,-np.interp(Y,G,p1)/n1,0.), np.interp(Y,G,c2)/n2, np.where(ins,np.interp(Y,G,p2)/n2,0.)
M.smooth_profiles=prof
w,Rf=0.03,4.1
dd=M.run(240,w,Rf,0.0)
r=np.exp(dd['s']); ex=lambda i:M.Fder(2j/(r[i]*(np.sin(dd['th'])+1j*np.cos(dd['th']))+2j/M.zs),0).real
print('T=0, m=240 grid: max error against exact rho_bar_0 at r1,R0,R: %.1e %.1e %.1e'%tuple(abs(dd['U'][i]-ex(i)).max() for i in (0,np.argmin(abs(r-dd['R0'])),np.argmin(abs(r-dd['R'])))))
for m,T,nper,nr in [(240,2.,12,60),(240,3.,12,60),(240,4.,12,60),(240,6.,12,60),(240,6.,20,100),(480,6.,12,60)]:
    q=M.run(m,w,Rf,T,nper=nper,nr=nr); print('C^inf profile m=%d T=%.1f nper=%d nr=%d: critical points in r>R: %.3f, |Z|/R=%s, min|dZbar/dZ| on r=R %.4f'%(m,T,nper,nr,q['W']/2,', '.join('%.4f'%abs(z) for z in q['cands']) or '-',q['minH']),flush=True)
