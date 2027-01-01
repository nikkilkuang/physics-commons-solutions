import sys,json,os; sys.path.insert(0,'scratch/r7/run/solution/code'); os.chdir('scratch/r7/run/solution/code')
import numpy as np, phi_net as pn, tables6 as t6, warnings; warnings.filterwarnings('ignore'); np.seterr(all='ignore')
from phi_net import *
from dspin_table import S1
zof=lambda r:r['xi2']*min(1.,r['S']**(2/3))
def tree(P,root):
    par={root:None}; order=[root]
    first,cross={},{}
    def common(t,u):
        if (t,u) not in first: first[t,u]=next((i for i,r in enumerate(P[t]) if locate(P[u],r) is not None),None)
        return first[t,u]
    def meet(t,u):
        if (t,u) not in cross: cross[t,u]=crossings(P[t],P[u],True)
        return cross[t,u]
    while True:
        new=None
        for t in P:
            if t in par: continue
            for u in par:
                i=common(t,u)
                if i is not None: new=(t,u,P[t][i]); break
            if new: break
        if not new:
            for t in P:
                for u in (list(par) if t not in par and len(P[t])>2 else ()):
                    for q in meet(t,u): new=(t,u,q); break
                    if new: break
                if new: break
            if not new: break
        t,u,q=new; par[t]=(u,q); order.append(t)
    return par
def pos(L,q):
    z=locate(L,q,tol=1e-4)
    if z is None: return None
    i,ex=z; return float(i) if ex else i+.5
def run(P,roots,loops,rootsall):
    done={}; 
    for root in roots:
        Q={t:P[t] for t in P if t==root or (t not in done and t not in rootsall)}; done.update(tree(Q,root))
    def chain(t,q):
        """list of (run, entry point) from t up to the root"""
        o=[(t,q)]
        while done[t] is not None: t,q=done[t]; o.append((t,q))
        return o
    cover={}
    for l in loops:
        t,u=l[0],l[1]; q=dict(kap=l[2],O1=l[3],O2=l[4])
        # exact point: find nearest in P[t]
        b=min(P[t],key=lambda r:np.abs(pn.P(r)-pn.P(q)).max()); 
        if np.abs(pn.P(b)-pn.P(q)).max()<2e-3: q=b
        a,c=chain(t,q),chain(u,q); ra=[x[0] for x in a]; com=next(x for x in [x[0] for x in c] if x in ra)
        ia=ra.index(com); ic=[x[0] for x in c].index(com)
        for ch,i in ((a,ia),(c,ic)):
            for k in range(i):       # run ch[k] from ch[k][1] to its attach point done[run][1]
                r,q1=ch[k]; q2=done[r][1]; cover.setdefault(r,[]).append((q1,q2))
        cover.setdefault(com,[]).append((a[ia][1],c[ic][1]))
    return done,cover
def report(P,done,cover,label):
    G={}
    for t in P:
        if t not in done: print('not attached',t); continue
        for r in P[t]:
            if 'anchor' in r or zof(r)>=.01: continue
            k=(round(r['O1'],3),round(r['O2'],2)); G.setdefault(k,[]).append((r['kap'],t))
    C={}
    for t,v in cover.items():
        for q1,q2 in v:
            X=points(P[t]); 
            p1,p2=pos(P[t],q1),pos(P[t],q2)
            if p1 is None or p2 is None: p1=float(np.abs(X-pn.P(q1)).max(1).argmin()); p2=float(np.abs(X-pn.P(q2)).max(1).argmin())
            lo,hi=min(p1,p2),max(p1,p2)
            # solutions of run t within [lo,hi]
            for i,r in enumerate(P[t]):
                if lo-1e-9<=i<=hi+1e-9 and hi>lo: C.setdefault((round(r['O1'],3),round(r['O2'],2)),set()).add((round(r['kap'],4),t))
    print(label)
    for k in sorted(G,key=lambda k:(k[0],k[1])):
        q=sorted({round(x[0],4) for x in G[k]})
        if len(q)<4 or q[-1]/q[0]<1.2: continue
        c=sorted({x[0] for x in C.get(k,())}); runs=sorted({x[1] for x in C.get(k,())})
        print(k,'kappa %.3f-%.3f'%(q[0],q[-1]),'| covered by loops:', 'NONE' if len(c)<2 else '%.3f-%.3f %s'%(c[0],c[-1],' '.join(runs)))
if __name__=='__main__':
    R,l=t6.ring_rows(); rootsall=('L15','L17','L19','L21','L23','L26','L30','L36','L45')
    P=paths([t for t in S1 if os.path.exists(os.path.join(data,t+'.jsonl'))]+t6.have(t6.COLD+t6.DS),kmax=1e-3,xmax=t6.XC)
    done,cover=run(P,rootsall,l,rootsall)
    print({t:(v[0] if v else None) for t,v in done.items()})
    report(P,done,cover,'RINGS')
    S,ls=t6.sat_rows(); P=paths(t6.have(t6.SAT+t6.SDS),kmax=1e-3,xmax=t6.XC); done,cover=run(P,('S11',),ls,('S11',)); print({t:(v[0] if v else None) for t,v in done.items()}); report(P,done,cover,'SATURNS')
