# small exact/numerical checks for 2.5, Prop. 2, Theorem (ii), quotient in "Idea", numbers in README
import sys
sys.path.append('/home/agent/.local/lib/python3.12/site-packages')
import sympy as sp, itertools, math, json
x, y, X, Y = sp.symbols('x y X Y')
def vstar(c, l, x=x, y=y):
    f = [y - ci*x**2 for ci in c]; pr = [f[1]*f[2], f[0]*f[2], f[0]*f[1]]
    return sp.expand(sum(li*q for li, q in zip(l, pr))), sp.expand(2*x*sum(ci*li*q for ci, li, q in zip(c, l, pr)))
monP = [(a, b) for b in range(3) for a in range(5) if a+2*b-1 <= 2]
monQ = [(a, b) for b in range(3) for a in range(5) if a+2*b-2 <= 2]
print('monomial fields of degree <=2:', len(monP), len(monQ))
def j(P, Q):
    PP, QQ = sp.Poly(sp.expand(P), x, y), sp.Poly(sp.expand(Q), x, y)
    return [PP.coeff_monomial(x**a*y**b) for a, b in monP] + [QQ.coeff_monomial(x**a*y**b) for a, b in monQ]
Nj = [(1,0),(x,0),(y,0),(0,1),(0,x),(0,x**2),(0,x**3),(0,x**4),(0,y),(0,x*y),(0,x**2*y),(0,y**2)]
def br(U, V):  # [U,V] = DV U - DU V (sign irrelevant for the determinant)
    return tuple(sp.diff(V[k], x)*U[0]+sp.diff(V[k], y)*U[1]-sp.diff(U[k], x)*V[0]-sp.diff(U[k], y)*V[1] for k in (0, 1))
def detB(c, l):
    v = vstar(c, l)
    rows = [j(*n) for n in Nj] + [j(*br(u, v)) for u in ((1, 0), (0, x), (0, 1))]
    return sp.Matrix(rows).det()
c, l = (0, 1, 3), (3, 1, 4)
print('v*:', vstar(c, l), ' det(B) =', detB(c, l))
# Theorem (ii): same family with l' near l: (B) persists and m changes
def m(l): 
    A1 = math.log(l[2]**2/(l[0]*l[1])); A2 = math.log(l[0]**2/(l[1]*l[2])); return A1, A2, abs(math.log(A1/A2))
for lp in ((3,1,4), (3,1,sp.Rational(401,100)), (3,1,sp.Rational(39,10)), (sp.Rational(31,10),1,4), (3,sp.Rational(101,100),4)):
    fl = tuple(float(t) for t in lp); print('  l\'=', fl, 'det(B)=', float(detB(c, lp)), 'A1,A2,m=', m(fl))
