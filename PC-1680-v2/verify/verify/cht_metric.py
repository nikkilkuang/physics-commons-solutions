"""Chen-Hong-Teo unbalanced doubly spinning ring (arXiv:1108.1849, Eqs. (3.1)-(3.4)), exact sympy pieces.
Parameters m=mu, n=nu, l=lambda, scale varkappa = 1.  Naming here follows PS / our text: phi = ring angle (their psi),
psi = polar angle of S^2 (their phi).  r1, r2, r3 are the square roots appearing in omega_phi, omega_psi and J."""
import sympy as sp
x, y, m, n, l = sp.symbols('x y m n l')
Ph = 1-l*m-l*n+m*n
Ps = m-l*n+m*n-l*m**2
Xi = m+l*n-m*n-l*m**2
def Gf(a): return (1-a**2)*(1+m*a)*(1+n*a)
def Hf(a, b):
    return (Ph*Ps+n*(l-m)*(1+l)*Ph+n*Ps*Xi*a**2*b**2+n*(m+n)*(l-m)*(1-l*m)*(1-l*m*a**2*b**2)
            + l*(m+n)*(1-l*m-n*(l-m)*a*b)*((1-l*m)*a+n*(l-m)*b))
# omega_ring = (m+n)/H(y,x) * R1 * (1+y) * o_ring,   R1^2 = 2 l (l-m)(1+l)(1-l m) Ph Xi/((1-l)(1-m n) Ps)
o_ring = Ph*(1+n*x**2*y)+n*(1-m)*(1+l*x-x*y*(x+l))
R1sq = 2*l*(l-m)*(1+l)*(1-l*m)*Ph*Xi/((1-l)*(1-m*n)*Ps)
# omega_pol = (m+n)/H(y,x) * R2 * (1-x^2) y,         R2^2 = 2 n l (1-l^2) Ph Ps Xi/(1-m n)
R2sq = 2*n*l*(1-l**2)*Ph*Ps*Xi/(1-m*n)
# J = 2 (m+n) R3 (1-x^2)(1-y^2)/((1-m n) Ph (x-y)) * jj,   R3^2 = n (l-m)(1-l m)
R3sq = n*(l-m)*(1-l*m)
jj = (Ph*Ps+n*(l-m)*(1+l)*Ph-n*Ps*Xi*x*y+n*(m+n)*(l-m)*(1-l*m)*(1+l*x+l*y+l*m*x*y))
# R1 R2 = 2 l (1+l) n^{1/2} ... : R1*R2 = r12 * R3 with
r12 = 2*l*(1+l)*Ph*Xi/(1-m*n)
def Fnum(a, b):   # F(a,b) = 2/(m n (1-m n) Ph (a-b)^2) * Fnum(a,b)
    B0 = Ps+n*(l-m)*(1+n)
    t1 = Gf(a)*(b**2-1)*(m*(1-l**2)*B0**2-(m+n)*(1-l*m)*(1+n*b)*(Ps*Xi-l*m*(l-m)*B0))
    t2 = n*Gf(b)*((l-m)*(1-l*m)*(l*(m+n)**2*(1-l*m)+B0*(m+n-m*n*a)*a)
                  + (Ps*Xi+l*m*Ph*(Ph-1)*(Ph-Ps+Xi))*(1+(m+n)*a)*a**2
                  + m*n*Ph*(Ps*Xi-l*m*(m+n)*(l-m)*(1-l*m))*a**4)
    return t1+t2
Fpref = 2/(m*n*(1-m*n)*Ph)           # over (x-y)^2
Lampref = 2*(1-m)**2*(1-n)/((1-l)*(1-m*n)*Ph*Ps)   # Lambda = Lampref * H(x,y)/(x-y)^2
# closed forms quoted by CHT (varkappa = 1)
kap2 = ((m-n)*(1-l)*(1+m)/(4*(m+n)*(1-m)*Xi))**2*2*(1-m*n)*Ph*Ps/(l*(1+l)*(1-n))
Om_ring2 = (l-m)*(1-l)*(1-l*m)*(1-m*n)*Ps/(2*l*(1+l)*Ph*Xi)/(1-m)**2
Om_pol2 = ((1+m)/(m+n))**2*n*(1-l)*(1-m*n)*Ps/(2*l*(1+l)*Ph*Xi)
kE2 = ((1+m)/(1-m))**2*(1-l)*(1+n)*Ps/((1+l)*(1-n)*Xi)
