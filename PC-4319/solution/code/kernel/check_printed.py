"""Transcription check: reads the formulas printed in solution.md, (4.5)-(4.7) and Appendix A, and tests them.
(4.5): against the Lie derivative; (4.6), (4.7): against the brute-force linearised Einstein tensor (modes_lib.dEin_plus), symbolic l, M, Lambda
(the text uses M = 1, Lambda = 0); (A.6), the intermediate formulas and the eliminations: against the definitions and the printed (4.6), f = 1 - 2/r.
Usage: python3 check_printed.py [path to solution.md]"""
import re, sys, os
from modes_lib import *
here = os.path.dirname(os.path.abspath(__file__)); cand = [os.path.join(here, *up, 'solution.md') for up in (('..', '..'), ('..', '..', 'solution'))]
path = sys.argv[1] if len(sys.argv) > 1 else next(c for c in cand if os.path.exists(c))
text = open(path).read(); L, Ys = sp.symbols('L Y'); F = {n: sp.Function(n)(r) for n in 'ABIJGPQabp'}; d = sp.diff; bad = []
TOK = re.compile(r"\\frac|\\sqrt|\d+|[A-Za-z]|'|[-+()\[\]{}^/=,.]")
def tokens(s):
    s = re.sub(r'\\(?:big|Big|bigg|Bigg)[lr]?(?![a-z])', '', s); s = re.sub(r'\\\\|&|\\,|\\quad|\\qquad|\s|\{\}', ' ', s).replace('\\tfrac', '\\frac'); out = []; i = 0
    while i < len(s):
        if s[i] == ' ': i += 1; continue
        m = TOK.match(s, i)
        if not m: raise ValueError('unknown symbol in formula: ' + s[i:i+30])
        out.append(m.group()); i = m.end()
    return out
class Parser:
    def __init__(self, t): self.t = t; self.i = 0
    def peek(self): return self.t[self.i] if self.i < len(self.t) else None
    def next(self): x = self.t[self.i]; self.i += 1; return x
    def expr(self, stop):
        val = sp.Integer(0); sign = 1; first = True
        while self.peek() is not None and self.peek() not in stop:
            if self.peek() in '+-': sign = 1 if self.next() == '+' else -1
            elif not first: raise ValueError('operator expected at %s' % self.t[self.i:self.i+6])
            v = sp.Integer(1); n = 0
            while self.peek() is not None and self.peek() not in stop and self.peek() not in '+-':
                if self.peek() == '/': assert n > 0; self.next(); v /= self.factor()
                else: v *= self.factor(); n += 1
            assert n > 0, 'empty term'; val += sign*v; first = False
        return val
    def primes(self, v):
        n = 0
        while self.peek() == "'": self.next(); n += 1
        return d(v, r, n) if n else v
    def arg(self):                       # argument of \frac, \sqrt or ^: group, or a single letter or digit
        if self.peek() == '{': self.next(); v = self.expr('}'); assert self.next() == '}'; return v
        x = self.t[self.i]
        if x.isdigit() and len(x) > 1: self.t[self.i] = x[1:]; return sp.Integer(x[0])      # \frac12 -> 1, 2
        return self.primes(self.atom(self.next()))
    def atom(self, x):
        if x.isdigit(): return sp.Integer(x)
        if x in ('L', 'Y', 'r', 'f'): return {'L': L, 'Y': Ys, 'r': r, 'f': f}[x]
        return F[x]
    def factor(self):
        x = self.next()
        if x == '\\frac': a = self.arg(); b = self.arg(); v = a/b
        elif x == '\\sqrt': v = sp.sqrt(self.arg())
        elif x in '([': v = self.expr(')]'); assert self.next() in ')]'
        else: v = self.atom(x)
        n = 0
        while self.peek() == "'": self.next(); n += 1
        if self.peek() == '^': self.next(); e = self.arg(); v = (d(v, r, n) if n else v)**e; n = 0
        return d(v, r, n) if n else v
def parse(s): p = Parser(tokens(s)); v = p.expr(','); assert p.peek() in (None, ','), p.t[p.i:]; return v
def after(label, s, end=None):           # text after the label (which must occur once in s): up to `end`, else up to the next ',' or '.' at depth 0
    assert s.count(label) == 1, (s.count(label), label); rest = s[s.index(label) + len(label):]
    if end: return rest[:rest.index(end)]
    depth = 0
    for j, c in enumerate(rest):
        depth += (c in '([{') - (c in ')]}')
        if c in ',.' and depth == 0 and rest[j-1] != '\\': return rest[:j]
        if rest.startswith('$$', j) or rest.startswith('\\end', j) or rest.startswith('$', j): return rest[:j]
def test(name, z):
    z = sp.simplify(z.doit() if hasattr(z, 'doit') else z)
    if z != 0: bad.append(name); print('MISMATCH in', name, ':', str(z)[:160])
