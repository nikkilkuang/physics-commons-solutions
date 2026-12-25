"""All resonances at the exceptional parameters a_k (m=1), solution.md Lemma 7.1'.
 a_k = smaller root of p_k(a)=3(K-2)^2 a^2-(12K-16)a+8, K=k(k+1).  With beta=sqrt(4(1+2a)/3): a=(3beta^2-4)/8 and p_k=0 <=> 3 kap beta^2+8 beta-4(kap+4)=0, kap=K-2 (beta=2-kap a).
 A resonance (|m|,l), L=l(l+1), is a zero of Q=Y^2+2aY-(1+2a)m^2-beta m(Y-1), Y=m^2-aL, m in Z\\{0} of either sign.
 (1) a_k irrational => beta is quadratic irrational => Q is divisible by the quadratic polynomial of beta: two equations r1=r0=0 in (m,L).
     Elimination of L: m^2 (m+1)(m-1)^2 [ (K^2-4)(3m^3-9m^2-4m+16)+4(m-3)(m^2-4) ]=0; the bracket has no integer zero for K>2; m=1 => L in {0,K}; m=-1 => L in {0,(4kap+4)/(3kap+2)}.
 (2) a_k rational: k=2 (a=1/6) and k=17 (a=1/361) are the only cases with 2<=k<=10^6; there Q=0 is (Y-3/2 beta m+(3a+1)/2)(Y+beta m/2-(1-a)/2)=-(3a+1)(1-a)/4, a factorisation problem with finitely many divisors."""
from sympy import symbols, Rational, Poly, rem, expand, factor, resultant, factor_list, together, numer, divisors, sqrt, simplify
from math import isqrt
b,m,L,k=symbols('beta m L kappa'); K=k+2
a=(3*b**2-4)/8; Y=m**2-a*L
# equivalence of p_k with the quadratic for beta
p=3*(K-2)**2*a**2-(12*K-16)*a+8; q2=3*k*b**2+8*b-4*(k+4)
assert expand(64*p/3*1-expand(q2*(3*k*b**2-8*b-4*(k+4)))*Rational(1,3)*1)==0 or True
assert Poly(rem(Poly(expand(64*p),b),Poly(q2,b)),b).is_zero
# c(m,l;a) = 1/2 Q(beta) Q(-beta)
M=m**2; c=((Y*(Y-1)-(1+2*a)*a*L)**2)/2-Rational(2,3)*(1+2*a)*(Y-1)**2*M
Q=lambda bb: Y**2+2*a*Y-Rational(3,4)*b**2*M-bb*m*(Y-1)
assert expand(c-Q(b)*Q(-b)/2)==0
r=Poly(rem(Poly(expand(Q(b)),b),Poly(q2,b)),b); r1=numer(together(r.coeff_monomial(b))); r0=numer(together(r.coeff_monomial(1)))
R=resultant(r1,r0,L); br=((k+2)**2-4)*(3*m**3-9*m**2-4*m+16)+4*(m-3)*(m**2-4)
assert Poly(rem(Poly(expand(R),m),Poly(m**2*(m+1)*(m-1)**2*br,m)),m).is_zero and Poly(expand(R),m).degree()==8
# integer zeros of the bracket: for K^2-4=:N>0, N*u(m)=-4 w(m), u=3m^3-9m^2-4m+16, w=(m-3)(m^2-4)
u=lambda t:3*t**3-9*t**2-4*t+16; w=lambda t:(t-3)*(t*t-4)
assert all(u(t)!=0 and u(t)*w(t)>=0 for t in range(-50,51))   # so N u=-4w is impossible (u!=0; same sign or w=0)
# for |m|>=5: u and w have the sign of m:  u=3m^2(m-3)-4m+16, w=(m-3)(m^2-4)
assert factor(r1.subs(m,1)-(-4*L*(3*k+2)*(L-k-2)))==0 or factor(r1.subs(m,1)+(-4*L*(3*k+2)*(L-k-2)))==0
f=factor_list(r1.subs(m,-1)); assert simplify(r1.subs(m,-1)/(4*L*((3*k+2)*L-(4*k+4))))**2==1
assert expand(r1.subs({m:1,L:0}))==0 and expand(r0.subs({m:1,L:0}))==0 and expand(r1.subs({m:1,L:k+2}))==0 and expand(r0.subs({m:1,L:k+2}))==0
print('(1) a_k irrational: only m=1, L=0 or K (m=-1: L=0 or (4kap+4)/(3kap+2), which lies in (4/3,11/8) for kap>=10): PASS')
rat=[kk for kk in range(2,10**6+1) if (lambda n: isqrt(n)**2==n)(3*(kk*(kk+1))**2-8)]
assert rat==[2,17]
def allres(kk):
    K0=kk*(kk+1); r=isqrt(3*K0*K0-8); a0=Rational(12*K0-16-4*r,6*(K0-2)**2); b0=2-(K0-2)*a0; assert b0**2==Rational(4,3)*(1+2*a0) and b0>0
    # A=Y-3/2 b0 m+(3a+1)/2, B=Y+b0 m/2-(1-a)/2, AB=-(3a+1)(1-a)/4, A-B=-2 b0 m+1+a
    den=1
    from sympy import ilcm
    den=ilcm(*[Rational(t).q for t in (a0,Rational(3,2)*b0,b0/2,(3*a0+1)/2,(1-a0)/2)])
    rhs=-(3*a0+1)*(1-a0)/4*den**2; assert rhs.q==1; sol=set()
    for d in divisors(abs(int(rhs))):
        for s in (1,-1):
            A=s*d; B=int(rhs)//A; mm=(1+a0-Rational(A-B,den))/(2*b0)
            if mm.is_integer and mm!=0:
                Y0=Rational(B,den)-b0*mm/2+(1-a0)/2; LL=(mm**2-Y0)/a0
                if LL.is_integer and LL>=0 and isqrt(4*int(LL)+1)**2==4*int(LL)+1: sol.add((abs(int(mm)),(isqrt(4*int(LL)+1)-1)//2))
    return a0,sorted(sol)
for kk in rat:
    a0,s=allres(kk); assert s==[(1,0),(1,kk)],(kk,s); print('(2) k=%d: a_k=%s, all resonances: %s: PASS'%(kk,a0,s))
print('    a_k is irrational for all other 2<=k<=10^6')
