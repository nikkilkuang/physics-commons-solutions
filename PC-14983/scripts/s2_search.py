#!/usr/bin/env python3
"""One Semantic Scholar query per call. Enforces: >=5 s between requests, and after HTTP 429 no request for >=90 s
(stored in a cooldown file, so it also holds between calls). Usage: s2_search.py out.json "query" """
import sys,time,json,os,urllib.request,urllib.parse,urllib.error
cd='sources/s2/cooldown.txt'
now=time.time(); nb=float(open(cd).read()) if os.path.exists(cd) else 0
if now<nb: sys.exit(f"cooldown: {nb-now:.0f} s left, no request sent")
out,q=sys.argv[1],sys.argv[2]
url="https://api.semanticscholar.org/graph/v1/paper/search?"+urllib.parse.urlencode(dict(query=q,fields="title,year,authors,externalIds,publicationDate",limit=20))
try:
    data=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research-script'}),timeout=40).read()
    open(cd,'w').write(str(time.time()+5))
except urllib.error.HTTPError as e:
    open(cd,'w').write(str(time.time()+(90 if e.code==429 else 10))); sys.exit(f"HTTP {e.code}; cooldown set, stop")
open(out,'wb').write(data); d=json.loads(data); print('total',d.get('total'))
for p in d.get('data') or []:
    print(p.get('year'),(p.get('title') or '')[:130],'|',', '.join(a['name'] for a in p.get('authors',[])[:3]),'|',(p.get('externalIds') or {}).get('ArXiv'))
