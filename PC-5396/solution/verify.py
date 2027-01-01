#!/usr/bin/env python3
"""Exact verification of the classification of the 1,320 orbits of extreme rays of the five-variable Shannon cone.

Standard library only, integer arithmetic only (the optional --selftest uses floating point for random distributions).
Written independently of the search code: sets are frozensets of labels, nothing is imported from the search scripts.

  python3 verify.py              verify everything (a few seconds)
  python3 verify.py --selftest   negative controls and tests on random distributions (about 20 s)

What is checked
  A  every representative satisfies all 85 elemental inequalities and its tight elementals have rank 30 (so it spans an extreme ray);
     the 1,320 S5-orbits are disjoint and have 117,983 elements in total; this set equals both lists of extreme rays (enum/rays_*.txt)
  B  "entropic": explicit subspaces of GF(p)^d with rank(V_S) = scale*h(S) for all 31 subsets S
  C  the six inequalities (data/inequalities.json): each is an exact integer combination of Shannon inequalities and of the equalities of
     Lemma 3 (iid copies).  The proofs in solution.md, sections 5.2-5.4: every formula in `code font` is read from solution.md itself; each
     "x := y" is a definition, and each relation <=, >=, = is an identity between entropies or has an exact certificate in data/handproofs.json
     (a relation "=" must be a combination of the equalities of Lemma 3 alone)
  D  "not almost entropic": an instance (nonempty sets S_1..S_n substituted for the variables, overlaps allowed) of one of these
     inequalities is negative on the representative
  E  the claimed result: numbers of orbits and rays per class, no undecided orbit, type numbers as in enum/type_numbers.txt, the nine types of
     section 6 (all their Ingleton expressions are nonnegative), the second certificates; classification.csv, the instances and values stored
     in violations.json (not that they are the minima) and the tables printed in sections 1, 2, 3 and 6 of solution.md agree with classification.json
Not checked: completeness of the list of rays, the numbers in enum/type_numbers.txt themselves, section 5.5, statements of solution.md outside
`code font` and tables, and whether each step of a proof follows for the reason given.  The formats are described in solution.md, section 8."""
import csv, json, math, os, random, re, sys
from itertools import combinations, permutations, product
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
CLAIM = {'entropic': (139, 6383), 'not almost entropic': (1181, 111600), 'undecided': (0, 0)}           # orbits, rays
CLASSES = {'GF(2)': (124, 6206), 'GF(3)': (13, 175), 'GF(5)': (2, 2), 'ZY': (1155, 109870), 'E1': (15, 890), 'E2': (2, 120), 'J': (5, 420), 'F': (3, 240), 'C': (1, 60)}
NINE = [333, 346, 419, 492, 612, 973, 981, 1000, 1313]
N = (1, 2, 3, 4, 5)
SUBSETS = [frozenset(c) for r in range(1, 6) for c in combinations(N, r)]          # order used for the vectors h
INDEX = {S: k for k, S in enumerate(SUBSETS)}
P = 1000003                                                                       # prime for the rank lower bound

def need(cond, msg):
    if not cond: raise AssertionError(msg)

# ---------------------------------------------------------------- A: rays
def elemental_rows():
    rows = []
    full = frozenset(N)
    for i in N: rows.append({full: 1, full - {i}: -1})                              # H(i | rest)
    for i, j in combinations(N, 2):
        rest = [x for x in N if x not in (i, j)]
        for r in range(4):
            for K in combinations(rest, r):
                K = frozenset(K); d = {K | {i}: 1, K | {j}: 1, K | {i, j}: -1}
                if K: d[K] = -1
                rows.append(d)
    need(len(rows) == 85, 'number of elemental inequalities')
    return rows
ELEM = elemental_rows()

def rank_mod_p(rows, stop):
    piv = {}                                                                      # pivot column -> normalised row
    for row in rows:
        v = [row.get(S, 0) % P for S in SUBSETS]
        for c in range(31):
            if v[c]:
                if c in piv:
                    f = v[c]; w = piv[c]; v = [(a - f * b) % P for a, b in zip(v, w)]
                else:
                    f = pow(v[c], P - 2, P); piv[c] = [a * f % P for a in v]; break
        if len(piv) == stop: break
    return len(piv)

def check_ray(h):
    need(len(h) == 31 and all(isinstance(x, int) for x in h) and any(h), 'vector format')
    H = dict(zip(SUBSETS, h)); tight = []
    for row in ELEM:
        v = sum(c * H[S] for S, c in row.items()); need(v >= 0, 'elemental inequality violated')
        if v == 0: tight.append(row)
    # rank over Q >= rank mod P; rank over Q <= 30 because h != 0 is orthogonal to all tight rows
    need(rank_mod_p(tight, 31) == 30, 'tight rank is not 30')

PERM_INDEX = [[INDEX[frozenset(p[i - 1] for i in S)] for S in SUBSETS] for p in permutations(N)]
def orbit(h):
    return {tuple(h[k] for k in ix) for ix in PERM_INDEX}

# The files enum/rays_*.txt list the TIGHT extreme rays (h(N)=h(N-i) for all i) in 26 coordinates: the subsets of size <= 3 in
# bitmask order (bit i-1 <-> label i), then h(N); the five 4-subsets have the value h(N).
SHORT = [S for S in sorted(SUBSETS, key=lambda S: sum(1 << (i - 1) for i in S)) if len(S) <= 3] + [frozenset(N)]
def lift(v):
    need(len(v) == 26, 'ray file format'); d = dict(zip(SHORT, v))
    return tuple(d[S] if len(S) != 4 else d[frozenset(N)] for S in SUBSETS)

