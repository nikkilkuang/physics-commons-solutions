import urllib.request, urllib.parse, re, time, sys
Q=['all:"SQG" AND all:patch AND (all:"ill-posed" OR all:"ill-posedness")',
   'all:"SQG" AND all:patch AND (all:touching OR all:touch OR all:contact OR all:collision)',
   'all:"quasi-geostrophic" AND all:patch AND (all:touching OR all:"ill-posedness" OR all:contact)',
   'au:Jeon_J AND au:Zlatos_A','au:Zlatos_A AND (all:SQG OR all:patch)',
   'all:patch AND all:"norm inflation" AND (all:SQG OR all:"active scalar" OR all:vortex)',
   'abs:"g-SQG" AND abs:patches','abs:"generalized SQG" AND abs:patches']
seen={}
for q in Q:
    u='https://export.arxiv.org/api/query?'+urllib.parse.urlencode(dict(search_query=q,sortBy='submittedDate',sortOrder='descending',max_results=25))
    try: s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script/1.0'}),timeout=30).read().decode()
    except Exception as e: print('ERR',q,e); time.sleep(4); continue
    es=re.findall(r'<entry>(.*?)</entry>',s,re.S); print(f'\n### {q}  -> {len(es)} shown')
    for e in es:
        g=lambda t:re.sub(r'\s+',' ',re.search(rf'<{t}[^>]*>(.*?)</{t}>',e,re.S).group(1)).strip()
        i=g('id').split('/')[-1]; new='' if i in seen else '*'; seen[i]=1
        print(f"{new:1s} {i:16s} {g('published')[:10]} {g('title')[:120]} | {', '.join(re.findall(r'<name>(.*?)</name>',e))[:60]}")
    time.sleep(4)
