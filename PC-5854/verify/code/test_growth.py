"""Check of the asymptotic formula for the principal angular part of r*alphabar on H+ (Theorem B(b)), m > 0, s = -1:
   a(tau) = <S_*, Psi_-(tau, r+, .)> = exp(-i m tau/2) tau^(1/2 - i m) I_0 P(log tau) + O(tau^(1/3) logs),
   P(t) = 1/(2 i nu A_L A_R) sum_n r^n (m/2)^(-i nu(2n+1)) 2^(-al_n) exp(-i pi al_n/2) exp(i nu(2n+1) t)/Gamma(al_n),
   al_n = 3/2 - i m + i nu (2n+1),  r = B_L B_R/(A_L A_R),  A_e, B_e from PC-980 Part II sec. 3 (Whittaker connection coefficients).
The time-domain field comes from evolve.py (independent of the proof). Printed: the ratio a/(formula with I_0 = 1); it must tend to a
constant (= I_0) at a rate not slower than tau^(-1/6).   usage: test_growth.py m N Nl data kmax"""
import sys, functools, mpmath as mp
print=functools.partial(print,flush=True)
from evolve import *
s=-1; m,N,Nl=[int(v) for v in sys.argv[1:4]]; kind=sys.argv[4]; kmax=int(sys.argv[5]); ws=m/2
def level(n):
    L,C=cosmatrix(s,m,n+2); S2=(np.eye(n+2)-C@C)[:n,:n]; A=np.diag((L[:n]+.5)**2)+ws*ws*S2+2*s*ws*C[:n,:n]-2*m*ws*np.eye(n)
    w,V=np.linalg.eigh(A); return w[0],V[:,0]
lam,Sv=level(Nl); nu=mp.sqrt(m*m-mp.mpf(float(lam))); i=mp.mpc(0,1)
def AB(e,sg):                                                       # e=-1: horizon (L), +1: infinity (R); kappa_e = 2 i zeta - e s
    ka=i*m-e*s; return mp.power(-2*i,mp.mpf(1)/2+sg*i*nu-ka)*mp.gamma(-2*sg*i*nu)/mp.gamma(mp.mpf(1)/2-sg*i*nu-ka)
AL,AR,BL,BR=AB(-1,1),AB(1,1),AB(-1,-1),AB(1,-1); r=BL*BR/(AL*AR)
print('m=%d lambda_*-m^2=%.6f nu=%s |r|e^(2 pi nu)=%s, formula cosh ratio=%s'%(m,float(lam)-m*m,mp.nstr(nu,8),mp.nstr(abs(r)*mp.exp(2*mp.pi*nu),8),mp.nstr(mp.cosh(mp.pi*(m-nu))/mp.cosh(mp.pi*(m+nu)),8)))
al=lambda n: mp.mpf(3)/2-i*m+i*nu*(2*n+1)
cn=[r**n*mp.power(mp.mpf(m)/2,-i*nu*(2*n+1))*mp.power(2,-al(n))*mp.exp(-i*mp.pi*al(n)/2)/mp.gamma(al(n))/(2*i*nu*AL*AR) for n in range(60)]
Pf=lambda t: sum(c*mp.exp(i*nu*(2*n+1)*t) for n,c in enumerate(cn))
ts=[mp.pi/nu*k/40 for k in range(40)]; ab=[abs(Pf(t)) for t in ts]; print('|P|: min %.4e max %.4e over one period pi/nu = %.3f in log tau ; |c_1/c_0| = %.3e'%(min(ab),max(ab),mp.pi/nu,abs(cn[1]/cn[0])))
P_=build(s,m,N,Nl); n=P_['n']; U0=data(P_,kind); pw=powers(P_['L'],1.0,kmax); old=None
print('    tau      |a| tau^-1/2      ratio a/formula                 relative change per half octave')
for k in range(3,kmax+1):
    for f in (1.0,1.5):
        if f==1.5 and k==kmax: continue
        U=pw[k]@U0 if f==1.0 else pw[k-1]@(pw[k]@U0)
        tau=2.0**k*f; a=complex(Sv @ U.reshape(2,n,Nl)[0,0]); F=mp.exp(-i*m*tau/2)*mp.power(tau,mp.mpf(1)/2-i*m)*Pf(mp.log(tau)); q=complex(mp.mpc(a)/F)
        print('%7.0f   %.6e   %+.6f %+.6fi     %s'%(tau,abs(a)*tau**-.5,q.real,q.imag,'%.2e'%(abs(q-old)/abs(q)) if old is not None else ''),flush=True); old=q
