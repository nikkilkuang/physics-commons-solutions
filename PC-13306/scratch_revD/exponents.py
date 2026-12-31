"""Referee D: every comparison of powers of delta used in Section 8 (Steps B-D), as inequalities between exponents, for all 0<alpha<=1/6.
Convention: M = delta^(-mu), mu = alpha^2/10 (worst case), T ~ delta^(2 alpha) log(1/delta) (log treated as "strict inequality needed").
Each entry: (name, exponent_of_error, exponent_of_claimed_bound, strict?)  error <= C*bound  iff  e_err >= e_bound  (strict if a log or a constant has to be absorbed)."""
from fractions import Fraction as Fr
import itertools
def table(a):
    mu=a*a/10; R=-a/16; R2=-a/4          # exponents: R=delta^R etc.
    t=[]
    # Step B
    t+= [("B2  T M^2 -> 0", 2*a-2*mu, 0, True)]
    t+= [("B3  M T^(1/3) <= d^(a/2)", 2*a/3-mu, a/2, True), ("B3  d^(1/4) <= d^(a/2)", Fr(1,4), a/2, False), ("B3 T^(1/3)U", 2*a/3, a/2, True)]
    t+= [("B4i  T << d^(4a/3)", 2*a, 4*a/3, True)]
    t+= [("B4iii  d^a <= d^(a/2)", a, a/2, False), ("B4iii M^2 d^(2a) <= d^(a/2)", 2*a-2*mu, a/2, False)]
    t+= [("B4iv  d^(a/2) log <= d^(a/3)", a/2, a/3, True), ("B4iv d^(1/4) <= d^(a/3)", Fr(1,4), a/3, False)]
    t+= [("B4 slope d^(1/3) M^0", Fr(1,3), Fr(1,3), False)]
    t+= [("B5  4R<=R2", R, R2, True), ("B5 R2<=d^(-1/2)", R2, Fr(-1,2), False), ("B5 2R<=d^(-1/4)", R, Fr(-1,4), True), ("B5 2Rd<=d^(2/3)/2", 1+R, Fr(2,3), True)]
    t+= [("B5 d^(a/2)R2 <= d^(a/4)", a/2+R2, a/4, False), ("B5 d^(a/3)<=d^(a/4)", a/3, a/4, False)]
    # Step C(1)
    t+= [("C1 d^a R2^(1-2a) <= d^(a/4)", a+R2*(1-2*a), a/4, False)]
    t+= [("C1 R^-3 <= d^(a^2/2)", -3*R, a*a/2, False), ("C1 d^(a/4)<=d^(a^2/2)", a/4, a*a/2, False), ("C1 R2^(-1/2-2a)<=d^(a^2/2)", -R2*(Fr(1,2)+2*a), a*a/2, False)]
    # C(2)
    t+= [("C2 R2^(-2a) = d^(a^2/2)", -2*a*R2, a*a/2, False), ("C2 R^-4", -4*R, a*a/2, False)]
    # C(3)
    t+= [("C3 near ii  d^(1/2)R^(1-2a) <= d^(1/6)", Fr(1,2)+R*(1-2*a), Fr(1,6), False), ("C3 near ik d^(-1/2)d^(2/3)", Fr(1,6), Fr(1,6), False), ("C3 near ik d^(1/2)R", Fr(1,2)+R, Fr(1,6), False)]
    t+= [("C3 far 1/6>=a", Fr(1,6), a, False), ("C3 far 1/2>=a", Fr(1,2), a, False), ("C3 far 1/3>=a", Fr(1,3), a, False), ("C3 far 2a>=a", 2*a, a, False)]
    t+= [("C3 int |X'|^(-1/2-2a) grows (a<1/4)", Fr(1,2)-2*a, 0, True)]
    # end of claim, divide by M
    t+= [("Claim M d^a <= d^(a^2/2)", a-mu, a*a/2, False), ("Claim M^2 d^(2a) <= d^(a^2/2)", 2*a-2*mu, a*a/2, False)]
    # Step D
    t+= [("D  M^3 d^(a^2/2) = d^(a^2/5)", a*a/2-3*mu, a*a/5, False), ("D  M^3 d^(a^2/2) -> 0", a*a/2-3*mu, 0, True)]
    # Cor
    t+= [("Cor a: d <= 1/Lambda", 1, mu, False), ("Cor a: d^(-3/32) > d^(-a^2/10)", mu, Fr(3,32), None)]
    return t
bad=[]; worst={}
N=600
for j in range(1,N+1):
    a=Fr(j,6*N)
    for nm,e,b,st in table(a):
        if st is None: ok = e<b
        elif st: ok = e>b
        else: ok = e>=b
        if not ok: bad.append((float(a),nm,float(e),float(b)))
        m=float(e-b)
        if nm not in worst or m<worst[nm][0]: worst[nm]=(m,float(a))
print("violations:",len(bad)); print(bad[:5])
for nm,(m,a) in worst.items(): print(f"{nm:48s} min(e_err-e_bound)={m:+.5f} at alpha={a:.4f}")
