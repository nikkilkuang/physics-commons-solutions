# Written by the separate review agent (Claude Code, Claude Opus 5.5) during the deep review of PC-3937, not by the solver.
# Unchanged from the review except for these two comment lines. Exact SymPy checks of identities on the critical path.
# Independent symbolic checks of the algebra on the critical path of PC-003937 solution.md.
import sympy as s
k, a, r, h, m, w, T, f, fb, c, K, A = s.symbols('k a r h m w T f fbar c K A', real=True)

# (A) D(h,r) is the Hawking mass of a CMC surface; D_r = r^2 C/2, D_h = -h r^3/4
p = 1 - h**2/4
D = (k*r + p*r**3)/2
C = 3*p + k/r**2
assert s.simplify(s.diff(D, r) - r**2*C/2) == 0
assert s.simplify(s.diff(D, h) + h*r**3/4) == 0
# with r' >= h r/(2c), c <= C:  dD/dh >= (h r^3/4)(C/c - 1)
cc = s.symbols('cc', positive=True)
assert s.simplify(s.diff(D, r)*h*r/(2*cc) + s.diff(D, h) - h*r**3/4*(C/cc - 1)) == 0
# C(h,r) nondecreasing in r iff k<=0
assert s.simplify(s.diff(C, r) + 2*k/r**3) == 0

# (B) Conformal identity (12): U^5(R~+6) for g~=U^4 g_L, with (11)
u, lap, d, X = s.symbols('u lap d X')     # X = chi(R_g+6)
RgL = d - 6 + X                           # definition of d_L
lap_u = (d + 24*u + d*u)/8                # from (11): -8 lap u + 24u + d u = -d
lhs = -8*lap_u + RgL*(1+u) + 6*(1+u)**5
assert s.expand(lhs - (X*(1+u) + 6*((1+u)**5 - 1 - 5*u))) == 0

# (C) Kottler CH flux (9) gives m; conformal end gives 8 fbar; slice H expansion
V = s.sqrt(r**2 + k)
eps = 2*m/r**3   # e(ds,ds) for Kottler to leading order (b-orthonormal)
# integrand 2 r eps * r^2 (area) -> 4 m ; flux = 4 w m
assert s.limit(2*r*eps*r**2, r, s.oo) == 4*m
U = 1 + f/r**3
phi = U**4 - 1
integrand = -2*V*(V*s.diff(phi, r)) + 2*r*phi      # d/ds = V d/dr, dV/ds = r
assert s.simplify(s.limit(integrand*r**2, r, s.oo) - 32*f) == 0   # -> 4 w m0 = 32 w fbar
H = U**-2*(2*V/r + 4*V*s.diff(U, r)/U)
assert s.simplify(s.limit(r**3*(H - 2 - k/r**2), r, s.oo) + 16*f) == 0
# D(H_+, b) -> 8 fbar when H_+ = 2 + k/T^2 - 16 fbar/T^3 and b = T + O(1/T)
q = s.symbols('q')
Hp = 2 + k/T**2 - 16*fb/T**3
b = T + q/T
Dlim = s.limit(((k*b + (1 - Hp**2/4)*b**3)/2), T, s.oo)
assert s.simplify(Dlim - 8*fb) == 0

# (D) Why k=1 fails at the outer barrier: C(H_+(T), T) ~ -2/T^2 for k=1, +2/T^2 for k=-1
Cb = (3*(1 - Hp**2/4) + k/T**2)
print('C(H_+,b) leading:', s.limit(Cb*T**2, T, s.oo))   # = -2k

# (E) Section 5: choice of c, boundary terms and final limit
kap = (k + 3*a**2)/(2*a)
cval = 2/(3*(3 + k/a**2))
Sig = w*a**2
inner = cval*kap*(-s.Rational(2, 3)*Sig + cval*(3*Sig + k*w))   # integrated inner flux of C(W,.)
assert s.simplify(inner) == 0
lim = -w*(k*a + a**3)/2/3 + (s.Rational(1, 3) - cval)*kap*Sig
assert s.simplify(lim) == 0
assert s.simplify(cval*kap - a/3) == 0
# completing the square in (20): with I1 = int V|C|^2 = -(2/3)J - P, P = int V H u_n^2, J = int V u_n, Q = int V/H
J, P, Q, Om = s.symbols('J P Q Om')
I1 = -s.Rational(2, 3)*J - P
sq = P + s.Rational(4, 3)*J + s.Rational(4, 9)*Q
lhs20 = s.Rational(3, 2)*(I1 + sq)
rhs20 = s.Rational(2, 3)*Q - Om - cval*kap*Sig   # with -J = Om + c kappa |Sigma|
assert s.simplify(lhs20.subs(J, -Om - cval*kap*Sig) - rhs20) == 0
# K_Sigma from c(3+K)=2/3
assert s.simplify(s.solve(s.Eq(cval*(3 + K), s.Rational(2, 3)), K)[0] - k/a**2) == 0

# (F) Section 6: warped product ds^2 + r(s)^2 h0, K(h0)=k, R=-6 -> first integral
sv = s.symbols('s')
rr = s.Function('r')(sv)
Rw = -4*rr.diff(sv, 2)/rr + 2*(k - rr.diff(sv)**2)/rr**2
eq = s.simplify(-(Rw + 6)*rr**2/2)    # = 2 r r'' + r'^2 - k - 3 r^2
Iint = rr*(k + rr**2 - rr.diff(sv)**2)/2
dI = s.diff(Iint, sv)
r2 = s.solve(s.Eq(eq, 0), rr.diff(sv, 2))[0]
assert s.simplify(dI.subs(rr.diff(sv, 2), r2)) == 0
# Kottler (19): 2V/H - dV/dn = -m/r^2 on slices
fK = r**2 + k - 2*m/r
VK = s.sqrt(fK); HK = 2*s.sqrt(fK)/r; dVn = s.sqrt(fK)*s.diff(VK, r)
assert s.simplify(2*VK/HK - dVn + m/r**2) == 0
# hyperbolic infimum
F = (k*a + a**3)/2
assert s.simplify(F.subs({k: -1, a: 1/s.sqrt(3)}) + 1/(3*s.sqrt(3))) == 0
print('all identity checks passed')
