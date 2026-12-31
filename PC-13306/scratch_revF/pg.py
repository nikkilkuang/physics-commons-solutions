import re,sys
p=sys.argv[1]; pats=sys.argv[2:]
s=open(p,'rb').read().decode('utf-8','replace').replace('\x00','')
ms=[(m.start(),int(re.search(r'\d+',m.group(0)).group(0))) for m in re.finditer(r'=+ *PAGE *\d+ *=+',s)]
def page(pos):
    r='?'
    for a,b in ms:
        if a<=pos: r=b
    return r
flat=re.sub(r'\s+',' ',s)
for q in pats:
    n=0
    for m in re.finditer(q,s,re.S):
        n+=1
        if n>12: break
        print('p',page(m.start()),'|',re.sub(r'\s+',' ',s[max(0,m.start()-200):m.end()+300])); print('--')
    print('== pattern',q,'hits',n)