S45 = text[text.index('acts by\n$$'):text.index('\\tag{4.5}')]; S46 = text[text.index('\\big(D\\mathrm{Ein}(k)|_{TS^2}\\big)_{\\rm tf}=r^2'):text.index('\\tag{4.7}')]; app = text[text.index('## Appendix A'):text.index('## Appendix B')]
# ---- (4.5) against Lie_xi g on the axisymmetric representative
Y = sp.Function('Y')(th); dY = d(Y, th); s1 = sp.sin(th); c1 = sp.cos(th); om = s1*dY; W = d(om, th) - 2*c1/s1*om; Htt = d(Y, th, 2); Hpp = s1*c1*dY
def red(e):
    Y2 = -c1/s1*dY - L*Y; Y3 = d(Y2, th).subs(d(Y, th, 2), Y2); Y4 = d(Y3, th).subs(d(Y, th, 2), Y2)
    return sp.simplify(sp.expand(e.subs(d(Y, th, 4), Y4).subs(d(Y, th, 3), Y3).subs(d(Y, th, 2), Y2)))
def tensor(A, B, I, J, G, P, Q):         # (4.3)
    m = sp.zeros(4, 4); m[0, 0] = 2*A*Y*f; m[1, 1] = B*Y/f; m[1, 2] = m[2, 1] = I*dY; m[1, 3] = m[3, 1] = P*om
    m[2, 2] = r**2*(J*Y + G*Htt); m[3, 3] = r**2*(J*Y*s1**2 + G*Hpp); m[2, 3] = m[3, 2] = r**2*Q*W; return m
D45 = {n: parse(after(n + '\\mapsto ', S45)) - F[n] for n in 'ABIJGPQ'}
xi = [0, F['a']*Y, F['b']*dY, F['p']*r**2*om]; LX = lie(xi); T = tensor(*(D45[n] for n in 'ABIJGPQ'))
for i in R4:
    for j in range(i, 4):
        if red(LX[i, j] - T[i, j]) != 0: bad.append('(4.5)'); print('MISMATCH in (4.5), component', i, j)
print('(4.5) as printed:', 'OK' if not bad else 'FAILED')
# ---- (4.6), (4.7) against the brute-force linearised Einstein tensor
E = {k: parse(after('\\mathcal E_{%s}&=' % v, S46)) for k, v in {'tt': '\\tau\\tau', 'rr': 'rr', 'rth': 'r\\vartheta', 'tf': '\\rm tf'}.items()}
Er = parse(after('D\\mathrm{Ein}(k)_{r\\cdot}=', S46[S46.index('For odd $k$'):], '\\,P\\star dY'))
De = dEin_plus(tensor(F['A'], F['B'], 0, F['J'], 0, 0, 0)); Do = dEin_plus(tensor(0, 0, 0, 0, 0, F['P'], 0)); n0 = len(bad)
for name, z in (('E_tautau', De[0, 0] - E['tt']*f*Y), ('E_rr', De[1, 1] - E['rr']*Y/f), ('E_rtheta', De[1, 2] - E['rth']*dY), ('no rphi part', De[1, 3]), ('no tau-r part', De[0, 1]),
                ('E_tf', De[2, 2] - De[3, 3]/s1**2 - r**2*E['tf']*(Htt - Hpp/s1**2)), ('no thetaphi part', De[2, 3]), ('(4.7)', Do[1, 3] - Er*F['P']*om), ('(4.7), dY part', Do[1, 2])):
    if red(z) != 0: bad.append(name); print('MISMATCH in', name)
print('(4.6), (4.7) as printed, symbolic l, M, Lambda:', 'OK' if len(bad) == n0 else 'FAILED')
# ---- Appendix A, f = 1 - 2/r. Definitions with N^2 = f(1+2eAY), u^2 = (1+eBY)/f, rho^2 = r^2(1+eJY), Y constant in r, Laplacian of Y = -L Y
e = sp.symbols('epsilon'); f0 = 1 - 2/r; at = lambda z: sp.sympify(z).subs({M: 1, Lam: 0}).doit(); lin = lambda z: d(z, e).subs(e, 0); n1 = len(bad)
A, B, J = F['A'], F['B'], F['J']; q = sp.sqrt(f); put = lambda z, **k: z.subs({F[n]: sp.sympify(v) for n, v in k.items()}).doit()
nu = lambda z: q/sp.sqrt(1 + e*B*Ys)*d(z, r); k0 = nu(sp.log(f*(1 + 2*e*A*Ys))/2); k1 = nu(sp.log(r**2*(1 + e*J*Ys))/2)
RS = (2 + e*L*J*Ys)/(r**2*(1 + e*J*Ys)); Rh = RS - 6*k1**2 - 4*nu(k1) + e*L*B*Ys/r**2
def part(a, b=None): i = app.index(a); return app[i:app.index(b, i)] if b else app[i:]
def chk(name, printed, value): test(name, at(printed - value))
A6 = part('*Linearisation.*', '\\tag{A.6}'); TT = part('that is\n$$', '*$rr$.*'); RR = part('*$rr$.*', '*$r\\cdot$.*'); RT = part('*$r\\cdot$.*', '*Trace-free part.*')
chk('kappa_0', parse(after('$\\kappa_0=', A6, '$')), k0.subs(e, 0)); chk('kappa_1', parse(after('$\\kappa_1=', A6, '$')), k1.subs(e, 0))
for name, label, value in (('delta kappa_0', '\\delta\\kappa_0=', lin(k0)), ('delta kappa_1', '\\delta\\kappa_1=', lin(k1)), ('delta R_Sigma', '\\delta R_\\Sigma=', lin(RS)),
                           ('delta(Lap N/N)', '\\delta(N^{-1}\\Delta_\\Sigma N)=', -L*A*Ys/r**2), ('delta(Lap u/u)', '\\delta(u^{-1}\\Delta_\\Sigma u)=', -L*B*Ys/(2*r**2))): chk(name, parse(after(label, A6)), value)
