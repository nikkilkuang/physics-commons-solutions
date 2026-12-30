"""Rates of all quantities in Theorems A and B, from the independent time-domain solver evolve.py (numerical support only).
usage: test_rates.py s m N Nl data Tmax      (data: gauss = away from H+, horizon = reaches H+)
A = sum over first/second order commuted terms T,D,angular of |.|^2,  columns:
 E    : majorant of the degenerate energy E^1 of Lemma 9.1 (both halves of the slice), theorem: <= C tau^-2 (logs)
 H0   : |Psi| on H+         s=+1: <= tau^-3/2 (every m);  s=-1: <= tau^1/2 (m!=0), tau^-1 (m=0);  logarithms in all bounds
 H1   : s=+1: |d_x Psi| on H+ <= tau^-1/2 ;  s=-1: |K Psi| on H+ <= tau^-1/2
 dH   : |d_x Psi| on H+ (for s=-1, m=0 it must tend to a constant)
 Flux : int_tau^T |A_1 Psi|^2 on H+ (s=+1: <= tau^-2)
 mid  : |Psi| at r = 2;   I0 : |Psi| at scri+
Resolution limits tau to about N^2/40. The column E, which contains the most derivatives, is the first to fail: with N = 128 it is right up to tau = 512 and wrong at
tau = 1024 for s = -1 (it even grows for m = 0 and m = 2); with N = 180 it is right up to tau = 1024."""
import sys,time
from evolve import *
s,m,N,Nl=[int(v) for v in sys.argv[1:5]]; kind=sys.argv[5]; T=float(sys.argv[6])
t0=time.time(); P=build(s,m,N,Nl); dt=0.5; E1=powers(P['L'],dt,0)[0]; n=P['n']; X=P['X']; D=P['D']; w=P['w']; ell=P['ell']
U=data(P,kind); lam=np.sqrt(ell*(ell+1.)); XD=(X*(1-X))[:,None]
def L2(a): return (np.abs(a)**2).sum(axis=-1)
Lop=P['L']
def quantities(U):
    V=U.reshape(2,n,Nl); psi=V[0]; pt=V[1]; ptt=(Lop@U).reshape(2,n,Nl)[1]
    # first-order set: 1, T, D, angular ; second-order set
    f0=[psi]; f1=[pt,XD*(D@psi),lam*psi]
    f2=[ptt,XD*(D@pt),lam*pt,XD*(D@(XD*(D@psi))),lam*(XD*(D@psi)),lam*lam*psi]
    A2=sum(L2(a) for a in f0+f1+f2)
    dA1=sum(L2(D@a) for a in f0+f1)                                   # d_X of first-order set (X ~ z near both ends)
    KH=sum(L2(b) for b in ([pt+0.5j*m*psi]+[ptt+0.5j*m*pt,XD*(D@(pt+0.5j*m*psi)),lam*(pt+0.5j*m*psi)]))
    KI=sum(L2(b) for b in ([pt]+[ptt,XD*(D@pt),lam*pt]))
    z=np.minimum(X,1-X); left=X<=0.5
    good=A2+dA1
    if s==1: e=np.where(left,A2+dA1,z**2*A2+KI)
    else:    e=np.where(left,z**2*A2+KH,A2+dA1)
    dpsi=D@psi; A1H=sum(L2(a) for a in f0+f1)[0]
    return [ (w*e).sum(), np.sqrt(L2(psi)[0]), np.sqrt(L2(dpsi)[0]) if s==1 else np.sqrt(L2(pt+0.5j*m*psi)[0]), np.sqrt(L2(dpsi)[0]), A1H, np.sqrt(L2(psi)[np.argmin(np.abs(X-0.5))]), np.sqrt(L2(psi)[-1]) ]
steps=int(round(T/dt)); out={}; marks=[2.0**(k/1.0) for k in range(2,40) if 2.0**k<=T]; fl=[]
for q in range(1,steps+1):
    U=E1@U; tau=q*dt
    V=U.reshape(2,n,Nl); psi=V[0]; fl.append((np.abs(psi[0])**2).sum()+(np.abs(V[1][0])**2).sum()+(np.abs(lam*psi[0])**2).sum())
    if any(abs(tau-t)<1e-9 for t in marks): out[tau]=quantities(U)
fl=np.array(fl)*dt
print('s=%+d m=%d N=%d Nl=%d data=%s   (%.0f s)'%(s,m,N,Nl,kind,time.time()-t0))
print('%7s'%'tau'+''.join('%20s'%c for c in ('E','H0','H1','dH','Flux','mid','I0')))
prev=None
for tau in sorted(out):
    v=out[tau]; v[4]=fl[int(round(tau/dt)):].sum()
    if prev: r=[np.log(a/b)/np.log(tau/prev[0]) if a>0 and b>0 else np.nan for a,b in zip(v,prev[1])]
    else: r=[np.nan]*7
    print('%7.0f'%tau+''.join('  %10.3e (%+5.2f)'%(a,b) for a,b in zip(v,r))); prev=(tau,v)
