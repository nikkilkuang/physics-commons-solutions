# (1) exponents in (6.12): each error term = prod of norms; check Hoelder sum = 1 and resulting power of kappa (vol A ~ kappa^3) and m.
from fractions import Fraction as Fr
import numpy as np
L={'chiP6':(Fr(1,6),Fr(1,2)),'chiw6':(Fr(1,6),Fr(0)),'dw2':(Fr(1,2),Fr(0)),'dX2':(Fr(1,2),Fr(1,2)),'dchi2':(Fr(1,2),Fr(1,2))}
terms={'P dphi dw':(['chiP6','dw2'],-1),'phi dw dX':(['dw2','dX2'],0),'chi w dphi divX':(['chiw6','dX2'],-1),'chi^2 w P ddphi':(['chiw6','chiP6'],-2)}
for k,(f,p) in terms.items():
    s=sum(L[a][0] for a in f); v=1-s; print(f'{k:18s} vol exponent {v}  kappa power {p+3*v}  m power {sum(L[a][1] for a in f)}')
print('w dphi dchi        : vol(G.2-G.1)^(1/2)=m^(3/2), total m^2 kappa^-1 ;  main term: m^(1/2)*|dY|, |dY|<=k^-1 k^(3/2)+1 -> kappa^(1/2) for kappa>=c0')
print('dyadic sum  sum_i 2^-i (2^(i+1))^(1/2) =',sum(2.0**-i*2**((i+1)/2) for i in range(200)))
# (2) Section 7(b): 2pi <= L/(q-2) * ( q log+ |S|_q + log 1/L + C_q )  ==> log |S|_q >= pi (1-2/q)/L ; test the chain on random concentrated profiles
rng=np.random.default_rng(0); worst=9
for t in range(20000):
    q=2+10**rng.uniform(-1,1.3); n=40; a=10**rng.uniform(-30,0,n); S=10**rng.uniform(-2,14,n); u=10**rng.uniform(-6,0.3,n)
    a*=12.57/ max(a.sum(),12.57); mu=u*S**2*a; Lam=mu.sum(); E=(mu*np.log1p(S)).sum()
    Sq=(S**q*a).sum(); area=12.57; Cq=np.log(2.0*2**q)+np.log(1+area)
    rhs=Lam/(q-2)*(max(np.log(Sq),0)+np.log(1/Lam)+Cq); worst=min(worst,(rhs-E)/abs(E))
print('Section 7(b) Jensen chain: min (rhs-lhs)/lhs over random samples =',worst,'(must be >=0)')
