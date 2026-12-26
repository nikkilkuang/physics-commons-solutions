# Independent exact root count for the headline at e=27, h=u=3 (minimal theory), eq. (1078):
#   e = 4u + 8S - 4 sigma/S - (S^2 - sigma - h)^2,  S > sqrt(sigma),  sigma = 1/T (degree-one cover).
import sympy as sp
S=sp.symbols('S',positive=True)
h=u=3; e=27
def count(T):
    sig=sp.Rational(1)/T
    poly=sp.Poly(sp.expand(S*(4*u+8*S-(S**2-sig-h)**2-e)-4*sig),S)
    rts=[r for r in sp.real_roots(poly) if sp.N(r,30)>sp.sqrt(sig)]
    return len(rts)
for T in [sp.Rational(1,100),sp.Rational(1,50),sp.Rational(1,37),sp.Rational(1,36),sp.Rational(1,35),sp.Rational(1,20),1,10,1000]:
    print('T=',T,' roots S>sqrt(sigma):',count(T))
print('T_h=16/(e+h^2-4u)^2 =',sp.Rational(16,(e+h*h-4*u)**2))
