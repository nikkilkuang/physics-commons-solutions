"""Part A: frame identities, inverse metric, and Maxwell (3.40)-(3.43) => Teukolsky (3.27), s = +1, -1."""
from alg_common import *
g=sp.zeros(4); st2=Sn**2
g[0,0]=(-Dl+st2)/Sg; g[0,3]=g[3,0]=(Dl*st2-st2*(r**2+1))/Sg
g[3,3]=(-Dl*st2**2+st2*(r**2+1)**2)/Sg; g[1,1]=Sg/Dl; g[2,2]=Sg
A=(r**2+1)**2-Dl*Sn**2
gi=sp.zeros(4)
gi[0,0]=-A/Dl/Sg; gi[0,3]=gi[3,0]=-((r**2+1)-Dl)/Dl/Sg; gi[3,3]=(Dl-Sn**2)/(Dl*Sn**2)/Sg; gi[1,1]=Dl/Sg; gi[2,2]=1/Sg
pr=g*gi-sp.eye(4)
chk('A0 inverse metric used in box_g is the inverse of (2.7)',sum(sp.symbols('q%d'%i)*pr[i] for i in range(16)))
chk('A0 -det g = Sigma^2 sin^2',-(g[0,0]*g[3,3]-g[0,3]**2)*g[1,1]*g[2,2]-Sg**2*Sn**2)
chk('A1 e1 + i e2 = D_+/conj(kappa)',Ep(F)-Dp(F)/kapb)
chk('A1 e1 - i e2 = D_-/kappa',Em(F)-Dm(F)/kap)
Q=lambda f:e4(f)*Sg
P3=lambda f:e3(f)*Dl
chk('A2 [Sigma e4, D_+] = 0',Q(Dp(F))-Dp(Q(F)))
chk('A2 [Delta e3, D_-] = 0',P3(Dm(F))-Dm(P3(F)))
cot=C/Sn; q2=sp.sqrt(2)
# (3.40): D_+ U = conj(kappa) sqrt2 kappa^3/(2 Sigma) e3(kappa^-1 Delta ap);  (3.42): Sigma e4 U = Delta kappa^2/sqrt2 (kappa(e1-ie2)+cot)(kappa^-1 ap)
rhsDp=lambda ap:e3(ap*(Dl/kap))*(kapb*q2*kap**3/(2*Sg))
rhsQ=lambda ap:(Em(ap/kap)*kap+ap*(cot/kap))*(Dl*kap**2/q2)
comb=Q(rhsDp(F))-Dp(rhsQ(F)); T=teuk(1,F)
c=sp.simplify((comb.c[(0,2)]/T.c[(0,2)]).subs(Sn,sp.sqrt(1-C**2))); print('    integrability(+) = c * Teukolsky(+), c =',sp.factor(c))
chk('A3 (3.40)+(3.42) => (3.27), s=+1',comb-T*c)
# (3.41): D_- U = kappa sqrt2 kappa Sigma/(2 Delta) e4(kappa^-1 am);  (3.43): Delta e3 U = 2 Sigma kappa^2/(2 sqrt2 Sigma)(conj(kappa)(e1+ie2)+cot)(kappa^-1 am)
rhsDm=lambda am:e4(am/kap)*(kap*q2*kap*Sg/(2*Dl))
rhsP=lambda am:(Ep(am/kap)*kapb+am*(cot/kap))*(kap**2/q2)
comb2=P3(rhsDm(F))-Dm(rhsP(F)); T2=teuk(-1,F)
c2=sp.simplify((comb2.c[(0,2)]/T2.c[(0,2)]).subs(Sn,sp.sqrt(1-C**2))); print('    integrability(-) = c * Teukolsky(-), c =',sp.factor(c2))
chk('A3 (3.41)+(3.43) => (3.27), s=-1',comb2-T2*c2)
print('PART A','ALL PASS' if OK[0] else 'FAILED')
