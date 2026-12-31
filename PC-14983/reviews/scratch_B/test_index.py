"""Index formula: total index inside a coherently oriented polycycle = 1 + 1/2 sum_v (h_v-1).
Test on X_H, H = product of affine functions (line arrangements with double, triple, quadruple points).
Interior index computed independently: every bounded face of the arrangement contains exactly one critical point of H of index +1 (Varchenko/Orlik-Terao;
also verified below by the winding number of X_H along the curve shifted into the interior), a point on m lines has index 1-m."""
import numpy as np, itertools
from collections import defaultdict
class DG:
    def __init__(self): self.s=defaultdict(list)
    def add_nodes_from(self,n): self.n=list(n)
    def add_edge(self,a,b): self.s[a].append(b)
    def edges(self): return [(a,b) for a in self.s for b in self.s[a]]
def simple_cycles(G,length_bound):
    for r in G.n:
        st=[(r,[r])]
        while st:
            v,p=st.pop()
            for w in G.s[v]:
                if w==r and len(p)>2: yield list(p)
                elif w>r and w not in p and len(p)<length_bound: st.append((w,p+[w]))
def setup(lines):
    lines=np.array(lines,float); n=len(lines)
    pts=[]
    for i,j in itertools.combinations(range(n),2):
        M=lines[[i,j],:2]
        if abs(np.linalg.det(M))<1e-9: continue
        z=np.linalg.solve(M,-lines[[i,j],2])
        if not any(np.linalg.norm(z-p)<1e-7 for p in pts): pts.append(z)
    pts=np.array(pts)
    on=[[k for k in range(n) if abs(lines[k,:2]@p+lines[k,2])<1e-7] for p in pts]
    def X(z):
        v=lines[:,:2]@z+lines[:,2]; g=np.zeros(2)
        for k in range(n): g+=np.prod(np.delete(v,k))*lines[k,:2]
        return np.array([g[1],-g[0]])
    G=DG(); G.add_nodes_from(range(len(pts)))
    for k in range(n):
        t=np.array([-lines[k,1],lines[k,0]]); idx=sorted([i for i in range(len(pts)) if k in on[i]],key=lambda i: pts[i]@t)
        for a,b in zip(idx,idx[1:]):
            m=(pts[a]+pts[b])/2; s=X(m)@(pts[b]-pts[a])
            G.add_edge(*((a,b) if s>0 else (b,a)))
    return lines,pts,on,X,G
def test(lines,maxlen=12,wcheck=40):
    lines,pts,on,X,G=setup(lines); cnt=0; hist=defaultdict(int); w=0
    for cyc in simple_cycles(G,maxlen):
        P=pts[cyc]; L=len(cyc)
        if L<3: continue
        A=0.5*sum(P[i][0]*P[(i+1)%L][1]-P[(i+1)%L][0]*P[i][1] for i in range(L))
        poly=P if A>0 else P[::-1]; c=cyc if A>0 else cyc[::-1]
        tot=0; hs=[]
        for i in range(L):
            v=poly[i]; a=poly[i-1]-v; b=poly[(i+1)%L]-v         # interior corner: ccw from b to a
            th=(np.arctan2(a[1],a[0])-np.arctan2(b[1],b[0]))%(2*np.pi)
            rays=[]
            for k in on[c[i]]:
                for s in (1,-1):
                    t=s*np.array([-lines[k,1],lines[k,0]]); ang=(np.arctan2(t[1],t[0])-np.arctan2(b[1],b[0]))%(2*np.pi)
                    if 1e-7<ang<th-1e-7: rays.append(ang)
            hs.append(len(rays)+1)
        rhs=1+0.5*sum(h-1 for h in hs)
        # interior index
        def inside(z):
            an=np.unwrap(np.append(*(lambda q:(q,q[0]))(np.arctan2(poly[:,1]-z[1],poly[:,0]-z[0])))) if False else None
            s=0
            for i in range(L):
                a=poly[i]-z; b=poly[(i+1)%L]-z; s+=np.arctan2(a[0]*b[1]-a[1]*b[0],a@b)
            return abs(s)>np.pi
        vin=[i for i in range(len(pts)) if i not in cyc and inside(pts[i])]
        # faces inside by Euler for the closed disc: V-E+F=1
        nodes=set(cyc)|set(vin); E=0
        for a,b in G.edges():
            if a in nodes and b in nodes:
                if inside(0.5*(pts[a]+pts[b])) or any({a,b}=={cyc[i],cyc[(i+1)%L]} for i in range(L)): E+=1
        F=1-len(nodes)+E; lhs=F+sum(1-len(on[i]) for i in vin)
        assert abs(lhs-rhs)<1e-9 and all(h%2==1 for h in hs),(lhs,rhs,hs)
        if w<wcheck:                                   # direct winding number of X along the shifted curve
            eps=1e-3; path=[]
            for i in range(L):
                a,b=poly[i],poly[(i+1)%L]; path.append((a,b))
            # inner offset polygon by moving vertices along interior bisector
            off=[]
            for i in range(L):
                a=poly[i-1]-poly[i]; b=poly[(i+1)%L]-poly[i]; th=(np.arctan2(a[1],a[0])-np.arctan2(b[1],b[0]))%(2*np.pi); ang=np.arctan2(b[1],b[0])+th/2
                off.append(poly[i]+eps/np.sin(th/2)*np.array([np.cos(ang),np.sin(ang)]))
            tot=0
            for i in range(L):
                s=np.linspace(0,1,20001); s=0.5-0.5*np.cos(np.pi*s); seg=off[i]+np.outer(s,off[(i+1)%L]-off[i])
                V=np.array([X(z) for z in seg[::10]]) ; an=np.unwrap(np.arctan2(V[:,1],V[:,0])); tot+=an[-1]-an[0]
            assert abs(tot/2/np.pi-lhs)<0.05,(tot/2/np.pi,lhs,hs); w+=1
        cnt+=1; hist[tuple(sorted((h,len(on[v])) for h,v in zip(hs,c) if h>1))]+=1
    print('lines',len(lines),'points by multiplicity',np.unique([len(o) for o in on],return_counts=True),' cycles tested',cnt,' winding numbers checked',w)
    print('   (h_v, number of lines at v) with h_v>1 occurring:',sorted({x for k in hist for x in k}))
# grid with diagonals: triple/quadruple points
test([(1,0,0),(1,0,-1),(1,0,-2),(1,0,-3),(0,1,0),(0,1,-1),(0,1,-2),(0,1,-3)],maxlen=12,wcheck=6)
test([(1,0,0),(1,0,-1),(1,0,-2),(0,1,0),(0,1,-1),(0,1,-2),(1,-1,0),(1,1,-2)],maxlen=10,wcheck=6)
rng=np.random.default_rng(1)
# random lines, three of them through the origin, three through (1,.3)
L=[(np.cos(a),np.sin(a),0) for a in rng.uniform(0,np.pi,3)]+[(np.cos(a),np.sin(a),-(np.cos(a)+.3*np.sin(a))) for a in rng.uniform(0,np.pi,3)]+[(np.cos(a),np.sin(a),r) for a,r in zip(rng.uniform(0,np.pi,2),rng.uniform(-1,1,2))]
test(L,maxlen=10,wcheck=6)
