"""INSPIRE-HEP: papers citing the key sources (via record ids) and broader abstract queries. One request every 5 s."""
import json, sys, time, urllib.parse, urllib.request
out = sys.argv[1]
def get(q, size=60, fields='titles,arxiv_eprints,earliest_date,authors.full_name,control_number'):
    url = 'https://inspirehep.net/api/literature?' + urllib.parse.urlencode({'q': q, 'size': size, 'sort': 'mostrecent', 'fields': fields})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'python-urllib'}), timeout=40) as r: d = json.load(r)
            time.sleep(5); return d['hits']
        except Exception as e:
            code = getattr(e, 'code', None); print('ERROR', code, type(e).__name__, '|', q, flush=True); time.sleep(65 if code == 429 else 8)
    return None
def dump(fh, label, hits):
    if hits is None: fh.write(f'# FAILED\t{label}\n'); print('FAILED', label, flush=True); return
    fh.write(f"# {hits['total']} hits\t{label}\n"); print(hits['total'], '|', label, flush=True)
    for h in hits['hits']:
        m = h['metadata']; ax = (m.get('arxiv_eprints') or [{}])[0].get('value', '-')
        fh.write('\t'.join([m.get('earliest_date', '-'), ax, m['titles'][0]['title'].replace('\n', ' '), '; '.join(a['full_name'] for a in m.get('authors', [])[:3])]) + '\n')
    fh.flush()
with open(out, 'w') as fh:
    for ax in ('2612.13691', '2610.34555', '2611.31019', '2309.04238', '2610.08052'):
        h = get(f'arxiv:{ax}')
        if not h or h['total'] != 1: fh.write(f'# record not unique or not found: {ax}\n'); print('no unique record', ax, h and h['total'], flush=True); continue
        rec = h['hits'][0]['metadata']['control_number']; dump(fh, f'cites {ax} (recid {rec})', get(f'refersto:recid:{rec}'))
    for q in ('abstract "static" and abstract "positive cosmological constant" and date > 2026-08',
              'abstract "static black holes" and abstract "de Sitter" and date > 2026-08',
              'abstract "several black holes" and date > 2026-06',
              'abstract "multiple black holes" and abstract "cosmological constant" and date > 2026-06',
              'title "multi-black hole" and date > 2026-06'):
        dump(fh, q, get(q))
print('DONE')
