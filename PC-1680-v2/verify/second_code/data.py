"""Constants of Part 5 (from DATA.md) and the two data files.  All floats are exact binary64 values."""
from flint import arb, fmpq, arb_mat, fmpq_mat, ctx
N = 4096
XC, JC = -0.26627094068047524, 0.6349773266624049
F33, F44 = 0.42534474919988874, 0.1265107874437668
# F[b][a]:  e_a = sum_b F[b][a] d_b
F = [[11.811457005279674, 0.0, 0.0],
     [0.9121157217379463, 0.06111707187357978, 0.05528857776210039],
     [1.346989735828403, -0.35500756390032795, 0.11057715552420078]]
L1, L2 = fmpq(18, 100), fmpq(30, 100)
W1, W2 = fmpq(23284483, 10**8), fmpq(8356263, 10**8)
AL1, AL2 = fmpq(78, 100), fmpq(90, 100)
GAMMA, ETA, DELTA = fmpq(17, 100), fmpq(14, 100), fmpq(3, 100)

def tstar():
    return arb('0.945850540797048463206139247 +/- 1e-26')

def t_of_sigma(s):
    """s: fmpq"""
    return tstar()-arb(s)/N

SLOTS = [(a, b) for a in range(5) for b in range(a, 5)]
assert SLOTS == [(0,0),(0,1),(0,2),(0,3),(0,4),(1,1),(1,2),(1,3),(1,4),(2,2),(2,3),(2,4),(3,3),(3,4),(4,4)]

def load_L(path=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'arb', 'ring_finite_basis.txt')):
    rows = [[int(s) for s in line.split()] for line in open(path) if line.strip()]
    assert len(rows) == 15 and all(len(r) == 15 for r in rows)
    return rows          # integers, entry = integer/10^9

def load_packets(path=__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'arb', 'ring_packets_4096.txt')):
    """returns {side: (m, {(i,j): [15 integers]})}; lambda=m/2^40, coefficients/2^44"""
    out = {}
    cur = None
    for line in open(path):
        s = line.split()
        if not s or s[0].startswith('#'):
            continue
        if s[0] == 'side':
            cur = {}
            out[int(s[1])] = (int(s[2]), cur)
        else:
            v = [int(q) for q in s]
            assert len(v) == 17
            assert (v[0], v[1]) not in cur
            cur[(v[0], v[1])] = v[2:]
    assert sorted(out) == [-1, 1] and all(len(c) == 10 for (_, c) in out.values())
    return out
