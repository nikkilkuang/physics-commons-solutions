"""Referee's symbolic check of (4.1)-(4.6): start from the delay equation, derive the Fourier equation, compare with (4.2), (4.4), (4.5)."""
import sympy as sp
th, om, tau, s, r = sp.symbols('theta omega tau s r', positive=True)   # r = sqrt(s)
n = 4
z = {k: sp.Symbol('z_%s%d' % ('m' if k < 0 else 'p', abs(k))) for k in range(-n, n+1) if k != 0}
# --- the ODE for y = e^X - 1 from X'(t) = -alpha (e^{X(t-1)}-1), y(theta) = e^{X(theta/omega)} - 1
t, al = sp.symbols('t alpha', positive=True); X = sp.Function('X')
y_of = lambda th_: sp.exp(X(th_/om)) - 1
yp = sp.diff(y_of(th), th)
yp = yp.subs(sp.Derivative(X(th/om), th), -al*(sp.exp(X(th/om-1))-1)/om)     # chain rule: d/dtheta X(theta/omega) = X'(theta/omega)/omega
if yp.has(sp.Subs): yp = yp.replace(lambda e: isinstance(e, sp.Subs), lambda e: -al*(sp.exp(X(th/om-1))-1))
target = -(al/om)*(sp.exp(X((th-om)/om))-1)*(1+y_of(th))
print('ODE tau y\' = -y(theta-omega)(1+y) with tau = omega/alpha:', sp.simplify(sp.expand(yp-target)) == 0)
# --- Fourier coefficients with y = r sum_odd z_k e^{ik th} + r^2 sum_even z_k e^{ik th}, here z_{+-1} symbolic
E = sp.Symbol('E')                     # e^{i theta}
w = sp.Symbol('w')                     # e^{-i omega}
Y = {k: (r if k % 2 else r**2)*z[k] for k in z}
coef = {}
for k in range(-2*n, 2*n+1):
    c = 0
    if k in Y: c += tau*sp.I*k*Y[k] + w**k*Y[k]
    c += sum(w**j*Y[j]*Y[k-j] for j in Y if (k-j) in Y)
    coef[k] = sp.expand(c)
def c_jl(j, l): return 1 if (j % 2 and l % 2) else r**2
def H(k): return (sp.I*k*tau+w**k)*z.get(k, 0) + sum(c_jl(j, k-j)*w**j*z[j]*z[k-j] for j in z if (k-j) in z)
ok = all(sp.simplify(sp.expand(coef[k]/(r if k % 2 else r**2) - H(k))) == 0 for k in range(-2*n, 2*n+1) if k != 0)
print('(4.2) = Fourier coefficient / sqrt(s) (odd), / s (even), |k| <= %d:' % (2*n), ok)
# --- (4.4)
ok = True
S = sp.Symbol('S')
def HS(k, zz=z): return (sp.I*k*tau+w**k)*zz.get(k, 0) + sum((1 if (j % 2 and (k-j) % 2) else S)*w**j*zz[j]*zz[k-j] for j in zz if (k-j) in zz)
for k in range(-2*n, 2*n+1):
    if k == 0: continue
    ok &= sp.expand(sp.diff(HS(k), tau) - sp.I*k*z.get(k, 0)) == 0
    ok &= sp.expand(sp.diff(HS(k), S) - sum(w**j*z[j]*z[k-j] for j in z if (k-j) in z and not (j % 2 and (k-j) % 2))) == 0
    for j in z:
        l = k-j
        f = (sp.I*j*tau+w**j if k == j else 0) + ((1 if (j % 2 and l % 2) else S)*(w**j+w**l)*z[l] if l in z else 0)
        ok &= sp.expand(sp.diff(HS(k), z[j]) - f) == 0
print('(4.4):', ok)
# --- (4.5): d/domega with w = e^{-i omega}
ok = True
for k in range(-2*n, 2*n+1):
    if k == 0: continue
    lhs = sp.diff(HS(k), w)*(-sp.I*w)
    rhs = -sp.I*k*w**k*z.get(k, 0) - sp.I*sum(j*(1 if (j % 2 and (k-j) % 2) else S)*w**j*z[j]*z[k-j] for j in z if (k-j) in z)
    ok &= sp.expand(lhs-rhs) == 0
print('(4.5):', ok)
# --- (4.6): Hopf point
val = {S: 0, tau: 1, w: -sp.I, z[1]: 1, z[-1]: 1, z[2]: (2-sp.I)/5, z[-2]: (2+sp.I)/5, z[3]: 0, z[-3]: 0, z[4]: 0, z[-4]: 0}
print('(4.6) solves H = 0 at omega = pi/2:', all(sp.simplify(HS(k).subs(val)) == 0 for k in range(-2*n, 2*n+1) if k != 0), ' (H_0 component not required; value of the k = 0 coefficient / s:', sp.simplify(sum(w**j*z[j]*z[-j] for j in (1, -1)).subs(val)), ')')
# --- tangent at the Hopf point: solve D_x H v = -d_omega H in the modes |k| <= 4
v = {q: sp.Symbol('v_'+str(q)) for q in ['tau', 's']+[k for k in z if abs(k) >= 2]}
eqs = []
for k in range(-n, n+1):
    if k == 0: continue
    e = sp.diff(HS(k), w)*(-sp.I*w) + sp.diff(HS(k), tau)*v['tau'] + sp.diff(HS(k), S)*v['s'] + sum(sp.diff(HS(k), z[j])*v[j] for j in z if abs(j) >= 2)
    eqs.append(sp.expand(e.subs(val)))
sol = sp.solve(eqs, list(v.values()), dict=True)[0]
print('tangent at the Hopf point: tau\' =', sp.nsimplify(sp.simplify(sol[v['tau']])), ' s\' =', sp.nsimplify(sp.simplify(sol[v['s']])), ' z_2\' =', sp.simplify(sol[v[2]]), ' z_3\' =', sp.simplify(sol[v[3]]), ' z_4\' =', sp.simplify(sol[v[4]]), '; alpha\'(pi/2) =', sp.N(1-sp.pi/2*sol[v['tau']]))
