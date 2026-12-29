#!/usr/bin/env python3
"""Identities used in step4_stationarity.md, with computer algebra (sympy).  Equation numbers are those of the text."""
import sympy as sp
ok = True
def zero(name, x):
    global ok; x = sp.simplify(x); good = x == 0; ok &= good; print(("ok   " if good else "FAIL ")+name+("" if good else f": {x}"))
# (4.1) commutators of d_j = a_j - sum_i B_ij^* f_i for a general matrix B (3 outgoing, 2 incoming packets).  Commutator form [z_i, z_j^*] of (f1, f2, f3, a1, a2):
B = sp.Matrix(3, 2, lambda i, j: sp.Symbol(f"p{i}{j}", real=True)+sp.I*sp.Symbol(f"q{i}{j}", real=True)); M = sp.Matrix(sp.BlockMatrix([[sp.eye(3), B], [B.H, sp.eye(2)]]))
d = sp.Matrix(sp.BlockMatrix([[-B.H, sp.eye(2)]]))                                                    # rows: d_j as combination of (f, a);  [u, v^*] = u M v^dagger
zero("(4.1) [d_j, f_i^*] = 0", sum((abs_ := (d*M*sp.Matrix(sp.BlockMatrix([[sp.eye(3), sp.zeros(3, 2)]])).H).applyfunc(sp.expand)).applyfunc(lambda z: z*sp.conjugate(z))))
zero("(4.1) [d_j, d_j'^*] = (1 - B^*B)_jj', (B^*B)_jj' = sum_i B_ij^* B_ij'", sum(((d*M*d.H-(sp.eye(2)-B.H*B)).applyfunc(sp.expand)).applyfunc(lambda z: z*sp.conjugate(z))))
# one frequency: values quoted after (6.4)
n, z, x, mu, s, ph = sp.symbols("n z x mu s phi", positive=True); G = 1/(1+z); r = sp.sqrt(z/(1+z))*sp.exp(sp.I*ph); y = 1/sp.sqrt(G)          # Gamma = 1/(1+z), z > 0, covers 0 < Gamma < 1
v = sp.Matrix([1, -sp.conjugate(r)*y]); N = G*n*v*v.H; zero("(6.4) the eigenvalue that is not zero is n", sp.simplify(N.trace()-n)); zero("(6.4) rank one", sp.simplify(N.det())); zero("(6.4) cc element is (1-Gamma) n", sp.simplify(N[1, 1]-(1-G)*n))
t = sp.sqrt(G); f, c = sp.Matrix([t, sp.conjugate(r)]), sp.Matrix([-r, t])                          # f = t b + r' a, c = -r'^* b + t a as vectors (b, a), conjugated; b has n quanta, a is empty
P = sp.diag(n, 0); zero("picture near the barrier: <f^*f>, <c^*c>, |<c^*f>|^2", sum(sp.simplify(z)**2 for z in ((f.H*P*f)[0]-G*n, (c.H*P*c)[0]-(1-G)*n, sp.simplify((c.H*P*f)[0]*(f.H*P*c)[0])-G*(1-G)*n**2)))
# entropy function
g = lambda z: (z+1)*sp.log(z+1)-z*sp.log(z)
F = s*sp.log(1+x/s)+x*sp.log(x+s); zero("A(ii) d/ds of the primitive is ln(1+x/s)", sp.diff(F, s)-sp.log(1+x/s)); zero("A(ii) g(x) = int_0^1 ln(1+x/s) ds", sp.simplify(sp.expand_log(F.subs(s, 1)-sp.limit(F, s, 0)-g(x), force=True)))
zero("section 9: ln(1+1/x) = int_0^1 ds/(x+s)", sp.simplify(sp.expand_log(sp.integrate(1/(x+s), (s, 0, 1))-sp.log(1+1/x), force=True)))
h2 = lambda z: -z*sp.log(z)-(1-z)*sp.log(1-z); zero("(3.2) (1+y) h2(y/(1+y)) = g(y)", sp.simplify(sp.expand_log((1+x)*h2(x/(1+x))-g(x), force=True)))
zero("(3.2) g(y) - h2(y) = (1+y) ln(1+y) + (1-y) ln(1-y); its second derivative is 2/(1-y^2) > 0, value and slope 0 at y = 0", sp.simplify(sp.diff(g(x)-h2(x), x, 2)-2/(1-x**2))**2+sp.simplify(g(x)-h2(x)-(1+x)*sp.log(1+x)-(1-x)*sp.log(1-x))**2)
D = g(mu)+sp.diff(g(mu), mu)*(x-mu)-g(x); zero("(8.2) g(mu)+g'(mu)(x-mu)-g(x) = x ln(x/mu)-(1+x)ln((1+x)/(1+mu))", sp.simplify(sp.expand_log(D-(x*sp.log(x/mu)-(1+x)*sp.log((1+x)/(1+mu))), force=True)))
zero("(8.2) x(x/mu-1) + (1+x)((1+mu)/(1+x)-1) = (x-mu)^2/mu", x*(x/mu-1)+(1+x)*((1+mu)/(1+x)-1)-(x-mu)**2/mu)
zero("section 11: g(N) = ln(1+N) + N ln(1+1/N)", sp.simplify(sp.expand_log(g(x)-sp.log(1+x)-x*sp.log(1+1/x), force=True)))
n1 = sp.Symbol("n1", positive=True); zero("comparison: D = g(n)-g((1-G)n)-Gn ln(1+1/n) is the relative entropy of (1-G)n to n", sp.simplify(sp.expand_log((g(n)-g((1-G)*n)-G*n*sp.log(1+1/n))-((1-G)*n*sp.log(((1-G)*n)/n)-(1+(1-G)*n)*sp.log((1+(1-G)*n)/(1+n))), force=True)))
# window and offsets
th = sp.Function("theta"); o_, o1, W_, et = sp.symbols("omega omega1 W eta", positive=True); zero("(2.2) w^2(om) + w^2(om+W) = 1 at the lower edge, for every step function theta (the other factor of (2.1) is 1 there)", sp.sin(sp.pi/2*th((o_-o1+et)/(2*et)))**2+sp.cos(sp.pi/2*th(sp.simplify((o_+W_-(o1+W_)+et)/(2*et))))**2-1)
W, S, w, h0, h1 = sp.symbols("W S w h0 h1", positive=True); a, b = sp.symbols("a b", complex=True); u = sp.sqrt(1-w**2)                         # at the lower edge: w(omega) = w, w(omega+W) = u
q0 = lambda sg: (1-w**2)*a-w*u*sp.exp(-sg*sp.I*W*S)*b; q1 = lambda sg: (1-u**2)*b-w*u*sp.exp(sg*sp.I*W*S)*a                                          # (1-Pi_s) psi at omega and omega+W; psi = (a, b)
ex = sp.expand(h0*q0(1)*(sp.conjugate(a)*(1-w**2)-w*u*sp.exp(sp.I*W*S)*sp.conjugate(b))+h1*q1(1)*(sp.conjugate(b)*(1-u**2)-w*u*sp.exp(-sp.I*W*S)*sp.conjugate(a)))
av = sp.simplify(sp.integrate(ex, (S, 0, 2*sp.pi/W))*W/2/sp.pi); H0 = (1-w**2)**2*h0+w**2*u**2*h1; H1 = (1-u**2)**2*h1+u**2*w**2*h0
zero("(9.4) average over the offsets is multiplication by h~", sp.simplify(sp.expand(av-H0*a*sp.conjugate(a)-H1*b*sp.conjugate(b))))
pr = sp.Matrix([[w**2, w*u], [w*u, u**2]]); zero("(2.5) is a projection (2x2 block at the edge, s = 0)", sum((pr*pr-pr).applyfunc(sp.simplify).applyfunc(lambda z: z**2)))
print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED")
