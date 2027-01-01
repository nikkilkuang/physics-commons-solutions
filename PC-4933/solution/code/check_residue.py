"""check_residue.py : the residue tau_1 in the proof of Proposition 12 (solution.md, Section 8), part (b), on random exponents.
barF = prod_a (1 - e^(-r_a) t^(-m_a)) over B = Z_n[t,1/t];  Delta = expansion of 1/barF in powers of 1/e minus the expansion in powers of e;  tau_1(f) = coefficient of e^0 in f Delta.
Tests: barF Delta = 0;  the matrix tau_1(e^(-i) e^j), 0 <= i,j < r = sum r_a, is unitriangular (so the form is perfect);  (barF/(1-1/h_a)) Delta = sum over all powers of h_a = e^r_a t^m_a.
Elements of B[e,1/e] are dicts {(exponent of e, exponent of t): coefficient}."""
import random
rnd = random.Random(12)
def mul(f, g, n):
    h = {}
    for (a, b), c in f.items():
        for (a1, b1), c1 in g.items(): k = (a+a1, b+b1); h[k] = (h.get(k, 0) + c*c1) % n
    return {k: c for k, c in h.items() if c}
def cut(f, lo, hi): return {k: c for k, c in f.items() if lo <= k[0] <= hi}
def test(n, rm, K=24):                                      # expansions are computed for |exponent of e| <= K and compared where they are exact
    r = sum(a for a, _ in rm); plus = {(0, 0): 1}; minus = {(0, 0): 1}; barF = {(0, 0): 1}
    for a, m in rm:
        plus = cut(mul(plus, {(-a*j, -m*j): 1 for j in range(K//a+1)}, n), -K, 0)
        minus = cut(mul(minus, {(a*j, m*j): n-1 for j in range(1, K//a+1)}, n), 0, K)
        barF = mul(barF, {(0, 0): 1, (-a, -m): n-1}, n)
    D = dict(plus)
    for k, c in minus.items(): D[k] = (D.get(k, 0) - c) % n
    D = {k: c for k, c in D.items() if c}
    ok = not cut(mul(barF, D, n), -K+r, K-r)
    tau = lambda i: {b: c for (a, b), c in D.items() if a == -i}                     # tau_1(e^i)
    ok &= all(tau(j-i) == ({0: 1} if i == j else {}) for i in range(r) for j in range(i+1))
    for s, (a, m) in enumerate(rm):
        F1 = {(0, 0): 1}
        for q, (a1, m1) in enumerate(rm):
            if q != s: F1 = mul(F1, {(0, 0): 1, (-a1, -m1): n-1}, n)
        ok &= cut(mul(F1, D, n), -K+r, K-r) == {(a*j, m*j): 1 for j in range(-K, K+1) if -K+r <= a*j <= K-r}
    return ok
res = [test(rnd.choice([2, 3, 4, 6, 8, 9, 12]), [(rnd.randint(1, 3), rnd.randint(-3, 3)) for _ in range(rnd.randint(1, 5))]) for _ in range(400)]
print(f"residue form of Proposition 12: {sum(res)} of {len(res)} random products pass (barF Delta = 0, unitriangular matrix, sum over the powers of h_a)")
