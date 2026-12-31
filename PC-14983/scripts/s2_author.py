#!/usr/bin/env python3
"""One Semantic Scholar author query per call: prints the papers of the authors found, from a given year on.
Same cooldown file as s2_search.py (>=5 s between requests, no request for >=90 s after HTTP 429).
Usage: s2_author.py out.json "author name" [first year] """
import sys,time,json,os,urllib.request,urllib.parse,urllib.error
cd='sources/s2/cooldown.txt'
now=time.time(); nb=float(open(cd).read()) if os.path.exists(cd) else 0
if now<nb: sys.exit(f"cooldown: {nb-now:.0f} s left, no request sent")
out,q=sys.argv[1],sys.argv[2]; y0=int(sys.argv[3]) if len(sys.argv)>3 else 2025
url="https://api.semanticscholar.org/graph/v1/author/search?"+urllib.parse.urlencode(dict(query=q,fields="name,paperCount,papers.title,papers.year,papers.venue,papers.externalIds,papers.publicationDate",limit=10))
try:
    data=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research-script'}),timeout=40).read()
    open(cd,'w').write(str(time.time()+5))
except urllib.error.HTTPError as e:
    open(cd,'w').write(str(time.time()+(90 if e.code==429 else 10))); sys.exit(f"HTTP {e.code}; cooldown set, stop")
open(out,'wb').write(data); d=json.loads(data); print('authors',d.get('total'))
for a in d.get('data') or []:
    P=[p for p in (a.get('papers') or []) if (p.get('year') or 0)>=y0]
    print('*',a['name'],'papers',a.get('paperCount'),'since',y0,':',len(P))
    for p in sorted(P,key=lambda p:p.get('publicationDate') or str(p.get('year')),reverse=True):
        e=p.get('externalIds') or {}
        print('   ',p.get('publicationDate') or p.get('year'),(p.get('title') or '')[:150],'|',(p.get('venue') or '')[:40],'|',e.get('ArXiv'),e.get('DOI'))