# ---------------------------------------------------------------- B: linear representations
def gf_rank(vectors, p):
    piv = {}
    for v in vectors:
        v = [x % p for x in v]
        for c in range(len(v)):
            if v[c]:
                if c in piv:
                    f = v[c]; v = [(a - f * b) % p for a, b in zip(v, piv[c])]
                else:
                    f = pow(v[c], p - 2, p); piv[c] = [a * f % p for a in v]; break
    return len(piv)

def check_linear(h, cert):
    p, dim, V, scale = cert['p'], cert['dim'], cert['V'], cert['scale']
    need(p in (2, 3, 5, 7), 'field'); need(len(V) == 5 and scale >= 1, 'representation format')
    need(all(len(v) == dim for W in V for v in W), 'vector length')
    for S in SUBSETS:
        need(gf_rank([v for i in S for v in V[i - 1]], p) == scale * h[INDEX[S]], 'rank mismatch on %s' % sorted(S))

# ---------------------------------------------------------------- C: inequalities from conditionally i.i.d. copies
def copy_structure(n0, steps):
    """[(D, [block_0,...,block_k], variables existing before the step)], total number of variables"""
    out, n = [], n0
    for st in steps:
        A, D, k = st['A'], frozenset(st['D']), st['k']
        need(k >= 1 and len(set(A)) == len(A) and not (set(A) & D) and all(1 <= x <= n for x in list(A) + list(D)), 'copy step')
        blocks, before = [tuple(A)], frozenset(range(1, n + 1))
        for _ in range(k): blocks.append(tuple(range(n + 1, n + 1 + len(A)))); n += len(A)
        out.append((D, blocks, before))
    return out, n

def iso_ok(step, S, T):
    """T is the image of S under a permutation of the blocks, S inside D u blocks"""
    D, blocks, _ = step
    if not S <= D.union(*map(frozenset, blocks)): return False
    for perm in permutations(range(len(blocks))):
        image = set(S & D)
        for b, blk in enumerate(blocks):
            for pos, x in enumerate(blk):
                if x in S: image.add(blocks[perm[b]][pos])
        if image == set(T): return True
    return False

def ind_row(step, S):
    """h(S)-h(D) = sum over parts P of S\\D in {old variables}, block_1, ..., block_k of (h(D u P)-h(D)), as a row (lhs - rhs)"""
    D, blocks, before = step
    need(D <= S and S <= before.union(*map(frozenset, blocks)), 'independence set')
    parts = [S & (before - D)] + [S & frozenset(b) for b in blocks[1:]]
    need(frozenset().union(*parts) == S - D, 'parts do not cover')
    row = {}
    def add(X, c):
        if X: row[X] = row.get(X, 0) + c
    add(S, 1); add(D, -1)
    for Q in parts:
        if Q: add(D | Q, -1); add(D, 1)
    return row

def check_identity(want, cert, struct, n, name):
    """scale*want == sum m I(i;j|K) + sum z (copy equality) identically, all m > 0 ; hence want >= 0 for all entropy vectors"""
    total = {}
    def acc(row, m):
        for S, c in row.items():
            if S: total[S] = total.get(S, 0) + m * c
    for i, j, K, m in cert['shannon']:
        K = frozenset(K); need(isinstance(m, int) and m > 0, 'multiplier sign'); need(i != j and i not in K and j not in K, 'elemental form')
        need(all(isinstance(x, int) and 1 <= x <= n for x in K | {i, j}), 'label range')
        acc({K | {i}: 1, K | {j}: 1}, m); acc({K | {i, j}: 1}, -m); acc({K: 1}, -m)
    for t, S, T, m in cert['iso']:
        S, T = frozenset(S), frozenset(T); need(isinstance(m, int), 'integer'); need(iso_ok(struct[t], S, T), 'iso %s %s' % (S, T)); acc({S: 1}, m); acc({T: 1}, -m)
    for t, S, m in cert['ind']:
        need(isinstance(m, int), 'integer'); acc(ind_row(struct[t], frozenset(S)), m)
    need(isinstance(cert['scale'], int) and cert['scale'] > 0, 'scale')
    need({S: c for S, c in total.items() if c} == {S: cert['scale'] * c for S, c in want.items() if c}, 'identity fails for ' + name)

def check_inequality(q):
    n0 = q['variables']; struct, n = copy_structure(n0, q['copy_steps']); need(n == q['total_variables'], 'variable count'); want = {}
    for S, c in q['coefficients']:
        S = frozenset(S); need(S and S <= frozenset(range(1, n0 + 1)) and S not in want, 'coefficient set'); want[S] = c
    check_identity(want, q, struct, n, q['name'])

