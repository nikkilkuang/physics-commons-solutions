"""Damage tests: textual mutations of a COPY of certify_curve.py and of centers.json; each mutant is run on a sample of cells and on the junction."""
import sys, json, importlib.util, os, math
from concurrent.futures import ProcessPoolExecutor
SRC = open('scratch/review_v1/B/solution/code/certify_curve.py').read(); DATA = 'scratch/review_v1/B/solution/data/centers.json'; W = 'scratch/review_v1/B/work/mut/'
CELLS = [0, 10, 60, 124, 200, 300, 346, 347]
NOTEST = ("    for k in g:\n        t = sum(", "    for k in []:\n        t = sum(")
code = {
 'original': [],
 'H: sign of the odd-odd sum': [("+odd+s*rest", "-odd+s*rest")],
 'H: sign of the s-term': [("+odd+s*rest", "+odd-s*rest")],
 'H and DH: e^{+ik omega}': [("return (-I*k*omega).exp()", "return (I*k*omega).exp()")],
 'H: factor s on odd-odd instead of on the rest': [("+odd+s*rest", "+s*odd+rest")],
 'H: linear term without e^{-ik omega}': [("(I*k*tau+ph[k])*z.get(k, zero)+odd", "(I*k*tau)*z.get(k, zero)+odd")],
 'DH: minus in (ph_j+ph_l)': [("(ph[c]+ph[l])*z[l]", "(ph[c]-ph[l])*z[l]")],
 'DH: minus in (ph_j+ph_l), self-test off': [("(ph[c]+ph[l])*z[l]", "(ph[c]-ph[l])*z[l]"), NOTEST],
 'DH: only one of the two phases, self-test off': [("(ph[c]+ph[l])*z[l]", "(ph[c])*z[l]"), NOTEST],
 'DH: diagonal sign': [("D[c][c] = I*c*tau+ph[c]", "D[c][c] = I*c*tau-ph[c]")],
 'DH: s-column with wrong parity': [("and not both_odd(j, k-j)), zero) for k in range(-2*n", "and both_odd(j, k-j)), zero) for k in range(-2*n")],
 'DH: s forgotten in c_jl, self-test off': [("(1 if both_odd(c, l) else s)*", "1*"), NOTEST],
 'parity wrong for negative odd numbers (j%2==1 and j>0)': [("return j % 2 == 1 and l % 2 == 1", "return j % 2 == 1 and l % 2 == 1 and j > 0")],
 'A: tail with the wrong sign': [("v[k]/(I*k*tau_m) for k in v", "v[k]/(-I*k*tau_m) for k in v")],
 'A: mirrored columns not conjugated': [("= v.conjugate() if mirrored else v", "= v")],
 'A: tail with tau_m forgotten': [("v[k]/(I*k*tau_m) for k in v", "v[k]/(I*k) for k in v")],
 'radius E = 0.99 Y0/(1-Z0)': [("up(arb(5)/4*Y0/(1-Z0))", "up(arb(99)/100*Y0/(1-Z0))")],
 'radius E = 1.0001 Y0/(1-Z0)': [("up(arb(5)/4*Y0/(1-Z0))", "up(arb(10001)/10000*Y0/(1-Z0))")],
 'frequency shifted by 2^-12 in every cell': [("omega = lambda t: om_a+t*d", "omega = lambda t: om_a+t*d+arb(2)**-12")],
 'frequency shifted by 2^-9 in every cell': [("omega = lambda t: om_a+t*d", "omega = lambda t: om_a+t*d+arb(2)**-9")],
 'cell end points: omega runs only to 0.9 d': [("omega = lambda t: om_a+t*d", "omega = lambda t: om_a+t*d*9/10")],
 'norm weight of tau 1 instead of 16': [("W_TAU, W_S = arb(16), arb(8)", "W_TAU, W_S = arb(1), arb(8)")],
 'norm weight of s 1 instead of 8': [("W_TAU, W_S = arb(16), arb(8)", "W_TAU, W_S = arb(16), arb(1)")],
 'weight 1 instead of |k|': [("W_S if c == 's' else abs(c) ", "W_S if c == 's' else 1 ")],
 'bound (i) without |Ah\'\'|/8': [("at_b])+second/8)", "at_b]))")],
 'bound (ii) without the drift': [("(norm(u)+norm(v)/2)/w(c)", "norm(u)/w(c)")],
 'bound (iii) dropped': [("Z0 = largest(column+[(abs(dtau)/2+(1+2*zeta0)/(J+1))/tau_m])", "Z0 = largest(column)")],
 'M replaced by 1/tau_m': [("M = largest([1/tau_m]+[", "M = largest([1/tau_m]+0*[")],
 'second derivative without the factor 2': [("[1, 1, 2][i]", "[1, 1, 1][i]")],
}
def make(name, subs):
    s = SRC
    for a, b in subs:
        assert s.count(a) >= 1, (name, a, s.count(a)); s = s.replace(a, b)
    p = W+'m_%02d.py' % list(code).index(name); open(p, 'w').write(s); return p
