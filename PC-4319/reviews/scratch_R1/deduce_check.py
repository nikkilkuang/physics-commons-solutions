"""Referee R1: the reductions in Step 2 of Prop 4.6, starting from (4.6) verified in modes_check.py (M=1)."""
import sympy as sp
r = sp.Symbol('r', positive=True); L = sp.Symbol('L')
f = 1-2/r; fp = sp.diff(f, r)
A, B, J, a, b, I = [sp.Function(n)(r) for n in 'A B J a b I'.split()]
def Ett(J, B, L): return f*sp.diff(J, r, 2) + (3*f/r+fp/2)*sp.diff(J, r) - (L-2)/(2*r**2)*J - f/r*sp.diff(B, r) - (f/r**2+fp/r+L/(2*r**2))*B
def Err(A, J, B, L): return 2*f/r*sp.diff(A, r) - L/r**2*A + (f/r+fp/2)*sp.diff(J, r) - (L-2)/(2*r**2)*J - (f/r**2+fp/r)*B
def Ert(A, B, J): return -sp.diff(A, r) + (1/r-fp/(2*f))*A + (1/(2*r)+fp/(4*f))*B - sp.diff(J, r)/2
print('== l>=2 even')
Jp = sp.diff(B, r) + fp/f*B
print('E_rtheta with A=-B/2, J\'=..:', sp.simplify(Ert(-B/2, B, J).subs(sp.diff(J, r), Jp)))
Jsol = (r**2*fp*sp.diff(B, r) + (L-2*f+r**2*fp**2/f)*B)/(L-2)
res = Err(-B/2, J, B, L).subs(sp.diff(J, r), Jp).subs(J, Jsol)
print('E_rr -> J formula residual:', sp.simplify(res))
e = Ett(J, B, L)
e = e.subs(sp.diff(J, r, 2), sp.diff(Jp, r)).subs(sp.diff(J, r), Jp).subs(J, Jsol).doit()
claim = f/r**2*sp.diff(r**2*f*sp.diff(B, r), r) - (L*f/r**2 + fp**2)*B
rat = sp.simplify(sp.expand(e)/1)
print('E_tt - claim*factor :', [sp.simplify(sp.expand(e*f_ - claim)) for f_ in (1, f, 2, 2*f)])
# compatibility condition: d/dr Jsol = Jp mod ODE
B2 = sp.solve(claim, sp.diff(B, r, 2))[0]
comp = sp.diff(Jsol, r) - Jp
print('compatibility (Bianchi) d/dr J - J\' mod ODE:', sp.simplify(comp.subs(sp.diff(B, r, 2), B2)))
print('== l=1 even')
Bsol = sp.solve(Ert(A, B, sp.Integer(0)), B)[0]
print('coefficient of B in E_rtheta:', sp.factor(sp.simplify(1/(2*r)+fp/(4*f))))
e = sp.simplify(Err(A, sp.Integer(0), Bsol, 2))
print('E_rr (J=0,L=2) =', sp.factor(e))
print('  Ett(J=0) on A=C/(r-2)^2:', sp.simplify(Ett(sp.Integer(0), Bsol.subs(A, 1/(r-2)**2).doit(), 2)), '  B there:', sp.factor(sp.simplify(Bsol.subs(A, 1/(r-2)**2).doit())))
b0 = r**2/(r-2); a0 = r**2/(r-2)**2
print('  gauge (a0,b0): I:', sp.simplify(a0+sp.diff(b0, r)-2*b0/r), ' J:', sp.simplify(2*f/r*a0-2*b0/r**2), ' A-(r-2)^-2:', sp.simplify(fp*a0/2-1/(r-2)**2),
      ' B-Bsol:', sp.simplify(2*f*sp.diff(a0, r)+fp*a0 - Bsol.subs(A, 1/(r-2)**2).doit()))
# b ODE
aa = 2*b/r - sp.diff(b, r)
eqJ = 2*f/r*aa - 2*b/r**2 - J
bprime = sp.solve(eqJ, sp.diff(b, r))[0]
print('  r f b\' - ((2f-1)b - r^2J/2) =', sp.simplify(r*f*bprime - ((2*f-1)*b - r**2*J/2)))
print('  (b/b0)\' + J/2 =', sp.simplify(sp.diff(b/b0, r).subs(sp.diff(b, r), bprime) + J/2))
print('== l=0')
print('Ett(J=0,L=0) * (-r^2) - ((r-2)B)\' =', sp.simplify(-r**2*Ett(sp.Integer(0), B, 0) - sp.diff((r-2)*B, r)))
print('Err(J=0,L=0) = ', sp.simplify(Err(A, sp.Integer(0), B, 0) - (2*f/r*sp.diff(A, r) - B/r**2)))
c1, c2 = sp.symbols('c1 c2')
J0 = sp.Function('J')
aa = r*J/(2*f)
Afull = c2 - c1/(r-2) + fp*aa/2
Bfull = 2*c1/(r-2) + 2*f*sp.diff(aa, r) + fp*aa
print('  E_rr on A=c2-c1/(r-2),B=2c1/(r-2):', sp.simplify(Err(c2-c1/(r-2), sp.Integer(0), 2*c1/(r-2), 0)))
# Taylor at r=2
x = sp.Symbol('x'); j = sp.symbols('j0:5')
Jt = sum(j[i]*x**i for i in range(5))
As = sp.series(sp.simplify(Afull.subs(J, Jt.subs(x, r-2)).doit().subs(r, 2+x)), x, 0, 1).removeO()
Bs = sp.series(sp.simplify(Bfull.subs(J, Jt.subs(x, r-2)).doit().subs(r, 2+x)), x, 0, 1).removeO()
print('  A pole:', sp.simplify(sp.expand(As).coeff(x, -1)), ' B pole:', sp.simplify(sp.expand(Bs).coeff(x, -1)))
D = sp.simplify(sp.expand(2*As-Bs).subs(j[0], 2*c1))
print('  (2A-B)(2) with J(2)=2c1:', D, '   p=4c1 <=> J(2)=', '2c1 (a ~ 2J(2)/(r-2))')
print('== phi_v'); F = r-1
print('  Delta:', sp.simplify(sp.diff(r**2*f*sp.diff(F, r), r) - 2*F))
print('  T: A,B,I,J =', [sp.simplify(z) for z in (fp/2, 2*f*0+fp*1, 1+1-2*(r-1)/r, 2*f/r-2*(r-1)/r**2)])
