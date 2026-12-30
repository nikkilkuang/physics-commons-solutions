"""Semantic Scholar: papers citing a given DOI (title, year, venue, identifiers). 150 s pause after an HTTP 429, at most 8 attempts.
usage: python3 -I s2_citations.py DOI OUT.tsv"""
import json, sys, time, urllib.error, urllib.request
doi, out = sys.argv[1:3]
url = 'https://api.semanticscholar.org/graph/v1/paper/DOI:' + doi + '/citations?fields=title,year,venue,externalIds,authors&limit=200'
for k in range(8):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-agent/1.0'}), timeout=60) as r:
            d = json.load(r)
        break
    except urllib.error.HTTPError as e:
        print('HTTP', e.code, flush=True)
        if e.code != 429: sys.exit(1)
        time.sleep(150)
    except Exception as e:
        print('ERR', type(e).__name__, flush=True); time.sleep(60)
else:
    print('FAILED'); sys.exit(1)
rows = []
for x in d.get('data') or []:
    p = x['citingPaper']; i = p.get('externalIds') or {}
    rows.append((str(p.get('year')), i.get('ArXiv') or i.get('DOI') or '-', ' '.join((p.get('title') or '').split()),
                 ', '.join(a['name'] for a in (p.get('authors') or [])[:4]), p.get('venue') or ''))
rows.sort()
with open(out, 'w', encoding='utf-8') as f:
    for r in rows: f.write('\t'.join(r) + '\n'); print('\t'.join(r))
print(len(rows), 'citing papers')
