"""Check full-space constrained endpoints by principal blocks and directed point values."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import product
import json
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.linalg import eigvalsh
from scipy.optimize import nnls

from ambient import bounds
from distance_search import DGRAM, RADIUS
from ewald import energy
from flat_support import DATA
from optimize import FRAME, normal_eval
from reduce_search import match_d
from validated_value import evaluate_ball, input_ball


@lru_cache(None)
def root_lattice(key):
    raw=np.array(key,dtype=np.int64).reshape(5,5)
    mat=sp.Matrix(raw)
    if mat.det()!=4:return False
    u,_=match_d(raw*4.**(-.2),False)
    if u is None:return False
    u=sp.Matrix(u)
    assert abs(u.det())==1 and u.T*mat*u==sp.Matrix(DGRAM)
    return True


def principal_blocks(h,rho):
    """Enumerate by necessary entry intervals and positive principal submatrices."""
    ans=[]
    for du,B in enumerate([h*4.**.2,np.linalg.inv(h)*4.**.2]):
        fac=np.sqrt(.8)*rho
        low=np.exp(-fac)*B
        high=np.exp(fac)*B
        center=(low+high)/2
        radii=np.sinh(fac)*np.sqrt(np.outer(np.diag(B),np.diag(B)))
        L=np.ceil(center-radii-1.e-9).astype(int)
        U=np.floor(center+radii+1.e-9).astype(int)
        G=np.zeros((5,5),int)
        def walk(i):
            for d in range(max(2,2*((L[i,i]+1)//2)),U[i,i]+1,2):
                G[i,i]=d
                for off in product(*(range(L[j,i],U[j,i]+1) for j in range(i))):
                    G[i,:i]=G[:i,i]=off
                    sub=np.s_[:i+1,:i+1]
                    # In dimension zero the determinant-one normalization is deferred.
                    if min(np.linalg.eigvalsh(G[sub]-low[sub])[0],
                           np.linalg.eigvalsh(high[sub]-G[sub])[0]) < -1.e-8:continue
                    if i<4:
                        walk(i+1)
                    elif round(np.linalg.det(G))==4:
                        d0=float(np.linalg.norm(np.log(eigvalsh(G,B))))
                        if d0<=rho+1.e-9 and root_lattice(tuple(G.flat)):
                            P=G.copy()*4.**(-.2)
                            ans.append((du,G.copy(),np.linalg.inv(P) if du else P,d0))
        walk(0)
    return ans


def exact_center(h):
    M=sp.Matrix([[sp.Rational(float(x)) for x in row] for row in h])
    return (M+M.T)/2


def audit(name):
    base=DATA/f'distance_{name.lower()}'
    retry=DATA/(base.name+'_retry')
    orig=sorted(base.glob(f'{name}_*.json'))
    revised={p.name:p for p in retry.glob(f'{name}_*.json')}
    records=[];best={};statuses=Counter()
    for path in orig:
        rec=json.loads(revised.get(path.name,path).read_text())
        raw=np.array(rec['H']);h=(raw+raw.T)/2;h/=np.linalg.det(h)**.2
        counts=Counter(q['status'] for q in rec['rounds']);statuses.update(counts)
        assert rec['rounds'][-1]['fine'] and rec['rounds'][-1]['length']<.002 and rec['rounds'][-1]['success']
        near=principal_blocks(h,RADIUS+.015)
        orig_ids=sorted((c['dual'],tuple(np.array(c['gram']).flat)) for c in rec['near'])
        assert orig_ids==sorted((du,tuple(m.flat)) for du,m,_,_ in near)
        assert near and min(v[3] for v in near)>RADIUS-1.e-6
        V=np.linalg.cholesky(h).T;W=np.linalg.inv(V)
        _,g,_=normal_eval(np.zeros(14),V,name,5.5,14)
        dg=[]
        for _,_,P,d in near:
            if abs(d-RADIUS)>1.e-5:continue
            a,E=np.linalg.eigh(W.T@P@W)
            dg.append(-2*np.einsum('ij,kij->k',(E*np.log(a))@E.T,FRAME))
        assert dg
        co,res=nnls(np.array(dg).T,g)
        key=round(rec['value'],6)
        v=dict(seed=rec['seed'],cluster=key,value=rec['value'],distance=min(t[3] for t in near),
               centers=len(near),multiplier=co.tolist(),projected_gradient=res,iterations=rec['rounds'][-1]['steps'])
        records.append(v)
        if key not in best or rec['value']<best[key]['value']:best[key]=rec
    checks=[]
    for key,r in sorted(best.items()):
        h=np.array(r['H']);C=exact_center(h);vals,ct=evaluate_ball(input_ball(C),16,6.5)
        ref=vals[2 if name=='Wilson' else 1]
        lo,hi=map(float,bounds(ref))
        # An independent reduced-pair evaluation, before rational interval normalization.
        h=(h+h.T)/2;h/=np.linalg.det(h)**.2
        alt=float(energy(h,6.5,16)[2 if name=='Wilson' else 1])
        assert lo<=alt<=hi
        members=[v for v in records if v['cluster']==key]
        checks.append(dict(cluster=key,count=len(members),representative=r['seed'],directed=[lo,hi],gauss=alt,
                           max_projected_gradient=max(v['projected_gradient'] for v in members)))
    result=dict(objective=name,original_starts=len(orig),retried=list(revised),final_step_statuses=dict(statuses),
                min_dist=min(v['distance'] for v in records),max_dist=max(v['distance'] for v in records),
                minimum_trial_feasibility=min(q['minimum_constraint'] for p in orig for q in json.loads(revised.get(p.name,p).read_text())['rounds']),
                clusters=checks,endpoints=records)
    (DATA/f'distance_checked_{name}.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    print({k:v for k,v in result.items() if k!='endpoints'},flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--objective',choices=['Wilson','E3'],default='Wilson')
    audit(p.parse_args().objective)