# 2.5: rho(alpha(d,e)) = d*rho(alphahat(e)) for R=0: bring vhat[e] into the normal form by an element of G3
G = lambda t: sum(l[i]*sp.prod([t-c[k] for k in range(3) if k != i]) for i in range(3))
L = sum(l); F = lambda t: -2*L*sp.prod([t-ck for ck in c]); H = lambda t: sp.expand(F(t)+2*t*G(t))
Z = X*(X-1); t = sp.symbols('t')
w = {0:4, 1:3, 2:2, 3:5, 4:4, 5:3, 6:2, 7:1, 8:3, 9:2, 10:1, 11:1}   # w_j = 3 - deg N_j (computed below as a check)
deg = [-1,0,1,-2,-1,0,1,2,0,1,2,2]; assert all(w[k] == 3-deg[k] for k in w)
def normal(e):
    E = sum(e[i]*sp.prod([sp.Rational(1)*(t-c[k])/(c[i]-c[k]) for k in range(3) if k != i]) for i in range(3))
    Se = sp.expand(E - t*G(t) - F(t)/2)
    P = sp.expand(sp.cancel(Z**2*sp.expand(G(t)).subs(t, Y/Z))); Q = sp.expand(sp.cancel(Z**2*sp.expand(X*H(t)+Se).subs(t, Y/Z)))
    a, b, a1 = sp.symbols('a b a1')
    # (X,Y) = (x+a, y+b*x+a1): field in (x,y): xdot = P, ydot = Q - b*P
    sub = {X: x+a, Y: y+b*x+a1}
    p = sp.expand(P.subs(sub, simultaneous=True)); q = sp.expand(Q.subs(sub, simultaneous=True) - b*p)
    pp = sp.Poly(p, x, y)
    sol = sp.nsolve([pp.coeff_monomial(x**2), pp.coeff_monomial(x**3), pp.coeff_monomial(x*y)], [a, b, a1], [0.5, 0.01, 0.2])
    vals = dict(zip((a, b, a1), sol)); p = sp.Poly(p.subs(vals), x, y); q = sp.Poly(q.subs(vals), x, y)
    al = [p.coeff_monomial(mm) for mm in (1, x, y)] + [q.coeff_monomial(mm) for mm in (1, x, x**2, x**3, x**4, y, x*y, x**2*y, y**2)]
    pv, qv = vstar(c, l)
    al[7] -= sp.Poly(qv, x, y).coeff_monomial(x**4); al[10] -= sp.Poly(qv, x, y).coeff_monomial(x**2*y); al[11] -= sp.Poly(qv, x, y).coeff_monomial(y**2)
    return [float(v) for v in al], [float(s) for s in sol]
for e in ((0,0,0), (0.1,-0.05,0.08), (0.3,0.3,-0.3), (-1,1,1), (1,-1,1), (1,1,1)):
    try:
        al, g = normal(tuple(sp.Rational(str(v)) for v in e)); rho = sum(abs(v)**(1/w[k]) for k, v in enumerate(al))
        r = []
        for X0 in (10, 50, 200):
            low = min((((s*X0-g[0])**4 + (ci*s*X0*(s*X0-1)-g[1]*(s*X0-g[0])-g[2])**2)**0.25) for s in (1,-1) for ci in c); r.append(round(low/rho, 2))
        print('  e=', e, ' rho(alpha)/d =', round(rho, 3), ' g =', [round(v, 4) for v in g], ' min N/rho at |X|=10,50,200:', r)
    except Exception as ex: print('  e=', e, 'failed', type(ex).__name__, ex)
d = 1.0; de = (d/2)**2
al0 = {0: -657*de**2/361, 2: 73*de/19, 4: -1836*de**2/361, 6: 540*de/19, 9: -366*de/19}
print('  explicit curve of 6.3: rho/d =', round(sum(abs(v)**(1/w[k]) for k, v in al0.items()), 3))
# Prop. 2: numbers (saddles, antisaddles) near p and near q: index -2 each, 6 saddles, 4 antisaddles, one antisaddle near each Omega
for bound in (4, 99):
    print('  multiplicity bound', bound, ':', [((s, a), (6-s, 2-a)) for s in range(7) for a in range(3) if s-a == 2 and (6-s)-(2-a) == 2 and s+a <= bound and 8-s-a <= bound])
# Idea / Prop. 6 (iii): layers ln(1/eps_n) ~ C lam^n for gamma, C' mu^n for gamma' (mu = 1/lambda(gamma'))
A1, A2, _ = m((3, 1, 4)); lam, mu = math.exp(A1), math.exp(A2)
for T in (1e3, 1e30, 1e300):   # T = ln(1/eps)
    nu = sum(1 for n in range(1, 5000) if n*A1 + 1.0 < math.log(T)); nup = sum(1 for n in range(1, 5000) if n*A2 + 0.3 < math.log(T))
    print(f'  ln(1/eps)={T:.0e}: nu\'/nu = {nup/nu:.4f}, nu/nu\' = {nu/nup:.4f}, ln lam(gamma)/|ln lam(gamma\')| = {A1/A2:.4f}')
print('status.json is valid JSON:', bool(json.load(open('status.json'))))
