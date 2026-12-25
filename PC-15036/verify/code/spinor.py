"""Near-zone loop of a massless Weyl fermion, order m^3 T^2, electric and magnetic tide.

The massless Dirac operator is Weyl covariant in any D.  With gam_ij the conformal spatial metric, c=(d-1)/(d-2), e=(gam)^(-1/2) and half-density spinors, up to
similarity factors and an overall i (Killing frequency xi=1):
   D = g0 e^{-cU} + (1/2){ e_a^i , k_i - i om_i } g_a + (1/8) e^{cU} f_ab g0 g_a g_b ,     f_ab = e_a^i e_b^j f_ij   (f, om: Lorentzian, as in mag_vertices.py)
The totally antisymmetric part of the spin connection of gam does not contribute at this order (its insertions have at most two independent vectors).
F_Weyl = - Tr_4 log D  (two degrees of freedom, fermionic sign).   g0 is moved to the left by hand; the remaining trace is over the d spatial gamma matrices.
usage: spinor.py E eps e [nworkers]        spinor.py B eps aa,bb,kk [nworkers]"""
import re, sys, os, json, time, itertools, sympy as sp, mpmath as mp
from concurrent.futures import ProcessPoolExecutor, as_completed
import vertices as tv, mag_vertices as mv, loops, bgcache
from formrun import run
from integrals import Red
from flint import fmpq
from driver import AV, OUT
EV = '''repeat;
id once EV(i1?,i2?) = d_(i1,i2)-1/2*GG(i1,i2)+3/8*GG(i1,N1)*GG(N1,i2);
sum N1;
endrepeat;
id GG(i1?,i2?) = HH(i1,i2);
'''
def lag(tide):
    KL, KR = (mv.KL, mv.KR) if tide == 'B' else ((lambda i: 'kl(%s)' % i), (lambda i: 'kr(%s)' % i))
    s = 'L V = mS*EXPU(-cx)+1/2*mG*ga(i1)*EV(i1,i2)*(%s+%s)' % (KL('i2'), KR('i2'))
    if tide == 'B': s += '+1/8*mP*EXPU(cx)*ga(i1)*gb(i2)*EV(i1,i3)*EV(i2,i4)*ff(i3,i4)'
    return s+';\n'
def vertex(tide, nm, par, tag=''):
    '''par['cx'] (optional): exponent of the conformal factor of the optical metric, exp(-2 cx U) gam_ij; default cx = c, the D-dimensional Dirac operator'''
    par = dict(par); par.setdefault('cx', par['c'])
    n, m = nm; N = n+m; H = (mv.HEAD if tide == 'B' else tv.HEAD).replace('V x,', 'V ga,gb,x,').replace('S d,', 'S cx,mS,mG,mP,d,').replace('CF U,', 'CF EV,U,')
    if tide == 'B':
        src = H+lag(tide)+EV+mv.EXPS+mv.prune(N)
        return mv.finish(src, n, m, par, 'spv_B_%d%d%s' % (n, m, tag), tv.ft(n), extra='argument;\nid cx = %s;\nendargument;\n' % par['cx'])
    src = H+lag(tide)+EV+'id EXPU(n?) = 1+n*U(1)+n^2/2*U(1)^2+n^3/6*U(1)^3+n^4/24*U(1)^4;\nif ( count(HH,2,dHH,2,U,1,dU,1) > %d ) discard;\n.sort\n' % N+tv.BG
    src += '.sort\nif ( (count(tm,1) != %d) || (count(te,1) != %d) ) discard;\n' % (n, m)+tv.AVG.replace('?{kl,kr}', '?{kl,kr,ga}')+'id tm = 1; id te = 1;\n'+tv.ft(n)
    src += '.sort\nid EE = 1;\nid e2(i1?,i1?) = 0;\nid q.q = QI^-1;\n'
    blk = ''.join('id %s = %s;\n' % (k, v) for k, v in par.items() if k != 'd')+'argument;\nid d = %s;\nid c = %s;\nid cx = %s;\nendargument;\nid d = %s;\n' % (par['d'], par['c'], par['cx'], par['d'])
    src = src.replace('.sort\n', blk+'.sort\n')+blk+'B QI,XX;\nPrint +s;\n.end\n'
    return re.sub(r'\s+', '', re.search(r'V\s*=(.*?);', run(src, 'spv_E_%d%d%s' % (n, m, tag)), re.S).group(1))
