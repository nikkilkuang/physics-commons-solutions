"""Checks for Proposition A (4) of solution.md (smooth data give smooth solutions).
Part 1: averages. w=A_1(alpha'), q=A_2(g w^2), gbar=A_0 g, phi=A_0 alpha, g=exp(r^2 A_1(w^2)), with (A_n F)(r)=int_0^1 x^n F(xr)dx,
        for a polynomial alpha; power series in r. Also the formula for d_u(r phi) in the converse of A.1.
Part 2: (A.5): with D the derivative along ingoing rays, D d_r^j alpha = (j+1)/2 r q d_r^j alpha + E_j and
        E_j = (1/2) d_r^{j-1}(r g w^3 - 3 r q w) + sum_i c_ij d_r^i(r q) d_r^{j-i} alpha, for j=1..6, from (A.2) and (A.3) alone;
        d_r(r q) and d_r(r g w^3 - 3 r q w) are polynomials in r, g, w, q, d_r alpha.
Part 3: (A.6) from the metric form (1.1).
Part 4: comparison of Taylor coefficients of the wrong parity at the centre, n=1,3,5.
Part 5: the spatial metric in Cartesian coordinates.
Part 6: the metric of a C^1 solution is C^1 across the centre (used in Lemma 8)."""
import sys, site
sys.path.append(site.getusersitepackages())
import sympy as sp
ok = True
def z(name, e, simp=sp.expand):
    global ok; s = sp.simplify(simp(e)); good = (s == 0); ok &= good; print(('ok   ' if good else 'FAIL ') + name + ('' if good else f'  {s}'))
# ---------- Part 1
r, x = sp.symbols('r x', positive=True); a = sp.symbols('a0:5'); N = 8
trunc = lambda e: sum(sp.expand(e).coeff(r, i)*r**i for i in range(N))
al = sum(c*r**i for i, c in enumerate(a))
A = lambda n, F: sp.expand(sp.integrate(sp.expand(x**n*F.subs(r, x*r)), (x, 0, 1)))
phi = sp.expand(sp.integrate(al, (r, 0, r))/r); th = sp.expand(al-phi); w = sp.expand(th/r)
E = sp.expand(sp.integrate(sp.expand(th**2/r), (r, 0, r))); g, term = sp.Integer(1), sp.Integer(1)
for i in range(1, N): term = trunc(term*E/i); g += term
gb = trunc(sp.integrate(g, (r, 0, r))/r); q = sp.expand((trunc(g)-gb)/r**2)
low = lambda e, k: sum(sp.expand(e).coeff(r, i)*r**i for i in range(k))
z('phi = A_0 alpha', phi-A(0, al)); z("w = A_1(alpha')", w-A(1, sp.diff(al, r))); z('q = A_2(g w^2)', low(q-A(2, sp.expand(g*w**2)), N-3))
z('gbar = A_0 g', low(gb-A(0, g), N-1)); z('log g = r^2 A_1(w^2)', E-r**2*A(1, sp.expand(w**2)))
z("g' = r g w^2", low(sp.diff(g, r)-r*g*w**2, N-2)); z("gbar' = r q", low(sp.diff(gb, r)-r*q, N-3))
# the formula for d_u(r phi) in the converse of A.1: along rays D = d_t - (1/2) gbar d_r, and d_t alpha = P + (1/2) gbar alpha'
Pp = r**2*q*w/2; alt = sp.expand(Pp+gb*sp.diff(al, r)/2); intr = lambda F: sp.integrate(sp.expand(F), (r, 0, r))
z('D(r phi) = -(1/2)[alpha(t,0) + int_0^r gbar\' phi]', low(intr(alt)-gb*al/2+(al.subs(r, 0)+intr(sp.diff(gb, r)*phi))/2, N-3))
z("gbar' = r^-2 int_0^r g theta^2", low(r**2*sp.diff(gb, r)-intr(trunc(sp.expand(g*th**2))), N-1))
# ---------- Part 2: symbols with the derivation d_r given by (A.3)
J = 6; W, Q, G = sp.symbols('w q g'); al_ = sp.symbols('al1:%d' % (J+3))       # al_[k-1] = d_r^k alpha
def dr(e):
    s = sp.diff(e, r)+sp.diff(e, W)*(al_[0]-2*W)/r+sp.diff(e, Q)*(G*W**2-3*Q)/r+sp.diff(e, G)*r*G*W**2
    return sp.expand(s+sum(sp.diff(e, al_[k])*al_[k+1] for k in range(len(al_)-1)))
def drn(e, n):
    for _ in range(n): e = dr(e)
    return e
P = r**2*Q*W/2; gbp = r*Q
# D F_r = d_r(D F) + (1/2) gbar' F_r ;  D alpha = P
F = {1: sp.expand(dr(P)+gbp*al_[0]/2)}
z('(A.4)', F[1]-r*(2*Q*al_[0]+G*W**3-3*Q*W)/2)
for j in range(1, J): F[j+1] = sp.expand(dr(F[j])+gbp*al_[j]/2)
H = r*G*W**3-3*r*Q*W; c = {(0, j): sp.Rational(j+1, 2) for j in range(1, J+1)}
for j in range(1, J):
    for i in range(1, j+1): c[(i, j+1)] = c.get((i, j), 0)+c[(i-1, j)]
for j in range(1, J+1):
    Ej = drn(H, j-1)/2+sum(c[(i, j)]*drn(r*Q, i)*al_[j-i-1] for i in range(1, j))
    z(f'(A.5) j={j}', F[j]-sp.Rational(j+1, 2)*r*Q*al_[j-1]-Ej)
