"""list all math.DS / math.CA papers submitted since a date (paged, 4 s between requests)"""
import sys,re,time,urllib.parse,urllib.request
cat,start,end=sys.argv[1:4]; pages=int(sys.argv[4]) if len(sys.argv)>4 else 2
kw=re.compile(r'vector field|bifurcat|equilibri|singular point|polycycle|saddle|planar|limit cycle|unfold|moduli|modulus|topological(ly)? equiv|local famil',re.I)
for p in range(pages):
    query=f'cat:{cat} AND submittedDate:[{start}0000 TO {end}2359]'
    u='https://export.arxiv.org/api/query?search_query='+urllib.parse.quote(query)+f'&start={p*100}&max_results=100&sortBy=submittedDate&sortOrder=descending'
    s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-agent/1.0'}),timeout=60).read().decode('utf-8','replace')
    es=re.findall(r'<entry>(.*?)</entry>',s,re.S)
    tot=re.search(r'<opensearch:totalResults[^>]*>(\d+)',s)
    print(f'## {cat} page {p}: {len(es)} entries, total {tot.group(1) if tot else "?"}')
    for e in es:
        g=lambda t:re.sub(r'\s+',' ',re.search(rf'<{t}>(.*?)</{t}>',e,re.S).group(1))
        if kw.search(g('title')+' '+g('summary')):
            print(g('published')[:10],g('id').split('/abs/')[-1],'|',g('title'))
    if len(es)<100: break
    time.sleep(4)
