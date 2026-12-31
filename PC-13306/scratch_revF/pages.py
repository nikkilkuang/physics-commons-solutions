import re,sys
p=sys.argv[1]
s=open(p,'rb').read().decode('utf-8','replace').replace('\x00','')
pat=sys.argv[2:]
# page markers
lines=s.split('\n')
page='?'
for i,l in enumerate(lines):
    m=re.search(r'(?:=+|-+|\[|<)\s*page\s*(\d+)',l,re.I)
    if m: page=m.group(1)
    for q in pat:
        if re.search(q,l): print(f'p{page} L{i+1}: {l[:200]}')
