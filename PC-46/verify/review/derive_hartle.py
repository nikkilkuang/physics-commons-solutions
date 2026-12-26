"""Independent derivation of Hartle's l=2 second-order equations from the Einstein tensor.

Metric (Hartle 1967 form), to O(eps^2):
 ds^2 = -e^nu (1+2 eps^2 (h0+h2 P2)) dt^2 + (1+2 eps^2 (m0+m2 P2)/(r-2m))/(1-2m/r) dr^2
        + r^2 (1+2 eps^2 k2 P2) [dth^2 + sin^2 th (dphi - eps w dt)^2]
Fluid: u = u^t (1,0,0,eps*Om), rigid; p -> p + eps^2 (rho+p) ps, rho -> rho + eps^2 (rho+p) ps * drho/dp.
"""
import sympy as sp
import pickle, sys, time

t0 = time.time()
eps = sp.Symbol('eps')
r, th = sp.symbols('r theta', positive=True)
Om = sp.Symbol('Omega')
x = sp.Symbol('x')  # cos(theta)
nu = sp.Function('nu')(r)
m = sp.Function('m')(r)
w = sp.Function('w')(r)  # frame dragging omega(r)
h0 = sp.Function('h0')(r); h2 = sp.Function('h2')(r)
m0 = sp.Function('m0')(r); m2 = sp.Function('m2')(r)
k2 = sp.Function('k2')(r)
p0s = sp.Function('p0s')(r); p2s = sp.Function('p2s')(r)
rho = sp.Function('rho')(r); p = sp.Function('p')(r)
cs2inv = sp.Function('drhodp')(r)  # d rho / d p along the background

P2 = (3*sp.cos(th)**2 - 1)/2
X = [sp.Symbol('t'), r, th, sp.Symbol('phi')]

def trunc(e, n=2):
    e = sp.expand(e)
    return sum(e.coeff(eps, k)*eps**k for k in range(n+1))

H = eps**2*(h0 + h2*P2)
Mp = eps**2*(m0 + m2*P2)
Kk = eps**2*k2*P2
g = sp.zeros(4, 4)
s2 = sp.sin(th)**2
g[0, 0] = -sp.exp(nu)*(1 + 2*H) + r**2*(1 + 2*Kk)*s2*(eps*w)**2
g[0, 3] = g[3, 0] = -r**2*(1 + 2*Kk)*s2*eps*w
g[3, 3] = r**2*(1 + 2*Kk)*s2
g[1, 1] = (1 + 2*Mp/(r - 2*m))/(1 - 2*m/r)
g[2, 2] = r**2*(1 + 2*Kk)
g = g.applyfunc(trunc)

# inverse by Neumann series around the diagonal background
g0 = g.subs(eps, 0)
g0i = sp.diag(*[1/g0[i, i] for i in range(4)])
dlt = (g - g0)
gi = g0i - g0i*dlt*g0i + g0i*dlt*g0i*dlt*g0i
gi = gi.applyfunc(trunc)
chk = (g*gi).applyfunc(trunc).applyfunc(sp.simplify)
assert chk == sp.eye(4), chk
print('inverse ok', time.time()-t0, flush=True)

# Christoffel symbols Gamma^a_{bc}
dg = [[[sp.diff(g[b, c], X[d]) for d in range(4)] for c in range(4)] for b in range(4)]
Gam = [[[0]*4 for _ in range(4)] for _ in range(4)]
for a in range(4):
    for b in range(4):
        for c in range(b, 4):
            s = 0
            for d in range(4):
                if gi[a, d] != 0:
                    s += gi[a, d]*(dg[d][c][b] + dg[d][b][c] - dg[b][c][d])
            Gam[a][b][c] = Gam[a][c][b] = trunc(s/2)
print('christoffel ok', time.time()-t0, flush=True)

# Ricci R_{bc} = d_a Gam^a_bc - d_c Gam^a_ba + Gam^a_ad Gam^d_bc - Gam^a_cd Gam^d_ba
Ric = sp.zeros(4, 4)
for b in range(4):
    for c in range(b, 4):
        s = 0
        for a in range(4):
            s += sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
            for d in range(4):
                s += Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a]
        Ric[b, c] = Ric[c, b] = trunc(s)
print('ricci ok', time.time()-t0, flush=True)
Rs = trunc(sum(gi[a, b]*Ric[a, b] for a in range(4) for b in range(4)))
Gmix = sp.zeros(4, 4)  # G^a_b
for a in range(4):
    for b in range(4):
        Gmix[a, b] = trunc(sum(gi[a, c]*Ric[c, b] for c in range(4)) - sp.KroneckerDelta(a, b)*Rs/2)
print('einstein ok', time.time()-t0, flush=True)

# Fluid
P = p + eps**2*(rho + p)*(p0s + p2s*P2)
E = rho + eps**2*(rho + p)*(p0s + p2s*P2)*cs2inv
U = [1, 0, 0, eps*Om]
norm = trunc(sum(g[a, b]*U[a]*U[b] for a in range(4) for b in range(4)))
# u^t = (-norm)^(-1/2), series in eps
ut2 = trunc(sp.series(1/(-norm), eps, 0, 3).removeO())  # (u^t)^2
Ulow = [trunc(sum(g[a, b]*U[b] for b in range(4))) for a in range(4)]
Tmix = sp.zeros(4, 4)
for a in range(4):
    for b in range(4):
        Tmix[a, b] = trunc((E + P)*ut2*U[a]*Ulow[b] + sp.KroneckerDelta(a, b)*P)
EQ = (Gmix - 8*sp.pi*Tmix).applyfunc(trunc)
with open(sys.argv[1], 'wb') as f:
    pickle.dump({'EQ': EQ, 'ut2': ut2}, f)
print('done', time.time()-t0, flush=True)