def data_mutants():
    out = {}; D = lambda: json.load(open(DATA)); hx = lambda v: float(v).hex(); fh = float.fromhex
    def bump(c, q, e, k=None, part=0):
        if k is None: c[q] = hx(fh(c[q])+e)
        else: c[q][k-1][part] = hx(fh(c[q][k-1][part])+e)
    for e in (1e-2, 1e-3, 1e-4, 1e-6):
        d = D(); bump(d['nodes'][200], 'z', e, 2); out['node 200: Re z_2 + %g' % e] = (d, [199, 200])
    for e in (1e-2, 1e-3, 1e-4):
        d = D(); bump(d['nodes'][200], 'tau', e); out['node 200: tau + %g' % e] = (d, [199, 200])
    d = D(); bump(d['nodes'][200], 'omega', 1e-3); out['node 200: omega + 1e-3 (cell 200 shorter, 199 longer)'] = (d, [199, 200])
    d = D(); bump(d['nodes'][200], 'omega', 1e-4); out['node 200: omega + 1e-4'] = (d, [199, 200])
    d = D()
    for c in d['nodes'][:-1]: bump(c, 'omega', 1e-3)
    out['all nodes: omega + 1e-3'] = (d, [0, 100, 200, 346, 347])
    d = D(); c = d['nodes'][200]; c['z'] = [[a, hx(-fh(b))] for a, b in c['z']]; out['node 200: z replaced by its complex conjugate'] = (d, [199, 200])
    d = D(); d['nodes'][200], d['nodes'][201] = d['nodes'][201], d['nodes'][200]; out['nodes 200 and 201 exchanged'] = (d, [199, 200, 201])
    d = D(); d['nodes'][200]['z'][0] = [hx(1+2.0**-52), hx(0)]; out['node 200: z_1 = 1 + 2^-52'] = (d, [199, 200])
    d = D(); d['nodes'][-1]['s'] = hx(1e-3); out['last node: s = 1e-3'] = (d, [347])
    d = D(); d['nodes'][-1]['z'][1] = [hx(.4), hx(.2)]; out['last node: wrong sign of Im z_2'] = (d, [347])
    d = D(); d['N'][0] = 40; out['N[0] = 40 < n'] = (d, [0])
    d = D(); d['N'][0] = 56; out['N[0] = 56'] = (d, [0])
    for m in (2, 4, 10):
        d = D(); del d['nodes'][201:200+m]; del d['N'][201:200+m]; out['%d cells merged into one (nodes removed)' % m] = (d, [200])
    return out
def run(arg):
    p, path, i = arg; sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location('m', p); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    if i == 'mesh':
        try:
            nodes, N = m.load(path); m.need(len(nodes) == len(N)+1 and nodes[0][0] == m.arb(0.885) and nodes[-1][0].contains(m.arb.pi()/2), 'mesh from the double 0.885 to pi/2'); return i, 'ok'
        except ArithmeticError as e: return i, str(e)
    if i == 'J':
        try: nodes, N = m.load(path); m.junction(nodes, N); return i, 'ok'
        except (ArithmeticError, IndexError) as e: return i, str(e) or repr(e)
    try: r = m.job((path, i))
    except Exception as e: return i, repr(e)
    return i, r['failed'] if 'failed' in r else 'ok'
if __name__ == '__main__':
    jobs = []; names = []
    for name, subs in code.items():
        p = make(name, subs)
        for i in ['J']+CELLS: jobs.append((p, DATA, i)); names.append('CODE  '+name)
    orig = W+'m_00.py'
    for q, (name, (d, cells)) in enumerate(data_mutants().items()):
        path = W+'d_%02d.json' % q; json.dump(d, open(path, 'w'))
        for i in ['mesh']+cells+(['J'] if 0 in cells else []): jobs.append((orig, path, i)); names.append('DATA  '+name)
    with ProcessPoolExecutor(6) as ex: res = list(ex.map(run, jobs, chunksize=2))
    table = {}
    for name, (i, r) in zip(names, res): table.setdefault(name, []).append((i, r))
    for name, rs in table.items():
        failed = [(i, r.replace('NOT VERIFIED: ', '')) for i, r in rs if r != 'ok']; print('%-72s %s' % (name, 'NOT NOTICED (%d of %d passed)' % (len(rs)-len(failed), len(rs)) if not failed else 'noticed: %d of %d fail: ' % (len(failed), len(rs))+'; '.join(sorted({r for i, r in failed}))+'   passed: '+str([i for i, r in rs if r == 'ok'])))
