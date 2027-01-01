import sys; sys.path.append('~/.local/lib/python3.12/site-packages')
import pymupdf, numpy as np
base='sources/arXiv_1412.5680/src/'
f=sys.argv[1]
p=pymupdf.open(base+f)[0]; dr=p.get_drawings()
print(p.rect, len(dr))
for i,d in enumerate(dr):
    P=[]
    for it in d['items']:
        for q in it[1:]:
            if hasattr(q,'x'): P.append((q.x,q.y))
    P=np.array(P) if P else np.zeros((0,2))
    if len(P): print(i,d['type'],'n',len(P),'col',d.get('color'),'fill',d.get('fill'),'w',d.get('width'),'x %.2f..%.2f y %.2f..%.2f'%(P[:,0].min(),P[:,0].max(),P[:,1].min(),P[:,1].max()))
print([(w[4],[round(v,2) for v in w[:4]]) for w in p.get_text('words')])
