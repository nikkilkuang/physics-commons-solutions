"""Second, smaller arXiv pass: one request per 5 s, results appended as they arrive. Usage: python3 -I arxiv_retry.py out.tsv"""
import sys, time, urllib.parse, urllib.request, urllib.error, xml.etree.ElementTree as ET
NS={'a':'http://www.w3.org/2005/Atom'}; out=sys.argv[1]; rng='submittedDate:[202611200000 TO 202612312359]'
Q=['abs:"axial symmetry" AND abs:"black holes"','abs:"continuous symmetry" AND abs:"black holes"','abs:static AND abs:"Einstein equations" AND abs:symmetry AND cat:gr-qc',
   'ti:static AND (cat:math.DG OR cat:math.AP OR cat:gr-qc)','abs:"de Sitter" AND cat:math.DG','abs:"static black holes"','au:McCormick_S','au:LeFloch','au:Ozuch','au:Hintz AND abs:"black holes"']
time.sleep(70)
for q in Q:
    url='https://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':f'({q}) AND {rng}','max_results':100,'sortBy':'submittedDate','sortOrder':'descending'})
    for k in range(4):
        try: data=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research-agent/1.0'}),timeout=60).read(); break
        except urllib.error.HTTPError as e: data=None; print('HTTP',e.code,q,flush=True); time.sleep(75)
        except Exception as e: data=None; print('ERR',type(e).__name__,q,flush=True); time.sleep(15)
    if data is None: print('FAILED',q,flush=True); continue
    es=ET.fromstring(data).findall('a:entry',NS); print(len(es),'::',q,flush=True)
    with open(out,'a') as f:
        for e in es: f.write('\t'.join([q,e.find('a:id',NS).text.split('/abs/')[-1],e.find('a:published',NS).text[:10],' '.join(e.find('a:title',NS).text.split()),', '.join(x.find('a:name',NS).text for x in e.findall('a:author',NS)),' '.join(e.find('a:summary',NS).text.split())])+'\n')
    time.sleep(5)
print('DONE',flush=True)
