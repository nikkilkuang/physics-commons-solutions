"""Symbolic checks for the intrinsic varying-moduli horizon calculation."""
import sympy as s

def check(expr):
    assert s.factor(expr) == 0, expr

# A dot denotes the coefficient of the one-form P in a differential.
sig, phi, A, B, F, alpha = s.symbols("sigma Phi A B F alpha", real=True)
sigma_dot = -phi * sig
A_dot = A*(A - phi) - B**2
F_dot = 2*(A-3*phi/2)*(4-F)
alpha_dot = 2*phi*alpha
B_expr = 2*alpha/(4-F)
B_dot = s.diff(B_expr, alpha)*alpha_dot + s.diff(B_expr, F)*F_dot
check(B_dot - (2*A - phi)*B_expr)
L = A+s.I*B
L_dot = A_dot + s.I*(2*A-phi)*B
check(L_dot - L*(L-phi))
check(sigma_dot/L - sig*L_dot/L**2 + sig)
check(sigma_dot*2*sig*alpha + sig**2*alpha_dot)

# Lowering a scalar index in the physical STU cone.
X, g = s.symbols("X g", positive=True)
C = 2*X**2/3 - 2*X*phi/(3*g)  # (Q^IJ - 2/3 X^I X^J) V_J
X_dot = 3*g*C/2
check(sigma_dot/X - sig*X_dot/X**2 + g*sig)

# Reconstruct the torus Gram matrix with no denominators in x-x0.
m, k, l, x, x0, e = s.symbols("m k l x x0 e", real=True)
t = x-x0
H = sig**3
poly = H-m*t**2/(4*g**2)-k**2/m
F_from_x = 4*poly/H
# e = |N|^2, e*A = m*(x-x0)/(g*sigma^2), e*B = 2*k/sigma^2.
Ae = m*t/(g*sig**2)
Be = 2*k/sig**2
check((Ae**2+Be**2)*sig**2/(4-F_from_x) - m/sig*sig**2)
# In the (N,Y) basis the Gram matrix is diag(e, e*F/4).
basis = s.Matrix([[-A,-B],[B,-A]]) * sig
gram = basis*s.diag(e,e*F/4)*basis.T
coords = s.diag(-1,-2*g/m)
gram = (coords*gram*coords).subs({A:Ae/e, B:Be/e})
gram = gram.subs({e:4-F_from_x, F:F_from_x}, simultaneous=True)
expected = s.Matrix([[m*sig-k**2/sig**2, -k*t/sig**2],
                     [-k*t/sig**2, 4*g**2*sig/m-t**2/sig**2]])
for residual in gram-expected:
    check(residual)
E = 4*g**2*poly/sig
check(expected.det()-E)

# The spatial Maxwell field in the oriented (x,y,z) frame.
# Its dual vector is grad X^I + X^I h - 2g (X^I)^2 Z.
d, sp = s.symbols("d sigma_prime", real=True)
XI = sig/(x+d)
XI_prime = sp/(x+d)-sig/(x+d)**2
Z = s.Matrix([-E, t/sig, -k/sig])/(2*g*sig)
h = s.Matrix([-sp*E,1,0])/sig
dual = s.Matrix([E*XI_prime,0,0])+XI*h-2*g*XI**2*Z
for residual in dual-s.Matrix([0,(d+x0)/(x+d)**2,k/(x+d)**2]):
    check(residual)
# Vol = dx^dy^dz. Dual vector components give F_xy=dual_z, F_xz=-dual_y.
check(dual[2]+s.diff(k/(x+d),x))
check(-dual[1]+s.diff(t/(x+d),x))

# At a root, the orbit metric is the square of the indicated one-form.
rod = s.Matrix([m*t/(2*g),-2*g*k/m])
for residual in (sig**2*expected-rod*rod.T).subs(sig**3, m*t**2/(4*g**2)+k**2/m).applyfunc(s.expand):
    # Expand first in case a product still contains the cube of sigma.
    check(s.expand(residual).subs(sig**3,m*t**2/(4*g**2)+k**2/m))

# Static branch. The squared slope of |U| is |dx|^2 (d|U|/dx)^2.
p, dp = s.symbols("poly poly_prime", positive=True)
usq = m*p/sig**2
slope_sq = (4*g**2*p/sig)*(s.diff(usq,p)*dp+s.diff(usq,sig)*sp)**2/(4*usq)
check(s.limit(slope_sq,p,0) - g**2*m*dp**2/sig**3)
r1,r2,r3 = s.symbols("r1 r2 r3")
cubic = (x-r1)*(x-r2)*(x-r3)
check(s.diff(cubic,x).subs(x,r2)/s.diff(cubic,x).subs(x,r1) + (r3-r2)/(r3-r1))
print("Horizon identities, Gram matrix, fluxes, endpoint slopes and cubic root ratio: exact.")

# On a minimal horizon, rotate the unit frame so Z=e3. This proves
# the uniform gradient estimate also where N tends to zero together with Delta.
n1, n2, n3, Delta = s.symbols("n1 n2 n3 Delta", real=True)
zu = s.Matrix([0,0,1])
nv = s.Matrix([n1,n2,n3])
nsq = nv.dot(nv)
numerator = Delta*zu.cross(nv)-nsq*zu+nv.dot(zu)*nv
check(numerator.dot(numerator) - (Delta**2 + nsq)*(nsq-nv.dot(zu)**2))

# In the round, constant-scalar example compare the horizontal and
# Hopf-direction metric coefficients in the original homogeneous metric.
scale, g0, alpha0, phi0, volume = s.symbols("scale g0 alpha0 phi0 volume", positive=True)
scalars = [scale,scale,4*scale]
L0 = sum(scalars)**2 - 4*sum(scalars[i]*scalars[(i+1)%3] for i in range(3))
assert L0 == 0
base_coeff = 1/(alpha0**2+g0**2*L0)
fiber_coeff = (alpha0/(alpha0**2+g0**2*L0))**2
check(base_coeff-fiber_coeff)
radius = 2*s.sqrt(base_coeff)
first_eigenvalue = 4/radius**2
integral = phi0*volume
hodge_bound = 3*s.sqrt(first_eigenvalue)*integral/(s.sqrt(volume)*3*phi0*s.sqrt(volume))
check(hodge_bound-alpha0)
q, ell = s.symbols("q ell", positive=True)
mu = [4*q, 4*q, q]
pair_mu = sum(mu[i]*mu[(i+1)%3] for i in range(3))
check(4*s.prod(mu)*(sum(mu)+ell**2)-pair_mu**2 - 64*q**3*ell**2)
charges = [value/4 for value in mu]
hprod = s.prod(charges)
hpair = sum(charges[i]*charges[(i+1)%3] for i in range(3))
check(((1+4*sum(charges))*hprod-hpair**2)/hprod**s.Rational(2,3)
      - hprod**s.Rational(1,3))
print("Minimal electric gradient and sharp maximum/minimum estimates on regular global-AdS black holes: exact.")
