import sys,re,time,urllib.parse,urllib.request
def q(query,n=25,sort='submittedDate'):
    u='https://export.arxiv.org/api/query?search_query='+urllib.parse.quote(query)+f'&max_results={n}&sortBy={sort}&sortOrder=descending'
    r=urllib.request.Request(u,headers={'User-Agent':'research-agent/1.0'})
    s=urllib.request.urlopen(r,timeout=60).read().decode('utf-8','replace')
    out=[]
    for e in re.findall(r'<entry>(.*?)</entry>',s,re.S):
        g=lambda t:re.sub(r'\s+',' ',re.search(rf'<{t}>(.*?)</{t}>',e,re.S).group(1))
        au=', '.join(re.findall(r'<name>(.*?)</name>',e))
        out.append((g('published')[:10],g('id').split('/abs/')[-1],g('title'),au,g('summary')))
    return out
if __name__=='__main__':
    full='-a' in sys.argv
    for qq in [a for a in sys.argv[1:] if a!='-a']:
        print('###',qq)
        try:
            for d,i,t,a,s in q(qq):
                print(d,i,'|',t,'|',a)
                if full: print('     ',s)
        except Exception as e: print('ERR',e)
        time.sleep(4)
