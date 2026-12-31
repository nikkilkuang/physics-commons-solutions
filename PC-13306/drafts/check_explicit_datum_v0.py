"""Corollary 8.2(c): two unit circles, bumps b_k delta_k^(3/2) phi((x-x_k)/delta_k), b_k=eps2 2^(-k), x_k=2^(-L k), delta_k=g(x_k), g(x)=2-2 sqrt(1-x^2).
Checks in 60+ digit arithmetic: admissibility (4.2), (Q1)-(Q3) at the base point x_k, and b_k Lambda_k >= 1 (which needs L > 5/alpha^2 and k large).
Printed: x_k; delta_k^(2/3)/(x_k/4) (must be <=1); min of g/delta_k on |x-x_k|<=delta_k^(2/3) (>=2/3); slopes/delta_k^(1/4) (bounded); min gap/delta_k (>=1/2); omega/x_k^(1/2) (bounded); log2(b_k Lambda_k)."""
import mpmath as mp
mp.mp.dps=400
phi=lambda X: (1-X*X)**7*(1+X/2) if abs(X)<1 else mp.mpf(0)
mx=max(abs(phi(mp.mpf(i)/500)) for i in range(-500,501)); ph=lambda X: phi(X)/mx; dph=lambda X: mp.diff(phi,X)/mx if abs(X)<1 else mp.mpf(0)
g=lambda x: 2*x*x/(1+mp.sqrt(1-x*x)); f1p=lambda x: -x/mp.sqrt(1-x*x); f1pp=lambda x: -(1-x*x)**mp.mpf(-1.5)
eps2=mp.mpf(1)/4
for q,L in ((6,181),(6,180),(10,501)):                      # alpha=1/q; 5/alpha^2=5q^2 (exact); L=180 for alpha=1/6 is the excluded borderline case
    al=mp.mpf(1)/q; print(f'alpha=1/{q}  5/alpha^2={5*q*q}  L={L}'+('' if L>5*q*q else '   BORDERLINE, not allowed: b Lambda must stay bounded'))
    for k in (1,5,200,2000):
        mp.mp.dps=max(60,int(float(3*L*k)*0.31)+40) if k<=5 else 60          # enough digits for x_k and x_k +- delta_k ; for large k only the ratios below are needed
        x=mp.mpf(2)**(-L*k); d=g(x); b=eps2*mp.mpf(2)**(-k); h=d**(mp.mpf(2)/3)
        r1=h/(x/4); gmin=min(g(x+h*mp.mpf(i)/50) for i in range(-50,51))/d
        gap=min((g(x+h*mp.mpf(i)/50)+b*d**mp.mpf(1.5)*ph(h*mp.mpf(i)/50/d))/d for i in range(-50,51)); gap=min(gap,1-b*mp.sqrt(d))
        sl=max(abs(f1p(x)),abs(f1p(x))+b*mp.sqrt(d)*abs(dph(mp.mpf(0))))/d**mp.mpf('.25')
        om=2*mp.sqrt(mp.quad(lambda t:f1pp(t)**2,[0,2*x])); Lam=min(d**(-al**2/10),om**mp.mpf(-.25))
        print(f'  k={k:5d} log2 x_k={int(-L*k)}  adm1={mp.nstr(r1,3)}  min g/delta={mp.nstr(gmin,6)}  slope/delta^(1/4)={mp.nstr(sl,3)}  min gap/delta={mp.nstr(gap,6)}  omega/x^(1/2)={mp.nstr(om/mp.sqrt(x),4)}  Lambda=delta^(-a^2/10): {Lam==d**(-al**2/10)}  log2(b Lambda)={mp.nstr(mp.log(b*Lam,2),5)}')
