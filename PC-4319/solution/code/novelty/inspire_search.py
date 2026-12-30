"""A few INSPIRE-HEP literature queries for the novelty check (one request every 5 s, generic scholarly terms only).
Writes titles, dates and arXiv ids to the given output file."""
import json, sys, time, urllib.parse, urllib.request
out = sys.argv[1]
queries = [
 't static and t "black holes" and t "de Sitter" and t multiple and date > 2025',
 'a "McCormick, Stephen" and date > 2024',
 't "static" and t "vacuum" and t "de Sitter" and date > 2025-06',
 't "non-axisymmetric" and t "static" and date > 2023',
 'abstracts.value:"static" and abstracts.value:"cosmological constant" and abstracts.value:"without axial symmetry" and date > 2023',
 'abstracts.value:"static vacuum" and abstracts.value:"de Sitter" and abstracts.value:"gluing" and date > 2024',
 't "static triples" and date > 2022',
 'refersto:arxiv:2612.13691',
 'refersto:arxiv:2610.34555',
 'refersto:arxiv:2309.04238 and date > 2025',
]
with open(out, 'w') as fh:
    for q in queries:
        url = 'https://inspirehep.net/api/literature?' + urllib.parse.urlencode({'q': q, 'size': 40, 'sort': 'mostrecent', 'fields': 'titles,arxiv_eprints,earliest_date,authors.full_name'})
        for attempt in range(3):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'python-urllib'}), timeout=40) as r: d = json.load(r)
                break
            except Exception as e:
                code = getattr(e, 'code', None); print('ERROR', code, type(e).__name__, '|', q, flush=True); d = None
                time.sleep(65 if code == 429 else 8)
        if d is None: fh.write(f'# FAILED\t{q}\n'); continue
        hits = d['hits']['hits']; fh.write(f"# {d['hits']['total']} hits\t{q}\n"); print(d['hits']['total'], '|', q, flush=True)
        for h in hits:
            m = h['metadata']; ax = (m.get('arxiv_eprints') or [{}])[0].get('value', '-')
            fh.write('\t'.join([m.get('earliest_date', '-'), ax, m['titles'][0]['title'].replace('\n', ' '), '; '.join(a['full_name'] for a in m.get('authors', [])[:3])]) + '\n')
        fh.flush(); time.sleep(5)
print('DONE')
