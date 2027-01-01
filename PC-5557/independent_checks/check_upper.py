"""Independent exact check of the two one-batch classical-witness upper bounds in query-memory.md.
(B) all-gap: four-way mixture with paired readouts, <= ceil(R0/2) XOR calls, acceptance 1/2-(H-v)^2/(8U^2), eq. (178).
(C) perfect completeness: R0 parallel phase calls, rejection (H-v)^2/(4U^2).
Parity of two oracle bits with one coherent XOR call is simulated as an explicit 2-dim state vector."""
from fractions import Fraction as F
from itertools import product
import random

def xor_query_parity(b0, b1):
    # control |+>, address a0 on |0>, a1 on |1>, target |->: phases (-1)^b0, (-1)^b1; H on control; P(outcome 1)
    amp0 = F((-1)**b0 + (-1)**b1, 2)  # amplitude of |0> after H (times 1/sqrt2 * 1/sqrt2 -> factor 1/2)
    amp1 = F((-1)**b0 - (-1)**b1, 2)
    p1 = amp1*amp1
    assert amp0*amp0 + p1 == 1
    assert p1 in (0, 1)
    return int(p1), 1  # outcome bit, calls used

def sign_of_product(bits):
    """Random subset J, pair parity calls; returns exact mean sign and max calls."""
    R = len(bits); tot = F(0); maxcalls = 0
    for J in product((0, 1), repeat=R):
        sel = [b for b, t in zip(bits, J) if t]
        par = len(sel) % 2; calls = 0
        for i in range(0, len(sel) - 1, 2):
            o, c = xor_query_parity(sel[i], sel[i+1]); par ^= o; calls += c
        if len(sel) % 2:
            par ^= sel[-1]; calls += 1
        maxcalls = max(maxcalls, calls)
        tot += (-1)**par
    mean = tot / 2**R
    assert mean == (1 if all(bits) else 0)
    return mean, maxcalls

def instance(K, Q, m, rng):
    x = [[rng.randrange(Q) for _ in range(m)] for _ in range(K)]
    Y = [[rng.randrange(2) for _ in range(K*(Q-1)+1)] for _ in range(m)]
    H = sum(Y[j][sum(x[i][j] for i in range(K))] for j in range(m))
    return x, Y, H

def slot_bits(x, Y, j, z, K):
    return [int(x[i][j] == z[i]) for i in range(K)] + [Y[j][sum(z)]]

def check(K, Q, m, rng):
    x, Y, H = instance(K, Q, m, rng)
    U = m * Q**K; R0 = K + 1
    samples = [(j, z) for j in range(m) for z in product(range(Q), repeat=K)]
    # one-sample estimator mean
    one = F(0); maxc = 0
    for j, z in samples:
        mu, c = sign_of_product(slot_bits(x, Y, j, z, K)); one += mu; maxc = max(maxc, c)
    one /= len(samples); assert one == F(H, U)
    # two-sample estimator: paired readout slot = conjunction of the two sampled bits
    two = F(0)
    for (j, z), (j2, z2) in product(samples, repeat=2):
        b = [p & q for p, q in zip(slot_bits(x, Y, j, z, K), slot_bits(x, Y, j2, z2, K))]
        mu, c = sign_of_product(b); two += mu; maxc = max(maxc, c)
    two /= len(samples)**2; assert two == F(H*H, U*U)
    assert maxc == (R0 + 1)//2
    for v in range(0, m + 1, 2):
        cl = F(v, U)
        mean = (-two + one*cl + one*cl - cl*cl) / 4
        acc = (1 + mean) / 2
        assert acc == F(1, 2) - F((H - v)**2, 8*U*U)
        # (C) perfect completeness: projection amplitude onto uniform state = average phase over both branches
        e1 = F(0)
        for j, z in samples:
            bits = slot_bits(x, Y, j, z, K)
            e1 += sum(F((-1)**sum(1 - b for b, t in zip(bits, J) if t)) for J in product((0, 1), repeat=R0)) / 2**R0
        e1 /= len(samples)
        e2 = sum(F(-1) if a < v else F(0) for a in range(U)) / U  # balanced sign outside range averages to 0
        amp = (e1 + e2) / 2
        rej = amp * amp
        assert rej == F((H - v)**2, 4*U*U)
    return H

rng = random.Random(20270101)
cases = 0
for K, Q, m in ((1, 2, 1), (1, 2, 4), (2, 4, 1), (2, 4, 4), (3, 8, 1)):
    for _ in range(6 if m*Q**K <= 64 else 2):
        check(K, Q, m, rng); cases += 1
print(f"independent upper-bound checks passed on {cases} random instances: (178) acceptance, (C) rejection, max calls per sign = ceil((K+1)/2) = ceil(R0/2)")
