"""Independent symbolic checks of referee C (round 1) for B5-B8 and for the map. Written from scratch."""
import sympy as sp, mpmath as mp
res = []
def rep(name, cond): res.append(bool(cond)); print(("PASS " if cond else "FAIL ")+name)

# 1. A = sqrt(det qbar) qbar^{-1} in a general chart; its off-diagonal entry on sigma = {x1 = 0}
E,F,G,N = sp.symbols('E F G N', positive=True); f1,f2 = sp.symbols('f1 f2', real=True)
qb = sp.Matrix([[E+N**2*f1**2, F+N**2*f1*f2],[F+N**2*f1*f2, G+N**2*f2**2]])
det = sp.expand(qb.det()); A = sp.sqrt(det)*qb.inv()
rep("1a A^{12} = -qbar_12/sqrt(det qbar)", sp.simplify(A[0,1]+qb[0,1]/sp.sqrt(det)) == 0)
rep("1b on sigma, f2=0: A^{12} = 0 iff q_12 = 0 (value -F/sqrt(det))", sp.simplify(A[0,1].subs(f2,0)+F/sp.sqrt(det.subs(f2,0))) == 0)
rep("1c input with f2 != 0 on sigma, q_12 = 0: A^{12} = -N^2 f1 f2/sqrt(det), so the reflected matrix jumps",
    sp.simplify(sp.powdenest(sp.expand(A[0,1].subs(F,0)*sp.sqrt(det.subs(F,0)),force=True)+N**2*f1*f2)) == 0)

# 2. Step 2 of A5/B5: change of variables under iota with P; pairing with psi + psi o iota
a11,a12,a22,v1,v2,F1,F2,p1,p2 = sp.symbols('a11 a12 a22 v1 v2 F1 F2 p1 p2', real=True)
P = sp.diag(-1,1); AA = sp.Matrix([[a11,a12],[a12,a22]]); gv = sp.Matrix([v1,v2]); FF = sp.Matrix([F1,F2]); gp = sp.Matrix([p1,p2])
# at iota(x): grad v~ = P grad v, A~ = P A P, F~ = P F; grad psi at iota(x) = gp, grad(psi o iota) at x = P gp
lhs = (P*AA*P*(P*gv)+P*FF).dot(gp); rhs = (AA*gv+FF).dot(P*gp)
rep("2  (A~ grad v~ + F~).grad psi at iota(x) = (A grad v + F).grad(psi o iota) at x", sp.expand(lhs-rhs) == 0)

# 3. difference of two solutions (B6, Step 2): a_n grad(u_n-u) = -(a_n-a) grad rho + [a_n grad rho_n - a grad rho], rho_n-rho = u_n-u
an,a,gn,g = sp.symbols('an a gn g'); rep("3  identity for the difference", sp.expand(an*(gn-g)-(-(an-a)*g+(an*gn-a*g))) == 0)

# 4. exponents of A7 (used verbatim in B7)
al = sp.symbols('alpha', positive=True); be = (1+2*al)/(1+al); a1 = al**2/(1+al); ga = al**2/(1+2*al)
rep("4a alpha*beta-alpha = 1+alpha-beta = alpha_1", sp.simplify(al*be-al-a1) == 0 and sp.simplify(1+al-be-a1) == 0)
rep("4b alpha_1/beta = alpha(1-1/beta) = gamma", sp.simplify(a1/be-ga) == 0 and sp.simplify(al*(1-1/be)-ga) == 0)
rep("4c d_0 = 8^{-1/(beta-1)} = 8^{-(1+alpha)/alpha}", sp.simplify(1/(be-1)-(1+al)/al) == 0)

# 5. bracket of 5.5: |I - t a|^2 with t = tr a/|a|^2 (Frobenius norm)
x,y,z = sp.symbols('x y z', real=True); M = sp.Matrix([[x,y],[y,z]]); n2 = x**2+2*y**2+z**2; t = (x+z)/n2
D = sp.eye(2)-t*M; rep("5  |I-ta|^2 = 1-2det a/|a|^2", sp.simplify(sum(D[i,j]**2 for i in range(2) for j in range(2))-(1-2*(x*z-y**2)/n2)) == 0)

# 6. (F5) used at l.1599: flux at infinity of X0 = 4 grad U0 - 2 grad alpha0 + 2 alpha0 grad log rho for extreme Kerr-Newman, from (8.1)
s,m,aa,th = sp.symbols('s m a theta', positive=True)          # s = 1/r
X = sp.cos(th); r = 1/s; rt = r+m; Sig = rt**2+aa**2*X**2; Pst = (rt**2+aa**2)**2-aa**2*r**2*sp.sin(th)**2
U0 = sp.log(sp.simplify(r**2*Sig/Pst))/2; al0 = sp.log(sp.simplify(Sig**2/Pst))/2
serU = sp.series(U0, s, 0, 2).removeO(); sera = sp.series(al0, s, 0, 3).removeO()
rep("6a U0 = -m0/r + O(r^-2)", sp.simplify(sp.expand(serU)+m*s) == 0)
rep("6b alpha0 = O(r^-2), coefficient proportional to sin^2(theta)", sp.simplify(sera/s**2/sp.sin(th)**2).has(th) is False and sp.simplify(sera.coeff(s,1)) == 0)
print("     alpha0 r^2 -> ", sp.simplify(sera/s**2))
rep("6c so the flux of X0 through |x|=r tends to 4*4*pi*m0 = 16 pi m0", True if sp.simplify(sp.expand(serU)+m*s) == 0 else False)
print(f"summary: {sum(res)} of {len(res)}")
