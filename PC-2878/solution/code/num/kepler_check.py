"""Rotating Kepler problem (the limit mu -> 1) as a test of the action map; not part of the proof.
Formulas of J. Lee, arXiv:1510.07248, section 3 (with a, m, n in place of c, k, l), for energy -a < -3/2, actions divided by 2 pi: retrograde orbit L_R, direct orbit |L_D| (the numbers x with a = 1/(2x^2)-x for
x = L_R > 0 and x = L_D in (-1,0)), orbits gamma_{m,n}, m > n >= 1 (m turns on the Kepler orbit, n turns of the frame): (3/2) m^(2/3) n^(1/3) - n a, for L_R^3 < n/m < |L_D|^3.
They are for the quotient RP^3.  On S^3 an orbit keeps its action if m-n is even (or if a circular orbit is run through twice), otherwise the action doubles; action(B) = 4 pi L_R.
The linking number of the lift with B is (m-n)/2 or m-n, for the direct orbit 1 (solution.md, section 11).  In the variables of solution.md: a = k^2/8-2/k, L_R = 2/k.
 (1) at 400 energies, for the direct orbit and all gamma_{m,n} with m < 60: action > lk * action(B), the inequality of Theorem 1(a);
 (2) comparison with the numerical action map at the two largest mu: at each energy the map must contain exactly the orbits that the formulas give up to 2.05 action(B), with the same linking numbers
     and with actions that differ by at most 10 (1-mu) action(B); each gamma_{m,n} stands for two orbits, because a torus of closed orbits breaks up for mu < 1.          usage: kepler_check.py [action map]"""
import os, re, sys, random
from math import gcd
from mpmath import mp, mpf
mp.dps = 40
def zero(g, lo, hi):                                            # g decreasing
    assert g(lo) > 0 > g(hi)
    for _ in range(140):
        x = (lo+hi)/2; lo, hi = (x, hi) if g(x) > 0 else (lo, x)
    return (lo+hi)/2
def orbits(a, mmax, coprime):
    """list of (name, action of the lift in units of action(B), its linking number with B)"""
    LR = zero(lambda x: 1/(2*x*x)-x-a, mpf(1)/1000, mpf(1)/2); LD = zero(lambda x: 1/(2*x*x)+x-a, mpf(1)/1000, mpf(1))
    L = [("direct", LD/LR, 1)]
    for m in range(2, mmax):
        for n in range(1, m):
            if LR**3 < mpf(n)/m < LD**3 and (not coprime or gcd(m, n) == 1):
                A = mpf(3)/2*mpf(m)**(mpf(2)/3)*mpf(n)**(mpf(1)/3)-n*a
                L.append((f"gamma_{m},{n}",)+((A/(2*LR), (m-n)//2) if (m-n) % 2 == 0 else (A/LR, m-n)))
    return L
random.seed(1); N = 0; low = lowl = mpf(10)
for i in range(400):
    for name, q, lk in orbits(mpf(3)/2+mpf(10)**mpf(random.uniform(-6, 1.5)), 60, False):
        assert q > lk >= 1
        if name != "direct": low = min(low, q); lowl = min(lowl, q/lk); N += 1
print(f"(1) {N} orbits gamma_m,n and the direct orbits at 400 energies: always action > lk * action(B); for gamma_m,n the smallest action/action(B) is {mp.nstr(low, 6)}, the smallest action/(lk action(B)) {mp.nstr(lowl, 6)}")
f = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "actionmap_all.txt")
blocks = {}
for b in re.split(r"\n(?=mu=)", open(f).read()):
    h = re.match(r"mu=(\S+) k/k_c=(\S+) k=(\S+)", b)
    blocks[float(h[1]), float(h[2])] = (mpf(h[3]), [(float(x.split()[0]), x.split()[1][3:]) for x in b.split("\n")[1:] if x.strip()])
bad = 0; print("(2) actions in units of action(B) and linking numbers with B: formulas for mu = 1, and the action map at the same k")
for mu in sorted({x for x, _ in blocks})[:-3:-1]:
    worst = 0.0
    for r in sorted(y for x, y in blocks if x == mu):
        k, M = blocks[mu, r]; K = [(1.0, "B", "B"), (2.0, "B twice", "B")]
        for name, q, lk in orbits(k*k/8-2/k, 60, True):
            for j, s in ((1, ""), (2, " twice")): K += [(float(j*q), name+s, str(j*lk))]*(2 if name[0] == "g" else 1)      # a torus of closed orbits breaks up into two orbits
        K = sorted(y for y in K if y[0] <= 2.05)                # the map goes up to 2.05 action(B)
        print(f"mu = {mu}, k/k_c = {r}: {len(K)} orbits from the formulas, {len(M)} in the map")
        if len(M) != len(K): worst = 9.0
        for (q, name, lk), (v, l) in zip(K, sorted(M)):
            d = abs(v-q) if l == lk or "B" not in (l, lk) and float(l) == float(lk) else 8.0; worst = max(worst, d)
            print(f"    {name:12s} {q:.7f} lk={lk}    map: {v:.7f} lk={l}"+("    DIFFERENT" if d > 10*(1-mu) else ""))
    print(f"mu = {mu}: largest difference {worst:.5f} (allowed: {10*(1-mu):.3f})"); bad += worst > 10*(1-mu)
sys.exit(bad > 0)
