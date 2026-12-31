#!/usr/bin/env python3
"""One Semantic Scholar request per call: papers citing a given paper. Same cooldown file as s2_search.py (no request for >=90 s after HTTP 429).
Usage: s2_citations.py out.json arXiv:1506.06797 [offset]"""
import sys,time,json,os,urllib.request,urllib.parse,urllib.error
cd='sources/s2/cooldown.txt'
now=time.time(); nb=float(open(cd).read()) if os.path.exists(cd) else 0
if now<nb: sys.exit(f"cooldown: {nb-now:.0f} s left, no request sent")
out,pid=sys.argv[1],sys.argv[2]; off=sys.argv[3] if len(sys.argv)>3 else '0'
url="https://api.semanticscholar.org/graph/v1/paper/"+urllib.parse.quote(pid)+"/citations?"+urllib.parse.urlencode(dict(fields="title,year,authors,externalIds,publicationDate",limit=100,offset=off))
try:
    data=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research-script'}),timeout=40).read()
    open(cd,'w').write(str(time.time()+5))
except urllib.error.HTTPError as e:
    open(cd,'w').write(str(time.time()+(90 if e.code==429 else 10))); sys.exit(f"HTTP {e.code}; cooldown set, stop")
open(out,'wb').write(data); d=json.loads(data); L=d.get('data') or []; print('entries',len(L),'next',d.get('next'))
for c in sorted(L,key=lambda c:-(c['citingPaper'].get('year') or 0)):
    p=c['citingPaper']; print(p.get('year'),(p.get('title') or '')[:140],'|',', '.join(a['name'] for a in (p.get('authors') or [])[:3]),'|',(p.get('externalIds') or {}).get('ArXiv'))
