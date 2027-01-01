"""Strength of the frozen random field of the beta-equation (solution.md Sec. 2.2).
Part 1 (computer algebra): critical combination c = 2 dp - dq, variance of its sampling noise for free and for fixed diagonal, the same from the
replica quadratic form (m -> 1), and saturation of the Cauchy-Schwarz bound for one hard species coupled to one soft mode.
Part 2 (numbers): hard spheres (A2) and square well (A3): density part, hard-mode part, bound (2.7), temperature of ladder loops, scales in d = 3."""
import io, contextlib, runpy, sys, numpy as np, sympy as sp
ok = lambda name, c: print(('PASS ' if c else 'FAIL ')+name, flush=True)
def algebra():
    S, F, Ph, m, d, k1, Sb = sp.symbols('S F Phi m delta kappa1 S_b', positive=True); chi = S-F; q, dd = sp.symbols('q dd')
    K = chi*Ph*sp.Matrix([[S, -F], [2*F, S-3*F]]); l = sp.Matrix([[2, -1]]); l2 = sp.Matrix([[1, -1]])   # linearised p = S chi M[p], q = chi^2 (S M[p]^2+M[q])
    chi_, Mp, Mq = 1/(1/S+sp.Symbol('Mq')), sp.Symbol('Mp'), sp.Symbol('Mq'); P, Q = S*chi_*Mp, chi_**2*(S*Mp**2+Mq); at = {Mp: F/(S*chi), Mq: F/(S*chi)}
    J = sp.Matrix([[sp.diff(P, Mp), sp.diff(P, Mq)], [sp.diff(Q, Mp), sp.diff(Q, Mq)]]).subs(at)*Ph; ok('linearisation of the reference-state equations', sp.simplify(J-K) == sp.zeros(2, 2))
    ok('2dp-dq is a left eigenvector, eigenvalue (S-F)^2 dM/dF (critical)', sp.simplify(l*K-chi**2*Ph*l) == sp.zeros(1, 2)); ok('dp-dq is a left eigenvector, eigenvalue (S-F)(S-2F) dM/dF (not critical)', sp.simplify(l2*K-chi*(S-2*F)*Ph*l2) == sp.zeros(1, 2))
    C = sp.Matrix([[S*F+F**2, 2*F**2], [2*F**2, 2*F**2]]); ok('free diagonal: var(2 eta_p - eta_q) = 2F(2S-F)', sp.simplify((l*C*l.T)[0]-2*F*(2*S-F)) == 0)
    M = F/(S*chi); ca = 2*chi*sp.sqrt(M)*(1-chi*M); cb = -chi**2*M; ok('fixed diagonal: 2F(2S-F)(1-f)^2', sp.simplify(ca**2*S+cb**2*2-2*F*(2*S-F)*chi**2/S**2) == 0)
    D, B = 1/(S-F), -F/((S-F)*(S-F+m*F)); e = dd-q; al = (D+m*B)*q+B*e; form = al**2*m+2*al*D*e+D**2*e**2                         # Tr[(G^-1 dG)^2]/m, uniform dG
    ser = lambda x, n: sp.simplify(sp.diff(x.subs(m, 1+d), d, n).subs(d, 0)/sp.factorial(n)); cq = -ser(form.subs(dd, 0), 2)/q**2; c1 = ser(sp.expand(form), 1).expand().coeff(q, 1).coeff(dd, 1)
    ok('replicas, fixed diagonal: -(m2+m3) term = 2F(2S-F)/(S^2 chi^2)', sp.simplify(2*cq-2*F*(2*S-F)/(S**2*chi**2)) == 0); ok('replicas, free diagonal: 2F(2S-F)/chi^4', sp.simplify(2*cq+(c1/2)**2*2*S**2-2*F*(2*S-F)/chi**4) == 0)
    S0 = 1/(1/Sb-k1**2*S**2/2); A = -k1*F*(2*S-F)/chi**2; tot = 2*F*(2*S-F)/chi**4+A**2*S0; cuu = (1/chi**2-(S+F)/(S*chi**2))/2; cuv = F/(S*chi**2); cvv = (S-2*F)/(S*chi**2)/4
    v2 = sp.simplify(1/(2*(cvv-cuv**2/(4*cuu)))); F0 = S0-1/(1/Sb-k1**2/4*v2); ok('one hard species + soft mode: A^2 S0 + hard part = A^2 S0^2/F0 (bound saturated)', sp.simplify(tot-A**2*S0**2/F0) == 0)
def numbers(name, q, f, b, dsdn, S0, F0, n, mu3=None, Gam=None):
    w = q**2*(q[1]-q[0])/(2*np.pi**2); hard = np.sum(b**2*2*f*(2-f)/(1-f)**2/w); fix = np.sum(b**2*2*f*(2-f)/w); T = np.sum(b**2/w); dens = dsdn**2*n*S0; low = dens*S0/F0
    print(f"{name}: density part (dsdn)^2 n S0 = {dens:.5f}; hard modes {hard:.5g} (fixed diagonal {fix:.4g}); sum {dens+hard:.5f}; right side of the bound (2.7) with MCT f0, (dsdn)^2 n S0^2/F0 = {low:.5f}; [(dsdn)^2 n F0 = {dsdn**2*n*F0:.5f}]; ladder temperature T = {T:.4g}")
    if mu3 is None: return
    for nm, D in (('sum', dens+hard), ('lower bound', low)):
        g0 = (D/np.sqrt(mu3)/Gam**1.5)**(1/3); print(f"   d=3 scales with {nm}: g0={g0:.3f} sigma_G={mu3*g0**3:.4f} xi0={np.sqrt(Gam/mu3)/g0:.3f} l0={np.sqrt(np.pi**2/6/mu3/g0):.3f}  mu3 g0^2 T/Dsig2={mu3*g0**2*T/D:.2g}")
if __name__ == '__main__':
    algebra(); z = np.load('../data/a3_msa_d03.npz'); g = lambda k: float(z[k]); numbers('square well A3 (MSA, width 0.03)', z['q'], z['f'], z['b'], g('dsdn'), g('S0'), g('Fc0'), 6*g('phi')/np.pi, g('mu3'), g('Gamma'))
    sys.argv = ['run_hs.py', '300', '0.2']
    with contextlib.redirect_stdout(io.StringIO()): ns = runpy.run_path('run_hs.py')
    nz = ns['nz']; numbers('hard spheres A2 (PY)', ns['m'].q, ns['f'], ns['cr']['b'], nz['dsdn'], nz['S0'], nz['Fc0'], 6*ns['phi']/np.pi)