# ---- the proofs in solution.md.  Syntax of a formula in `code font`:
#   chain   side REL side [REL side ...]      REL one of ≤ ≥ =
#   side    signed sum of  [coefficient] factor ;  coefficient: integer, j or (j−1) ;  factor: I(S;S), I(S;S|S), h(S), h(S|S), a defined name, (side), [side] ; or 0
#   S       string of labels A..E and of defined sets (U, X, Y₂, ...)
#   x := y  definition: a set, a linear expression, "copy of S over S", "i.i.d. copies of S over S", or "U := U_j" (then U stands for U₁ and U₂, j=1,2)
SYMBOL = re.compile('[A-Z][₁₂₃₄₅]?')
class Proof:
    def __init__(self, body):
        """definitions, copy steps and relations of one subsection"""
        self.sets = {c: frozenset([k + 1]) for k, c in enumerate('ABCDE')}; self.names, self.generic, self.steps, self.n, chains = {}, set(), [], 5, []
        for f in re.findall('`([^`]+)`', body):
            f = re.sub(r'\s+', ' ', f)
            if ':=' in f: self.define(*[x.strip() for x in f.split(':=')])
            else: need(re.search('[≤≥=]', f), 'formula without relation: ' + f); chains.append(f.replace(' ', ''))
        self.struct, n = copy_structure(5, self.steps); need(n == self.n, 'copies'); self.relations = []                                      # (text, j, REL, row)
        for f in chains:
            parts = re.split('([≤≥=])', f); generic = 'j' in f or any(x in self.generic for x in SYMBOL.findall(re.sub('|'.join(map(re.escape, self.names)) or '$^', ' ', f)))
            for j in ((1, 2) if generic else (0,)):
                v = [self.parse(x, j) for x in parts[::2]]
                for k, rel in enumerate(parts[1::2]):
                    a, b = (v[k + 1], v[k]) if rel != '≥' else (v[k], v[k + 1]); d = dict(a)                                                      # a - b >= 0 (or = 0)
                    for S, c in b.items(): d[S] = d.get(S, 0) - c
                    self.relations.append((parts[2 * k] + rel + parts[2 * k + 2], j, rel, {S: c for S, c in d.items() if c}))
        self.main = self.relations[0] if self.relations else None
    def define(self, x, y):
        m = re.fullmatch(r'(copy|i\.i\.d\. copies) of ([A-Z₁-₅]+) over ([A-Z₁-₅]+)', y); new = [z.strip() for z in x.split(',')]
        need(not any(z in self.sets or z in self.names or z in self.generic for z in new), 'defined twice: ' + x)
        if m:
            need((m[1] == 'copy') == (len(new) == 1), 'number of copies'); A = self.labels(m[2], 0); self.steps.append({'A': sorted(A), 'D': sorted(self.labels(m[3], 0)), 'k': len(new)}); need(len(A) == 1, 'copied block')
            for z in new: self.n += 1; self.sets[z] = frozenset([self.n])
        elif y == x + '_j': need(x + '₁' in self.sets and x + '₂' in self.sets, 'generic set'); self.generic.add(x)
        elif re.match(r'[Ih]\(', y): self.names[x] = y
        else: self.sets[x] = self.labels(y, 0)
    def labels(self, s, j):
        t = SYMBOL.findall(s); need(t and ''.join(t) == s, 'set %r' % s); out = frozenset()
        for x in t:
            if x in self.generic: need(j, 'j'); x += '₀₁₂'[j]
            need(x in self.sets, 'unknown symbol ' + x); out |= self.sets[x]
        return out
    def parse(self, s, j):
        d, k = self.sum(s, 0, j); need(k == len(s), 'syntax: ' + s); return d
    def sum(self, s, k, j):
        d, sign = {}, 1
        if s[k:k + 1] == '−': sign, k = -1, k + 1
        while True:
            m = re.compile(r'\d+|j|\(j−1\)').match(s, k); c = 1
            if m: c, k = {'j': j, '(j−1)': j - 1}.get(m[0]) if 'j' in m[0] else int(m[0]), m.end(); need(j or 'j' not in m[0], 'j')
            if not (m and m[0] == '0'):
                f, k = self.factor(s, k, j)
                for S, v in f.items(): d[S] = d.get(S, 0) + sign * c * v
            if s[k:k + 1] not in ('+', '−'): return d, k
            sign, k = (1 if s[k] == '+' else -1), k + 1
    def factor(self, s, k, j):
        for x in sorted(self.names, key=len, reverse=True):
            if s.startswith(x, k): return self.parse(self.names[x], 0), k + len(x)
        if s[k:k + 1] in ('(', '['): d, e = self.sum(s, k + 1, j); need(s[e:e + 1] == {'(': ')', '[': ']'}[s[k]], 'bracket: ' + s); return d, e + 1
        m = re.compile(r'(I|h)\(([^();|]+)(?:;([^();|]+))?(?:\|([^();|]+))?\)').match(s, k); need(m and (m[1] == 'I') == bool(m[3]), 'syntax: ' + s[k:])
        X, Y, Z, d = self.labels(m[2], j), self.labels(m[3], j) if m[3] else None, self.labels(m[4], j) if m[4] else frozenset(), {}
        for S, c in (((X | Z, 1), (Y | Z, 1), (X | Y | Z, -1), (Z, -1)) if Y else ((X | Z, 1), (Z, -1))):
            if S: d[S] = d.get(S, 0) + c
        return d, m.end()

def subsection(md, number):
    m = re.search(r'^### %s .*?(?=^##)' % re.escape(number), md, re.S | re.M); need(m, 'section %s of solution.md not found' % number); return m[0]

