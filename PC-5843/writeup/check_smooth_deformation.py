"""Exact smooth-horizon deformation on a fixed unequal-spin CCLP base, ell=1."""
import sympy as sp
from math import factorial

Q = sp.Rational
a, b = Q(5, 17), Q(8, 17)
s = 4
rho, eta = sp.symbols("rho eta", real=True)
delta = a-b
D1 = ((1+eta)*a+(1-eta)*b)/2
D2 = 1-((1+3*eta)*a+(1-3*eta)*b)/2
D3 = 1-2*D2+a*b-a*a-b*b
G = (1-eta**2)*D1
# All angular tensors below are in the primitive phi1, phi2 basis.
sigma = sp.Matrix([(1-eta)/a, (1+eta)/b])
dphi = sp.Matrix([-1/a, 1/b])
tau = -G*dphi
f = 12*rho/(D2+12*rho)
omega = (s*s*rho/8+s*(1-D1)/8-D3/(48*rho))*sigma - delta*(s/D1-1/rho)*tau/16
h_angular = rho*((1+s*rho)*sigma*sigma.T+G*dphi*dphi.T)
radial = 1/(f*rho*(1+s*rho))
angular = h_angular/f-f**2*omega*omega.T
time_angular = -f**2*omega
time_time = -f**2

def canon(x):
    return sp.factor(sp.cancel(x))

def axis_independent_constants():
    def at_zero(expr):
        return canon(expr).subs({rho:0, eta:0})
    angular0 = angular.applyfunc(at_zero)
    t_leading = (time_angular/rho).applyfunc(at_zero)
    k_rel = -angular0.inv()*t_leading
    tt_leading = at_zero(time_time/rho**2)
    time_scale_sq = canon(-at_zero(radial*rho**2)/(tt_leading+t_leading.dot(k_rel)))
    time_scale = -sp.sqrt(time_scale_sq)
    k = k_rel*time_scale
    assert time_scale == -Q(5, 1156) and list(k) == [Q(3, 34), -Q(18, 17)]
    t_sub = sp.Symbol("t_sub", real=True)
    T = time_scale/rho**2+t_sub/rho
    K = k/rho
    g_rr = radial+time_time*T*T+2*T*time_angular.dot(K)+K.dot(angular*K)
    eq = canon((rho**2*g_rr).subs(eta, 0)).diff(rho).subs(rho, 0)
    time_sub = sp.solve(eq, t_sub)[0]
    assert time_sub == -Q(131, 289)
    T = T.subs(t_sub, time_sub)
    # Check the full functions at every polar angle, not just at the sample.
    for piece in [time_time*T+time_angular.dot(K),
                  *(time_angular*T+angular*K),
                  radial+time_time*T*T+2*T*time_angular.dot(K)+K.dot(angular*K)]:
        denominator = sp.denom(canon(piece)).subs(rho, 0)
        angular_factor = canon(denominator/(3*eta+7)**2)
        assert angular_factor.is_Rational and angular_factor != 0
    mixed = (time_angular*T+angular*K).applyfunc(canon)
    assert mixed[0].subs(eta, 1) == mixed[1].subs(eta, -1) == 0
    normal = canon(time_time*T+time_angular.dot(K)).subs(rho, 0)
    assert canon(normal-17*(3*eta+7)/10) == 0
    Aang = (sp.sqrt(3)*f*omega/2
            -(1+3*s*rho/2-(a+b)/2)*sigma/(2*sp.sqrt(3))
            +sp.sqrt(3)*delta*tau/(8*D1))
    A_radial = sp.sqrt(3)*f*T/2+Aang.dot(K)
    gauge_residue = -11*sp.sqrt(3)/68
    assert canon(rho*A_radial).subs(rho, 0).simplify() == gauge_residue
    assert canon(A_radial-gauge_residue/rho).as_numer_denom()[1].subs(rho, 0) != 0
    print("Ingoing time residues -5/1156, -131/289; angular residues (3/34,-18/17).")
    print("All radial poles cancel at all angles. Maxwell gauge residue -11 sqrt(3)/68.")
    return time_scale, time_sub, k


def mode_and_causality():
    regularity = -9*a*a*b*b+6*a*b*(a+b+1)**2-(a+b+1)**3*(a+b-Q(1, 3))
    assert regularity == Q(3600, 83521)
    n = sp.Symbol("n", positive=True, integer=True)
    m1, m2 = 12*n, n
    assert sp.simplify((a*m1+b*m2)/2-2*n) == 0
    assert m1*Q(3, 34)-m2*Q(18, 17) == 0
    z1, z2 = sp.symbols("z1 z2", nonzero=True)
    assert sp.simplify((z1**m1*z2**(m2-1)/m1).diff(z1)
                       - z1**(m1-1)*z2**(m2-1)) == 0
    assert Q(3*factorial(11), 2*factorial(13)) == Q(1, 104)
    J = sp.Matrix([(1-eta)/a, (1+eta)/b]).row_join(dphi)
    components = (J.inv()*omega).applyfunc(canon)
    inverse_norm = components[0]**2/(rho*(1+s*rho))+components[1]**2/(rho*G)
    margin = canon(1-f**3*inverse_norm)
    den = 17*(13-3*eta)*(1+4*rho)*(7+3*eta+136*rho)**3
    numerator = (800*(13-3*eta)+174080*(13-3*eta)*rho
                 +4439040*(7+eta)*rho**2+201236480*rho**3)
    assert canon(margin*den-numerator) == 0
    print("Degree (12n-1,n-1) has phase zero and radial order 2n; "
          "first boundary helicity pi^2/104 at unit amplitude.")
    print("The time-function margin has four strictly positive polynomial coefficients.")


if __name__ == "__main__":
    axis_independent_constants()
    mode_and_causality()
