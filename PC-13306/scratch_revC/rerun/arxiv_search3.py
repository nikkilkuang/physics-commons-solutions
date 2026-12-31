"""Third novelty search (before the final claim). One request every 5 s."""
import urllib.request, urllib.parse, re, time
Q=['abs:"norm inflation" AND abs:patch','abs:patches AND abs:"non-existence" AND (abs:SQG OR abs:"quasi-geostrophic" OR abs:Euler)',
   'abs:"generalized SQG" AND abs:patch AND submittedDate:[202506010000 TO 202612312359]','abs:fronts AND abs:SQG AND abs:unstable',
   'abs:"g-SQG" AND submittedDate:[202509010000 TO 202612312359]','abs:"Kelvin-Helmholtz" AND abs:patch AND abs:SQG',
   'abs:"free boundary" AND abs:touching AND abs:"ill-posed"','abs:"touching patches"']
seen=set()
for q in Q:
    u='https://export.arxiv.org/api/query?'+urllib.parse.urlencode(dict(search_query=q,sortBy='submittedDate',sortOrder='descending',max_results=15))
    try: s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script/1.0'}),timeout=20).read().decode()
    except Exception as e: print('ERR',q,e); time.sleep(5); continue
    es=re.findall(r'<entry>(.*?)</entry>',s,re.S); print(f'\n### {q}  -> {len(es)} shown')
    for e in es:
        g=lambda t:re.sub(r'\s+',' ',re.search(rf'<{t}[^>]*>(.*?)</{t}>',e,re.S).group(1)).strip()
        i=g('id').split('/')[-1]; print(f"{' ' if i in seen else '*'} {i:16s} {g('published')[:10]} {g('title')[:110]} | {', '.join(re.findall(r'<name>(.*?)</name>',e))[:60]}"); seen.add(i)
    time.sleep(5)
