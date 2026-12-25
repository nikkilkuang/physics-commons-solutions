"""Order m^n E^2 part of Tr log D_xi (xi=1) in dimensional regularisation.

Tr log(D0+V) = sum_words (-1)^(len+1) (#rotations/len) Tr[Delta V Delta V ...].
Words are rotated so that the last vertex contains m (carries momentum); pure-tide vertices act as derivatives on the
functions of the line momentum standing to their right (implemented by a shift k -> k+p, Taylor expansion).
Result returned as (cT, cK): F = N111 * ( cT*T^3 + cK*K3 ),  N111 = f1^3 pi^(3d/2)/(2 pi)^(3d)   (m=E^2=1)
"""
import re, itertools, sys, os, time
from flint import fmpq
import sympy as sp, mpmath as mp
from formrun import run
from integrals import Red, T_num, K3_num
import vertices, bgcache

def necklaces(vs):
    n = len(vs); seen = set(); out = []
    for s in sorted(set(itertools.permutations(vs))):
        if s in seen: continue
        orb = {s[i:]+s[:i] for i in range(n)}; seen |= orb
        # rotate: last vertex must carry m
        w = next(o for o in sorted(orb) if o[-1][0] > 0)
        # start right after an m-vertex and put pure-tide insertions as late as possible
        out.append((w, fmpq((-1)**(n+1)*len(orb), n)))
    return out

def words(order, avail):
    """multisets of vertices with total order (n,m); all m-powers on one vertex are scaleless and skipped"""
    n, m = order; res = []
    def rec(rem, start, cur):
        if rem == (0, 0):
            if sum(1 for v in cur if v[0] > 0) >= 2: res.append(tuple(cur))
            return
        for i in range(start, len(avail)):
            v = avail[i]
            if v[0] <= rem[0] and v[1] <= rem[1]: rec((rem[0]-v[0], rem[1]-v[1]), i, cur+[v])
    rec((n, m), 0, [])
    return res

def fexp(sym, base, UU, n_max, order):
    pass

