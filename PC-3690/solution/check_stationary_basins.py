"""Match every stationary search endpoint and check the negative-curvature samples."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.linalg import expm

from ambient import bounds,chol
from check_haar_local import verify_start
from check_stationary_neighborhood import ball_metric
from check_three_descents import amat,detone,trace
from ewald import energy
from optimize import FRAME,normal_eval
from reduce_search import match_d
from stationary_basin_search import DATA, OUT, full_jet


def load(p):
    return json.loads(p.read_text())


def centers():
    b=np.eye(5,dtype=int)
    for i in range(4):
        b[i+1,i]=-1
    b[:,4]=[0,0,0,1,1]
    d=amat((b.T@b).tolist())/arb(4).root(5)
    return {'D5':d,'D5dual':d.inv()}


def distance(raw, transform, center):
    assert detone(transform)
    h=ball_metric(raw)
    chol(h)
    u=amat(transform)
    g=u.transpose()*h*u
    excess=trace(center.inv()*g+g.inv()*center)-10
    return bounds(max(arb(0),excess.upper()).sqrt())[1]


def curv_samples(rec,proof):
    h=np.asarray(rec['stationary_H'])
    h=(h+h.T)/2
    h=h/np.linalg.det(h)**.2
    r=proof['radius']
    s=np.array(proof['S_numerator'],dtype=float)/proof['denominator']
    assert np.array_equal(s,s.T) and np.trace(s)==0 and 0<r<=1/32
    a=np.einsum('ij,aij->a',s,FRAME)
    root=np.linalg.cholesky(h).T
    rng=np.random.default_rng(np.random.SeedSequence([3690,91,rec['index']]))
    test=[]
    for amt in (0.,.98,-.91):
        z=rng.normal(size=14)
        shift=np.einsum('a,aij->ij',z,FRAME)
        shift*=amt*r/np.linalg.norm(shift,2)
        w=expm(shift/2)@root
        eps=4.e-5
        plus=normal_eval(eps*a,w,'E3',5.5,14.5)[1]
        minus=normal_eval(-eps*a,w,'E3',5.5,14.5)[1]
        v=float((plus-minus)@a/(2*eps))
        assert proof['enclosures'][-1][1]-1.e-5 <= v <= proof['upper']+1.e-5, (
            rec['index'], amt, v, proof['enclosures'][-1])
        assert v<0
        test.append(v)
    return test


def run(count,regions):
    ctx.prec=176
    source=load(DATA/'haar_local/seed_1/starts.json')
    ids=sorted(np.random.default_rng(3690037).permutation(source['count'])[:count])
    c=centers();matched=Counter();stops=Counter();newton=Counter();indices=Counter()
    distances=[];direct=[];energy_errors=[];gradient=[];critical=[];radii=[];upper=[]
    sign_samples=[];individual=[]
    checked_gradients=[];spectrum_changes=[]
    for idx in ids:
        idx=int(idx)
        row=source['rows'][idx]
        rec=load(OUT/f'start_{idx:04d}.json')
        assert (rec['index'],rec['original_proposal'])==(row['index'],row['proposal'])
        verify_start(row)
        l=np.array(rec['eigenvalues'])
        assert np.all(np.diff(l)>=0) and np.min(np.abs(l))>1.e-5
        k=int((l<0).sum());indices[k]+=1
        if regions:
            _,g,m=full_jet(np.asarray(rec['stationary_H']),5.65,15.)
            fresh=np.linalg.eigvalsh(m)
            assert int((fresh<0).sum())==k
            spectrum_changes.append(float(np.max(abs(fresh-l))))
            checked_gradients.append(float(np.linalg.norm(g)))
        assert [v['sign'] for v in rec['descents']]==([-1,1] if k else [0])
        newton[rec['fine']['stop']]+=1
        critical.append(rec['fine_gradient_norm'])
        if not k:
            h=np.array(rec['stationary_H'])
            candidates=[(key,match_d(h,key=='D5dual')[0]) for key in c]
            found=[(key,u) for key,u in candidates if u is not None]
            assert len(found)==1
            key,u=found[0]
            d=distance(h.tolist(),u.tolist(),c[key]);assert d<1.e-6
            direct.append([idx,key,d,u.tolist()])
        elif regions:
            proof=load(OUT/'neighborhoods'/f'start_{idx:04d}.json')
            assert proof['metric']==rec['stationary_H'] and proof['index']==idx
            assert proof['upper']==proof['enclosures'][-1][2]<0
            assert proof['radius']==proof['enclosures'][-1][0]>0
            sign_samples.append(curv_samples(rec,proof))
            radii.append(proof['radius']);upper.append(proof['upper'])
        for v in rec['descents']:
            tag=v['match']['orbit']
            assert tag in c and detone(v['minkowski'])
            dist=distance(v['H'],v['match']['change'],c[tag])
            assert dist<1.e-6
            distances.append(dist);matched[tag]+=1
            stops[v['fine']['stop']]+=1
            gradient.append(v['fine']['norm'])
            diff=abs(float(energy(np.asarray(v['H']),5.9,15.)[1])-v['fine']['value'])
            energy_errors.append(diff)
            individual.append([idx,v['sign'],tag,dist])
    result=dict(starts=count,search_stops=newton,search_gradient_max=max(critical),
                numerical_indices=indices,descents=len(individual),orbits=matched,
                descent_stops=stops,descent_gradient_max=max(gradient),max_distance=max(distances),
                finer_value_discrepancy=max(energy_errors),direct_positive_candidates=direct,
                regions=len(radii),matches=individual)
    if regions:
        assert len(radii)+len(direct)==count
        result.update(smallest_radius=min(radii),radii=Counter(radii),
                      largest_curvature_upper=max(upper),finite_difference_points=3*len(radii),
                      largest_sample_curvature=float(np.max(sign_samples)),
                      content_weight_gradient_max=max(checked_gradients),
                      content_weight_spectrum_change_max=max(spectrum_changes))
    out=OUT/('complete.json' if regions else 'endpoints.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    print({k:v for k,v in result.items() if k not in ('matches','direct_positive_candidates')},flush=True)


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--count',type=int,default=128)
    p.add_argument('--regions',action='store_true')
    a=p.parse_args()
    run(a.count,a.regions)
