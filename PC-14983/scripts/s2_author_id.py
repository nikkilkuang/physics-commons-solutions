#!/usr/bin/env python3
"""One Semantic Scholar request per call: the publications of one author, given by the author id (names are ambiguous).
Same cooldown file as s2_search.py (>=5 s between requests, no request for >=90 s after HTTP 429).
Usage: s2_author_id.py out.json authorId [first year] """
import sys,time,json,os,urllib.request,urllib.parse,urllib.error
cd='sources/s2/cooldown.txt'
now=time.time(); nb=float(open(cd).read()) if os.path.exists(cd) else 0
if now<nb: time.sleep(nb-now+1) if nb-now<10 else sys.exit(f"cooldown: {nb-now:.0f} s left, no request sent")
out,aid=sys.argv[1],sys.argv[2]; y0=int(sys.argv[3]) if len(sys.argv)>3 else 2019
url="https://api.semanticscholar.org/graph/v1/author/"+urllib.parse.quote(aid)+"?"+urllib.parse.urlencode(dict(fields="name,paperCount,papers.title,papers.year,papers.venue,papers.externalIds,papers.publicationDate"))
try:
    data=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research-script'}),timeout=40).read()
    open(cd,'w').write(str(time.time()+5))
except urllib.error.HTTPError as e:
    open(cd,'w').write(str(time.time()+(90 if e.code==429 else 10))); sys.exit(f"HTTP {e.code} at {time.strftime('%H:%M:%S',time.gmtime())} UTC; cooldown set, stop")
open(out,'wb').write(data); a=json.loads(data)
P=a.get('papers') or []
print('*',a.get('name'),aid,'papers',a.get('paperCount'),'listed',len(P),'since',y0,':',sum((p.get('year') or 0)>=y0 for p in P))
for p in sorted(P,key=lambda p:p.get('publicationDate') or str(p.get('year')),reverse=True):
    if (p.get('year') or 0)>=y0:
        e=p.get('externalIds') or {}
        print('   ',p.get('publicationDate') or p.get('year'),(p.get('title') or '')[:150],'|',(p.get('venue') or '')[:40],'|',e.get('ArXiv'),e.get('DOI'))