for nm, e in (('r q', r*Q), ('r g w^3 - 3 r q w', H)):
    d = dr(e); good = not sp.denom(sp.together(d)).free_symbols and d.free_symbols <= {r, W, Q, G, al_[0]}
    ok &= good; print(('ok   ' if good else 'FAIL ')+f'd_r({nm}) = {d} is a polynomial in r, g, w, q, d_r alpha')
# ---------- Part 3
T, X = sp.symbols('T x'); R, V, O = (sp.Function(n)(T, X) for n in ('r', 'phi', 'om'))      # om = log Omega
dv = lambda e: (sp.diff(e, T)+sp.diff(e, X))/2; du = lambda e: (sp.diff(e, T)-sp.diff(e, X))/2; Om2 = sp.exp(2*O)
c1 = du(R*dv(R))+Om2/4; c2 = dv(dv(R)/Om2)+R*dv(V)**2/Om2; c3 = du(du(R)/Om2)+R*du(V)**2/Om2; c4 = du(R**2*dv(V))+dv(R**2*du(V))
z('(A.6) first', sp.diff(R**2, X, 2)-sp.diff(R**2, T, 2)-2*Om2+8*c1)
z('(A.6) second', sp.diff(R**2*sp.diff(V, X), X)-sp.diff(R**2*sp.diff(V, T), T)+2*c4)
third = sp.diff(R, X, 2)+sp.diff(R, T, 2)-2*sp.diff(R, X)*sp.diff(O, X)-2*sp.diff(R, T)*sp.diff(O, T)+R*(sp.diff(V, X)**2+sp.diff(V, T)**2)
z('(A.6) third', third-2*Om2*(c2+c3))
# ---------- Part 4
for n in (1, 3, 5):
    fn = lambda s: sp.Function(s)(T)
    Rs = sum(fn(f'r{k}')*X**k for k in range(1, n+2) if k % 2 == 1)+fn(f'r{n+1}')*X**(n+1)
    Vs = sum(fn(f'p{k}')*X**k for k in range(0, n+1) if k % 2 == 0)+fn(f'p{n}')*X**n
    Os = sum(fn(f'o{k}')*X**k for k in range(1, n+1) if k % 2 == 0)+fn(f'o{n}')*X**n         # log(Omega/rho), rho = Omega on the centre
    rho = fn('r1')                                                                               # first equation at x=0: d_x r = Omega
    ex = sum(sp.expand((2*Os)**k)/sp.factorial(k) for k in range(0, n+1))
    e1 = sp.expand(sp.diff(Rs**2, X, 2)-sp.diff(Rs**2, T, 2)-2*rho**2*ex).coeff(X, n)
    e2 = sp.expand(sp.diff(Rs**2*sp.diff(Vs, X), X)-sp.diff(Rs**2*sp.diff(Vs, T), T)).coeff(X, n)
    lo = sp.diff(sp.log(rho), T)+sp.diff(Os, T)
    e3 = sp.expand(sp.diff(Rs, X, 2)+sp.diff(Rs, T, 2)-2*sp.diff(Rs, X)*sp.diff(Os, X)-2*sp.diff(Rs, T)*lo+Rs*(sp.diff(Vs, X)**2+sp.diff(Vs, T)**2)).coeff(X, n-1)
    rn, pn, on = fn(f'r{n+1}'), fn(f'p{n}'), fn(f'o{n}')
    z(f'n={n}: first', e1-2*rho*((n+1)*(n+2)*rn-2*rho*on)); z(f'n={n}: second', e2-n*(n+1)*rho**2*pn); z(f'n={n}: third', e3-n*((n+1)*rn-2*rho*on))
# ---------- Part 5
X3 = sp.symbols('X1:4', real=True); dX = sp.symbols('dX1:4', real=True); Y, Om = sp.symbols('Y Omega', positive=True)
rad = sp.sqrt(sum(t**2 for t in X3)); XdX = sum(s*t for s, t in zip(X3, dX)); dx2 = XdX**2/rad**2; ang = (sum(t**2 for t in dX)-dx2)/rad**2
z('spatial metric', Om**2*dx2+(rad*Y)**2*ang-(Y**2*sum(t**2 for t in dX)+(Om**2-Y**2)*XdX**2/rad**2), simp=sp.together)
# ---------- Part 6: C^1 solutions. r = r1(z) y + r2(z) y^2 + o(y^2); d_u lambda = 0 on the centre forces r2 = 0, and then the metric is C^1 there
Zz, yy = sp.symbols('z y'); R1, R2 = sp.Function('R1')(Zz), sp.Function('R2')(Zz); rs = R1*yy+R2*yy**2
Dv = lambda e: (sp.diff(e, Zz)+sp.diff(e, yy))/2; Du = lambda e: (sp.diff(e, Zz)-sp.diff(e, yy))/2; at = lambda e: sp.expand(e).subs(yy, 0).doit()
z('d_u lambda = -R2/2 on the centre', at(Du(Dv(rs)))+R2/2); O2 = sp.expand(-4*Dv(rs)*Du(rs)); rh = sp.expand(rs/yy)
z('R2=0: d_y Omega^2 = 0', at(sp.diff(O2, yy)).subs(R2, 0).doit()); z('R2=0: d_y(r/y) = 0', at(sp.diff(rh, yy)).subs(R2, 0).doit())
z('R2=0: Omega^2-(r/y)^2 = o(y)', at(O2-rh**2).subs(R2, 0).doit()+at(sp.diff(O2-rh**2, yy)).subs(R2, 0).doit())
print('ALL OK' if ok else 'FAILED'); sys.exit(not ok)
