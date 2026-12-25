import os, sympy as sp, background
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'background_solution.txt')
def load():
    if not os.path.exists(F):
        s = background.solve(); open(F, 'w').write('\n'.join('%s = %s' % kv for kv in s.items()))
    out = {}
    for l in open(F):
        k, v = l.split(' = '); out[sp.Symbol(k)] = sp.sympify(v, locals={'d': background.d, 'e': background.e})
    return out
