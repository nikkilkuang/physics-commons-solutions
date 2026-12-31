import urllib.request, urllib.parse, re, time
Q=['au:Zlatos AND submittedDate:[202506010000 TO 202612312359]','au:Jeon_Junekey','ti:SQG AND submittedDate:[202609010000 TO 202612312359]',
   'abs:"quasi-geostrophic" AND abs:"ill-posed" AND submittedDate:[202501010000 TO 202612312359]',
   'abs:patch AND abs:"same sign" AND (abs:vortex OR abs:SQG)','abs:"vortex patches" AND abs:touching',
   'abs:"contour dynamics" AND submittedDate:[202509010000 TO 202612312359]','abs:patches AND abs:"ill-posedness" AND (abs:Euler OR abs:SQG)']
seen=set()
for q in Q:
    u='https://export.arxiv.org/api/query?'+urllib.parse.urlencode(dict(search_query=q,sortBy='submittedDate',sortOrder='descending',max_results=30))
    try: s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script/1.0'}),timeout=30).read().decode()
    except Exception as e: print('ERR',q,e); time.sleep(5); continue
    es=re.findall(r'<entry>(.*?)</entry>',s,re.S); print(f'\n### {q}  -> {len(es)} shown')
    for e in es:
        g=lambda t:re.sub(r'\s+',' ',re.search(rf'<{t}[^>]*>(.*?)</{t}>',e,re.S).group(1)).strip()
        i=g('id').split('/')[-1]; print(f"{' ' if i in seen else '*'} {i:16s} {g('published')[:10]} {g('title')[:120]} | {', '.join(re.findall(r'<name>(.*?)</name>',e))[:60]}"); seen.add(i)
    time.sleep(5)
