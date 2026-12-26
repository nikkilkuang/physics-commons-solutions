import sympy as sp
c, z, t = sp.symbols('c z t', positive=True)
b = 1-2*c; d = c+z; Y = t+z
cdot, zdot = t-c, 2*z-Y*d/b
dot = lambda f: sp.diff(f, c)*cdot + sp.diff(f, z)*zdot
al = sp.Rational(12, 5)
u = al*d/b
lhs = dot(u) - ((4+u)*Y/b - u*(u+3))
rhs = ((al-4)*Y + 2*al*(d+z))/b + al*(al-2)*d**2/b**2
print('Riccati supersolution identity:', sp.simplify(lhs-rhs) == 0)
# with Y <= 3c+z: (al-4)Y + 2al(d+z) >= (al-4)(3c+z)+2al(c+2z) since al-4<0
print('lower bound of numerator at Y=3c+z:', sp.expand((al-4)*(3*c+z)+2*al*(c+2*z)))
B = b + sp.sqrt(b); D = B - d
Ddot = dot(D)
claim = 2*(3*c-t) + (2-(Y+B)/b)*D
print('Buchdahl gap identity:', sp.simplify(Ddot-claim) == 0)
