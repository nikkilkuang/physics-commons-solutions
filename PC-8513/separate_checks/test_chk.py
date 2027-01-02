"""Brute-force validation of chk.c polynomials on random small graphs (reviewer code)."""
import random, subprocess, sys, itertools

CHK = sys.argv[1]

def g6(n, edges):
    bits = []
    es = set(map(frozenset, edges))
    for j in range(1, n):
        for i in range(j):
            bits.append(1 if frozenset((i, j)) in es else 0)
    while len(bits) % 6:
        bits.append(0)
    s = chr(63 + n)
    for k in range(0, len(bits), 6):
        v = 0
        for b in bits[k:k + 6]:
            v = 2 * v + b
        s += chr(63 + v)
    return s

def count_colorings(n, adj, q):
    col = [-1] * n
    def rec(v):
        if v == n:
            return 1
        tot = 0
        for c in range(q):
            if all(col[u] != c for u in adj[v] if u < v):
                col[v] = c
                tot += rec(v + 1)
        col[v] = -1
        return tot
    return rec(0)

random.seed(8513)
cases = []
for trial in range(400):
    n = random.randint(1, 9)
    deg = [0] * n
    edges = []
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    random.shuffle(pairs)
    target = random.randint(0, len(pairs))
    for (i, j) in pairs[:target]:
        if deg[i] < 4 and deg[j] < 4:
            edges.append((i, j)); deg[i] += 1; deg[j] += 1
    cases.append((n, edges))
# named graphs
K44 = [(i, 4 + j) for i in range(4) for j in range(4)]
cases.append((8, K44))
cases.append((5, [(i, j) for i in range(5) for j in range(i + 1, 5)]))
cases.append((9, [(i, (i + 1) % 9) for i in range(9)]))
inp = "\n".join(g6(n, e) for n, e in cases) + "\n"
out = subprocess.run([CHK, "-p"], input=inp, capture_output=True, text=True, check=True).stdout
polys = [list(map(int, l.split()[2:])) for l in out.splitlines() if l.startswith("P ")]
assert len(polys) == len(cases), (len(polys), len(cases))
bad = 0
for (n, e), c in zip(cases, polys):
    adj = [[] for _ in range(n)]
    for i, j in e:
        adj[i].append(j); adj[j].append(i)
    for q in range(0, min(n, 5) + 1):
        val = sum(ci * q ** i for i, ci in enumerate(c))
        if val != count_colorings(n, adj, q):
            bad += 1
            print("MISMATCH", n, e, q)
            break
print("cases", len(cases), "bad", bad)
print("K44", polys[-3])
print("K5", polys[-2])
print("C9", polys[-1])
