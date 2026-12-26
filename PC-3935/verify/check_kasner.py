"""Exact check of the identities (D1), (D3) = (7.1), (D2) = (7.2), (D3b) = (7.3), (D4) = (7.4), (D6) = (8.13) of solution.md on Kasner-type Einstein metrics with Lam>0
   G = dt^2 + sum a_i(t)^2 dx_i^2,  a_i = V^{1/3} exp(q_i B), B'=1/V, V = V0 sin(sqrt(3 Lam) t),
   3 Lam V0^2 = (3/2) sum q_i^2.   Here everything depends on t only; delta is O(1)."""
import sympy as sp
t, Lam, q1, q2 = sp.symbols('t Lambda q1 q2', real=True)
q = [q1, q2, -q1-q2]
V = sp.Function('V')(t)
H = [sp.diff(V, t)/(3*V)+qi/V for qi in q]
Vp = sp.diff(V, t)
Q = sum(qi**2 for qi in q)
# rules: V'' = -3 Lam V , V'^2 = (3/2) Q - 3 Lam V^2
def red(e):
    e = sp.together(e.doit())
    for _ in range(4):
        e = e.subs(sp.diff(V, t, 4), 9*Lam**2*V).subs(sp.diff(V, t, 3), -3*Lam*Vp).subs(sp.diff(V, t, 2), -3*Lam*V)
    v, w = sp.symbols('v w')
    e = sp.together(e.subs(Vp, w).subs(V, v)); n, d = sp.fraction(e)
    rel = w**2-(sp.Rational(3, 2)*Q-3*Lam*v**2)
    n = sp.rem(sp.expand(n), rel, w); return sp.simplify(sp.factor(n)/d)
lam = [-H[1]*H[2]-Lam/3, -H[0]*H[2]-Lam/3, -H[0]*H[1]-Lam/3]      # W+ eigenvalues (K_jk - Lam/3)
ok = True
def show(name, val):
    global ok; ok = ok and all(v == 0 for v in (val if isinstance(val, list) else [val])); print(name, val)
show('trace', red(sum(lam)))
show('K_ti=K_jk', [red(-(sp.diff(H[i], t)+H[i]**2)-(-H[(i+1) % 3]*H[(i+2) % 3])) for i in range(3)])
V2, V3 = -H[2], -H[1]                      # dt-components of V_12, V_13
l1, l2, l3 = lam
show('D1', red(sp.diff(l1, t)-((l1-l2)*V2+(l1-l3)*V3)))
S, D = V2+V3, V2-V3; de = (l2-l3)/(2*l1)
lap = lambda f: sp.diff(f, t, 2)+sum(H)*sp.diff(f, t)
div = lambda X: sp.diff(X, t)+sum(H)*X
show('D2', red(lap(l1)-(2*Lam*l1-6*l1**2+2*(l1**2+l2**2+l3**2)+2*(l1-l2)*V2**2+2*(l1-l3)*V3**2)))
show('D3', red(sp.diff(l1, t)/l1-(sp.Rational(3, 2)*S-de*D)))
show('D3b', red(div(S)-(4*Lam/3-2*l1-(S**2-D**2)/2)))
# (D4) divided by lam1^{2/3}:  -(div(de D) + (2/3) (log lam1)' de D) = 4 de^2 lam1 + (3/4-de^2/3) D^2
show('D4', red(-(div(de*D)+sp.Rational(2, 3)*sp.diff(l1, t)/l1*de*D)-(4*de**2*l1+(sp.Rational(3, 4)-de**2/3)*D**2)))
g = sp.diff(l1, t)/l1
show('D6', red(lap(l1)/l1-g**2 - (2*Lam-3*l1+4*de**2*l1-g**2/3+2*(sp.Rational(3, 4)-de**2/3)*D**2)))
import random
random.seed(1)
v, w = sp.symbols('v w')
for _ in range(3):
    a, b = random.uniform(-1, 1), random.uniform(-1, 1); L = 1.0
    Qn = float(Q.subs({q1: a, q2: b})); vv = random.uniform(0.2, 0.9)*(Qn/2/L)**0.5; ww = (1.5*Qn-3*L*vv**2)**0.5
    ls = [float(x.subs(Vp, w).subs(V, v).subs({w: ww, v: vv, q1: a, q2: b, Lam: L})) for x in lam]
    s = sorted(ls)[::-1]; print('sample eigenvalues', [round(x, 4) for x in ls], 'delta(top)=', round((s[1]-s[2])/2/s[0], 4))
print('ALL PASS' if ok else 'SOME FAILED')
