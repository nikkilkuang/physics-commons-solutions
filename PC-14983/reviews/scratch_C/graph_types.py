# all four sign choices of the two triangles (Darboux fields near the double eye): is the graph of the nine connections isomorphic to G, and which exponents result?
import numpy as np, itertools, math
import sympy as sp
from darboux import field_sym
G={('I','S1'),('S1','M'),('M','I'),("I'",'I'),('S1',"I'"),('I','S2'),('S2',"I'"),("I'","M'"),("M'",'S2')}
names=['M','S1','I',"I'",'S2',"M'"]
def graph(c,l,sp_,sq):
    c=np.array(c,float);hp=np.array([sp_*(c[1]-c[0]),0,sp_*(c[2]-c[1])]);hq=np.array([-sq*(c[1]-c[0]),0,-sq*(c[2]-c[1])])
    x,y,F,P,Q=field_sym(c,l,hp,hq);fP=sp.lambdify((x,y),P)
    cur=lambda i,X:c[i]*X*(X-1)+hp[i]+(hq[i]-hp[i])*X
    V=[]
    for i,j in [(0,1),(0,2),(1,2)]:
        A=c[i]-c[j];B=-(c[i]-c[j])+(hq[i]-hp[i])-(hq[j]-hp[j]);C=hp[i]-hp[j]
        r=np.roots([A,B,C]); r=np.sort(r.real); V+= [(r[0],(i,j),'p'),(r[1],(i,j),'q')]
    arr=[]
    for i in range(3):
        on=sorted([(v[0],k) for k,v in enumerate(V) if i in v[1]])
        for a,b in zip(on,on[1:]):
            d=fP((a[0]+b[0])/2,cur(i,(a[0]+b[0])/2)); arr.append((a[1],b[1],i+1) if d>0 else (b[1],a[1],i+1))
    return V,arr
l=(2.0,1.0,2.2)
for s1,s2 in itertools.product((1,-1),repeat=2):
    V,arr=graph([-1,0.1,1],l,0.1*s1,0.1*s2)
    E={(a,b) for a,b,i in arr}
    iso=[p for p in itertools.permutations(range(6)) if {(p[names.index(u)],p[names.index(v)]) for u,v in G}==E]
    print('signs (p,q)=',s1,s2,' number of isomorphisms with G:',len(iso))
    for p in iso:
        lab=dict(zip(names,p)); ln={(a,b):i for a,b,i in arr}
        inl={v:[i for (a,b),i in ln.items() if b==lab[v]][0] for v in names};ou={v:[i for (a,b),i in ln.items() if a==lab[v]][0] for v in names}
        print('   exponents (in/out line):',{v:'l%d/l%d'%(inl[v],ou[v]) for v in names},' near p:',[v for v in names if V[lab[v]][2]=='p'])
