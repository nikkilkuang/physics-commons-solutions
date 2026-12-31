#!/usr/bin/env python3
"""One Semantic Scholar request per call: title, abstract and venue of one paper. Same cooldown file as s2_search.py.
Usage: s2_paper.py out.json DOI:10.xxxx/yyy """
import sys,time,json,os,urllib.request,urllib.parse,urllib.error
cd='sources/s2/cooldown.txt'
now=time.time(); nb=float(open(cd).read()) if os.path.exists(cd) else 0
if now<nb: time.sleep(min(nb-now+1,10)) if nb-now<10 else sys.exit(f"cooldown: {nb-now:.0f} s left, no request sent")
out,pid=sys.argv[1],sys.argv[2]
url="https://api.semanticscholar.org/graph/v1/paper/"+urllib.parse.quote(pid,safe=':/')+"?"+urllib.parse.urlencode(dict(fields="title,abstract,year,authors,venue,externalIds"))
try:
    data=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research-script'}),timeout=40).read()
    open(cd,'w').write(str(time.time()+5))
except urllib.error.HTTPError as e:
    open(cd,'w').write(str(time.time()+(90 if e.code==429 else 10))); sys.exit(f"HTTP {e.code}; cooldown set, stop")
open(out,'wb').write(data); p=json.loads(data)
print(p.get('year'),p.get('title'),'|',', '.join(a['name'] for a in p.get('authors') or []),'|',p.get('venue'),'|',p.get('externalIds')); print('ABSTRACT:',p.get('abstract'))
