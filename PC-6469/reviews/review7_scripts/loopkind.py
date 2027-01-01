import sys; sys.path.insert(0,'scratch/r7/scripts')
from cycles import *
def kinds(P,roots,loops,rootsall,lab):
    a=dict(same=0,multi=0); mx={'same':0,'multi':0}; L0={}
    for l in loops:
        done,cover=run.cache if hasattr(run,'cache') else (None,None)
        d,c=run1(P,l); om=set()
        for t,v in c.items():
            X=points(P[t])
            for q1,q2 in v:
                p1=float(np.abs(X-pn.P(q1)).max(1).argmin()); p2=float(np.abs(X-pn.P(q2)).max(1).argmin())
                for i in range(int(min(p1,p2)),int(max(p1,p2))+1): om.add((round(P[t][i]['O1'],2),round(P[t][i]['O2'],2)))
        k='same' if len(om)<=1 else 'multi'; a[k]+=1; mx[k]=max(mx[k],abs(l[-1]))
    print(lab,a,'largest defects',mx)
TREE={}
def run1(P,l):
    done=TREE['d']
    def chain(t,q):
        o=[(t,q)]
        while done[t] is not None: t,q=done[t]; o.append((t,q))
        return o
    t,u=l[0],l[1]; q=dict(kap=l[2],O1=l[3],O2=l[4]); cover={}
    a,c=chain(t,q),chain(u,q); ra=[x[0] for x in a]; com=next(x for x in [x[0] for x in c] if x in ra); ia=ra.index(com); ic=[x[0] for x in c].index(com)
    for ch,i in ((a,ia),(c,ic)):
        for k in range(i): r,q1=ch[k]; cover.setdefault(r,[]).append((q1,done[r][1]))
    cover.setdefault(com,[]).append((a[ia][1],c[ic][1])); return done,cover
R,l=t6.ring_rows(); rootsall=('L15','L17','L19','L21','L23','L26','L30','L36','L45')
P=paths([t for t in S1 if os.path.exists(os.path.join(data,t+'.jsonl'))]+t6.have(t6.COLD+t6.DS),kmax=1e-3,xmax=t6.XC)
d={}
for root in rootsall: d.update(tree({t:P[t] for t in P if t==root or (t not in d and t not in rootsall)},root))
TREE['d']=d
kinds(P,None,[x for x in l if x[4]==0],None,'one spin'); kinds(P,None,[x for x in l if x[4]!=0],None,'two spins')
S,ls=t6.sat_rows(); P=paths(t6.have(t6.SAT+t6.SDS),kmax=1e-3,xmax=t6.XC); TREE['d']=tree(P,'S11'); kinds(P,None,ls,None,'Saturns')
