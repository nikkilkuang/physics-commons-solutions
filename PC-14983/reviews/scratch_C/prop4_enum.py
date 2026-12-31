# exhaustive check of the conclusion of Prop. 4: all pairs (gamma,gamma') of polycycles with three vertices carried by G
# satisfying (S0) (common connection E: s2->s1, different E1,E3) and (S1) (exactly one saddle strictly inside each).
from walks_core import *
import itertools
TRI={'f1':[('I','S1'),('S1','M'),('M','I')],'f12':[("I'",'I'),('I','S1'),('S1',"I'")],'f23':[('I','S2'),('S2',"I'"),("I'",'I')],'f2':[("I'","M'"),("M'",'S2'),('S2',"I'")]}
def simple_walks(Lmax):
    for L in range(3,Lmax+1):
        for w in closed_walks(L):
            if simple(w): yield w
def corner_face(v,a,b):
    # corner between in-arrow a=(u,v) and out-arrow b=(v,x): the triangle containing both, else 'out'
    for f in TRI:
        if a in TRI[f] and b in TRI[f]: return f
    return 'out'
orient={'f1':1,'f23':1,'f12':-1,'f2':-1}
def windings(w):
    n={e:w.count(e) for e in edges}
    single={'f1':('S1','M'),'f12':('S1',"I'"),'f23':('I','S2'),'f2':("I'","M'")}
    return {**{f:orient[f]*n[single[f]] for f in single},'out':0}
polys=[]
for w in simple_walks(12):
    W=windings(w); n=len(w)
    visits=[(w[k][1],w[k],w[(k+1)%n],k) for k in range(n)]   # (vertex, in arrow, out arrow, index)
    for comb in itertools.combinations(range(n),3):
        vs=[visits[k][0] for k in comb]
        if len(set(vs))<3: continue
        # polycycle passes THROUGH the vertices at these visits, other visits are passages in the corner
        inside=[]
        okp=True
        for v in ccw:
            if v in vs: continue
            strands={}
            for (x,a,b,k) in visits:
                if x==v: strands.setdefault((a,b),0); strands[(a,b)]+=1
            ins=[('in',o) for kk,o in ccw[v] if kk=='in']; outs=[('out',o) for kk,o in ccw[v] if kk=='out']
            vals=set()
            for i in ins:
                for o in outs:
                    a=(i[1],v) if i[1] else None; b=(v,o[1]) if o[1] else None
                    f=corner_face(v,a,b) if a and b else 'out'
                    if not strands.get((a,b),0): vals.add(W[f])
            assert len(vals)==1,(w,v,vals)
            if vals.pop()!=0: inside.append(v)
        polys.append((w,comb,tuple(vs),tuple(inside)))
print('polycycles with three vertices (walk, choice of vertices):',len(polys),'; with exactly one saddle inside:',sum(len(p[3])==1 for p in polys))
def conn(p,i):  # connection from i-th vertex to the next : sequence of arrows
    w,comb,vs,ins=p; n=len(w); k0=comb[i]; k1=comb[(i+1)%3]
    r=[];k=(k0+1)%n
    while True:
        r.append(w[k])
        if k==k1: break
        k=(k+1)%n
    return tuple(r)
sol=set()
P1=[p for p in polys if len(p[3])==1]
for p in P1:
    for i in range(3):      # s2=vs[i], s1=vs[i+1], m=vs[i+2]
        s2,s1,m=p[2][i],p[2][(i+1)%3],p[2][(i+2)%3]; E=conn(p,i);E1=conn(p,(i+1)%3);E2=conn(p,(i+2)%3)
        for q in P1:
            for j in range(3):
                t2,t1,mm=q[2][j],q[2][(j+1)%3],q[2][(j+2)%3]
                if (t2,t1)!=(s2,s1) or mm==m: continue
                if conn(q,j)!=E: continue
                E3=conn(q,(j+1)%3);E4=conn(q,(j+2)%3)
                # different connections leaving s1 must start with different arrows (only one separatrix along each arrow)
                if E1[0]==E3[0] or E2[-1]==E4[-1]: continue
                # the interior saddle must not be a vertex of the other curve?  (not required) 
                sol.add((s1,s2,m,mm,p[3][0],q[3][0],'->'.join(e[0] for e in E),'->'.join(e[0] for e in E1),'->'.join(e[0] for e in E2),'->'.join(e[0] for e in E3),'->'.join(e[0] for e in E4)))
for s in sorted(sol): print('s1,s2,m,m\',i,i\' =',s[:6],' E:',s[6],' E1:',s[7],' E2:',s[8],' E3:',s[9],' E4:',s[10])