def check_proof(name, body, cert, ineqs):
    """the displayed relations of one of the subsections 5.2-5.4; returns (number of relations, number of identities among them)"""
    p = Proof(body); q = ineqs[name]; shown = {(text, j): (rel, d) for text, j, rel, d in p.relations}
    m = re.search(r'\*\*%s\.\*\* `([^`]+)`' % name, body); need(m is not None and re.sub(r'\s', '', m[1]) == p.main[0] and p.main[3] == {frozenset(S): c for S, c in q['coefficients']}, 'main statement of %s' % name)
    need(p.steps == q['copy_steps'] == cert['copy_steps'] and re.sub(r'\s', '', q['text']) == p.main[0], 'copy steps or text of %s' % name)
    need(list(shown) == [(r['relation'], r['j']) for r in cert['relations']], 'the relations displayed in solution.md and those of data/handproofs.json differ (%s)' % name)
    for r in cert['relations']:
        rel, d = shown[r['relation'], r['j']]
        if not d: need(r.get('identity') is True, 'identity'); continue                                                                       # an identity between entropies: nothing to prove
        need('identity' not in r, 'not an identity: ' + r['relation']); need(rel != '=' or not r['shannon'], 'equality proved by inequalities: ' + r['relation']); check_identity(d, r, p.struct, p.n, r['relation'])
    return len(p.relations), sum(not d for _, _, _, d in p.relations)

def check_four_variable_texts(md, ineqs):
    p = Proof('`Ing := I(A;B|C)+I(A;B|D)+I(C;D)−I(A;B)`'); body = subsection(md, '5.1'); need('`Ing := I(A;B|C)+I(A;B|D)+I(C;D)−I(A;B)`' in body, 'definition of Ing')
    for name in ('ZY', 'E1', 'E2'):
        m = re.search(r'\*\*%s\*\*: `([^`]+) ≥ 0`' % name, body); need(m, name); d = p.parse(m[1].replace(' ', ''), 0)
        need({S: c for S, c in d.items() if c} == {frozenset(S): c for S, c in ineqs[name]['coefficients']} and ineqs[name]['text'].replace(' ', '') == (m[1] + '≥0').replace(' ', ''), 'text of ' + name)

# ---------------------------------------------------------------- D: violated instances
def instance_value(H, q, sub):
    """sum_T c_T h(union of S_i, i in T) ; H: frozenset -> number"""
    return sum(c * H[frozenset().union(*[sub[i - 1] for i in T])] for T, c in q['coefficients'])

def check_violation(h, cert, ineqs):
    q = ineqs[cert['name']]; sub = [frozenset(s) for s in cert['substitution']]
    need(len(sub) == q['variables'] and all(s and s <= frozenset(N) for s in sub), 'substitution format')
    v = instance_value(dict(zip(SUBSETS, h)), q, sub); need(v == cert['value'] and v < 0, 'value %s' % v)

def ingleton_nonnegative(h):
    """all Ingleton expressions I(a;b|c)+I(a;b|d)+I(c;d)-I(a;b) with nonempty subsets a,b,c,d of {1..5} (overlaps allowed) are >= 0"""
    g = [0] * 32
    for S, v in zip(SUBSETS, h): g[sum(1 << (i - 1) for i in S)] = v
    for a in range(1, 32):
        for b in range(a, 32):
            ab = g[a] + g[b] - g[a | b]; T = [(c, g[a | c] + g[b | c] - g[a | b | c]) for c in range(1, 32)]          # I(a;b|c) = T_c - g[c]
            if any(tc + td - g[c | d] < ab for c, tc in T for d, td in T): return False                               # sum = T_c + T_d - g[c|d] - I(a;b)
    return True

def one(task):
    e, ineqs = task
    try:
        check_ray(e['h'])
        if e['status'] == 'entropic': need(e['certificate']['type'] == 'linear' and 'second_certificate' not in e, 'type'); check_linear(e['h'], e['certificate'])
        elif e['status'] == 'not almost entropic':
            for c in [e['certificate']] + ([e['second_certificate']] if 'second_certificate' in e else []): need(c['type'] == 'inequality', 'type'); check_violation(e['h'], c, ineqs)
        else: need(e['status'] == 'undecided', 'unknown status')
    except (AssertionError, KeyError, TypeError) as x: return 'orbit %s: %r' % (e['id'], x)
    return None

# ---------------------------------------------------------------- E: the claimed result
def label(e): c = e['certificate']; return '-' if not c else 'GF(%d)' % c['p'] if c['type'] == 'linear' else c['name']
def check_claim(cls):
    need([e['id'] for e in cls] == list(range(1320)), 'orbit numbers')
    with open(os.path.join(HERE, 'enum', 'type_numbers.txt')) as f: num = [l.split() for l in f if l[0] != '#']
    need([(e['id'], e['bbs']) for e in cls] == [(int(a), None if b == '-' else int(b)) for a, b in num] and sorted(e['bbs'] or 0 for e in cls) == list(range(1320)), 'type numbers differ from enum/type_numbers.txt')
    need([tuple(e['h']) for e in cls if e['bbs'] is None] == [max(tuple(int(i in S) for S in SUBSETS) for i in N)], 'modular orbit')
    count = lambda f, k: (sum(f(e) == k for e in cls), sum(e['size'] for e in cls if f(e) == k))
    for s, want in CLAIM.items(): need(count(lambda e: e['status'], s) == want, '%s: %d orbits, %d rays' % (s, *count(lambda e: e['status'], s)))
    for s, want in CLASSES.items(): need(count(label, s) == want, '%s: %d orbits, %d rays' % (s, *count(label, s)))
    five = [e for e in cls if e['status'] == 'not almost entropic' and label(e) not in ('ZY', 'E1', 'E2')]; need(sorted(e['bbs'] for e in five) == NINE, 'the nine types')
    need(all(e['second_certificate']['name'] in ('J', 'F', 'C') for e in cls if label(e) in ('E1', 'E2')), 'second certificates')
    need(all(label(e) == 'C' or e['second_certificate']['name'] == 'C' for e in cls if e['bbs'] in (333, 419, 612, 1313)), 'C excludes the four types'); return five

