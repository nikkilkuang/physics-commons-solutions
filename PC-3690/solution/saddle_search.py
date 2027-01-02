"""Unrestricted deterministic descents from negative Hessian eigendirections."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.linalg import expm

from lines import DATA
from optimize import FRAME, normal_eval, minimize, integer_reduce
from reduce_search import match_d, minkowski


def jobs():
    saved=[json.loads(s) for s in (DATA/'stratum_hessians.jsonl').read_text().splitlines()]
    unique={}
    for obj in ('E3','Wilson'):
        for r in saved:
            if r['objective']==obj and r['numerical_negative']>0:
                key=(obj,round(r['value'],5))
                if key not in unique or r['gradnorm']<unique[key]['gradnorm']:
                    unique[key]=r
    return list(sorted(unique.values(),key=lambda r:(r['objective'],r['value'])))


def three_jobs():
    from critical_three_certificates import coordinate
    from critical_three_cover import OUT, read
    result=[]
    for objective in ('E3','Wilson'):
        data=json.loads((OUT/f'orbits_{objective}.json').read_text())
        points={tuple(p['ref']):p for p in data['points']}
        for ref in data['representatives']:
            if not isinstance(ref[0],str):
                continue
            point=points[tuple(ref)]
            record=read(DATA/point['file'])
            center=np.asarray(point['box']).mean(axis=0).tolist()
            raw=coordinate(*ref[:3]).metric([center,center])
            H=np.array([[float(raw[i,j].mid()) for j in range(5)] for i in range(5)])
            H=integer_reduce(H)[0]
            result.append(dict(H=H.tolist(),tag=ref,objective=objective,
                               value=sum(point['value'])/2,certified_index=point['full'],
                               eigenvalues=record['hessian']['numerical_eigenvalues'],
                               error=record['hessian']['operator_error']))
    assert len(result)==12
    return result


def run_i(job):
    idx,r=job
    h=np.array(r['H']);obj=r['objective']
    root=np.linalg.cholesky(h).T
    mat=[]
    for j in range(14):
        t=np.zeros(14);t[j]=.00016
        g=normal_eval(t,root,obj,4.6,12)[1]
        z=normal_eval(-t,root,obj,4.6,12)[1]
        mat.append((g-z)/(.00032))
    mat=np.array(mat)
    eig,directions=np.linalg.eigh((mat+mat.T)/2)
    assert np.max(abs(eig-r['eigenvalues']))<r.get('error',0.)+.0001
    if 'certified_index' in r:
        assert (eig<0).sum()==r['certified_index']
    rng=np.random.default_rng(np.random.SeedSequence([3690,20,idx]))
    neg=directions[:,eig<0]
    tests=[(f'eig{j}',neg[:,j]) for j in range(neg.shape[1])]
    for j in range(6):
        v=neg@rng.normal(size=neg.shape[1])
        tests.append((f'mix{j}',v/np.linalg.norm(v)))
    out=[]
    for label,d in tests:
        for sign in [-1,1]:
            noise=rng.normal(size=14);noise*=.0025/np.linalg.norm(noise)
            perturb=.1*sign*d+noise
            start=root.T@expm(np.einsum('k,kij->ij',perturb,FRAME))@root
            end,coarse=minimize(integer_reduce(start)[0],obj,3.4,9,100,8e-5)
            end,fine=minimize(integer_reduce(end)[0],obj,4.9,13,65,5e-7)
            name=None;basis=None;dist=None
            for dual in (False,True):
                basis,dist=match_d(end,dual)
                if basis is not None:
                    name='D5dual' if dual else 'D5';break
            out.append(dict(start_id=idx,tag=r['tag'],objective=obj,start_value=r['value'],
                            direction=label,sign=sign,perturbation=perturb.tolist(),initial_H=start.tolist(),
                            initial_U=minkowski(start).tolist(),H=end.tolist(),endpoint_U=minkowski(end).tolist(),
                            coarse=coarse,fine=fine,match=name,U=None if basis is None else basis.tolist(),distance=dist))
    return out


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--jobs',type=int,default=4);ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--three',action='store_true')
    a=ap.parse_args()
    starts=three_jobs() if a.three else jobs()
    with ProcessPoolExecutor(a.jobs) as pool,a.out.open('w',buffering=1) as dest:
        for group in pool.map(run_i,enumerate(starts,1000 if a.three else 0)):
            for r in group:dest.write(json.dumps(r)+'\n')
            print(group[0]['start_id'],group[0]['tag'],group[0]['objective'],len(group),
                  sum(r['match'] is None for r in group),flush=True)
