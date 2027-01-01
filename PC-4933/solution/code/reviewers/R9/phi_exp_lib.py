"""R9: the test of phi_test.py for codes with relations among the stabilizers (L not free, S not free over Z_n).  Input: FILE.exp written by export/my_analyze.m2
(sigma, generators G of L^*, relations N of S, generators P_a of S_a).  All string operators, loops, Phi and orders are computed here."""
import sys, time, itertools, random, math
import numpy as np
import phi_test as T
def rd(f): return eval(open(f).read().strip().replace('{', '[').replace('}', ']'), {'__builtins__': {}})
def cols(M, rows, nc, n):
    out = [[{} for _ in range(rows)] for _ in range(nc)]
    for i, j, a, b, c, u in M: out[j][i][(a, b, c)] = (out[j][i].get((a, b, c), 0) + u) % n
    return [[T.pc(f, n) for f in v] for v in out]
def load(fn):
    n, q, r, s, nN, planes, sig, G, N, Ps = rd(fn); p = min(d for d in range(2, n+1) if n % d == 0); k = round(math.log(n, p)); assert p**k == n
    gens = cols(sig, 2*q, r, n); E = cols(G, r, s, n); planes = [tuple(map(tuple, pl)) for pl in planes]; t, e1, e2 = T.basis_for(planes, None, 3); return T.Code(p, k, gens, planes, t, e1, e2, fn), E
