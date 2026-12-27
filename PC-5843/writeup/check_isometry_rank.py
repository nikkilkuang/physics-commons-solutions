"""Metric scalar invariants of the five-dimensional deformations (44).

The Einstein equation makes both even traces of F/sqrt(3) Ricci invariants.
Evaluate their Jacobian with the squared gradient of the first trace, to
first order in the deformation, at a regular point for arbitrary mode n.
"""
import sympy as sp


def reduced(expr):
    return sp.factor(sp.cancel(expr))


def angular_curl(sigma_coeff, angle_coeff):
    """Rows dr,deta and columns sigma,dvarphi; d sigma = d eta ^ d varphi."""
    return sp.Matrix([[sp.diff(sigma_coeff, r), sp.diff(angle_coeff, r)],
                      [sp.diff(sigma_coeff, eta), sp.diff(angle_coeff, eta) + sigma_coeff]])


r, eta = sp.symbols("r eta", real=True)
n = sp.symbols("n", integer=True, positive=True)
a, b = sp.Rational(5, 17), sp.Rational(8, 17)
d1 = (a*(1+eta) + b*(1-eta))/2
d2 = 1 - (a+b)/2 - 3*(a-b)*eta/2
d3 = 1 - 2*d2 + a*b - a**2 - b**2
G = (1-eta**2)*d1
f = 12*r/(12*r+d2)
slope = 1+4*r
u = b*(1-eta)/(b*(1-eta)+a*(1+eta))
point = {r: sp.Rational(1, 4), eta: 0}
D = sp.diag(f*r*slope, f*G/r)
E = sp.diag(-1/f**2, f/(r*slope), f/(r*G))

magnetic = f*angular_curl(2*r+(1-d1)/2-d3/(48*r), (a-b)*G*(4/d1-1/r)/16)/2
magnetic += angular_curl(-(1+6*r-(a+b)/2)/6, -(a-b)*(1-eta**2)/8)
base_field = sp.Matrix([f.diff(r)/2, f.diff(eta)/2]).row_join(magnetic).applyfunc(reduced)

# d alpha / S^n = Re exp(i*n*theta) (h1+i*dphi1) ^ (h2+i*dphi2).
# Its theta derivative at 0 is minus n times the imaginary part.
h1 = sp.Matrix([a/(2*r*slope), u.diff(eta)/(2*u)])
h2 = sp.Matrix([b/(2*r*slope), -u.diff(eta)/(2*(1-u))])
phi1 = sp.Matrix([[0, a/2, -a*(1+eta)/2]])
phi2 = sp.Matrix([[0, b/2, b*(1-eta)/2]])
variation = (-f*(h1*phi2-h2*phi1)/2).applyfunc(reduced)
P = (D*base_field*E*base_field.T).applyfunc(reduced)
dP = (D*(variation*E*base_field.T+base_field*E*variation.T)).applyfunc(reduced)
I, J = reduced(2*P.trace()), reduced(P.det())
dI = reduced(2*dP.trace())
dJ = reduced((P.adjugate()*dP).trace())


def gradient(expr):
    return sp.Matrix([expr.diff(r), expr.diff(eta)])


grad_I = gradient(I)
K = reduced(grad_I.dot(D*grad_I))
log_S = 2*sp.log(4*r/slope) + 6*sp.log(u) + sp.log(1-u)/2
# Dividing the theta variation by n*S^n leaves this extra n*dlog(S).
dK = 2*grad_I.dot(D*(gradient(dI)+n*dI*gradient(log_S)))
jacobian = sp.Matrix([list(gradient(v))+[q] for v, q in zip((I, J, K), (dI, dJ, dK))])
coefficient = reduced(jacobian.subs(point).det())
expected = -2**35*3**3*5**9*17**2*(27249584*n+71534389)/41**22
assert sp.simplify(coefficient-expected) == 0
print("Jacobian of the three metric scalars, epsilon-linear term divided by n*S^n:", coefficient)
