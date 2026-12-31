# Section 6.3: "Points of T' are obtained, e.g., from fields ... with three parabolas ... that meet pairwise in six points".
# Trace the bounded faces of the arrangement g1=-x(x-1)+a(x), g2=0, g3=x(x-1)+a(x), a linear with a(0)=h, a(1)=k.
import math
def faces(h,k):
    a=lambda x: h+(k-h)*x
    g=[lambda x:-x*(x-1)+a(x), lambda x:0.0*x, lambda x:x*(x-1)+a(x)]
    dg=[lambda x:-2*x+1+(k-h), lambda x:0.0, lambda x:2*x-1+(k-h)]
    def roots(A,B,C):
        D=B*B-4*A*C; assert D>0
        return sorted([(-B-math.sqrt(D))/(2*A),(-B+math.sqrt(D))/(2*A)])
    s=k-h
    pts={}
    pts[(0,1)]=roots(-1,1+s,h); pts[(1,2)]=roots(1,-1+s,h); pts[(0,2)]=roots(2,-2,0)
    V=[]                       # (x, y, curve i, curve j)
    for (i,j),r in pts.items():
        for x in r: V.append((x,g[i](x),i,j))
    on={i:sorted([n for n,v in enumerate(V) if i in v[2:]],key=lambda n:V[n][0]) for i in range(3)}
    # half edges: (curve, from, to); outgoing half edges at a vertex sorted by angle
    out={n:[] for n in range(6)}
    for i in range(3):
        for u,w in zip(on[i],on[i][1:]):
            m=dg[i](V[u][0]); out[u].append((math.atan2(m,1),i,w))
            m=dg[i](V[w][0]); out[w].append((math.atan2(-m,-1),i,u))
    nxt={}
    for n in out:
        out[n].sort()
    def turn(u,i,w):           # arriving at w from u on curve i: take the next half edge clockwise from the reversed one
        L=out[w]; idx=[q for q,e in enumerate(L) if e[1]==i and e[2]==u][0]
        e=L[(idx-1)%len(L)]; return (w,e[1],e[2])
    seen=set(); F=[]
    for u in out:
        for _,i,w in out[u]:
            if (u,i,w) in seen: continue
            cyc=[]; cur=(u,i,w)
            while cur not in seen:
                seen.add(cur); cyc.append(cur); cur=turn(*cur)
            # signed area with fine sampling
            A=0
            for (p,c,q) in cyc:
                N=400; xs=[V[p][0]+(V[q][0]-V[p][0])*t/N for t in range(N+1)]
                for x0,x1 in zip(xs,xs[1:]): A+=(x0*g[c](x1)-x1*g[c](x0))/2
            F.append((len(cyc),round(A,5)))
    return sorted(f for f in F if f[1]>0), [f for f in F if f[1]<=0]
for h,k in ((0.05,0.05),(0.05,0.03),(0.05,-0.05),(-0.04,0.03)):
    b,o=faces(h,k); print("a(0)=",h,"a(1)=",k,"bounded faces (edges, area):",b," outer:",o)
