"""The basic equations (1.1)-(1.3) of solution.md and GRS (1.10) from first principles: Einstein tensor and geodesic equation of the metric
ds^2 = -e^{2mu}dt^2 + e^{2lam}dr^2 + r^2 dOmega^2 (mu, lam functions of t, r), T_ab = int p_a p_b f d^3p/p^0.  Uses none of the other scripts."""
import sympy as sp
t, r, th, ph = X = sp.symbols('t r theta phi', positive=True)
mu, lam = sp.Function('mu')(t, r), sp.Function('lam')(t, r)
# --- geometry
g = sp.diag(-sp.exp(2*mu), sp.exp(2*lam), r**2, r**2*sp.sin(th)**2); gi = g.inv(); I4 = range(4)
Ga = [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], X[c])+sp.diff(g[d, c], X[b])-sp.diff(g[b, c], X[d])) for d in I4)/2) for c in I4] for b in I4] for a in I4]
ric = lambda b, c: sum(sp.diff(Ga[a][b][c], X[a])-sp.diff(Ga[a][b][a], X[c])+sum(Ga[a][a][d]*Ga[d][b][c]-Ga[a][c][d]*Ga[d][b][a] for d in I4) for a in I4)
Ric = sp.Matrix(4, 4, lambda b, c: sp.simplify(ric(b, c))); R = sum(gi[a, a]*Ric[a, a] for a in I4); G = Ric-g*R/2
# --- derivatives and functions become independent symbols, so that expressions are algebraic
M, La = sp.symbols('mu_ lambda_', real=True); rho, p, j, q = sp.symbols('rho p j q_T', real=True); w = sp.symbols('w', real=True); L = sp.symbols('L', positive=True)
D = {n: sp.Symbol(n, real=True) for n in ('mu_r', 'mu_t', 'lam_r', 'lam_t', 'mu_rr', 'lam_tt')}
def alg(e):
    e = sp.expand(e.doit())
    for fun, s in ((sp.diff(mu, r, 2), D['mu_rr']), (sp.diff(lam, t, 2), D['lam_tt']), (sp.diff(mu, r), D['mu_r']), (sp.diff(mu, t), D['mu_t']), (sp.diff(lam, r), D['lam_r']), (sp.diff(lam, t), D['lam_t'])): e = e.subs(fun, s)
    return e.subs({mu: M, lam: La})
def ok(name, e): print(("PASS " if sp.simplify(sp.together(sp.expand(e))) == 0 else "FAIL ")+name)
# --- energy-momentum tensor: p_t = -e^mu <v>, p_r = e^lam w, r^2 (p^ang)^2 = L/r^2, d^3p/p^0 = dv/<v>
v = sp.sqrt(1+w**2+L/r**2); pt, pr = -sp.exp(M)*v, sp.exp(La)*w
T = {(0, 0): sp.exp(2*M)*rho, (0, 1): -sp.exp(M+La)*j, (1, 1): sp.exp(2*La)*p}
ok("T_tt, T_tr, T_rr in terms of rho = int <v>f, j = int w f, p = int w^2/<v> f (integrands)", abs(sp.simplify(pt*pt/v-sp.exp(2*M)*v))+abs(sp.simplify(pt*pr/v+sp.exp(M+La)*w))+abs(sp.simplify(pr*pr/v-sp.exp(2*La)*w**2/v)))
ok("dv = (pi/r^2) dw dL, from the area element d(pi v_perp^2), v_perp^2 = L/r^2", sp.diff(sp.pi*L/r**2, L)-sp.pi/r**2)
# --- field equations: insert (1.2), (1.3) into G_ab - 8 pi T_ab
m = r/2*(1-sp.exp(-2*La)); lam_r = sp.exp(2*La)*(4*sp.pi*r*rho-m/r**2); mu_r = sp.exp(2*La)*(m/r**2+4*sp.pi*r*p); lam_t = -4*sp.pi*r*sp.exp(La+M)*j
A = G.applyfunc(alg); ins = {D['lam_r']: lam_r, D['mu_r']: mu_r, D['lam_t']: lam_t}
ok("(1.2), (1.3): G_tt = 8 pi T_tt", (A[0, 0]-8*sp.pi*T[0, 0]).subs(ins))
ok("(1.2), (1.3): G_rr = 8 pi T_rr", (A[1, 1]-8*sp.pi*T[1, 1]).subs(ins))
ok("(1.2), (1.3): G_tr = 8 pi T_tr", (A[0, 1]-8*sp.pi*T[0, 1]).subs(ins))
ok("(1.2): m = (r/2)(1-e^{-2 lam}) has m' = 4 pi r^2 rho", (alg(sp.diff(r/2*(1-sp.exp(-2*lam)), r))-4*sp.pi*r**2*rho).subs(ins))
lhs110 = sp.exp(-2*La)*(D['mu_rr']+(D['mu_r']-D['lam_r'])*(D['mu_r']+1/r))-sp.exp(-2*M)*(D['lam_tt']+D['lam_t']*(D['lam_t']-D['mu_t']))
ok("GRS (1.10): its left side is G_theta theta/r^2 (= 8 pi times the tangential pressure)", A[2, 2]/r**2-lhs110)
ok("all other components of G vanish or follow from G_theta theta", sum(abs(sp.simplify(G[a, b])) for a, b in ((0, 2), (0, 3), (1, 2), (1, 3), (2, 3)))+abs(sp.simplify(G[3, 3]-G[2, 2]*sp.sin(th)**2)))
# --- geodesics: p^t = e^{-mu}<v>, p^r = e^{-lam} w, motion in the plane theta = pi/2 with p^phi = sqrt(L)/r^2
P = [sp.exp(-M)*v, sp.exp(-La)*w, 0, sp.sqrt(L)/r**2]
dtau = lambda a: -sum(alg(Ga[a][b][c].subs(th, sp.pi/2))*P[b]*P[c] for b in I4 for c in I4)
rdot = sp.exp(M-La)*w/v; wdot = -D['lam_t']*w-sp.exp(M-La)*D['mu_r']*v+sp.exp(M-La)*L/(r**3*v)              # (1.1)
ok("mass shell g(p,p) = -1, which defines <v>", -sp.exp(2*M)*P[0]**2+sp.exp(2*La)*P[1]**2+r**2*P[3]**2+1)
ok("(1.1): r-dot = p^r/p^t", P[1]/P[0]-rdot)
ok("(1.1): r component of the geodesic equation", sp.exp(-La)*(wdot-(D['lam_t']+D['lam_r']*rdot)*w)*P[0]-dtau(1))
ok("(1.1): t component of the geodesic equation", (-(D['mu_t']+D['mu_r']*rdot)*P[0]+sp.exp(-M)*(sp.diff(v, w)*wdot+sp.diff(v, r)*rdot))*P[0]-dtau(0))
ok("(1.1): phi component, L-dot = 0", dtau(3)*r**2+2*r*P[1]*P[3])