def csv_row(e):
    t = lambda c: '%s; %s; value %d' % (c['name'], ' '.join('%s=%s' % (v, ''.join(map(str, s))) for v, s in zip('ABCDE', c['substitution'])), c['value'])
    c = e['certificate']; first = 'linear over GF(%d), dimension %d' % (c['p'], c['dim']) if c['type'] == 'linear' else t(c)
    return [str(e['id']), 'modular' if e['bbs'] is None else str(e['bbs']), str(e['size']), e['status'], first, t(e['second_certificate']) if 'second_certificate' in e else '', ' '.join(map(str, e['h']))]

CSV_HEADER = ['orbit', 'bbs_number', 'orbit_size', 'status', 'certificate', 'second certificate', 'h (nonempty subsets of 12345 by size, then lexicographic)']

def check_table_layout(md):
    """no table row can escape the comparison below: a paragraph with a separator line |---| is a header, the separator and rows "| ... |" with equally many cells; no other line begins with "|" """
    for P in re.split(r'\n[ \t]*(?=\n)', md):
        L = P.strip('\n').split('\n')
        if any('|' in l and re.fullmatch(r'[ \t|:-]*-[ \t|:-]*', l) for l in L):
            need(len(L) > 2 and re.fullmatch(r'\|(-+\|)+', L[1]) and all(re.match(r'\| \w', l) and l.endswith('|') and l.count('|') == L[1].count('|') for l in L[:1] + L[2:]), 'layout of the table ' + L[0][:50])
        else: need(not any(re.match(r'[ \t>]*\|', l) for l in L), 'table row outside a table: ' + L[0][:50])

def check_printed_tables(md, cls):
    """the tables printed in sections 1, 2, 3 and 6 of solution.md agree with classification.json; returns the number of table rows compared"""
    check_table_layout(md)
    def part(a, b): i = md.index('\n' + a); return md[i:md.index('\n' + b, i + 1)]
    cells = lambda t: [[c.strip() for c in l.strip().strip('|').split('|')] for l in t.split('\n') if re.match(r'\| ?[^-|]', l)]
    num = lambda x: int(x.strip('* ').replace(',', '')); by = {e['bbs']: e for e in cls}; rows = 0
    T = cells(part('## 1.', '## 2.')); need(len(T) == 5, 'table of section 1'); T = {r[0]: r for r in T}; classes = {}
    need(set(T) == {'outcome', 'entropic', 'almost entropic but not entropic', 'not almost entropic', 'undecided'}, 'table of section 1')
    for k, want in {**CLAIM, 'almost entropic but not entropic': (0, 0)}.items():
        need((num(T[k][1]), num(T[k][2])) == want, 'table of section 1: ' + k); rows += 1
        for n, a, b in re.findall(r'(GF\(\d\)|ZY|E1|E2|J|F|C) ([\d,]+)(?: orbits)? / ([\d,]+)', T[k][3]): need(n not in classes, 'table of section 1'); classes[n] = (num(a), num(b))
    need(classes == CLASSES, 'table of section 1: classes')
    with open(os.path.join(HERE, 'enum', 'pc5395_vectors.json')) as f: reg = {int(k): dict(zip(SUBSETS, v)) for k, v in json.load(f).items()}
    T = cells(part('## 2.', '## 3.'))[1:]; need([int(r[0]) for r in T] == sorted(reg), 'table of section 2')
    for t, k, p, out in T:
        e = by[int(t)]; c2 = e.get('second_certificate'); need(e['id'] == int(k) and sorted(p) == list('12345') and out == '%s (%s%s)' % (e['status'], label(e), '; also ' + c2['name'] if c2 else ''), 'table of section 2: type ' + t)
        need(e['h'] == [reg[int(t)][frozenset(int(p[i - 1]) for i in S)] for S in SUBSETS], 'table of section 2: labels of type ' + t); rows += 1
    L = re.findall(r'^\* GF\((\d)\): (\d+) orbits, (\d+) rays\. Types: (.*)$', part('## 3.', '## 4.'), re.M); need([x[0] for x in L] == ['2', '3', '5'], 'lists of section 3')
    for p, a, b, types in L:
        E = [e for e in cls if label(e) == 'GF(%s)' % p]; rows += 1
        need((len(E), sum(e['size'] for e in E)) == (int(a), int(b)) and [None if x == 'modular' else int(x) for x in types.strip().split(', ')] == sorted((e['bbs'] for e in E), key=lambda x: x or 0), 'list of section 3: GF(%s)' % p)
    body = part('## 6.', '## 7.'); T = [r for r in cells(body) if r[0] != 'type']; inst = lambda c: '%s(%s)' % (c['name'], ', '.join(''.join(map(str, s)) for s in c['substitution']))
    need([int(r[0]) for r in T] == sorted(e['bbs'] for e in cls if e['status'] != 'entropic' and label(e) != 'ZY'), 'types in the table of section 6')
    for r in T:
        e = by[int(r[0])]; t = r[3].strip('`'); h = [int(x) for x in (re.split('[ ,/]+', t) if ',' in t else re.sub('[ /]', '', t))]
        want = [str(e['bbs']), str(e['id']), str(e['size'])]; c2 = e.get('second_certificate'); need(r[:3] == want and h == e['h'], 'table of section 6: type ' + r[0])
        need(r[4:] == [inst(e['certificate']), str(e['certificate']['value'])] + ([inst(c2), str(c2['value'])] if c2 else ['', '']), 'table of section 6: certificates of type ' + r[0]); rows += 1
    m = re.search(r'remaining nine types are \*\*([\d, ]+)\*\*', body); need(m is not None and [int(x) for x in m[1].split(',')] == NINE, 'nine types in section 6')
    return rows

