# own enumeration for (4.2),(4.3): directed graph, four faces, winding numbers all in {0,s}, s=+1 or -1
import itertools
T={'f1':['I','S1','M'],'f12':["I'",'I','S1'],'f23':['I','S2',"I'"],'f2':["I'","M'",'S2']}
arrows={}
for f,v in T.items():
    for i in range(3): arrows.setdefault((v[i],v[(i+1)%3]),[]).append(f)
print(len(arrows),'arrows; shared:',{a:f for a,f in arrows.items() if len(f)==2})
# orientation from explicit coordinates of my example (c=(-0.6,0.3,1.3), roots 0,2.2 / 1,3.4): signed area of the triangles
import numpy as np
g2=lambda x:0.3*x*x; g1=lambda x:g2(x)-0.9*x*(x-2.2); g3=lambda x:g2(x)+(x-1)*(x-3.4)
r=np.sort(np.roots(np.polysub(np.poly([0,2.2])*(-0.9),np.poly([1,3.4]))).real)
pos={'M':(0,g1(0)),'S1':(r[0],g1(r[0])),'I':(1,g2(1)),"I'":(2.2,g1(2.2)),'S2':(r[1],g1(r[1])),"M'":(3.4,g2(3.4))}
onpar={('S1','M'):g1,('M','I'):g2,('I','S1'):g3,("I'",'I'):g2,('S1',"I'"):g1,('I','S2'):g3,('S2',"I'"):g1,("I'","M'"):g2,("M'",'S2'):g3}
def area(vs):
    a=0
    for i in range(len(vs)):
        u,v=vs[i],vs[(i+1)%len(vs)]; xs=np.linspace(pos[u][0],pos[v][0],400); ys=onpar[(u,v)](xs); a+=np.sum((xs[:-1]*ys[1:]-xs[1:]*ys[:-1]))/2
    return a
o={f:int(np.sign(area(v))) for f,v in T.items()}; print('orientations',o)
# number of passages from winding numbers w_f: for arrow a on the boundary of f (and f' or outside): n_a = o_f*(w_f - w_other)
def passages(w):
    n={}
    for a,fs in arrows.items():
        if len(fs)==1: n[a]=o[fs[0]]*w[fs[0]]
        else: n[a]=o[fs[0]]*(w[fs[0]]-w[fs[1]]); assert n[a]==o[fs[1]]*(w[fs[1]]-w[fs[0]])
    return n
def euler(n):
    # all closed walks (up to rotation) using each arrow exactly n_a times
    tot=sum(n.values()); start=next(a for a in n if n[a]>0)[0]; res=set()
    def rec(v,left,walk):
        if sum(left.values())==0:
            if v==start: 
                k=len(walk); rots=[tuple(walk[i:]+walk[:i]) for i in range(k)]; res.add(min(rots))
            return
        for a in left:
            if a[0]==v and left[a]>0:
                left[a]-=1; rec(a[1],left,walk+[v]); left[a]+=1
    rec(start,dict(n),[]); return res
for s in (1,-1):
    for sub in itertools.product((0,1),repeat=4):
        w={f:s*b for f,b in zip(T,sub)}
        if sum(sub)==0: continue
        n=passages(w)
        if min(n.values())<0: continue
        E=euler(n)
        print('faces inside',[f for f in T if w[f]],'->',[' '.join(e) for e in E])
