# usage: python3 -I code/arxlist.py file.html ...   prints id | title | authors of entries whose title matches scattering-type keywords
import re,sys,html
kw=re.compile(r'scatter|far[- ]field|inclusion|obstacle|transmission|schiffer|pompeiu|plane wave|acoustic|helmholtz|inverse (?:medium|problem|source|shape)|nonuniq|non-uniq|uniqueness|resonan|cloak|invisib|free boundar|overdetermined',re.I)
seen=set()
for f in sys.argv[1:]:
    t=open(f,encoding='utf-8',errors='replace').read()
    days=re.findall(r'<h3>([^<]*)</h3>',t); n=0; hits=[]
    for m in re.finditer(r'<dt>(.*?)</dt>\s*<dd>(.*?)</dd>',t,re.S):
        i=re.search(r'arXiv:(\d{4}\.\d{4,5})',re.sub(r'\s+',' ',m.group(1))) or re.search(r'/abs/(\d{4}\.\d{4,5})',m.group(1))
        ti=re.search(r'Title:</span>(.*?)</div>',m.group(2),re.S); au=re.search(r"list-authors'?\"?>(.*?)</div>",m.group(2),re.S)
        ti=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]*>','',ti.group(1)))).strip() if ti else '?'
        au=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]*>','',au.group(1)))).strip() if au else '?'
        n+=1; k=i.group(1) if i else '?'
        if kw.search(ti) and k not in seen: seen.add(k); hits.append((k,ti,au))
    print(f'## {f}: {n} entries, days: {[d.strip()[:32] for d in days][:7]}')
    for h in hits: print(' | '.join(h)[:230])
