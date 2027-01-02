"""Reviewer stage 2: summarise chk output; certify undecided ('H') graphs by flint root isolation.
usage: stage2.py raw.txt out.json
"""
import json, sys
from flint import fmpz_poly, arb

R0, R1 = arb(25) / 6, arb(25) / 7

def k44_poly():
    q = fmpz_poly([0, 1])
    def ff(k):
        r = fmpz_poly([1])
        for i in range(k):
            r *= (q - i)
        return r
    S4 = [0, 1, 7, 6, 1]
    return sum((S4[k] * ff(k) * (q - k) ** 4 for k in range(1, 5)), fmpz_poly([0]))

PK = k44_poly()

def parse_g6(s):
    n = ord(s[0]) - 63
    adj = [set() for _ in range(n)]
    bits = []
    for ch in s[1:]:
        v = ord(ch) - 63
        bits.extend((v >> (5 - b)) & 1 for b in range(6))
    k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                adj[i].add(j); adj[j].add(i)
            k += 1
    return n, adj

def k44_components(n, adj):
    seen = [False] * n; comps = 0
    for s in range(n):
        if seen[s]:
            continue
        comp = []; st = [s]; seen[s] = True
        while st:
            u = st.pop(); comp.append(u)
            for w in adj[u]:
                if not seen[w]:
                    seen[w] = True; st.append(w)
        if len(comp) == 8 and all(len(adj[u]) == 4 for u in comp):
            a = comp[0]; B = adj[a]; A = set(comp) - B
            if len(A) == 4 and len(B) == 4 and all(adj[u] == B for u in A) and all(adj[u] == A for u in B):
                comps += 1
    return comps

def strict_inside(p):
    """True if every root certified in |z|<25/6 and |z-1|<25/7; False if some root certified not; None if undecided."""
    if p.degree() <= 0:
        return True
    res = True
    for z, m in p.complex_roots():
        a0 = abs(z); a1 = abs(z - 1)
        if (a0 < R0) and (a1 < R1):
            continue
        if (a0 >= R0) or (a1 >= R1):
            res = False
        else:
            return None
    return res

def main():
    raw, outp = sys.argv[1], sys.argv[2]
    by = {}; total = 0; passed = 0; hard = 0
    exc = []; hard_pass = []; fails = []
    for line in open(raw):
        t = line.split()
        if not t:
            continue
        if t[0] == 'S':
            n, m, c, p, h = map(int, t[1:])
            by[m] = by.get(m, 0) + c; total += c; passed += p; hard += h
        elif t[0] == 'H':
            g = t[1]; co = list(map(int, t[2:])); P = fmpz_poly(co)
            r = strict_inside(P)
            if r is True:
                hard_pass.append(g); continue
            n, adj = parse_g6(g)
            j = k44_components(n, adj)
            rest = P
            for _ in range(j):
                qq, rr = divmod(rest, PK)
                assert rr == 0, g
                rest = qq
            r2 = strict_inside(rest) if j else r
            if j and r2 is True:
                exc.append({'g6': g, 'k44': j, 'coeff': co})
            else:
                fails.append({'g6': g, 'k44': j, 'coeff': co, 'status': str(r2)})
    out = {'raw': raw, 'total': total, 'by_edges': {str(k): by[k] for k in sorted(by)},
           'graeffe_pass': passed, 'undecided_stage1': hard, 'flint_pass': len(hard_pass),
           'k44_exceptions': exc, 'FAILS': fails}
    json.dump(out, open(outp, 'w'), indent=1)
    print(outp, total, passed, hard, len(hard_pass), len(exc), len(fails))

if __name__ == '__main__':
    main()
