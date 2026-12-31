"""Fourth novelty search: broad listings since 2025-08 instead of narrow phrases. One request every 5 s; titles of all hits, abstracts of hits that mention contact-type words."""
import urllib.request, urllib.parse, re, time, html
D='submittedDate:[202508010000 TO 202612312359]'
Q=[f'(abs:SQG OR ti:SQG) AND {D}',f'abs:"quasi-geostrophic" AND {D}',f'(abs:"vortex patch" OR abs:"vortex patches" OR abs:"patch solutions" OR abs:"patch problem") AND {D}']
W=re.compile(r'touch|contact|ill-?posed|non-?existence|norm inflation|merg|collision|two-front|two front|same sign|splash',re.I); seen={}
for q in Q:
    for start in (0,100,200):
        u='https://export.arxiv.org/api/query?'+urllib.parse.urlencode(dict(search_query=q,sortBy='submittedDate',sortOrder='descending',max_results=100,start=start))
        try: s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-script/1.0'}),timeout=25).read().decode()
        except Exception as e: print('ERR',q[:40],start,e); time.sleep(5); continue
        tot=int(re.search(r'totalResults[^>]*>(\d+)<',s).group(1)); es=re.findall(r'<entry>(.*?)</entry>',s,re.S)
        print(f'### {q[:75]}... total {tot}, start {start}, got {len(es)}')
        for e in es:
            g=lambda t:html.unescape(re.sub(r'\s+',' ',re.search(rf'<{t}[^>]*>(.*?)</{t}>',e,re.S).group(1)).strip())
            seen.setdefault(g('id').split('/')[-1],(g('published')[:10],g('title'),', '.join(re.findall(r'<name>(.*?)</name>',e))[:50],g('summary')))
        time.sleep(5)
        if start+100>=tot: break
print(f'\n{len(seen)} distinct papers; * = abstract or title mentions a contact-type word')
for i,(d,t,a,s) in sorted(seen.items(),key=lambda kv:kv[1][0],reverse=True): print(('*' if W.search(t+' '+s) else ' '),i,d,t[:115],'|',a)
print('\n==== abstracts of the marked papers')
for i,(d,t,a,s) in sorted(seen.items(),key=lambda kv:kv[1][0],reverse=True):
    if W.search(t+' '+s): print(f'\n{i} {t}\n  '+' ... '.join(s[max(0,m.start()-110):m.end()+110] for m in list(W.finditer(s))[:3]))