def diagram_source(spin, word, V, D, order_n, tide='E'):
    nv = len(word); nM = sum(1 for v in word if v[0] > 0)
    d = sp.Rational(D)
    # line bookkeeping
    L = 1; S = []; mom = []; shifts = []; ns = 0; vinfo = []
    for t, v in enumerate(word):
        mom.append((L, tuple(S)))
        if v[0] > 0:
            nxt = L % nM + 1; vinfo.append(('M', L, nxt, tuple(S))); L = nxt; S = []
        else:
            ns += 1; S.append(ns); shifts.append((ns, 2*v[1])); vinfo.append(('E', ns))
    zmax = {s: o for s, o in shifts}
    src = '#-\nOff statistics;\nS d,UU,A1,A2,A3,B1,B2,B3,QI,x1;\n'
    for s in zmax: src += 'S z%d(:%d);\n' % (s, zmax[s])
    src += 'S ' + ','.join('DP%d,QI%d,QH%d' % (t+1, t+1, t+1) for t in range(nv)) + ';\nCF QS,DS;\nDimension d;\nAutoDeclare I i,j,N,a;\n'
    src += 'V k1,k2,k3,' + ','.join('K%d' % (t+1) for t in range(nv)) + ',' + ','.join('q%d' % (t+1) for t in range(nv)) + ''.join(',p%d' % s for s in zmax) + ';\n'
    src += 'CT e2(symmetric),w' + ''.join(',XX%d,PT%d' % (s, s) for s in zmax) + ''.join(',P%d(symmetric)' % (t+1) for t in range(nv)) + ';\n'
    def vstr(t):
        s = V[word[t]]; tn = (t+1) % nv
        s = re.sub(r'\bkl\b', 'K%d' % (t+1), s); s = re.sub(r'\bkr\b', 'K%d' % (tn+1), s)
        s = re.sub(r'\bq\b', 'q%d' % (t+1), s); s = re.sub(r'\bQI\b', 'QI%d' % (t+1), s)
        s = re.sub(r'N(\d+)_\?', lambda m: 'N%d' % (100*(t+1)+int(m.group(1))), s)
        if vinfo[t][0] == 'E': s = re.sub(r'\bXX\b', 'XX%d' % vinfo[t][1], s)
        elif word[t][0] == 2 and vinfo[t][3]: s = 'QH%d*(%s)' % (t+1, s)      # implicit (q^2)^sig must be shifted as well
        def ren(m):
            k = int(m.group(1))
            if spin == 1: return ('i%d' % (10*(t+1)+3)) if k == 1 else ('i%d' % (10*(tn+1)+1))
            return ('i%d' % (10*(t+1)+2+k)) if k <= 2 else ('i%d' % (10*(tn+1)+k-2))
        if spin: s = re.sub(r'\ba(\d)\b', ren, s)
        return '(' + s + ')'
    def prop(t):
        T = t+1; i = 10*T
        if spin == 0: return 'DP%d' % T
        if spin == 1: return 'DP%d*P%d(i%d,i%d)' % (T, T, i+1, i+3)
        if spin == 3: return 'DP%d*P%d(i%d,i%d)*P%d(i%d,i%d)' % (T, T, i+1, i+3, T, i+2, i+4)      # 2-form (vertices are antisymmetrised)
        # graviton: pairs (i1,i2)->(i3,i4).  one symmetriser in the whole chain suffices
        r = 'P%d(i%d,i%d)*P%d(i%d,i%d)' % (T, i+1, i+3, T, i+2, i+4)
        if t == 0: r = '1/2*(%s+P%d(i%d,i%d)*P%d(i%d,i%d))' % (r, T, i+1, i+4, T, i+2, i+3)
        return 'DP%d*(%s-(%s)*P%d(i%d,i%d)*P%d(i%d,i%d))' % (T, r, 1/(d-1), T, i+1, i+2, T, i+3, i+4)
    src += 'L F = ' + '*'.join(prop(t)+'*'+vstr(t) for t in range(nv) if t == 0) + ';\n.sort\n'
    fixd = 'id d = %s;\n' % d
    for t in range(1, nv):
        src += 'multiply right %s*%s;\n' % (prop(t), vstr(t)) + fixd + '.sort\n'
    for t in range(nv):
        if spin:
            src += 'id P%d(i1?,i2?) = d_(i1,i2)+K%d(i1)*K%d(i2);\n' % (t+1, t+1, t+1) + fixd + '.sort\n'
    # q_t = K_t - K_{t+1}
    for t in range(nv):
        if vinfo[t][0] == 'M': src += 'id q%d = K%d-K%d;\n' % (t+1, t+1, (t+1) % nv+1)
    src += '.sort\n'
    # substitute shifts
    tot = lambda Ss: sum(zmax[s] for s in Ss)
    for t in range(nv):
        l, Ss = mom[t]
        src += 'id K%d = k%d%s;\n' % (t+1, l, ''.join('+z%d*p%d' % (s, s) for s in Ss))
        if Ss: src += '.sort\n'
    src += fixd
    Bn = lambda a, b: ('B%d' % (6-a-b)) if nM == 3 else 'B3'
    for t in range(nv):
        l, Ss = mom[t]
        if not Ss: src += 'id DP%d = A%d^-1;\n' % (t+1, l)
        else:
            u = '+'.join('2*k%d.p%d*z%d' % (l, s, s) for s in Ss)
            u += ''.join('+%d*p%d.p%d*z%d*z%d' % (1 if a == b else 2, a, b, a, b) for a in Ss for b in Ss if a <= b)
            src += 'id DP%d = %s;\n' % (t+1, '+'.join('(%d)*UU^%d*A%d^%d' % ((-1)**j, j, l, -1-j) for j in range(tot(Ss)+1)))
            src += 'repeat id once UU = %s;\n.sort\n' % u
    for t in range(nv):
        if vinfo[t][0] != 'M': continue
        _, l, nx, Ss = vinfo[t]; B = Bn(l, nx)
        if not Ss: src += 'id QI%d^x1? = %s^(-x1);\n' % (t+1, B)
        else:
            u = '+'.join('2*(k%d.p%d-k%d.p%d)*z%d' % (l, s, nx, s, s) for s in Ss)
            u += ''.join('+%d*p%d.p%d*z%d*z%d' % (1 if a == b else 2, a, b, a, b) for a in Ss for b in Ss if a <= b)
            if word[t][0] == 2:
                sig = (d-4)/2; fall = lambda j: '*'.join(['1'] + ['(%s-x1)' % (sig-i) for i in range(j)])
                src += 'id QH%d*QI%d^x1? = QS(x1);\nid QS(x1?) = %s;\n' % (t+1, t+1, '+'.join('%s*(%s)*UU^%d*%s^(-x1-%d)' % (sp.Rational(1, sp.factorial(j)), fall(j), j, B, j) for j in range(tot(Ss)+1)))
                src += 'repeat id once UU = %s;\n.sort\n' % u
                continue
            # QI^n with possibly negative n
            src += 'id QI%d^x1? = QS(x1);\nid QS(x1?neg0_) = (%s+UU)^(-x1);\n' % (t+1, B)
            src += 'id QS(x1?pos_) = %s;\n' % '+'.join('(%d)*binom_(x1-1+%d,%d)*UU^%d*%s^(-x1-%d)' % ((-1)**j, j, j, j, B, j) for j in range(tot(Ss)+1))
            src += 'repeat id once UU = %s;\n.sort\n' % u
    # contraction of x-tensors with Taylor coefficients
    for s in zmax:
        src += 'totensor p%d,PT%d;\n' % (s, s)
        for deg in range(1, zmax[s]+1):
            I = ['i%d' % (900+j) for j in range(deg)]; J = ['j%d' % (900+j) for j in range(deg)]
            rhs = '+'.join('*'.join('d_(%s,%s)' % (I[a], J[pi[a]]) for a in range(deg)) for pi in itertools.permutations(range(deg)))
            src += 'id XX%d(%s)*PT%d(%s) = i_^%d*(%s);\n' % (s, ','.join(x+'?' for x in I), s, ','.join(x+'?' for x in J), deg, rhs)
        src += 'if ( (count(XX%d,1) != 0) || (count(PT%d,1) != 0) ) discard;\nid z%d = 1;\n' % (s, s, s) + fixd + '.sort\n'
    if tide == 'B':
        import mag_vertices as mv
        src += mv.W0 + mv.AVGW.replace('EE*AVW', '(%s)' % (2/(d*(d*d-4)))).replace('D1', '(%s)' % (1/(d-1))) + fixd + '.sort\n'
    src += 'id e2(i1?,i1?) = 0;\n'
    av = 1/((d+2)*(d-1))
    src += 'id once e2(i1?,i2?)*e2(i3?,i4?) = (%s)*(d_(i1,i3)*d_(i2,i4)+d_(i1,i4)*d_(i2,i3)-(%s)*d_(i1,i2)*d_(i3,i4));\n' % (av, 2/d) + fixd + '.sort\n'
    if nM == 3:
        src += 'id k1.k2 = (A1+A2-2-B3)/2;\nid k2.k3 = (A2+A3-2-B1)/2;\nid k1.k3 = (A1+A3-2-B2)/2;\nid k3.k3 = A3-1;\n'
    else:
        src += 'id k1.k2 = (A1+A2-2-B3)/2;\n'
    src += 'id k1.k1 = A1-1;\nid k2.k2 = A2-1;\n'
    src += 'Print +s;\n.end\n'
    return src, nM

