# (written by an AI reviewer of Part II)
# Random test of Lemma 12.3: N_J<=N_*, exact relation sum_{corners}2/deg - arcs = -N_*  (i.e. V_i-E=chi-2), arcs<=3N_*, V_i<=2N_*, limit set covered by J
import numpy as np, time, sys
from cover_groups import *
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def random_config(Ns,r0,gapmin):
    n=Ns+2*r0; rad=np.exp(rng.uniform(-1.5,0.5,n)); gap=np.exp(rng.uniform(np.log(gapmin),0.7,n)); x=0; D=[]
    for i in range(n):
        x+=gap[i]+rad[i]; D.append((float(x),float(rad[i]))); x+=rad[i]
    p=rng.permutation(n); D=[D[i] for i in p]
    mir=D[:Ns]; pr=[(D[Ns+2*i],D[Ns+2*i+1],float(np.exp(rng.uniform(-2.5,2.5)))) for i in range(r0)]
    return mir,pr
def corners(S):
    """walk along the graph of u ; return N_J, arcs, list of (corner point, degree)"""
    comp=S.J(); r2=S.k; e=S.e; out=[]; arcs=0
    for a,b in comp:
        pos=a
        while True:
            d=1e-9*(1+abs(pos)); f=r2-(pos+d-e)**2; j=int(np.argmax(f))
            if f[j]<=0: break
            arcs+=1
            de=e-e[j]; num=(r2[j]-r2)+(e**2-e[j]**2)
            with np.errstate(divide='ignore',invalid='ignore'): xc=num/(2*de)
            cand=xc[(de>1e-13)&(xc>pos+2*d)]; end=e[j]+np.sqrt(r2[j])
            nx=min(cand.min() if len(cand) else np.inf,end)
            if nx>=end-1e-12: break
            y2=r2[j]-(nx-e[j])**2
            deg=1+int((np.abs(r2-(nx-e)**2-y2)<1e-7*(1+y2)).sum())   # +1 for e=inf
            out.append((nx,np.sqrt(y2),deg)); pos=nx
    return len(comp),arcs,out
stat={}; degs={}
t0=time.time(); bad=0; cnt=0; mincover=np.inf; maxratio=0
while time.time()-t0<30:
    Ns,r0=[(1,1),(2,1),(1,2),(3,0),(3,1),(2,2),(1,3)][rng.integers(7)]
    mir,pr=random_config(Ns,r0,0.05)
    S=Surf(mir,pr,eps=1e-6)
    if len(S.e)>150000: continue
    N=S.Nstar; nJ,arcs,cor=corners(S); comp=S.J()
    Vi=sum(2/d for _,_,d in cor); rel=Vi-arcs+N
    for _,_,d in cor: degs[d]=degs.get(d,0)+1
    deep=S.e[S.k<1e-5]; marg=np.full(len(deep),-np.inf)
    for u,v in comp: marg=np.maximum(marg,np.minimum(deep-u,v-deep))
    if len(deep): mincover=min(mincover,marg.min())
    ok=(nJ<=N) and abs(rel)<1e-9 and arcs<=3*N and Vi<=2*N and min([3]+[d for _,_,d in cor])>=3 and (len(deep)==0 or marg.min()>0)
    key=(Ns,r0); d=stat.setdefault(key,{}); d[(nJ,arcs)]=d.get((nJ,arcs),0)+1
    cnt+=1
    if not ok:
        bad+=1
        if bad<8: print("VIOLATION?",key,"N*",N,"N_J",nJ,"arcs",arcs,"corners",cor,"rel",rel,mir,pr, marg.min() if len(deep) else None)
print("configs",cnt,"bad",bad,"min margin of deep e's inside J",mincover,"degrees",degs)
for k in sorted(stat): print("N_sigma,r0=",k,"N*=",k[0]+2*k[1],"(N_J,arcs):count",dict(sorted(stat[k].items())))
