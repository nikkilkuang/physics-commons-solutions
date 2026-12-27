"""Verify the two-form and orientation algebra in the sphere-collar obstruction."""
import sympy as s
from itertools import combinations

def skew(entries):
    mat = s.zeros(4)
    for (i,j), val in zip([(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)], entries):
        mat[i,j], mat[j,i] = val,-val
    return mat

def half_wedge(mat):
    return mat[0,1]*mat[2,3]-mat[0,2]*mat[1,3]+mat[0,3]*mat[1,2]

a,b,c,d,e,f = s.symbols('a b c d e f')
form = skew([a,b,c,d,e,f])
e0,e1,e2,e3 = s.eye(4).columnspace()
h2, h3 = e2+d/a*e0-b/a*e1, e3+e/a*e0-c/a*e1
for horiz in (h2,h3):
    assert (form*horiz)[:2] == [0,0]
assert s.simplify((h2.T*form*h3)[0]*a-half_wedge(form)) == 0

# In an oriented orthonormal frame with Z_1=e1, beta=(b,c,d).
lam,delta,t,theta = s.symbols('lambda Delta t theta', real=True)
gnc = skew([1,0,0,-lam*c,-lam*d,-lam*delta])
assert half_wedge(gnc) == -lam*delta

# At positive, negative and zero signed f, directly raise the indices in
# the five-dimensional Hodge star in the (dv,nu,Z1,Z2,Z3) coframe.
signed = s.symbols("signed", real=True)
g5 = s.eye(5)
g5[:2,:2] = s.Matrix([[-signed**2, 1], [1, 0]])
assert g5.det() == -1
spin = s.zeros(5)
spin[1,2], spin[2,1] = 1, -1
spin[3,4], spin[4,3] = -signed, signed
raised = g5.inv()*spin*g5.inv()
for i,j in combinations(range(1,5),2):
    contraction = sum(s.LeviCivita(0,i,j,k,l)*raised[k,l]
                      for k,l in combinations(range(5),2))
    assert s.expand(contraction+signed*spin[i,j]) == 0

# An exact test form on a torus-fiber collar.
# Potential = lambda dt + lambda^2 (cos t dtheta + sin t dphi).
torus = skew([1,2*lam*s.cos(t),2*lam*s.sin(t),
              -lam**2*s.sin(t),lam**2*s.cos(t),0])
assert s.trigsimp(half_wedge(torus)) == -2*lam**3

# On sphere fibers take the globally smooth primitive sin^2(theta) dphi.
sphere = skew([1,0,2*lam*s.sin(theta)**2,0,0,
               2*lam**2*s.sin(theta)*s.cos(theta)])
assert half_wedge(sphere) == 2*lam**2*s.sin(theta)*s.cos(theta)
assert s.integrate(half_wedge(sphere),(theta,0,s.pi)) == 0
print("Normal-plane complement, Gaussian null Pfaffian and both topology/sign controls: exact.")
