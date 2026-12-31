#!/usr/bin/env python3
"""Save the complete list (date, id, title, keyword match) of the arXiv submissions of one category in a period.
Usage: arxiv_list_save.py outfile.tsv category YYYYMMDD YYYYMMDD
One request per 100 entries, 5 s between requests; stops at HTTP 429 or 503 without a retry."""
import sys,re,time,html,datetime,urllib.parse,urllib.request,urllib.error
out,cat,start,end=sys.argv[1:5]
kw=re.compile(r'vector field|bifurcat|equilibri|singular point|polycycle|saddle|planar|limit cycle|unfold|moduli|modulus|topological(ly)? equiv|local famil|separatri|heteroclinic|homoclinic|normal form',re.I)
rows=[]; p=0; total=None
while True:
    q=f'cat:{cat} AND submittedDate:[{start}0000 TO {end}2359]'
    u='https://export.arxiv.org/api/query?search_query='+urllib.parse.quote(q)+f'&start={p*100}&max_results=100&sortBy=submittedDate&sortOrder=descending'
    try: s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-agent/1.0'}),timeout=50).read().decode('utf-8','replace')
    except urllib.error.HTTPError as e: sys.exit(f'HTTP {e.code} at page {p}: stop, wait >= 60 s before the next call')
    es=re.findall(r'<entry>(.*?)</entry>',s,re.S)
    m=re.search(r'<opensearch:totalResults[^>]*>(\d+)',s); total=int(m.group(1)) if m else None
    for e in es:
        g=lambda t:html.unescape(re.sub(r'\s+',' ',re.search(rf'<{t}>(.*?)</{t}>',e,re.S).group(1)).strip())
        rows.append((g('published')[:10],g('id').split('/abs/')[-1],g('title'),'match' if kw.search(g('title')+' '+g('summary')) else ''))
    p+=1
    if len(es)<100 or p>=8 or (total is not None and p*100>=total): break
    time.sleep(5)
now=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
with open(out,'w',encoding='utf-8') as f:
    f.write(f'# arXiv API, category {cat}, submitted {start}-{end}, retrieved {now}, {len(rows)} of {total} entries; last column: keyword match in title or abstract\n')
    for r in rows: f.write('\t'.join(r)+'\n')
print(now,cat,'entries',len(rows),'of',total,'keyword matches',sum(1 for r in rows if r[3]))
