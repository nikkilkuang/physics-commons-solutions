"""Check the conformal cutoff algebra and the angular correction on a flat torus."""
import numpy as np
import sympy as s

u, Lu, R, S, lap = s.symbols('u Lu R S lap')
# Equation L u = S - (R+6) with L=-8 Delta+R+30.
lhs = -8*lap+R*(1+u)+6*(1+u)**5
remainder = 6*((1+u)**5-1-5*u)
assert s.expand(lhs-(R+6-8*lap+(R+30)*u+remainder)) == 0
assert s.factor(remainder-6*u**2*(10+10*u+5*u**2+u**3)) == 0
r, k, F, psi, delpsi = s.symbols('r k F psi delpsi')
# Quick normalization via radial conformal CH flux and the leading H correction.
radial_e = (1+F/r**3)**4-1
V = s.sqrt(r**2+k)
charge = s.limit(r**2*(-2*V**2*s.diff(radial_e,r)+2*r*radial_e)/4,r,s.oo)
H = (1+F/r**3)**-2 * (2*V/r+4*V*s.diff(1+F/r**3,r)/(1+F/r**3))
assert s.simplify(charge-8*F) == 0
assert s.simplify(s.limit(r**3*(H-2-k/r**2),r,s.oo)+16*F) == 0
print("Symbolic scalar-source decomposition, CH charge 8F, and H coefficient -16F passed.")

# Evaluate exact graph mean curvature by differentiating the divergence formula
# in a conformal end. This test concerns the endpoint calculation only.
# The graph and end functions depend on one angle of a square flat torus.
n = 2048
x = np.arange(n)*2*np.pi/n
f = 0.2 + 0.12*np.cos(x) - 0.08*np.sin(2*x)
fx = -0.12*np.sin(x) - 0.16*np.cos(2*x)
psi = 16*(0.12*np.cos(x)-0.02*np.sin(2*x))
psix = 16*(-0.12*np.sin(x)-0.04*np.cos(2*x))
psixx = 16*(-0.12*np.cos(x)+0.08*np.sin(2*x))
assert np.max(np.abs(-psixx-16*(f-np.mean(f)))) < 1.e-14
last_error = None
for radius in [12.,24.,48.,96.]:
    graph = psi/radius
    gp = psix/radius
    gpp = psixx/radius
    rho = radius*np.exp(graph)
    U = 1+f/rho**3
    W = np.sqrt(1+(gp/rho)**2)
    Hb = 2/W + (gp/rho)**2/W**3 - gpp/rho**2/W + gp**2*gpp/rho**4/W**3
    normalU = (-3*f/rho**3 - gp*fx/rho**5)/W
    H = (Hb+4*normalU/U)/U**2
    b = np.sqrt(np.mean(U**4*rho**2*W))
    mass = (1-np.min(H)**2/4)*b**3/2
    error = abs(mass-8*np.mean(f))
    if last_error is not None:
        assert error < 0.65*last_error
    last_error = error
    print(f"R={radius:.0f}, graph flux proxy={mass:.9f}, CH mass=1.600000000, error={error:.6e}")

# Expand the warped-product graph formula with general curvature and arbitrary
# angular jets. Work with a = 1/R and rho/R so no singular truncated series occur.
a, z, lapz, normz, hessz, gradfz = s.symbols("a z lapz normz hessz gradfz")
def trunc(expr):
    return s.series(expr,a,0,4).removeO().expand()
scale = trunc(s.cosh(a*z)+s.sqrt(1+k*a*a)*s.sinh(a*z))
scale_der = trunc(s.sqrt(1+k*a*a)*s.cosh(a*z)+s.sinh(a*z))
inv = trunc(a/scale)
log_der = trunc(scale_der/scale)
W = trunc(s.sqrt(1+inv**2*a**2*normz))
Hb = trunc(2*log_der/W + log_der*inv**2*a**2*normz/W**3
           - inv**2*a*lapz/W + inv**4*a**3*hessz/W**3)
U = trunc(1+F*inv**3)
normal_U = trunc((-3*F*inv**3*log_der-a*inv**5*gradfz)/W)
Hg = trunc((Hb+4*normal_U/U)/U**2)
assert s.expand(Hg-(2+k*a**2+(-2*k*z-lapz-16*F)*a**3)) == 0
area_ratio = trunc(scale**2*U**4*W)
assert s.expand(area_ratio).coeff(a,1) == 2*z
print("General-curvature graph expansion and zero-mean area-radius cancellation passed.")
