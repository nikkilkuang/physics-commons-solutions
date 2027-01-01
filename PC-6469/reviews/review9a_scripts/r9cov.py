import os,numpy as np,thermo as th,tables6 as t6
from phi_net import paths
from check_lines import ROOTS
def covered2(P,roots):
    """{(Omega1,Omega2): largest ln(kappa)-intervals [(a,b),...] of the line that lie on a closed loop of the net}.  The legs of all runs are merged to straight segments in (ln kappa, ln(Omega1-1), Omega2); two runs on the same segment
    count once, because their comparison tests only S.  Start values of different runs count as joined (ground node).  A piece of a segment lies on a closed loop if it is no bridge of the resulting graph."""
    legs_=[]
    for t in P:
        X,lg=th.legs(P[t])
        for a,b in lg: legs_.append((X[a:b+1],t))
    seg=[]                                                                                   # segments: direction, foot point, positions, intervals
    legs_=[u for u in legs_ if np.linalg.norm(u[0][-1]-u[0][0])>1e-9]
    for X,t in sorted(legs_,key=lambda u:-np.linalg.norm(u[0][-1]-u[0][0])):                 # longest first, so that a short, slightly inclined leg cannot tilt a segment
        for g in seg:
            s=X@g[0]; off=np.abs(X-g[1]-np.outer(s,g[0])).max()
            if off<(1e-3 if g[0][0]>1-1e-6 else 1e-4): break                                 # lines of constant (Omega1,Omega2): runs whose Omega1-1 differs by < 0.1 % count as one line
        else:
            d=X[-1]-X[0]; d=d/np.linalg.norm(d); d=d*np.sign(d[np.abs(d).argmax()]); g=[d,X[0]-X[0]@d*d,[],[],0.]; seg.append(g); s=X@d; off=0.
        g[2].extend(s); g[3].append((s.min(),s.max())); g[4]=max(g[4],off)
    for g in seg:                                                                            # union of the intervals
        u=[]
        for a,b in sorted(g[3]):
            if u and a<=u[-1][1]+1e-5: u[-1][1]=max(u[-1][1],b)
            else: u.append([a,b])
        g[3]=u
    N=[sorted(g[2]) for g in seg]; link=[]
    for i,g in enumerate(seg):
        for j in range(i):
            h=seg[j]; M=np.c_[g[0],-h[0]]; v=h[1]-g[1]; G=M.T@M
            if np.linalg.det(G)<1e-8: continue
            s=np.linalg.solve(G,M.T@v)
            if np.abs(M@s-v).max()<3e-5+g[4]+h[4] and all(any(a-3e-5<=x<=b+3e-5 for a,b in q[3]) for x,q in zip(s,(g,h))): N[i].append(s[0]); N[j].append(s[1]); link.append((i,s[0],j,s[1]))
    node={}; E=[]
    for i,g in enumerate(seg):                                                               # nodes: positions on a segment, merged at 3e-5
        last=None; k=-1
        for s in sorted(N[i]):
            if last is None or s-last>3e-5: k+=1; node[i,k]=s
            last=s
        for m in range(k):
            a,b=node[i,m],node[i,m+1]
            if any(u-3e-5<=a and b<=v+3e-5 for u,v in g[3]): E.append(((i,m),(i,m+1)))
    near=lambda i,s:min((abs(x-s),n) for n,x in node.items() if n[0]==i)[1]
    par={}
    def root(n):
        while par.get(n,n)!=n: n=par[n]
        return n
    for i,s,j,u in link: par[root(near(i,s))]=root(near(j,u))                                    # crossing points are one node
    for t in roots:
        if t in P: x=th.P(P[t][0]); par[root(min((np.abs(seg[i][1]+s*seg[i][0]-x).max(),(i,k)) for (i,k),s in node.items())[1])]=root('ground')
    adj={}
    for e,(a,b) in enumerate(E): a,b=root(a),root(b); adj.setdefault(a,[]).append((b,e)); adj.setdefault(b,[]).append((a,e))
    disc,low,bridge={},{},set(); c=0
    for r0 in adj:                                                                           # bridges (depth-first search without recursion)
        if r0 in disc: continue
        st=[(r0,-1,iter(adj[r0]))]; disc[r0]=low[r0]=c; c+=1
        while st:
            v,pe,it=st[-1]
            for w,e in it:
                if e==pe: continue
                if w in disc: low[v]=min(low[v],disc[w])
                else: disc[w]=low[w]=c; c+=1; st.append((w,e,iter(adj[w]))); break
            else:
                st.pop()
                if st:
                    low[st[-1][0]]=min(low[st[-1][0]],low[v])
                    if low[v]>disc[st[-1][0]]: bridge.add(pe)
    comp={root(a) for a,b in E}; seen=set(); nc=0                                                # self-check: the net must be connected
    for v in comp:
        if v in seen: continue
        nc+=1; st=[v]; seen.add(v)
        while st:
            for w,_ in adj[st.pop()]:
                if w not in seen: seen.add(w); st.append(w)
    covered2.parts=nc
    o={}
    for e,(a,b) in enumerate(E):
        g=seg[a[0]]
        if abs(g[0][2])>1-1e-6: o.setdefault((round(1+np.exp(g[1][1]),3),round(float(np.exp(g[1][0])),3)),[]).append((round(node[a],3),round(node[b],3),e not in bridge))
    return o

have=lambda tags:[t for t in tags if os.path.exists(os.path.join(th.data,t+'.jsonl'))]
R,_=t6.ring_rows(); T,_=t6.sat_rows()
P=paths(have(t6.S1+t6.COLD+t6.DS),kmax=1e-3,xmax=t6.XC); o=covered2({t:P[t] for t in P if t in R},ROOTS)
print('rings: segments with Omega2 varying (Omega1,kappa): first piece from Omega2=0; intervals in Omega2 on closed loops')
for k in sorted(o):
    q=sorted(o[k]); c=[(a,b) for a,b,f in q if f]; print('  ',k,'from %.2f to %.2f;'%(q[0][0],q[-1][1]),'on loop: %s'%(('%.2f-%.2f'%(c[0][0],c[-1][1])) if c else 'none'))
PS=paths(have(t6.SAT+t6.SDS),kmax=1e-3,xmax=t6.XC); o=covered2({t:PS[t] for t in PS if t in T},('S11',))
print('Saturns')
for k in sorted(o):
    q=sorted(o[k]); c=[(a,b) for a,b,f in q if f]; print('  ',k,'from %.2f to %.2f;'%(q[0][0],q[-1][1]),'on loop: %s'%(('%.2f-%.2f'%(c[0][0],c[-1][1])) if c else 'none'))