MOVE = 'repeat id GM(k1?)*ZZ = -ZZ*GM(k1);\nrepeat id ZZ*ZZ = 1;\n'
def source(word, V, D, tide):
    """FORM program of loops.diagram_source for the scalar, with the spinor chain inserted and traced before the momenta are shifted"""
    nv = len(word); V0 = {}
    src, nM = loops.diagram_source(0, word, {v: 'MARK%d%d' % v for v in V}, D, None, tide)
    head, rest = src.split('L F = ', 1); first, rest = rest.split('.sort\n', 1); body = rest[rest.index('id q'):] if 'id q' in rest else rest
    i0 = body.index('id q')
    vinfo = [('M' if v[0] > 0 else 'E') for v in word]; ns = 0; snum = {}
    L, S, moms = 1, [], []
    for t, v in enumerate(word):
        moms.append(tuple(S))
        if v[0] > 0: S = []
        else: ns += 1; snum[t] = ns; S.append(ns)
    def vstr(t):
        s = V[word[t]]; tn = (t+1) % nv
        for a, b in (('kl', 'K%d' % (t+1)), ('kr', 'K%d' % (tn+1)), ('q', 'q%d' % (t+1)), ('QI', 'QI%d' % (t+1)), ('ga', 'G%d' % (t+1)), ('gb', 'H%d' % (t+1)), ('mS', 'ZZ'), ('mG', 'GM(G%d)' % (t+1)), ('mP', 'ZZ*GM(G%d)*GM(H%d)' % (t+1, t+1))): s = re.sub(r'\b%s\b' % a, b, s)
        s = re.sub(r'N(\d+)_\?', lambda m: 'N%d' % (100*(t+1)+int(m.group(1))), s)
        if t in snum: s = re.sub(r'\bXX\b', 'XX%d' % snum[t], s)
        elif word[t][0] == 2 and moms[t]: s = 'QH%d*(%s)' % (t+1, s)
        return '('+s+')'
    head = head.replace('CF QS,DS;', 'CF QS,DS;\nF GM,ZZ;').replace('V k1,k2,k3,', 'V '+''.join('G%d,H%d,' % (t+1, t+1) for t in range(nv))+'k1,k2,k3,').replace('CT e2(symmetric)', 'CT '+''.join('TG%d,TH%d,' % (t+1, t+1) for t in range(nv))+'e2(symmetric)')
    fixd = 'id d = %s;\n' % sp.Rational(D)
    out = head
    for t in range(nv): out += ('L F = ' if t == 0 else 'multiply right, ')+'(ZZ+GM(K%d))*DP%d*%s;\n' % (t+1, t+1, vstr(t))+MOVE+fixd+'.sort\n'
    out += 'if ( count(ZZ,1) != 0 ) discard;\nmultiply left, gi_(1);\nid GM(k1?) = g_(1,k1);\ntracen,1;\n.sort\n'
    for t in range(nv):
        for v in 'GH': out += 'totensor %s%d,T%s%d;\nid T%s%d(i1?,i2?) = d_(i1,i2);\nif ( count(T%s%d,1) != 0 ) exit "odd gamma vector";\n' % (v, t+1, v, t+1, v, t+1, v, t+1)
        out += fixd+'.sort\n'
    return out+body[i0:], nM
def run_word(word, V, D, red, tag, tide):
    src, nM = source(word, V, D, tide); tab = loops.parse_out(run(src, 'spd%s_%s%s' % (tide, '_'.join('%d%d' % v for v in word), tag))); cT = cK = fmpq(0)
    for (a1,a2,a3,b1,b2,b3), co in tab.items():
        if nM == 3: x, y = red.I(-a1,-a2,-a3,-b1,-b2,-b3)
        elif all(v[0] <= 1 for v in word): x, y = red.Kint(-a1, -a2, -b3), fmpq(0)
        else: x, y = fmpq(0), red.Khalf(-a1, -a2, -b3)
        cT += co*x; cK += co*y
    return cT, cK, len(tab)
def job(a):
    tide, nk, wt, V, D, tag = a; t = time.time(); x, y, n = run_word(nk, V, sp.Rational(D), Red(loops.fq(D)), tag, tide); w = fmpq(*wt)*fmpq(-1); return nk, str(w*x), str(w*y), n, time.time()-t
def vjob(a): return a[1], vertex(*a)
def main(tide, eps, g, nw=6, order=(3,2), verbose=False, cx=None):
    eps = sp.Rational(eps); D = 3-2*eps; tag = ('_%s_%s' % (eps, g)).replace('/', 'o').replace('-', 'm').replace(',', '_'); t0 = time.time()
    par = tv.params(D, sp.Rational(g), bgcache.load(), 0) if tide == 'E' else mv.params(D, tuple(sp.Rational(x) for x in g.split(',')))
    if cx is not None: par['cx'] = '(%s)' % cx; tag += '_cx'
    ws = loops.words(order, AV); need = sorted({v for w in ws for v in w}, reverse=True); res = {}
    with ProcessPoolExecutor(nw) as ex:
        V = dict(ex.map(vjob, [(tide, nm, par, tag) for nm in need]))
        jobs = [(tide, nk, (int(wt.p), int(wt.q)), V, str(D), tag) for w in ws if not any(V[v] == '0' for v in w) for nk, wt in loops.necklaces(w)]
        jobs.sort(key=lambda j: -(len(j[1])*10+sum(v == (1,1) for v in j[1])*8+sum(v[0] > 0 for v in j[1])*6))
        for f in as_completed([ex.submit(job, j) for j in jobs]):
            nk, x, y, n, dt = f.result(); res[nk] = (x, y)
            if verbose: print(nk, n, '%.1fs' % dt, flush=True)
    P = lambda s: fmpq(*[int(q) for q in s.split('/')]); num = loops.numeric({k: (P(v[0]), P(v[1])) for k, v in res.items()}, eps); os.makedirs(OUT, exist_ok=True)
    if cx is not None: return num
    fn = '%sF%d%d_s12_eps%s_g%s.json' % ('mag' if tide == 'B' else '', order[0], order[1], str(eps).replace('/', 'o'), g.replace('/', 'o').replace(',', '_'))
    json.dump({'tide': tide, 'spin': '1/2 (Weyl)', 'order': order, 'eps': str(eps), 'gauge': g, 'F': mp.nstr(num, 40), 'words': {str(k): v for k, v in res.items()}}, open(os.path.join(OUT, fn), 'w'), indent=1)
    print('RESULT Weyl fermion', tide, 'eps', eps, 'gauge', g, 'F =', mp.nstr(num, 30), '(%.0fs)' % (time.time()-t0), flush=True); return num
if __name__ == '__main__':
    a = sys.argv; main(a[1], a[2], a[3], int(a[4]) if len(a) > 4 else 6, verbose='-v' in a)
