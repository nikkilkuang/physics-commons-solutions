"""Complete listing instead of keyword queries: all arXiv submissions in gr-qc and math.DG (primary or cross-listed) since a given day.
Titles and abstracts are written to a table; candidates are selected locally by broad words and printed for reading.
With --versions the current version numbers of the cited papers are printed as well. One request per 6 s.
Usage: python3 -I arxiv_listing.py FROM(YYYYMMDD) out.tsv [--to YYYYMMDD] [--versions] [--known old.tsv]"""
import sys, time, re, urllib.parse, urllib.request, urllib.error, xml.etree.ElementTree as ET
NS = {'a': 'http://www.w3.org/2005/Atom', 'o': 'http://a9.com/-/spec/opensearch/1.1/'}; API = 'https://export.arxiv.org/api/query?'
frm, out = sys.argv[1:3]
to = sys.argv[sys.argv.index('--to') + 1] if '--to' in sys.argv else '20270102'
known = {l.split('\t')[0].split('v')[0] for l in open(sys.argv[sys.argv.index('--known') + 1])} if '--known' in sys.argv else set()
def get(params):
    for k in range(4):
        try: return ET.fromstring(urllib.request.urlopen(urllib.request.Request(API + urllib.parse.urlencode(params), headers={'User-Agent': 'research-agent/1.0'}), timeout=90).read())
        except urllib.error.HTTPError as e: print('HTTP', e.code, flush=True); time.sleep(75)
        except Exception as e: print('ERR', type(e).__name__, flush=True); time.sleep(20)
    return None
def row(e):
    t = lambda k: ' '.join((e.find('a:' + k, NS).text or '').split())
    return (t('id').split('/abs/')[-1], t('published')[:10], t('title'), ', '.join(x.find('a:name', NS).text for x in e.findall('a:author', NS)), t('summary'))
if '--versions' in sys.argv:
    ids = '2612.13691,2610.34555,2611.31019,2612.29932,2610.08052,2309.04238,2303.07361,2612.44998,2612.32747,2601.17206,2611.32478,2612.45148,2612.45232,2612.46732'
    r = get({'id_list': ids, 'max_results': 20}); [print('version', row(e)[0], row(e)[2][:80]) for e in r.findall('a:entry', NS)] if r is not None else print('versions: FAILED'); time.sleep(6)
rows, start, total = {}, 0, None
while total is None or start < total:
    r = get({'search_query': f'(cat:gr-qc OR cat:math.DG) AND submittedDate:[{frm}0000 TO {to}2359]', 'start': start, 'max_results': 200, 'sortBy': 'submittedDate', 'sortOrder': 'descending'})
    if r is None: print('FAILED at', start); break
    total = int(r.find('o:totalResults', NS).text); es = r.findall('a:entry', NS); print('total', total, 'from', start, 'received', len(es), flush=True)
    if not es: break
    for e in es: v = row(e); rows[v[0]] = v
    start += len(es); time.sleep(6)
with open(out, 'w', encoding='utf-8') as f:
    for v in rows.values(): f.write('\t'.join(v) + '\n')
W = re.compile(r'static|stationary|killing|de sitter|cosmological constant|multi-?black|black holes|horizons|gluing|glue|einstein metric|einstein manifold|ricci-flat|axisymmetr|axial|rigidity|uniqueness|no-hair|polygon|platonic', re.I)
new = [v for v in rows.values() if v[0].split('v')[0] not in known]; c = [v for v in new if W.search(v[2] + ' ' + v[4])]
print('listed', len(rows), 'dates', min((v[1] for v in rows.values()), default='-'), 'to', max((v[1] for v in rows.values()), default='-'), '; not known before', len(new), '; candidates', len(c))
for v in sorted(c, key=lambda v: v[1]): print(v[0], v[1], '|', v[2][:150], '|', v[3][:60])
