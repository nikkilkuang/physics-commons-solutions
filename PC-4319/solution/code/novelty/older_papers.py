"""Literature pass without a date limit (after review R4): arXiv queries for static solutions with several black holes and Lambda > 0, and
INSPIRE-HEP abstract queries (the ones in inspire_citations.py used a syntax that returns nothing). One request every 5 s.
Usage: python3 -I older_papers.py arxiv out.tsv | inspire out.tsv [i-j: only the queries number i to j, counted from 0]"""
import json, sys, time, urllib.parse, urllib.request, urllib.error, xml.etree.ElementTree as ET
mode, out = sys.argv[1:3]; lo, hi = (map(int, sys.argv[3].split('-')) if len(sys.argv) > 3 and '-' in sys.argv[3] else (0, 99))
def fetch(url, agent):
    for k in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': agent}), timeout=60) as r: d = r.read()
            time.sleep(5); return d
        except urllib.error.HTTPError as e: print('HTTP', e.code, flush=True); time.sleep(75 if e.code == 429 else 15)
        except Exception as e: print('ERR', type(e).__name__, flush=True); time.sleep(15)
    return None
seen = {}
if mode == 'arxiv':
    NS = {'a': 'http://www.w3.org/2005/Atom', 'o': 'http://a9.com/-/spec/opensearch/1.1/'}
    Q = ['abs:static AND abs:"multi-black hole" AND abs:"de Sitter"',
         'abs:"static black holes" AND abs:"de Sitter" AND (abs:multiple OR abs:several OR abs:binary OR abs:binaries OR abs:"two black holes")',
         'abs:"static vacuum" AND abs:"positive cosmological constant"',
         'abs:static AND abs:"black holes" AND abs:"positive cosmological constant" AND (cat:math.DG OR cat:math.AP)',
         'abs:"black holes" AND abs:"regular polygon"', 'abs:"black holes" AND abs:polyhedron', 'abs:"black holes" AND abs:Platonic', 'abs:"black holes" AND abs:dihedral',
         'abs:"black holes" AND abs:"central configurations"',
         '(abs:"non-axisymmetric" OR abs:"without axial symmetry" OR abs:"no axial symmetry") AND abs:static AND abs:"black holes"',
         'abs:"discrete symmetry" AND abs:static AND abs:"black holes"',
         'abs:"static triples" OR abs:"static triple" OR abs:"static vacuum triple"',
         'abs:"vacuum static spaces" OR abs:"vacuum static space"',
         'abs:"Einstein metrics" AND abs:Schwarzschild AND abs:gluing',
         'abs:"multi-black-hole" AND abs:static AND abs:"cosmological constant"']
    for q in Q[lo:hi + 1]:
        d = fetch('https://export.arxiv.org/api/query?' + urllib.parse.urlencode({'search_query': q, 'max_results': 100, 'sortBy': 'submittedDate', 'sortOrder': 'descending'}), 'research-agent/1.0')
        if d is None: print('FAILED', q, flush=True); continue
        r = ET.fromstring(d); es = r.findall('a:entry', NS); print(r.find('o:totalResults', NS).text, 'hits,', len(es), 'read ::', q, flush=True)
        for e in es:
            i = e.find('a:id', NS).text.split('/abs/')[-1]
            seen.setdefault(i, (e.find('a:published', NS).text[:10], ' '.join(e.find('a:title', NS).text.split()), ', '.join(x.find('a:name', NS).text for x in e.findall('a:author', NS))[:80], ' '.join(e.find('a:summary', NS).text.split())))
else:
    A = 'abstracts.value:'
    Q = [f'{A}"static" and {A}"positive cosmological constant" and {A}"black holes"', f'{A}"static black holes" and {A}"de Sitter"', f'{A}"multiple black holes" and {A}"cosmological constant"',
         f'{A}"multi-black hole" and {A}"static"', f'{A}"black holes" and {A}"regular polygon"', f'{A}"static vacuum" and {A}"cosmological constant"']
    for q in Q[lo:hi + 1]:
        d = fetch('https://inspirehep.net/api/literature?' + urllib.parse.urlencode({'q': q, 'size': 100, 'sort': 'mostrecent', 'fields': 'titles,arxiv_eprints,earliest_date,authors.full_name,control_number'}), 'python-urllib')
        if d is None: print('FAILED', q, flush=True); continue
        h = json.loads(d)['hits']; print(h['total'], 'hits,', len(h['hits']), 'read ::', q, flush=True)
        for x in h['hits']:
            m = x['metadata']; i = (m.get('arxiv_eprints') or [{}])[0].get('value') or f"recid{m['control_number']}"
            seen.setdefault(i, (m.get('earliest_date', '-'), m['titles'][0]['title'].replace('\n', ' '), '; '.join(a['full_name'] for a in m.get('authors', [])[:3]), ''))
with open(out, 'w') as f:
    for i, v in sorted(seen.items(), key=lambda t: t[1][0]): f.write('\t'.join((i,) + v) + '\n')
print('different papers:', len(seen), ' 2612.13691 among them:', any(i.startswith('2612.13691') for i in seen))
