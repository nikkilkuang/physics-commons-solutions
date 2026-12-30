import numpy as np, itertools
from groups import check, symrot, gr
cub=[p for p in itertools.product((-1,0,1),repeat=3) if sum(map(abs,p))==2]
ico=[]
for s in itertools.product((1,-1),repeat=3):
    for v in ((s[0]*.5,s[1]*gr/2,s[2]*gr**2/2),):
        for c in (v,(v[1],v[2],v[0]),(v[2],v[0],v[1])): ico.append(c)
for a in (1,-1):
    for i in range(3):
        e=[0,0,0]; e[i]=a*gr; ico.append(tuple(e))
for nm,P in (('cubocta',cub),('icosidod',ico)):
    P=np.array(P,float); P/=np.linalg.norm(P,axis=1)[:,None]; print(nm,len(P)); check(nm,P,symrot(P))
