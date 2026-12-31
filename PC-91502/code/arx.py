import sys,re,html
seen=set()
lim=sys.argv[1]
for f in sys.argv[2:]:
    s=open(f,encoding='utf8').read()
    for e in re.findall(r'<entry>(.*?)</entry>',s,re.S):
        g=lambda t:html.unescape(re.sub(r'\s+',' ',(re.findall(r'<%s[^>]*>(.*?)</%s>'%(t,t),e,re.S) or [''])[0])).strip()
        i=g('id'); 
        if i in seen: continue
        seen.add(i)
        if g('published')[:10]>=lim: print(g('published')[:10],g('updated')[:10],i.split('/')[-1],'|',g('title'),'|',', '.join(re.findall(r'<name>(.*?)</name>',e)))
