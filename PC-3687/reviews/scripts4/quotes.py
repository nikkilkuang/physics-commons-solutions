import re
sol=open('review_pack4/solution.md').read()
src=open('review_pack4/gj/S-Matrix_AG.tex').read()
def norm(x):
    x=x.replace('\\ie\\','IE').replace('\\ie','IE').replace('\\ec\\','EC').replace('\\ec','EC')
    x=x.replace('{\\tt PIE}','PIE').replace('{\\tt NR}','NR').replace('{\\tt NIR}','NIR')
    x=x.replace('\\(','$').replace('\\)','$').replace('\\cal D','\\mathcal D').replace('\\mathcal{D}','\\mathcal D')
    x=x.replace('\\ref{main-theorem2}','4').replace('\\ref{main-theorem}','3')
    x=x.replace('``','"').replace("''",'"').replace('\\ ',' ')
    x=re.sub(r'\\tilde ','\\\\tilde ',x)
    x=re.sub(r'\s+','',x)
    x=x.replace('{','').replace('}','').replace('$','')
    return x
S=norm(src)
qs=[]
for i,l in enumerate(sol.split('\n'),1):
    for m in re.finditer(r'"([^"]{2,})"|“([^”]+)”',l):
        q=m.group(1) or m.group(2)
        qs.append((i,q))
for i,q in qs:
    n=norm(q)
    print(i, 'FOUND ' if n in S else 'NOT-IN', repr(q[:200]))
