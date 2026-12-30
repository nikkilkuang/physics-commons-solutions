"""Last arXiv pass before the end of the run: submissions of the last days that were not in the earlier result files.
One request per 5 s. Usage: python3 -I arxiv_final.py FROM(YYYYMMDD) out.tsv old1.tsv old2.tsv ..."""
import sys, time, urllib.parse, urllib.request, urllib.error, xml.etree.ElementTree as ET
NS = {'a': 'http://www.w3.org/2005/Atom'}; frm, out = sys.argv[1:3]; old = set()
for f in sys.argv[3:]: old |= {l.split('\t')[1].split('v')[0] for l in open(f) if l.count('\t') > 2 and l.split('\t')[1][:4].isdigit()} | {l.split('\t')[0].split('v')[0] for l in open(f) if l[:4].isdigit()}
Q = ['abs:"de Sitter" AND abs:"black holes" AND abs:static', 'abs:"static vacuum"', 'abs:"multi-black-hole" OR abs:"multiple black holes" OR abs:"multi-black hole"', 'abs:"cosmological constant" AND abs:horizons AND cat:math.DG',
     'abs:"Einstein metrics" AND abs:gluing', 'abs:"Killing field" AND abs:"black holes"', 'abs:"static" AND abs:"positive cosmological constant"']
new = {}
for q in Q:
    url = 'https://export.arxiv.org/api/query?' + urllib.parse.urlencode({'search_query': f'({q}) AND submittedDate:[{frm}0000 TO 202701012359]', 'max_results': 60, 'sortBy': 'submittedDate', 'sortOrder': 'descending'})
    data = None
    for k in range(3):
        try: data = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'research-agent/1.0'}), timeout=60).read(); break
        except urllib.error.HTTPError as e: print('HTTP', e.code, q, flush=True); time.sleep(75)
        except Exception as e: print('ERR', type(e).__name__, q, flush=True); time.sleep(15)
    if data is None: print('FAILED', q, flush=True); continue
    es = ET.fromstring(data).findall('a:entry', NS); print(len(es), '::', q, flush=True)
    for e in es:
        i = e.find('a:id', NS).text.split('/abs/')[-1]
        if i.split('v')[0] not in old and i not in new: new[i] = (e.find('a:published', NS).text[:10], ' '.join(e.find('a:title', NS).text.split()), ', '.join(x.find('a:name', NS).text for x in e.findall('a:author', NS)), ' '.join(e.find('a:summary', NS).text.split()))
    time.sleep(5)
with open(out, 'w') as f:
    for i, v in new.items(): f.write('\t'.join((i,) + v) + '\n')
print('known before:', len(old), ' new:', len(new)); [print(i, v[0], v[1][:140], '|', v[2][:60]) for i, v in sorted(new.items(), key=lambda t: t[1][0])]
