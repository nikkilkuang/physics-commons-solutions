"""Necessary rank-five product inequalities with both shortest directions prescribed."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import lru_cache
import json
from time import perf_counter

import highspy as hp
import numpy as np
from scipy.sparse import csr_matrix

from chart_intersection import base
from chart_lenses import data
from check_simultaneous_charts import FOLDER
from joint_chart_relax import canon


A=39/32
CAP=49/25


@lru_cache(8)
def chart_data(s,t,i):
    tag=s+'_'+t
    rows=json.loads((FOLDER/(tag+'_1521-1024.json')).read_text())['survivors']
    W=np.array(rows[i]['basis'],np.int64)
    P,Q,V,Z,M,_=data((s,t),W)
    banks=[]
    for bank,g in [(canon(np.concatenate((base(s)[4],Z))),M),
                   (canon(np.concatenate((base(t)[4]@W,V))),np.linalg.inv(M))]:
        banks.append(bank[np.argsort(((bank@g)*bank).sum(1))])
    return V,Z,banks


def proposal(s,t,i,mark,rounds,bits=45,refine=None):
    V,Z,uv=chart_data(s,t,i);x=np.array(mark['x']);y=np.array(mark['y'])
    R=(V@x)**2;S=(Z@y)**2
    n,m=len(V),len(Z);nm=n*m
    a=(uv[0]@V.T)**2-R;b=(uv[1]@Z.T)**2-S
    basis=np.einsum('ij,ik,jl->klij',V@Z.T,V,Z).reshape(25,nm)
    h=hp.Highs();h.setOptionValue('threads',1);h.setOptionValue('output_flag',False)
    h.setOptionValue('solver','simplex')
    h.addVars(nm+1,np.r_[np.zeros(nm),-1.e5],np.r_[np.full(nm,1/(A*A)),1.])
    h.changeColCost(nm,-1.)
    eq=csr_matrix(np.column_stack((basis,np.zeros(25))))
    ident=np.eye(5).ravel()
    h.addRows(25,ident,ident,eq.nnz,eq.indptr,eq.indices,eq.data)
    seen=set();labels=[];scales=[];rows=[];const=[]
    def push(tag,U,c=0):
        key=str(tag)
        if key in seen:return
        seen.add(key)
        u=np.broadcast_to(U,(n,m)).ravel()
        if c==0 and not np.any(u):return
        scale=max(1.,abs(c),np.max(np.abs(u)))
        labels.append(tag);scales.append(scale)
        rows.append(np.r_[u/scale,-1.]);const.append(-c/scale)
    p=R[:,None]*S
    push(['lower'] ,p,-A*A);push(['upper'],-p,CAP)
    push(['trace',0],-S[None,:],5);push(['trace',1],-R[:,None],5)
    for j in range(m):
        D=(V@Z[j])**2
        T=np.zeros((n,m));T[:,j]=D
        push(['lev',1,j],-T,1)
    for j in range(n):
        D=(Z@V[j])**2
        T=np.zeros((n,m));T[j,:]=D
        push(['lev',0,j],-T,1)
    def cond(side,k,j):
        T=np.zeros((n,m))
        if side==0:T[:,j]=a[k]
        else:T[j,:]=b[k]
        push(['cmp',side,uv[side][k].tolist(),j],T)
    for k in range(8):
        for j in range(m):cond(0,k,j)
        for j in range(n):cond(1,k,j)
    # Universal positivity (G[y])H >= y y^t and (H[x])G >= x x^t.
    def marked(side,u):
        if side==0:push(['mark',0,u.tolist()],((V@u)**2)[:,None]*S,-int(u@y)**2)
        else:push(['mark',1,u.tolist()],R[:,None]*((Z@u)**2),-int(u@x)**2)
    for k in range(10):
        marked(0,uv[0][k]);marked(1,uv[1][k])
    if refine is not None:refine.initialize(push)
    sent=0
    for it in range(rounds):
        K=csr_matrix(np.array(rows[sent:]));cnt=K.shape[0]
        if not cnt:break
        h.addRows(cnt,np.array(const[sent:]),np.full(cnt,hp.kHighsInf),K.nnz,K.indptr,K.indices,K.data)
        sent=len(rows)
        h.run()
        if h.getModelStatus()!=hp.HighsModelStatus.kOptimal:
            return dict(status='solver',message=str(h.getModelStatus()),iterations=it+1)
        sol=h.getSolution()
        vals=np.array(sol.col_value);g=vals[:-1].reshape(n,m);slack=vals[-1]
        if slack< -1.e-8:
            nu=np.array(sol.row_dual[:25]);wt=np.array(sol.row_dual[25:])/np.array(scales)
            un=2**bits
            ids=np.flatnonzero(wt>(1.e-14 if bits==45 else 0.))
            return dict(status='excluded',margin=slack,iterations=it+1,rows=sent,
                        weights=[[labels[k],int(round(wt[k]*un))] for k in ids if round(wt[k]*un)>0],
                        equalities=[int(round(float(v)*un)) for v in nu],bits=bits)
        # Test each length comparison on each opposite ray.
        for side,viol in enumerate((a@g,b@g.T)):
            for flat in np.argsort(viol.ravel())[:14]:
                k,j=divmod(int(flat),viol.shape[1])
                if viol[k,j]>=-1.e-7:break
                cond(side,k,j)
        M=V.T@((g@S)[:,None]*V);N=Z.T@((g.T@R)[:,None]*Z)
        for side,X in enumerate((M-np.outer(y,y),N-np.outer(x,x))):
            e,T=np.linalg.eigh(X)
            for val,w in zip(e,T.T):
                if val>=-1.e-6:break
                u=np.rint(16384*w).astype(np.int64)
                marked(side,u)
        ga=a[:70]@g@b[:70].T
        for f in np.argsort(ga.ravel())[:8]:
            k,j=divmod(int(f),ga.shape[1])
            if ga[k,j]>=-1.e-7:break
            push(['both',uv[0][k].tolist(),uv[1][j].tolist()],a[k,:,None]*b[j])
        if refine is not None:refine.update(push,g,it)
        if len(rows)==sent:
            return dict(status='relaxed',iterations=it+1,rows=sent,margin=slack,
                        det=[np.linalg.det(M),np.linalg.det(N)],p=float(R@g@S))
    return dict(status='limit',iterations=rounds,rows=sent,margin=slack,p=float(R@g@S))


def case(task):
    s,t,i,j,mark,rounds,bits=task
    return i,j,proposal(s,t,i,mark,rounds,bits)


if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('pair',nargs=2)
    pa.add_argument('--repair',action='store_true');pa.add_argument('--ids',nargs='*',type=int);pa.add_argument('--cap',type=int)
    pa.add_argument('--rounds',type=int,default=32);pa.add_argument('--jobs',type=int,default=1)
    a=pa.parse_args();s,t=a.pair;tag=s+'_'+t
    marks=json.loads((FOLDER/(tag+'_marks.json')).read_text());out=FOLDER/(tag+'_marked_product')
    out.mkdir(exist_ok=True);start=perf_counter()
    repair=set()
    if a.repair:
        checked=json.loads((FOLDER/(tag+'_marked_check.json')).read_text())
        repair={(i,k) for i,r in checked['cases'].items() for k in r['uncertified']}
    work=[(s,t,int(i),j,row,a.rounds,72 if a.repair else 45) for i,d in marks.items() if a.ids is None or int(i) in a.ids
          for j,row in enumerate(d['reps']) if (i,j) in repair or not (out/f'{i}_{j}.json').exists()]
    if a.cap is not None:work=work[:a.cap]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(case,w) for w in work]):
            i,j,r=f.result();p=out/f'{i}_{j}.json';tmp=p.with_suffix('.part')
            tmp.write_text(json.dumps(r,separators=(',',':'))+'\n');tmp.replace(p)
            print(i,j,r['status'],r.get('margin'),r['iterations'],round(perf_counter()-start,2),flush=True)
