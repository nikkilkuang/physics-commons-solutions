"""Polite arXiv API search (one request per 3.5 s). Usage: python3 -I arxiv_search.py out.tsv START END"""
import sys, time, urllib.parse, urllib.request, xml.etree.ElementTree as ET
NS={'a':'http://www.w3.org/2005/Atom'}
out, start, end = sys.argv[1:4]
rng=f'submittedDate:[{start}0000 TO {end}2359]'
Q=[
 'all:"de Sitter" AND all:static AND all:"black holes"',
 'all:"de Sitter" AND all:static AND all:horizons',
 'all:"static vacuum" AND all:"cosmological constant"',
 'abs:"static" AND abs:"positive cosmological constant"',
 'all:"static triple"', 'all:"static triples"', 'all:"static potential" AND all:Einstein',
 'abs:gluing AND abs:"black holes"', 'abs:gluing AND abs:Einstein AND abs:metrics',
 'abs:"multiple black holes"', 'abs:"multi-black hole" OR abs:"multi-black-hole"',
 'abs:"many black holes"', 'abs:"black hole" AND abs:polygon',
 'abs:"black holes" AND (abs:Platonic OR abs:polyhedral OR abs:tetrahedral OR abs:dihedral OR abs:icosahedral)',
 'abs:"black hole" AND abs:"discrete symmetry" AND abs:static',
 'abs:Kottler', 'abs:"Schwarzschild-de Sitter" AND (abs:uniqueness OR abs:rigidity OR abs:gluing OR abs:binary)',
 'abs:"non-axisymmetric" AND abs:static AND abs:"black hole"',
 'abs:"without axial symmetry" OR abs:"no axial symmetry" OR abs:"no continuous symmetry"',
 'abs:"static Einstein" AND abs:"cosmological constant"',
 'abs:"positive Einstein metrics"', 'abs:"Einstein metrics" AND abs:"S^2" AND abs:"connected sums"',
 'abs:"black binaries" OR abs:"static binary"', 'abs:"cosmological horizon" AND abs:static AND abs:construct',
]
seen={}
for i,q in enumerate(Q):
    url='https://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':f'({q}) AND {rng}','start':0,'max_results':100,'sortBy':'submittedDate','sortOrder':'descending'})
    for attempt in range(3):
        try:
            data=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research-agent/1.0'}),timeout=60).read(); break
        except urllib.error.HTTPError as e:
            print('HTTP',e.code,q,flush=True); time.sleep(65 if e.code==429 else 10); data=None
        except Exception as e:
            print('ERR',e,q,flush=True); time.sleep(10); data=None
    if data is None: print('FAILED',q); continue
    es=ET.fromstring(data).findall('a:entry',NS); new=0
    for e in es:
        k=e.find('a:id',NS).text.split('/abs/')[-1]
        if k not in seen:
            new+=1
            seen[k]=(e.find('a:published',NS).text[:10],' '.join(e.find('a:title',NS).text.split()),', '.join(x.find('a:name',NS).text for x in e.findall('a:author',NS)),' '.join(e.find('a:summary',NS).text.split()))
    print(f'{i+1}/{len(Q)} hits={len(es)} new={new} :: {q}',flush=True)
    time.sleep(3.5)
with open(out,'w') as f:
    for k,v in sorted(seen.items(),key=lambda t:t[1][0],reverse=True): f.write('\t'.join((k,)+v)+'\n')
print('total',len(seen))
