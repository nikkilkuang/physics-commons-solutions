# independent loop coverage: nodes = all stored points and crossing points, put on every leg they lie on; edges = consecutive nodes on a leg, deduplicated; bridges by edge removal (networkx or own)
import sys,os,json,numpy as np
sys.path.insert(0,'scratch/r8/run/solution/code')
import thermo as th, phi_net as pn, tables6 as t6
from scipy.spatial import cKDTree
def build(P,roots,tol=5e-5,tolO=1.2e-3):
    legs=[]
    for t in P:
        X,lg=th.legs(P[t])
        for a,b in lg:
            if np.linalg.norm(X[b]-X[a])>1e-9: legs.append((X[a],X[b],t))
    pts=[]
    for t in P: pts+=[th.P(r) for r in P[t]]
    for i,(a,b,t) in enumerate(legs):
        for c,d,u in legs[:i]:
            M=np.c_[b-a,c-d]; v=c-a; G=M.T@M
            if np.linalg.det(G)<1e-7*G[0,0]*G[1,1]: continue
            s=np.linalg.solve(G,M.T@v)
            if (s>-1e-6).all() and (s<1+1e-6).all() and np.abs(M@s-v).max()<tol*2: pts.append(a+s[0]*(b-a))
    pts=np.array(pts); 
    # merge nodes: scale ln(O1-1) by small factor tolerance (runs at O1=1.06994 vs 1.07 count as one)
    W=np.array([1/2e-4,1/tolO,1/2e-4]); tree=cKDTree(pts*W); lab=-np.ones(len(pts),int); n=0
    for i in range(len(pts)):
        if lab[i]>=0: continue
        st=[i]; lab[i]=n
        while st:
            for j in tree.query_ball_point(pts[st.pop()]*W,1.):
                if lab[j]<0: lab[j]=n; st.append(j)
        n+=1
    cen=np.array([pts[lab==k].mean(0) for k in range(n)]); E={}
    for a,b,t in legs:
        e=b-a; L=np.linalg.norm(e); s=((cen-a)@e)/L**2; off=np.abs((cen-a-np.outer(s,e))*W).max(1); m=np.where((off<1.)&(s>-3e-4/L)&(s<1+3e-4/L))[0]; m=m[np.argsort(s[m])]
        for i,j in zip(m,m[1:]):
            if i!=j: E.setdefault((min(i,j),max(i,j)),set()).add(t)
    g=n
    for t in roots:
        if t in P: k=int(np.argmin(np.abs(cen-th.P(P[t][0])).max(1))); E[(k,g)]={'root'}
    return cen,E
def bridges(E):
    adj={}
    for e,(a,b) in enumerate(E): adj.setdefault(a,[]).append((b,e)); adj.setdefault(b,[]).append((a,e))
    sys.setrecursionlimit(100000); disc={}; low={}; br=set(); c=[0]
    def dfs(v,pe):
        disc[v]=low[v]=c[0]; c[0]+=1
        for w,e in adj[v]:
            if e==pe: continue
            if w in disc: low[v]=min(low[v],disc[w])
            else:
                dfs(w,e); low[v]=min(low[v],low[w])
                if low[w]>disc[v]: br.add(e)
    nc=0
    for v in adj:
        if v not in disc: nc+=1; dfs(v,-1)
    return br,nc
have=lambda tags:[t for t in tags if os.path.exists(os.path.join(th.data,t+'.jsonl'))]
import threading; threading.stack_size(256*1024*1024)
def main():
    for name,tags,roots in (('rings',t6.S1+t6.COLD+t6.DS,('L15','L17','L19','L21','L23','L26','L30','L36','L45')),('saturns',t6.SAT+t6.SDS,('S11',))):
        P=pn.paths(have(tags),kmax=1e-3,xmax=t6.XC); rows=json.load(open(os.path.join(th.data,'rows_%s.json'%name)))['rows']; P={t:P[t] for t in P if t in rows}
        cen,E=build(P,roots); ek=list(E); br,nc=bridges(ek); print(name,'nodes',len(cen),'edges',len(ek),'bridges',len(br),'components',nc)
        cov={}
        for i,(a,b) in enumerate(ek):
            if i in br or b>=len(cen): continue
            d=cen[b]-cen[a]
            if abs(d[1])<2e-3 and abs(d[2])<5e-4 and abs(d[0])>1e-4:
                m=(cen[a]+cen[b])/2; k=(round(1+np.exp(m[1]),3),round(m[2],2)); cov.setdefault(k,[]).append((np.exp(min(cen[a][0],cen[b][0])),np.exp(max(cen[a][0],cen[b][0]))))
        for k in sorted(cov,key=lambda k:(k[1]>0,k)): print('   (%.3f,%.2f) loops down to %.3f  up to %.3f'%(*k,min(z[0] for z in cov[k]),max(z[1] for z in cov[k])))
t=threading.Thread(target=main); t.start(); t.join()