def check_violations_file(cls, ineqs):
    """data/violations.json (output of the search, not used as a certificate): every stored instance has the stored value"""
    with open(os.path.join(HERE, 'data', 'violations.json')) as f: v = json.load(f)
    need(sorted(map(int, v)) == list(range(1320)), 'violations.json'); n = 0
    for e in cls:
        H = dict(zip(SUBSETS, e['h']))
        for name, r in v[str(e['id'])].items():
            S = [frozenset(i for i in N if m >> (i - 1) & 1) for m in r['S']]; n += 1
            need(r['min'] <= r['value'] <= 0 and (any(S) and all(S) and instance_value(H, ineqs[name], S) == r['value'] < 0 or not any(S) and r['min'] == r['value'] == 0), 'violations.json: orbit %d, %s' % (e['id'], name))
    return n

def load():
    d = {}
    for f in ('classification', 'inequalities', 'handproofs'):
        with open(os.path.join(HERE, 'data', f + '.json')) as fh: d[f] = json.load(fh)
    with open(os.path.join(HERE, 'solution.md'), encoding='utf-8') as fh: md = fh.read()
    ineqs = {q['name']: q for q in d['inequalities']}; need(sorted(ineqs) == sorted(['ZY', 'E1', 'E2', 'J', 'F', 'C']) and len(ineqs) == len(d['inequalities']), 'inequalities'); return d['classification'], ineqs, d['handproofs'], md

def main():
    cls, ineqs, proofs, md = load()
    for q in ineqs.values():
        check_inequality(q)
        print('C  %-2s proved from %s: %d Shannon terms, %d copy equalities' % (q['name'], q['copy_steps'], len(q['shannon']), len(q['iso']) + len(q['ind'])))
    check_four_variable_texts(md, ineqs)
    for name, number in (('J', '5.2'), ('F', '5.3'), ('C', '5.4')):
        n, t = check_proof(name, subsection(md, number), proofs[name], ineqs); print('C  solution.md %s: all %d displayed relations of the proof of %s verified (%d identities, %d with certificates)' % (number, n, name, t, n - t))
    with Pool(min(8, os.cpu_count() or 1)) as pool: bad = [r for r in pool.imap_unordered(one, [(e, ineqs) for e in cls], chunksize=8) if r]
    need(not bad, '; '.join(bad[:5])); print('A,B,D  all %d orbit certificates verified' % len(cls)); seen = set()
    for e in cls:
        O = orbit(e['h']); need(len(O) == e['size'], 'orbit size'); need(tuple(e['h']) == max(O), 'representative is not the lexicographically largest vector'); need(not O & seen, 'orbits overlap'); seen |= O
    need(len(seen) == 117983, 'number of rays'); print('A  %d disjoint orbits, %d rays' % (len(cls), len(seen)))
    for fn in ('rays_dd.txt', 'rays_normaliz.txt'):
        with open(os.path.join(HERE, 'enum', fn)) as f: L = {lift(list(map(int, l.split()))) for l in f if l.strip()}
        L |= {tuple(int(i in S) for S in SUBSETS) for i in N}                        # the five modular rays (the files contain the tight rays)
        need(L == seen, fn + ' differs from the union of the orbits'); print('A  %s + 5 modular rays = union of the orbits' % fn)
    five = check_claim(cls)
    with Pool(min(9, os.cpu_count() or 1)) as pool: ok = pool.map(ingleton_nonnegative, [e['h'] for e in five], chunksize=1)
    need(all(ok), 'an orbit outside ZY, E1, E2 has a negative Ingleton expression')
    with open(os.path.join(HERE, 'data', 'classification.csv'), newline='') as f: rows = list(csv.reader(f))
    need(rows == [CSV_HEADER] + [csv_row(e) for e in cls], 'classification.csv differs from classification.json'); n, k = check_printed_tables(md, cls), check_violations_file(cls, ineqs); sub = {}
    for S, c in ineqs['J']['coefficients']: T = frozenset(2 if i == 5 else i for i in S); sub[T] = sub.get(T, 0) + c           # J with E := B
    need({S: c for S, c in sub.items() if c} == {frozenset(S): c for S, c in ineqs['ZY']['coefficients']}, 'ZY is not J with E=B')
    print('E  orbits/rays by certificate: ' + ', '.join('%s %d/%d' % (k, *v) for k, v in CLASSES.items()))
    print('E  the types %s have no negative Ingleton expression (so no four-variable inequality excludes them, see solution.md, section 6)' % NINE); print('E  J (which contains ZY), F and C exclude all 1181 orbits; C excludes 333, 419, 612, 1313')
    print('E  classification.csv, %d table rows printed in solution.md, the type numbers and the %d entries of violations.json agree with classification.json' % (n, k))
    print('E  ' + ', '.join('%s: %d orbits, %d rays' % (k, *v) for k, v in CLAIM.items())); print('ALL CHECKS PASSED')