MON = re.compile(r'^([+-]?)(\d+(?:/\d+)?)?\*?(.*)$')
def parse_out(out):
    txt = re.search(r'F\s*=(.*?);', out, re.S).group(1)
    txt = re.sub(r'\s+', '', txt)
    tab = {}
    if txt in ('0', ''): return tab
    terms = re.split(r'(?<!\^)(?=[+-])', txt)
    for tm in terms:
        if not tm: continue
        sg = -1 if tm[0] == '-' else 1; tm = tm.lstrip('+-')
        co = fmpq(1); ex = {}
        for f in tm.split('*'):
            m = re.match(r'^(\d+)(?:/(\d+))?$', f)
            if m: co *= fmpq(int(m.group(1)), int(m.group(2) or 1)); continue
            m = re.match(r'^([AB]\d)(?:\^(-?\d+))?$', f)
            if not m: raise ValueError('unparsed factor ' + f + ' in ' + tm)
            ex[m.group(1)] = ex.get(m.group(1), 0) + int(m.group(2) or 1)
        key = tuple(ex.get(s, 0) for s in ('A1','A2','A3','B1','B2','B3'))
        tab[key] = tab.get(key, fmpq(0)) + sg*co
    return tab

def run_word(spin, word, V, D, red, tag='', threads=0, tide='E'):
    src, nM = diagram_source(spin, word, V, D, None, tide)
    name = 'dia%s_s%d_%s%s' % (tide, spin, '_'.join('%d%d' % v for v in word), tag)
    tab = parse_out(run(src, name, threads))
    cT = fmpq(0); cK = fmpq(0)
    for (a1,a2,a3,b1,b2,b3), co in tab.items():
        if nM == 3:
            x, y = red.I(-a1,-a2,-a3,-b1,-b2,-b3)
        elif all(v[0] <= 1 for v in word):
            x, y = red.Kint(-a1, -a2, -b3), fmpq(0)      # order m^2: result in units T^2 (stored in cT)
        else:
            x, y = fmpq(0), red.Khalf(-a1, -a2, -b3)
        cT += co*x; cK += co*y
    return cT, cK, len(tab)

