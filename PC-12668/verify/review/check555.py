# Independent symbolic check of the axial identity (555) and the sign bounds (556) in solution.md Sec. 153.
import sympy as sp
u, H, d = sp.symbols('u H d', real=True)
Uf = sp.Function('U')
U = Uf(u)
Uu, Uuu, Uuuu = [sp.diff(U, u, k) for k in (1, 2, 3)]
y = sp.exp(u)
A = (10 + 13*y) / (4*(1 + y))
G = y**sp.Rational(5, 2) * (1 + y)**sp.Rational(3, 4)
assert sp.simplify(sp.diff(sp.log(G), u) - A) == 0
hinv2 = H**2 - U/2 - sp.Rational(3, 4)*d**2          # constraint h'^2 = 1 + h^2(U/2+3u'^2/4)
# flow along proper distance: u' = d, d' = -2Hd - U_u/3, H' = -h^-2 - 3d^2/2
def D(expr):
    return (sp.diff(expr, u)*d + sp.diff(expr, d)*(-2*H*d - Uu/3)
            + sp.diff(expr, H)*(-hinv2 - sp.Rational(3, 2)*d**2))
upp = -2*H*d - Uu/3
P = upp - H*d + sp.Rational(3, 4)*A*d**2
T = G*P
# L6 T = -h^-2 (h^2 T')' + (6/h^2 - U_uu/3 + 3 u'^2) T = -T'' - 2 H T' + (...)T
L6T = -D(D(T)) - 2*H*D(T) + (6*hinv2 - Uuu/3 + 3*d**2)*T
Au, Auu = sp.diff(A, u), sp.diff(A, u, 2)
C = 9*A*U/4 + 11*A*Uuu/12 + (2 + 7*(A**2 + Au)/12)*Uu + Uuuu/3
rhs = (-sp.Rational(5, 2)*A*P**2 + (sp.Rational(3, 4)*A**2 - 9 - 3*Au)*d**2*P
       + sp.Rational(3, 4)*(A*(A**2 - 12)/8 - Auu)*d**4 + C*d**2)
diff = sp.simplify(sp.expand(L6T/G - rhs))
print('identity (555) residual:', diff)
# sign facts
Y = sp.symbols('y', positive=True)
Ay = A.subs(sp.exp(u), Y).subs(u, sp.log(Y))
Ay = sp.simplify((10 + 13*Y)/(4*(1 + Y)))
Auy = sp.simplify(Y*sp.diff(Ay, Y)); Auuy = sp.simplify(Y*sp.diff(Auy, Y))
print('A_u =', sp.factor(Auy), ' A^2-12 numerator:', sp.factor(sp.numer(sp.together(Ay**2 - 12))))
q = sp.factor(sp.together(Ay*(Ay**2 - 12)/8 - Auuy))
print('A(A^2-12)/8 - A_uu =', q)
claimed = -(299*Y**3 + 1458*Y**2 + 2820*Y + 920)/(512*(1 + Y)**3)
print('matches claim:', sp.simplify(q - claimed) == 0)
def Cj(j):
    return sp.together((27*Ay + 11*Ay*j**2 - 24*j - 7*(Ay**2 + Auy)*j - 4*j**3)/12)
C2, C3, C4, C6 = [sp.factor(Cj(j)) for j in (2, 3, 4, 6)]
print('C2 =', C2); print('C6 =', C6)
e1 = sp.factor(sp.together(3*Y**2*C2 - 8*Y*C3 + 6*C4))
e2 = sp.factor(sp.together(12*(Y - 1)*C2 - 8*Y*C3 + 6*C4))
print('first  =', e1, ' matches:', sp.simplify(e1 - (23*Y**4 - 82*Y**3 + 112*Y**2 - 284*Y - 312)/(32*(1 + Y)**2)) == 0)
print('second =', e2, ' matches:', sp.simplify(e2 + (18*Y**2 - 85*Y + 158)/(8*(1 + Y))) == 0)
# ranges of C2, C6 for y>0 (limits and monotonicity via numerators)
for name, c in (('C2', C2), ('C6', C6)):
    print(name, 'at 0:', sp.limit(c, Y, 0), ' at oo:', sp.limit(c, Y, sp.oo), ' dC/dy numerator roots>0:',
          [r for r in sp.Poly(sp.numer(sp.together(sp.diff(c, Y))), Y).nroots() if abs(sp.im(r)) < 1e-12 and sp.re(r) > 0])
# first < -1 on [0,2]: check max numerically on fine grid with exact rationals + Sturm-type check
f1 = sp.together(e1 + 1)
num = sp.Poly(sp.numer(f1), Y)
print('first+1 numerator:', num.as_expr(), ' real roots in [0,2]:', [r for r in num.real_roots() if 0 <= r <= 2])
print('first+1 at y=0,1,2:', [e1.subs(Y, v) + 1 for v in (0, 1, 2)])
print('disc(18y^2-93y+150) =', 93**2 - 4*18*150)
e = sp.Rational(1, 10**4)
print('error bound 36e/(1-3e)+216e =', float(36*e/(1 - 3*e) + 216*e))