# ---------------------------------------------------------------- self test
def entropies(p, n):
    """entropy (bits) of every subset of the n coordinates of the distribution p: tuple -> probability"""
    H = {frozenset(): 0.0}
    for r in range(1, n + 1):
        for S in combinations(range(n), r):
            m = {}
            for x, q in p.items(): y = tuple(x[i] for i in S); m[y] = m.get(y, 0.0) + q
            H[frozenset(i + 1 for i in S)] = -sum(q * math.log2(q) for q in m.values() if q > 0)
    return H

def random_distribution(rng, n, size=2):
    pts = list(product(range(size), repeat=n)); sup = rng.sample(pts, rng.randint(2, len(pts))); w = [rng.random() ** rng.choice((1, 4)) for _ in sup]; s = sum(w)
    return {x: a / s for x, a in zip(sup, w)}

def extend(p, struct):
    """the actual conditionally i.i.d. copy construction, applied to a finite distribution"""
    for D, blocks, before in struct:
        D = sorted(D); A = blocks[0]; pD, pDA = {}, {}
        for x, q in p.items():
            d = tuple(x[i - 1] for i in D); a = tuple(x[i - 1] for i in A); pD[d] = pD.get(d, 0) + q; pDA.setdefault(d, {}); pDA[d][a] = pDA[d].get(a, 0) + q
        new = {}
        for x, q in p.items():
            d = tuple(x[i - 1] for i in D); opts = list(pDA[d].items())
            for ch in product(opts, repeat=len(blocks) - 1):
                w = q
                for a, r in ch: w *= r / pD[d]
                new[x + tuple(v for a, _ in ch for v in a)] = w
        p = new
    return p