chk('delta(nu(kappa_1))', parse(after('\\delta(\\nu(\\kappa_1))=', TT)), lin(nu(k1))); chk('-12 k1 dk1', parse(after('-12\\kappa_1\\delta\\kappa_1=', TT)), (-12*k1*lin(k1)).subs(e, 0))
chk('delta R_h', parse(after('\\delta R_h=', TT, '=-2')), lin(Rh)); chk('delta R_h = -2 E_tautau Y', -2*E['tt']*Ys, lin(Rh))
chk('rr line', parse(after('\\\\&\\quad=', RR, '=\\mathcal E_{rr}Y')), E['rr']*Ys); chk('rr, definition', E['rr']*Ys, lin(2*k0*k1 + k1**2 - RS/2 - e*L*A*Ys/r**2))
raw = after('this is\n$$', RT, '=\\sqrt f'); assert raw.count('dY') == 2; chk('r. line', parse(raw.replace('dY', ' ')), q*E['rth'])
l2 = part('### Eliminations', '*$\\ell=1$'); l1 = part('*$\\ell=1$, $I=J=0$.*', '*$\\ell=0$, $J=0$.*'); l0 = part('*$\\ell=0$, $J=0$.*')
v1 = parse(after('$2\\mathcal E_{r\\vartheta}=', l2, '$')); chk('l>=2: 2 E_rtheta', v1, 2*put(E['rth'], A=-B/2)); Jp = v1 + d(J, r); assert not at(Jp).simplify().has(J)
v2 = parse(after('2r^2\\mathcal E_{rr}=', l2, '.$$')); chk('l>=2: 2 r^2 E_rr', v2, 2*r**2*put(E['rr'], A=-B/2).subs(d(J, r), Jp)); Js = at(sp.solve(at(v2), J)[0]); J2 = d(at(Jp), r)
chk("l>=2: J''", parse(after("$J''=", l2, '$')), J2)
tt2 = at(put(E['tt'], A=-B/2)).subs(d(J, r, 2), J2).subs(d(J, r), at(Jp)).subs(J, Js); one, two = after('\\mathcal E_{\\tau\\tau}=fB', l2, '.$$').split('=\\tfrac1{r^2}(')
chk('l>=2: E_tautau, first form', parse('fB' + one), tt2); chk('l>=2: E_tautau, second form', parse('\\tfrac1{r^2}(' + two), tt2)
u1 = parse(after('$2r(r-2)\\mathcal E_{r\\vartheta}=', l1, '$')); u2 = parse(after('$r^2\\mathcal E_{rr}=', l1, '$')); u3 = parse(after('\\,\\mathcal E_{r\\vartheta}=', l1, '.$$'))
chk('l=1: E_rtheta', u1, 2*r*(r - 2)*put(E['rth'], J=0)); chk('l=1: E_rr', u2, r**2*put(E['rr'], J=0).subs(L, 2)); chk('l=1: combination', u3, (r - 1)*u2 + u1)
chk('l=0: E_tautau', parse(after('$r^2\\mathcal E_{\\tau\\tau}=', l0, '$')), r**2*put(E['tt'], J=0).subs(L, 0)); chk('l=0: E_rr', parse(after('$r^2\\mathcal E_{rr}=', l0, '$')), r**2*put(E['rr'], J=0).subs(L, 0))
# ---- the equations used in the proof of Proposition 4.6 for l >= 2
i = text.index('- **$\\ell\\ge2$, even.**'); pr = text[i:text.index('- **$\\ell=1$, even.**', i)].replace('\\bar ', '')
chk("proof: J'", parse(after("gives $J'=", pr, '$')), Jp); chk('proof: (L-2) J', parse(after('gives $(L-2)J=', pr, '$')), (L - 2)*Js)
lh, rh = pr[pr.index('$$') + 2:pr.index('\\qquad')].split('='); chk('proof: equation for B', parse(lh) - parse(rh), f*tt2)
print('Appendix A and the equations in the proof of Proposition 4.6 as printed:', 'OK' if len(bad) == n1 else 'FAILED')
