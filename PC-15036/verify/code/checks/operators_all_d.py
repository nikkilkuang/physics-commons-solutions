"""Graviton: the removable worldline operators O_R = int dtau R and O_V = int dtau R_{mn} v^m v^n in any dimension d (solution.md, Sec. 5, Delta C = 0 for the graviton).
A pole of their coefficients at d=3 would leave the derivative of I+II with respect to d as a finite remainder.  graviton_operators.py tests I+II=0 at d=3 and d=5 only (explicit
components); this script does it for rational d in exact arithmetic with separate vertices (FORM):
   I  : second variation of O on the background of the tide,
   II : second variation of S_EH on the background tide + c delta^d(x) z_{mn}, the contact term that O induces;  z = a eta + b v v, a = -2/(d-1), b = 0 (O_R), a = 1/(d-1), b = 1 (O_V).
Temporal gauge, xi = 1, order tide^2, measure d^dk/pi^(d/2):  int (k^2+1)^-n = Gamma(n-d/2)/Gamma(n), so that I and II are Gamma(1-d/2) times rational numbers.
Gauge of the background: electric tide in the coordinates x+zeta, zeta_i = al E_ij x_j x^2 + be x_i (x.E.x)  (al = be = 0: Sec. 3);  magnetic tide: parameter bb of mag_background.py.
usage: operators_all_d.py scan E|B|0 [workers]        29 values of d, comparison with the closed forms below (E 25 s, B 2 min with 3 workers); 0: without a tide
       operators_all_d.py E|B gauge d1,d2,...         single values, e.g.  E 0,0 3,17/5   B 1/5 3   E 1/3,-1/3 3 (the last one: 6 min)"""