def selftest():
    import copy
    rng = random.Random(5396); cls, ineqs, proofs, md = load(); worst, low, cnt = 0.0, 1e9, 0; numbers = {'J': '5.2', 'F': '5.3', 'C': '5.4'}
    # 1. on explicit copy distributions: every equality used in the two certificate files holds, every displayed relation of the proofs holds, the certificates reproduce the values
    for q in ineqs.values():
        struct, n = copy_structure(q['variables'], q['copy_steps']); rel = Proof(subsection(md, numbers[q['name']])).relations if q['name'] in numbers else []
        cert = [q] + ([x for x in proofs[q['name']]['relations'] if 'identity' not in x] if q['name'] in numbers else [])
        for _ in range(12):
            H = entropies(extend(random_distribution(rng, q['variables']), struct), n)
            for c in cert:
                for t, S, T, m in c['iso']: worst = max(worst, abs(H[frozenset(S)] - H[frozenset(T)]))
                for t, S, m in c['ind']: worst = max(worst, abs(sum(a * H[X] for X, a in ind_row(struct[t], frozenset(S)).items())))
            lhs = sum(c * H[frozenset(S)] for S, c in q['coefficients']); rhs = sum(m * (H[frozenset(K) | {i}] + H[frozenset(K) | {j}] - H[frozenset(K) | {i, j}] - H[frozenset(K)]) for i, j, K, m in q['shannon'])
            worst = max(worst, abs(q['scale'] * lhs - rhs)); low = min(low, lhs)
            for text, j, r, d in rel: v = sum(c * H[S] for S, c in d.items()); low = min(low, v); worst = max(worst, abs(v) if r == '=' else 0)
    print('copy equalities and displayed equations on explicit copy distributions: largest deviation %.1e ; smallest value of a displayed inequality %.1e' % (worst, low)); need(worst < 1e-9 and low > -1e-9, 'copy distributions')
    # 2. random five-variable distributions, random substitutions
    for _ in range(300):
        H = entropies(random_distribution(rng, 5), 5)
        for q in ineqs.values():
            for _ in range(20): low = min(low, instance_value(H, q, [frozenset(rng.sample(N, rng.choice([1] * 3 + [2, 3, 4, 5]))) for _ in range(q['variables'])])); cnt += 1
    print('%d random instances on random distributions: smallest value %.1e' % (cnt, low)); need(low > -1e-9, 'inequality violated by a distribution')
    # 3. all inequalities hold on the 139 linear orbits (random substitutions)
    m = 0
    for e in cls:
        if e['status'] == 'entropic':
            H = dict(zip(SUBSETS, e['h']))
            for q in ineqs.values(): m = min([m] + [instance_value(H, q, [frozenset(rng.sample(N, rng.randint(1, 5))) for _ in range(q['variables'])]) for _ in range(200)])
    print('minimum over random instances on the linear orbits:', m); need(m == 0, 'linear orbit violates an inequality')
    # 4. negative controls: every tampering must be detected
    def fails(f, *a):
        try: f(*a)
        except AssertionError: return True
        return False
    tried = caught = other = 0; rays = set().union(*(orbit(e['h']) for e in cls))
    def tamper(ok): nonlocal tried, caught; tried += 1; caught += ok
    for q in ineqs.values():
        for key in ('coefficients', 'shannon', 'iso', 'ind'):
            for k in range(len(q[key])): r = copy.deepcopy(q); r[key][k][-1] += 1; tamper(fails(check_inequality, r))
        r = copy.deepcopy(q); r['shannon'][0][-1] *= -1; tamper(fails(check_inequality, r)); r = copy.deepcopy(q); r['iso'][0][2] = sorted(set(q['iso'][0][2]) ^ {1}); tamper(fails(check_inequality, r))
    for e in cls:                                                                     # a changed vector, a changed certificate, a changed status
        h = list(e['h']); k = rng.randrange(31); h[k] += rng.choice((-1, 1)); x = one(({**e, 'h': h}, ineqs)); c = copy.deepcopy(e['certificate'])
        if x is None: need(tuple(h) in rays, 'tampered vector accepted although it is not an extreme ray'); tried += 1; other += 1       # another genuine extreme ray: then main() reports overlapping orbits
        else: tamper(True)
        if e['status'] != 'entropic': c['value'] -= 1
        else: i = max(range(5), key=lambda i: len(c['V'][i])); c['V'][i] = c['V'][i][1:]
        tamper(one(({**e, 'certificate': c}, ineqs)) is not None)
        if e['id'] % 40 == 0 or e['bbs'] in NINE: tamper(fails(check_claim, cls[:e['id']] + [{**e, 'status': 'undecided', 'certificate': None}] + cls[e['id'] + 1:]))
    readable = matched = same = 0
    for name, number in numbers.items():                                              # changed formulas in the text of the proofs, deleted or changed certificates
        body = subsection(md, number); R = proofs[name]['relations']; base = Proof(body).relations
        for m in re.finditer('`([^`]+)`', body):
            for a, b in (('I(A', 'I(B'), ('|D', '|E'), ('+', '−'), ('≤', '='), ('=', '≤'), ('≤', '≥'), ('2', '3'), ('d₁', 'd₂'), ('e₃', 'e₄'), ('j', '2'), (';D', ';E'), ('Y₂', 'Y₁'), ('copy of A', 'copy of B'), (m[1], 'I(A;U)≤I(A;U)'), ('`' + m[1] + '`', '')):
                if a not in m[0]: continue
                t = body[:m.start()] + m[0].replace(a, b, 1) + body[m.end():]
                try: new = Proof(t).relations
                except AssertionError: new = None
                if new == base: continue
                tamper(fails(check_proof, name, t, proofs[name], ineqs))
                if new is not None and len(new) == len(base):                           # now the same change also in the certificate file: only the exact check can detect it
                    readable += 1; c = {**proofs[name], 'relations': [{**r, 'relation': x[0], 'j': x[1]} for r, x in zip(R, new)]}
                    if fails(check_proof, name, t, c, ineqs): matched += 1
                    else: need([x[3] for x in new] == [x[3] for x in base] and all(x[2] in ('≤', '≥') or x[2] == y[2] for x, y in zip(new, base)), 'a false relation was accepted: ' + m[0]); same += 1
        for k in range(len(R)):
            tamper(fails(check_proof, name, body, {**proofs[name], 'relations': R[:k] + R[k + 1:]}, ineqs))
            if 'identity' not in R[k]: tamper(fails(check_proof, name, body, {**proofs[name], 'relations': R[:k] + [{**R[k], 'scale': R[k]['scale'] + 1}] + R[k + 1:]}, ineqs))
    print('changed formula with matching change of the certificate file: %d cases: %d rejected by the exact check, %d are the same or a weaker statement ("=" replaced by "≤")' % (readable, matched, same))
    rows = [('| entropic | **139** |', p + 'entropic | **138** | **6,383** | |\n| entropic | **139** |') for p in ('| ', ' | ', '|| ', '|- ', '')] + [('\n| 1313 | 443 | 60 |', '\n1313 | 443 | 61 | | | | | |\n| 1313 | 443 | 60 |')]     # contradictory rows
    for a, b in rows + [('**1,181**', '**1,180**'), ('GF(2) 124', 'GF(2) 125'), ('| 21435 |', '| 12345 |'), ('GF(2): 124 orbits, 6206 rays. Types: modular, 88,', 'GF(2): 124 orbits, 6206 rays. Types: modular,'), ('F(5, 1, 4, 3, 2) | -1', 'F(1, 5, 4, 3, 2) | -1'), ('**333, 346, 419', '**333, 419'), ('\n| 1313 | 443 | 60 |', '\n| 1313 | 443 | 61 |')]:
        need(a in md, 'control text ' + a); tamper(fails(check_printed_tables, md.replace(a, b, 1), cls))
    a, b = [next(e['id'] for e in cls if e['bbs'] == t) for t in (277, 1298)]; tamper(fails(check_claim, [{**e, 'bbs': cls[b]['bbs'] if e['id'] == a else cls[a]['bbs'] if e['id'] == b else e['bbs']} for e in cls]))
    print('negative controls: %d tampered inputs: %d rejected, %d changed one coordinate into another genuine extreme ray' % (tried, caught, other)); need(caught + other == tried, 'a tampered input was accepted')
    print('SELFTEST PASSED')

if __name__ == '__main__':
    selftest() if '--selftest' in sys.argv[1:] else main()
