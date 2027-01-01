# print the innermost loop(s) that contain the RNG rotate instruction
import re
L=open('./data/test/r.s',encoding='latin-1').read().split('\n')
lab={}
for i,l in enumerate(L):
    m=re.match(r'^(\.LBB\S+):',l)
    if m: lab[m.group(1)]=i
best=[]
for i,l in enumerate(L):
    m=re.match(r'^\s+j\w+\s+(\.LBB\S+)',l)
    if m and m.group(1) in lab and lab[m.group(1)]<i:
        b=L[lab[m.group(1)]:i+1]; nr=sum('vprolq' in x for x in b)
        if nr: best.append((len(b),nr,lab[m.group(1)],i))
best.sort(); print(best[:6])
n,nr,a,b=best[0]
ins=[x for x in L[a:b+1] if x.strip() and not x.strip().startswith(('.','#'))]
print('instructions',len(ins)); print('\n'.join(ins[:110]))
