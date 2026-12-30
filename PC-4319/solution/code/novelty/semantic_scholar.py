"""Literature pass in Semantic Scholar (it also covers journals that are not on arXiv), titles and abstracts, no date limit.
One request every 30 s, 150 s after an HTTP 429 (anonymous access is limited). Usage: python3 -I semantic_scholar.py out.tsv"""
import json, sys, time, urllib.parse, urllib.request, urllib.error
U = 'https://api.semanticscholar.org/graph/v1/paper/search/bulk?'
Q = ['"static" "black holes" "de Sitter" (polygon | polyhedron | dihedral | Platonic | "discrete symmetry")',
     '"static black holes" "de Sitter" (multiple | several | binary | binaries | "two black holes")',
     '"static vacuum" "positive cosmological constant"',
     '"static triples" | "static triple" | "static vacuum triple"',
     '"vacuum static spaces" | "vacuum static space"',
     '"central configurations" "black holes"',
     '"static black holes" ("without axial symmetry" | "non-axisymmetric" | nonaxisymmetric | "no axial symmetry" | "without rotational symmetry")',
     '"multi-black hole" static "cosmological constant"',
     '"static Einstein" gluing "black holes"',
     '"several black holes" static "cosmological constant"']
def fetch(url):
    for k in range(12):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-agent/1.0'}), timeout=60) as r: d = r.read()
            time.sleep(30); return json.loads(d)
        except urllib.error.HTTPError as e: print('HTTP', e.code, flush=True); time.sleep(150 if e.code == 429 else 40)
        except Exception as e: print('ERR', type(e).__name__, flush=True); time.sleep(40)
    return None
seen, bad = {}, []
for q in Q:
    d = fetch(U + urllib.parse.urlencode({'query': q, 'fields': 'title,year,externalIds,authors,abstract,venue', 'fieldsOfStudy': 'Physics,Mathematics', 'sort': 'publicationDate:desc'}))
    if d is None: bad.append(q); print('FAILED', q, flush=True); continue
    es = d.get('data') or []; print(d.get('total'), 'hits,', len(es), 'read ::', q, flush=True)
    for p in es:
        x = p.get('externalIds') or {}
        i = x.get('ArXiv') or x.get('DOI') or p['paperId'][:12]
        seen.setdefault(i, (str(p.get('year')), ' '.join((p.get('title') or '').split()), ', '.join(a['name'] for a in (p.get('authors') or [])[:4]), (p.get('venue') or '')[:60], ' '.join((p.get('abstract') or '').split())))
    with open(sys.argv[1], 'w', encoding='utf-8') as f:
        for i, v in sorted(seen.items(), key=lambda t: t[1][0]): f.write('\t'.join((i,) + v) + '\n')
print('different papers:', len(seen), 'failed queries:', len(bad), ' 2612.13691 among them:', '2612.13691' in seen, ' 2303.07361:', '2303.07361' in seen)
