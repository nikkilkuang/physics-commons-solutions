"""R10: where does the argument of Masood-ul-Alam and Yu (Comm. Anal. Geom. 23 (2015) 377-387) fail?
They compute Lap_E V (Euclidean Laplacian in the inverted coordinates X = x/r^2) in two ways, (9) and (10), and conclude m = 0 from the
term -2 c m^2 Z R^-6, which occurs in (9) only.  The terms with m^2 are of lowest order, so they can be tested in the simplest case:
g flat, Lambda = 0, V = c z, G = 1/r + m/2 (this solves (6) and (1) near q for EVERY m), Pi = G^4 g = psi^4 |dX|^2, psi = 1 + m/(2R).
"""
import sympy as sp
X=sp.symbols('X1:4',real=True); m,c=sp.symbols('m c',positive=True); e=sp.symbols('e',positive=True)
R=sp.sqrt(sum(a**2 for a in X)); psi=1+m/(2*R)
g=sp.eye(3)*psi**4; gi=sp.eye(3)*psi**-4
Gam=lambda k,i,j: sum(gi[k,l]*(sp.diff(g[l,i],X[j])+sp.diff(g[l,j],X[i])-sp.diff(g[i,j],X[l])) for l in range(3))/2
contr=[sp.simplify(sum(gi[i,i]*Gam(k,i,i) for i in range(3))) for k in range(3)]     # Pi^{ik} Gamma^m_{ik}
flatc=[sp.simplify(sum(Gam(k,i,i) for i in range(3))) for k in range(3)]             # delta^{ik} Gamma^m_{ik}
M=sp.symbols('M',positive=True)
print('Pi^{ik}Gamma^m_{ik}   = m R^-3 X^m *',sp.series(sp.simplify(contr[2]/(m*X[2]/R**3)).subs({X[0]:0,X[1]:0,X[2]:M}),m,0,2))
print('delta^{ik}Gamma^m_{ik}= m R^-3 X^m *',sp.series(sp.simplify(flatc[2]/(m*X[2]/R**3)).subs({X[0]:0,X[1]:0,X[2]:M}),m,0,2))
print('  (paper, p. 381: Pi^{ik}Gamma^m_{ik} = m R^-3 X^m - (1/2) m^2 R^-4 X^m + ..., i.e. factor 1 - m/(2R))')
V=c*X[2]/R**2                                                                          # V = c z, z = Z/R^2
LapE=sp.simplify(sum(sp.diff(V,a,2) for a in X)); print('Lap_E V, directly           =',LapE)
# Lap_Pi V from the equation of G: 2 G^-5 <dG,dV>_g in x-coordinates
x=sp.symbols('x1:4',real=True); r=sp.sqrt(sum(a**2 for a in x)); G=1/r+m/2; v=c*x[2]
LP=2*G**-5*sum(sp.diff(G,a)*sp.diff(v,a) for a in x)
LPX=sp.simplify(LP.subs({x[i]:X[i]/R**2 for i in range(3)},simultaneous=True))
LP2=sp.simplify(sum(sp.diff(psi**2*sp.diff(V,a),a) for a in X)/psi**6)
print('Lap_Pi V two ways, difference:',sp.simplify((LPX-LP2).subs({X[0]:sp.Rational(3,7),X[1]:sp.Rational(-2,5),X[2]:sp.Rational(11,9)})))
def coeffs(expr):   # expansion in 1/R along a fixed direction, divided by c Z
    n=(sp.Rational(1,3),sp.Rational(2,3),sp.Rational(2,3)); ex=expr.subs({X[i]:n[i]/e for i in range(3)},simultaneous=True)
    return sp.expand(sp.series(sp.simplify(ex/(c*n[2]/e)),e,0,7).removeO())
A=sum((1-gi[i,i])*sp.diff(V,X[i],2) for i in range(3))
right=A+sum(contr[k]*sp.diff(V,X[k]) for k in range(3))+LP2
paper=A+sum((m*X[k]/R**3-m**2*X[k]/(2*R**4))*sp.diff(V,X[k]) for k in range(3))+LP2
print('coefficients of c Z R^-k (e=1/R):')
print('  Lap_Pi V                                    ',coeffs(LP2),'   [paper (8): -2 e^4+5 m e^5-(15/2) m^2 e^6]')
print('  sum with the correct Christoffel contraction',coeffs(right))
print('  sum with the contraction printed in the paper',coeffs(paper),'   [paper (9): -2 e^4 - 2 m^2 e^6]')
