#!/usr/bin/env python3
"""One arXiv API request per call; prints id, title and the sentences of the abstract that contain a keyword.
Usage: arxiv_query_once.py out.xml 'search_query' max_results keyword-regex"""
import sys,re,html,urllib.parse,urllib.request,urllib.error,time
out,q,n,kw=sys.argv[1:5]
u='https://export.arxiv.org/api/query?search_query='+urllib.parse.quote(q)+f'&start=0&max_results={int(n)}&sortBy=relevance'
try: s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-agent/1.0'}),timeout=50).read().decode('utf-8','replace')
except urllib.error.HTTPError as e: sys.exit(f'HTTP {e.code}: stop, wait >= 60 s')
open(out,'w',encoding='utf-8').write(s); print(time.strftime('%H:%M:%S',time.gmtime()),'UTC, total',re.search(r'<opensearch:totalResults[^>]*>(\d+)',s).group(1))
for e in re.findall(r'<entry>(.*?)</entry>',s,re.S):
    g=lambda t:html.unescape(re.sub(r'\s+',' ',re.search(rf'<{t}>(.*?)</{t}>',e,re.S).group(1)).strip())
    print(g('id').split('/abs/')[-1],g('published')[:4],g('title')[:110])
    for x in re.split(r'(?<=[.]) ',g('summary')):
        if re.search(kw,x,re.I): print('      ',x[:260])
