"""Unbiased uniform sample of terminal boxes of the two marked forests.
Reads each joined record's .tsv (per-root tallies; codes 1..7 terminal, 8 retained),
draws N global terminal indices uniformly without replacement (seeded), maps each to
(record, index of the terminal within the record in DFS order).
usage: sample_terminals.py BOXDATA OUT.json N SEED"""
import json, sys, random, bisect, hashlib
from pathlib import Path
D = Path(sys.argv[1]); OUT = Path(sys.argv[2]); N = int(sys.argv[3]); SEED = int(sys.argv[4])
res = {'seed': SEED, 'N': N, 'forests': {}}
rng = random.Random(SEED)
for forest, jr in (('Wilson', 'marked_tree/continuation/joined_records.json'),
                   ('E3', 'marked_tree/third/continuation/joined_records.json')):
    recs = json.loads((D / jr).read_text())
    rels, cum, codes, tot = [], [], [0]*9, 0
    for k, h in recs:
        p = D / 'marked_tree' / k
        assert hashlib.sha256(p.read_bytes()).hexdigest() == h
        t = 0
        for line in p.with_suffix('.tsv').read_text().split('\n'):
            if not line.strip(): continue
            v = list(map(int, line.split())); tally = v[6:15]
            t += sum(tally[1:8])
            for c in range(9): codes[c] += tally[c]
        rels.append(k); tot += t; cum.append(tot)
    picks = sorted(rng.sample(range(tot), N))
    samples = []
    for g in picks:
        r = bisect.bisect_right(cum, g)
        base = cum[r-1] if r else 0
        samples.append({'global': g, 'record': rels[r], 'local': g - base})
    res['forests'][forest] = {'records': len(rels), 'terminal': tot, 'codes': codes, 'samples': samples,
                              'distinct_records': len({s['record'] for s in samples})}
    print(forest, len(rels), tot, codes, res['forests'][forest]['distinct_records'])
OUT.write_text(json.dumps(res, indent=1))