import os, re, sys, time
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as Fr
sys.path.insert(0, os.environ.get('LOVECODE') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
import sympy as sp
from formrun import run
import loops, vertices as tv, mag_vertices as mv
FULL = os.environ.get('FULL') == '1'
CLOSED = {   # I/Gamma(1-d/2) = -II/Gamma(1-d/2)
 ('E', 'R'): lambda d: (d+1)*(3*d**7-25*d**6+87*d**5+21*d**4+182*d**3-1124*d**2-392*d+384)/(48*d*(d-1)*(d+2)),
 ('E', 'V'): lambda d: -(d+1)*(d**8-13*d**7+89*d**6-27*d**5+1294*d**4-2672*d**3-8704*d**2+10752*d-5760)/(720*d*(d-1)*(d+2)),
 ('B', 'R'): lambda d: (d+1)*(5*d**5-18*d**4+13*d**3-12*d+144)/(2*d*(d-1)*(d+2)),
 ('B', 'V'): lambda d: (d-3)*(d-2)*(d+1)*(d**4-37*d**3+164*d**2-668*d+720)/(360*d*(d-1)),
 ('0', 'R'): lambda d: 0*d, ('0', 'V'): lambda d: -(d+1)*(d-2)/2}      # no tide, order tide^0
CHI = lambda s, a, b: 'u%s*1/2*(d_(i1,%s)*d_(i2,%s)+d_(i1,%s)*d_(i2,%s))' % (s, a, b, b, a)
FL = CHI('L', 'a1', 'a2'); FR = CHI('R', 'a3', 'a4')
# ---- background: metric gamma = delta+H, H = tm (contact, coefficient c) + te (tide, only in a transformed gauge) + te^2 (averaged over the orientation, it enters linearly) ----
def background(tide, gauge):
    H = 'tm*hc*dl*d_(i1,i2)+te^2*EE*(h1*r2^2*d_(i1,i2)+h2*r2*x(i1)*x(i2))'
    D = 'tm*hc*dlv(i3)*d_(i1,i2)+te^2*EE*(4*h1*r2*x(i3)*d_(i1,i2)+h2*(2*x(i1)*x(i2)*x(i3)+r2*(d_(i1,i3)*x(i2)+d_(i2,i3)*x(i1))))'
    if gauge:
        al, be = gauge; T = [(2*al, 'e2(i1,i2)*r2', '2*e2(i1,i2)*x(i3)'), (2*be, 'd_(i1,i2)*Exx', '2*d_(i1,i2)*y(i3)'),
                             (2*(al+be), '(x(i1)*y(i2)+x(i2)*y(i1))', '(d_(i1,i3)*y(i2)+x(i1)*e2(i2,i3)+d_(i2,i3)*y(i1)+x(i2)*e2(i1,i3))')]
        H += ''.join('+(%s)*te*%s' % (c, h) for c, h, _ in T if c); D += ''.join('+(%s)*te*%s' % (c, dh) for c, _, dh in T if c)
    return H, D
TAIL = {'E': """id dU(i1?) = tm*uc*dlv(i1)+te*y(i1)+4*te^2*EE*u2*r2*x(i1);
id U(1) = tm*uc*dl+te*Exx/2+te^2*EE*u2*r2^2;
repeat;
id e2(i1?,i1?) = 0;
id e2(i1?,x) = y(i1);
id x.x = r2;
id x.y = Exx;
endrepeat;
""", 'B': """id dU(i1?) = tm*uc*dlv(i1)+4*te^2*EE*u2*r2*x(i1);
id U(1) = tm*uc*dl+te^2*EE*u2*r2^2;
id OM(i1?) = te*w(i1,x,x);
id ff(i1?,i2?) = te*2*(w(i2,i1,x)-w(i1,i2,x));
""" + mv.W0 + 'id x.x = r2;\n'}
SYM = 'uc,hc,dl,h1,h2,u2'
HEAD = {'E': tv.HEAD.replace('RAT2,g;', 'RAT2,g,%s;' % SYM), 'B': mv.HEAD.replace('D1,wx,', 'D1,wx,%s,' % SYM)}
HEAD = {k: v.replace('V x,', 'V dlv,x,').replace('CT ', 'CT ddGG,DLV,').replace('CF U,', 'CF SE,U,').replace('tm(:2)', 'tm(:1)') for k, v in HEAD.items()}
def expand(K, n, m, tide, gauge):
    """fluctuation gamma -> gamma+chi; inverse metric and sqrt(det) with at most K factors of the perturbation; terms beyond the wanted order are dropped at once"""
    H, D = background(tide, gauge); kl, kr = ('kl(i3)', 'kr(i3)') if tide == 'E' else ('(kl(i3)-i_*OM(i3))', '(kr(i3)-i_*OM(i3))')
    cut = 'if ( count(te,1) > %d ) discard;\n' % m
    if n: cut += 'if ( count(x,1,r2,2%s) > 1 ) discard;\n' % (',y,1,Exx,2' if tide == 'E' else '')       # x^2 delta(x) = x^2 d_i delta(x) = 0
    sub = 'if ( count(g,1) == 0 );\nid GG(i1?,i2?) = %s+%s+%s;\nid dGG(i1?,i2?,i3?) = %s-i_*%s*%s+i_*%s*%s;\nelse;\nid GG(i1?,i2?) = %s;\nendif;\n%s%s.sort\n' % (H, FL, FR, D, kl, FL, kr, FR, H, TAIL[tide], cut)
    inv = 'd_(i1,i2)'
    for k in range(1, K+1): ix = ['i1']+['N%d' % j for j in range(1, k)]+['i2']; inv += '%s%s' % ('-' if k % 2 else '+', '*'.join('GG(%s,%s)' % (ix[j], ix[j+1]) for j in range(k)))
    s = 'id EXPU(n?) = 1+n*U(1)+n^2/2*U(1)^2+n^3/6*U(1)^3+n^4/24*U(1)^4;\n' + sub
    for _ in range(6): s += 'id once ginv(i1?,i2?) = %s;\nsum %s;\n' % (inv, ','.join('N%d' % j for j in range(1, max(K, 2)))) + sub
    def parts(k, m): return [[]] if k == 0 else [[j]+p for j in range(min(k, m), 0, -1) for p in parts(k-j, j)]
    s += 'id SG = 1%s;\n' % ''.join('+SE(%d)' % k for k in range(1, K+1))      # sqrt(det) = exp( sum_k (-1)^(k+1) tr(h^k)/(2k) ), SE(k): terms with k factors
    for k in range(1, K+1):
        rhs = []
        for p in parts(k, k):
            co = sp.Integer(1); used = 0; f = []
            for j in set(p): co *= sp.Rational((-1)**(j+1), 2*j)**p.count(j)/sp.factorial(p.count(j))
            for j in p: f.append('*'.join('GG(N%d,N%d)' % (used+a+1, used+(a+1) % j+1) for a in range(j))); used += j
            rhs.append('(%s)*%s' % (co, '*'.join(f)))
        s += 'id once SE(%d) = %s;\nsum %s;\n' % (k, '+'.join(rhs), ','.join('N%d' % j for j in range(1, k+1)))
    s += sub + 'if ( (count(g,1) == 0) && (match(uL*uR) == 0) ) discard;\nid uL = 1; id uR = 1; id g = 1;\n'
    return s if n else re.sub(r'tm\*[^+;]*\+', '', s)
def fourier(n, tide):
    """without contact term: x -> i d/dk acting to the right (as in vertices.py).  With it: delta(x) <-> 1, d_i delta(x) <-> i q_i, and x acts as i d/dq on that"""
    if n == 0: return tv.ft(0)
    e2 = 'id once e2(i1?,dlv) = e2(i1,N7)*DLV(N7);\n' if tide == 'E' else ''.join('id once w(%s) = w(%s)*DLV(N7);\n' % t for t in (('dlv,i1?,i2?', 'N7,i1,i2'), ('i1?,dlv,i2?', 'i1,N7,i2'), ('i1?,i2?,dlv', 'i1,i2,N7')))
    return '''
totensor x,XX;
if ( count(XX,1) == 0 ) multiply XX;
.sort
repeat;
id once r2 = XX(N1,N1)*RI;
sum N1;
id XX(?a)*XX(?b) = XX(?a,?b);
endrepeat;
id RI = 1;
repeat;
%ssum N7;
endrepeat;
totensor dlv,DLV;
id DLV(i1?) = i_*QV(i1);
id dl = 1;
repeat;
id once XX(i1?,?a)*QV(i2?) = XX(?a)*i_*d_(i1,i2);
endrepeat;
id XX = 1;
id XX(?a) = 0;
id QV(i1?) = q(i1);
''' % e2
def finish(par, name, src):
    blk = ''.join('id %s = %s;\n' % (k, v) for k, v in par.items() if k != 'd')
    arg = 'argument;\nid d = %s;\n%sendargument;\nid d = %s;\n' % (par['d'], ''.join('id %s = %s;\n' % (k, par[k]) for k in ('c', 'wx') if k in par), par['d'])
    out = run(src.replace('.sort\n', blk + arg + '.sort\n') + blk + arg + 'B XX;\nPrint +s;\n.end\n', name)
    return re.sub(r'\s+', '', re.search(r'V\s*=(.*?);', out, re.S).group(1))
# ---- vertices ----
def vertex(n, m, par, tide, gauge, tag):
    """-2 x (second variation of sqrt(-g) R) at order c^n tide^m, same normalisation as vertices.py"""
    if n and m == 2 and not FULL: return '0'            # at least four powers of x, at most two derivatives act on them and at most one on delta(x); FULL=1 computes it
    gauge = gauge if tide == 'E' and m and any(gauge) else None; K = 2+n+(m if gauge else m//2)
    L = 'L V = g*EXPU(-2*c)*SG*(ginv(a1,a3)*ginv(a2,a4)-ginv(a1,a2)*ginv(a3,a4))\n - 2*SG*ginv(i1,i2)*ginv(i3,i4)*ginv(i5,i6)*(Gam(i4,i1,i5)*Gam(i6,i2,i3)-Gam(i4,i1,i2)*Gam(i6,i3,i5))\n + 2*c*SG*ginv(i1,i2)*dU(i1)*dU(i2)'
    if tide == 'B': L += '\n - 1/2*EXPU(2*c)*SG*ginv(i1,i2)*ginv(i3,i4)*ff(i1,i3)*ff(i2,i4)'
    src = HEAD[tide] + L + ';\nid Gam(i1?,i2?,i3?) = 1/2*(dGG(i1,i3,i2)+dGG(i1,i2,i3)-dGG(i2,i3,i1));\n' + expand(K, n, m, tide, gauge)
    src += '.sort\nif ( (count(tm,1) != %d) || (count(te,1) != %d) ) discard;\n' % (n, m) + (tv.AVG.replace('{kl,kr}', '{kl,kr,dlv}') if tide == 'E' else mv.AVG) + 'id tm = 1; id te = 1;\n' + fourier(n, tide)
    return finish(par, 'od_%s%d%d_%s' % (tide, n, m, tag), src + '.sort\nid EE = 1;\n' + ('id e2(i1?,i1?) = 0;\n' if tide == 'E' else mv.W0))
def opvertex(which, m, par, tide, gauge, tag):
    """-2 x (second variation of O at x=0).  With N = e^U, g = e^(-2U/(d-2)) (gamma+chi), K_ij = d_t g_ij/(2N):  O_R = N (R[g]+K_ij K^ij+K^2)-2 Lap N ,  O_V = -N K_ij K^ij+Lap N
    (total time derivatives dropped).  At x=0: U = dU = 0, R[g] = R[gamma+chi]+2 c g^{ij} d_i d_j U , Lap N = g^{ij} d_i d_j U , d_t d_t -> -1.  A magnetic tide does not contribute: omega = O(x^2)."""
    if tide == 'B' and m: return '0'
    al, be = gauge if tide == 'E' else (0, 0); tt = 'd_(a1,a3)*d_(a2,a4)'; pp = 'd_(a1,a2)*d_(a3,a4)'; EU = 'te*ginv(i1,i2)*e2(i1,i2)' if tide == 'E' else '0'
    if which == 'R': L = 'ginv(i1,i2)*ginv(i3,i4)*(ddGG(i1,i4,i3,i2)-ddGG(i3,i4,i1,i2))+ginv(i1,i2)*ginv(i3,i4)*ginv(i5,i6)*(Gam(i5,i3,i2)*Gam(i6,i1,i4)-Gam(i5,i3,i4)*Gam(i6,i1,i2))+(2*c-2)*%s-1/2*uL*uR*(%s+%s)' % (EU, tt, pp)
    else: L = '%s+1/2*uL*uR*%s' % (EU, tt)
    sub = 'id GG(i1?,i2?) = %s+%s;\nid dGG(i1?,i2?,i3?) = -i_*kl(i3)*%s+i_*kr(i3)*%s;\n' % (FL, FR, FL, FR)
    dd = 'id ddGG(i1?,i2?,i3?,i4?) = -kl(i3)*kl(i4)*%s-kr(i3)*kr(i4)*%s' % (FL, FR)
    if al or be: dd += '+te*((%s)*e2(i1,i2)*d_(i3,i4)+(%s)*(d_(i1,i3)*e2(i2,i4)+d_(i1,i4)*e2(i2,i3)+d_(i2,i3)*e2(i1,i4)+d_(i2,i4)*e2(i1,i3))+(%s)*d_(i1,i2)*e2(i3,i4))' % (4*al, 2*(al+be), 4*be)
    src = HEAD[tide] + 'L V = -2*(%s);\nid Gam(i1?,i2?,i3?) = 1/2*(dGG(i1,i3,i2)+dGG(i1,i2,i3)-dGG(i2,i3,i1));\n' % L + dd + ';\n' + sub + '.sort\n'
    for _ in range(3): src += 'id once ginv(i1?,i2?) = d_(i1,i2)-GG(i1,i2)+GG(i1,N1)*GG(N1,i2);\nsum N1;\n' + sub + '.sort\n'
    src += 'if ( (count(uL,1) != 1) || (count(uR,1) != 1) || (count(te,1) != %d) ) discard;\nid uL = 1; id uR = 1; id te = 1;\n' % m + ('id e2(i1?,i1?) = 0;\n' if tide == 'E' else '') + '.sort\n'
    return finish(par, 'oo_%s%s%d_%s' % (tide, which, m, tag), src)
def params(d, tide, g, which):
    P = {'d': d, 'c': (d-1)/(d-2)}; q = 1/(d*(d+2)); AV = 1/((d+2)*(d-1))
    if tide == 'E':      # second order: gamma and U transformed with zeta and averaged over the orientation of E
        al, be = g; P.update(AV=AV, AV2=2/d, h1=-1/(4*d*(d-2)*(d+2))+al**2/d+4*q*al*be+be**2*(2*q+4*AV), h2=8*al**2/d+32*q*al*be+be**2*(8*q+4*AV*(d-2)/d), u2=al/d+2*be*q)
    else:
        M = {k: sp.Rational(v.strip('()')) for k, v in mv.params(d, (0, g[0], 0)).items()}; P.update(D1=1/(d-1), AVW=2/(d*(d*d-4)), wx=-2/(d-2), h1=M['h02'], h2=M['k02'], u2=M['u02'])
    a, b = (-2/(d-1), 0) if which == 'R' else (1/(d-1), 1); z00 = b-a; P['uc'] = -sp.Rational(z00)/2; P['hc'] = a-z00/(d-2)      # contact term in U and gamma_ij
    return {k: '(%s)' % sp.Rational(v) for k, v in P.items()}
def loop(V, d, tide, tag):
    """sum over the words, divided by Gamma(1-d/2); exact"""
    tot = Fr(0); h = Fr(int(d.p), int(d.q))/2
    for w in (((1, 2),), ((0, 1), (1, 1)), ((0, 2), (1, 0)), ((0, 1), (0, 1), (1, 0))) if (0, 1) in V else (((1, 0),),):
        if any(V[v] == '0' for v in w): continue
        for nk, wt in loops.necklaces(w):
            src, _ = loops.diagram_source(2, nk, V, d, None, tide)
            for key, co in loops.parse_out(run(src, 'ow%s_%s_%s' % (tide, '_'.join('%d%d' % v for v in nk), tag))).items():
                n = -key[0]; assert not any(key[1:]); f = Fr(int(wt.p), int(wt.q))*Fr(int(co.p), int(co.q))
                if n <= 0: continue                     # polynomial: zero in dimensional regularisation
                for j in range(n-1): f *= (1-h+j)/(j+1)
                tot += f
    return tot
def both(d, tide, g):
    """{'R': (I, II), 'V': (I, II)} divided by Gamma(1-d/2)"""
    d = sp.Rational(d); tag = re.sub(r'[^0-9A-Za-z]', '_', '%s_%s_%s' % (tide, d, '_'.join(map(str, g)))); out = {}; base = None; free = tide == '0'; tide = 'E' if free else tide
    for which in 'RV':
        P = params(d, tide, g, which)
        if free: out[which] = tuple(loop({(1, 0): v}, d, tide, n+which+tag) for n, v in (('I', opvertex(which, 0, P, tide, g, tag)), ('II', vertex(1, 0, P, tide, g, which+tag)))); continue
        if base is None: base = {(0, m): vertex(0, m, P, tide, g, tag) for m in (1, 2)}
        II = loop({**base, **{(1, m): vertex(1, m, P, tide, g, which+tag) for m in (0, 1, 2)}}, d, tide, 'II'+which+tag)
        I = loop({**base, **{(1, m): opvertex(which, m, P, tide, g, tag) for m in (0, 1)}, (1, 2): '0'}, d, tide, 'I'+which+tag)
        out[which] = (I, II)
    return out
def one(a): return a[0], both(*a)
def main():
    if sys.argv[1] == 'scan':
        tide = sys.argv[2]; nw = int(sys.argv[3]) if len(sys.argv) > 3 else 3; g = (0,) if tide == 'B' else (0, 0)
        ds = [3+sp.Rational(k, 7) for k in range(1, 28) if k % 7]+[sp.Rational(x) for x in ('3', '5', '17/5', '1499999/500000', '1500001/500000')]
    else:
        tide = sys.argv[1]; nw = 1; g = tuple(sp.Rational(x) for x in sys.argv[2].split(',')); ds = [sp.Rational(x) for x in sys.argv[3].split(',')]
    t0 = time.time(); ex = ProcessPoolExecutor(nw)
    for d, r in ex.map(one, [(d, tide, g) for d in ds]):
        x = Fr(int(d.p), int(d.q)); G = float(sp.gamma(1-d/2)); txt = []
        for w in 'RV':
            I, II = r[w]; assert I+II == 0, 'I+II is not zero'; assert I == CLOSED[tide, w](x), 'closed form'; txt.append('O_%s: I = %.9f, II = %.9f, I+II = %s' % (w, float(I)*G, float(II)*G, I+II))
        print('tide %s gauge %s d = %-15s %s   (%.0fs)' % (tide, ','.join(map(str, g)), d, ' ; '.join(txt), time.time()-t0), flush=True)
    print('tide %s: I = -II = closed form in d, exactly, at %d value(s) of d' % (tide, len(ds)))
if __name__ == '__main__': main()
