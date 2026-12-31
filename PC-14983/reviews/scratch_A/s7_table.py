# test of (2.8), of the above/below table and of "above stays above" on true connections found numerically (d=0 polynomial fields, e NOT small)
import numpy as np, sys, os
sys.path.insert(0,'reviews/scratch_A')
from flow import *
from multiprocessing import Pool
pert=np.zeros(1)
def endlabel(sep,c,l,e,dat,sg=1,rec=False):
    G,H,S,ro,si=dat
    X,Y=start(*sep,c,l,e,dat)
    out=np.zeros((60000 if rec else 1,2))
    code,Xe,Ye,m=integrate(X,Y,G,H,S,pert,sg,20.0,1000.0,1e-9,rec,out)
    if code==1:
        cc=Ye/Xe**2 if abs(Xe)>1e-9 else np.inf
        k=int(np.argmin(np.abs(c-cc)))
        lab='inf%s%d'%('+' if Xe>0 else '-',k+1)
        if abs(cc-c[k])>0.25*min(np.diff(c)): lab='inf?'
    else: lab='bounded'
    return lab,out[:m]
def job(seed):
    rng=np.random.default_rng(seed)
    res=[]
    for _ in range(60):
        c=np.sort(rng.uniform(-1.5,1.5,3))
        if min(np.diff(c))>0.4: break
    else: return res
    l=rng.uniform(0.7,3,3)
    es=[]
    for _ in range(6000):
        scale=10**rng.uniform(-1,1.3)
        e0=rng.normal(size=3)*scale
        if index_ok(c,l,e0) is not None: es.append(e0)
        if len(es)>=24: break
    if len(es)<2: return res
    labs=[[endlabel(sep,c,l,e,index_ok(c,l,e))[0] for sep in OUT] for e in es]
    for si_,sep in enumerate(OUT):
        prs=[(a,b) for a in range(len(es)) for b in range(a) if labs[a][si_]!=labs[b][si_]]
        rng.shuffle(prs)
        for a,b in prs[:3]:
            e0,e1=es[a],es[b]
            par=lambda t:(1-t)*e0+t*e1
            lo,hi=0.0,1.0; la,lb=labs[a][si_],labs[b][si_]; good=True
            for it in range(48):
                mid=(lo+hi)/2; d=index_ok(c,l,par(mid))
                if d is None: good=False;break
                L=endlabel(sep,c,l,par(mid),d)[0]
                if L==la: lo=mid
                else: hi=mid
            if not good: continue
            e=par(lo); d=index_ok(c,l,e)
            if d is None: continue
            _,tr=endlabel(sep,c,l,e,d,rec=True)
            dp=np.hypot(tr[:,0],tr[:,1]); dq=np.hypot(tr[:,0]-1,tr[:,1])
            own=dp if sep[0]=='p' else dq
            i0=np.argmax(own>0.05)
            dp2=dp.copy();dq2=dq.copy();dp2[:i0]=9;dq2[:i0]=9
            pt='p' if dp2.min()<dq2.min() else 'q'
            dd=dp2 if pt=='p' else dq2
            im=int(np.argmin(dd)); rm=dd[im]
            if rm>0.03: res.append(('noclose',seed,sep,float(rm),la,lb)); continue
            tgt=max(4*rm,0.004)
            ia=im
            while ia>i0 and dd[ia]<tgt: ia-=1
            x=tr[ia,0]-(0 if pt=='p' else 1); y=tr[ia,1]
            side='R' if x>0 else 'L'
            cc=tr[ia,1]/(tr[ia,0]*(tr[ia,0]-1))
            roots=d[3] if pt=='p' else d[4]
            j=int(np.argmin(np.abs(roots-cc)))+1
            conf=abs(roots[j-1]-cc)/min(np.diff(roots))
            res.append(('conn',seed,sep,(pt,side,j),float(rm),float(conf),e,c,l,roots))
    return res
def above(pt,side,j,i,c,ro,si):
    if pt=='p': return (ro[j-1]<c[i]) if side=='R' else (ro[j-1]>c[i])
    return (si[j-1]>c[i]) if side=='R' else (si[j-1]<c[i])
if __name__=='__main__':
    n=int(sys.argv[1]); off=int(sys.argv[2]) if len(sys.argv)>2 else 0
    job(0)
    with Pool(90) as p: R=p.map(job,range(off,off+n),chunksize=1)
    R=[r for q in R for r in q]
    con=[r for r in R if r[0]=='conn']; no=[r for r in R if r[0]=='noclose']
    print('label changes resolved to a connection:',len(con),' unresolved (closest approach>0.03):',len(no)); print('   unresolved: involving the label inf? :',sum('inf?' in (r[4],r[5]) for r in no),'; bounded<->inf :',[(r[1],r[2],round(r[3],3),r[4],r[5]) for r in no if 'inf?' not in (r[4],r[5])])
    viol=0; badinc=0; types={}; lowconf=0
    for r in con:
        _,seed,s,t,rm,conf,e,c,l,_=r
        if conf>0.25: lowconf+=1; continue
        d=index_ok(c,l,e)
        if t not in INC: badinc+=1; print('ends in a non-incoming separatrix',r[:6]); continue
        sg=tuple(int(np.sign(v)) if abs(v)>1e-6*np.max(np.abs(e)) else 0 for v in e)
        for i in range(3):
            a0=above(*s,i,c,d[3],d[4]); a1=above(*t,i,c,d[3],d[4])
            if abs(e[i])<1e-6*np.max(np.abs(e)): continue
            if (e[i]>0 and a0 and not a1) or (e[i]<0 and (not a0) and a1): viol+=1; print('VIOLATION',seed,s,t,'i',i+1,'e',e,rm,conf)
        types.setdefault((''.join(s[1:2])+str(s[2])+s[0],''.join(t[1:2])+str(t[2])+t[0]),[]).append(sg)
    print('low confidence identifications skipped:',lowconf,' ends at non incoming:',badinc,' violations of "above stays above":',viol)
    for k in sorted(types): print(k,len(types[k]),'sign patterns',sorted(set(types[k])))