def fq(x): x = sp.Rational(x); return fmpq(int(x.p), int(x.q))
def total(spin, eps, e, order=(3,2), verbose=False, tag='', only=None, g20=0):
    eps = sp.Rational(eps); D = 3-2*eps
    par = vertices.params(D, sp.Rational(e), bgcache.load(), g20)
    avail = [(1,0),(0,1),(2,0),(1,1),(0,2),(2,1),(1,2),(2,2)]
    ws = words(order, avail)
    need = {v for w in ws for v in w}
    V = {nm: vertices.vertex(spin, nm, par, tag) for nm in need}
    red = Red(fq(D)); res = {}
    for w in ws:
        if any(V[v] == '0' for v in w): continue
        for nk, wt in necklaces(w):
            if only is not None and nk not in only: continue
            t = time.time(); a, b_, n = run_word(spin, nk, V, D, red, tag)
            res[nk] = (wt*a, wt*b_)
            if verbose: print(nk, 'weight', wt, 'terms', n, round(time.time()-t, 1), 's', flush=True)
    return res

def numeric(res, eps):
    """sum -> F value at this eps"""
    mp.mp.dps = 80
    D = 3-2*sp.Rational(eps); d = mp.mpf(int(D.p))/int(D.q); h = d/2
    f1 = 4*mp.pi**h/mp.gamma(h-1); N111 = f1**3*mp.pi**(3*h)/(2*mp.pi)**(3*d)
    q = lambda x: mp.mpf(int(x.p))/int(x.q)
    cT = sum((v[0] for v in res.values()), fmpq(0)); cK = sum((v[1] for v in res.values()), fmpq(0))
    return N111*(q(cT)*T_num(d)**3+q(cK)*K3_num(d))
