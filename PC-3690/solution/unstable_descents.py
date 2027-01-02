"""Search both signs of mixed unstable directions with the integer-content evaluator."""
from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
from time import perf_counter

from flint import ctx
import numpy as np

from check_stationary_basins import centers, distance
from check_three_descents import detone
from ewald import energy, generic
from optimize import normal_eval
from stationary_basin_search import DATA, endpoint, full_jet, retract

SOURCE=DATA/'stationary_basin_search'
OUT=DATA/'unstable_descents'


def read(path):
    return json.loads(path.read_text())


def selected():
    return sorted(int(f.stem.split('_')[1]) for f in (SOURCE/'neighborhoods').glob('start_*.json'))


def run(idx):
    source=read(SOURCE/f'start_{idx:04d}.json')
    proof=read(SOURCE/'neighborhoods'/f'start_{idx:04d}.json')
    assert proof['metric']==source['stationary_H'] and proof['upper']<0
    h=np.array(source['stationary_H'])
    _,_,m=full_jet(h,4.85,12.8)
    ev,u=np.linalg.eigh(m)
    unstable=u[:,ev< -1.e-4]
    assert unstable.shape[1]>0
    rng=np.random.default_rng(np.random.SeedSequence([3690,89,idx]))
    random_vector=rng.normal(size=14)
    inside=unstable@(unstable.T@random_vector)
    outside=random_vector-inside
    # Projection of a fixed vector makes the choice independent of signs and
    # bases in degenerate eigenspaces. A small generic part breaks exact symmetry.
    direction=.25*inside/np.linalg.norm(inside)
    if np.linalg.norm(outside)>1.e-12:
        direction+=.0125*outside/np.linalg.norm(outside)
    values=[]
    for sign in (-1,1):
        start=retract(h,sign*direction)
        values.append(dict(sign=sign,start=start.tolist(),**endpoint(start)))
    result=dict(index=idx,negative=unstable.shape[1],direction=direction.tolist(),
                initial_curvature=float(direction@m@direction),values=values)
    target=OUT/f'start_{idx:04d}.json'
    temp=target.with_suffix('.partial')
    temp.write_text(json.dumps(result,separators=(',',':'))+'\n');temp.replace(target)
    return idx,[q['match'] and q['match']['orbit'] for q in values]


def join(ids):
    ctx.prec=184
    d=centers();labels=Counter();stops=Counter();changes=Counter()
    distances=[];errors=[];steps=[];curvature=[];results=[]
    for idx in ids:
        r=read(OUT/f'start_{idx:04d}.json')
        s=read(SOURCE/f'start_{idx:04d}.json')
        g=np.array(s['stationary_H']);direction=np.array(r['direction'])
        assert r['index']==idx and [v['sign'] for v in r['values']]==[-1,1]
        assert abs(np.linalg.norm(direction)-np.hypot(.25,.0125))<1.e-10
        assert r['initial_curvature']<0
        curvature.append(r['initial_curvature'])
        old=[v['match']['orbit'] for v in s['descents']]
        new=[]
        for row in r['values']:
            assert np.max(np.abs(np.asarray(row['start'])-retract(g,row['sign']*direction)))<2.e-10
            assert detone(row['minkowski'])
            match=row['match']
            tag=match['orbit'];assert tag in d
            val=distance(row['H'],match['change'],d[tag])
            assert val<1.e-6
            err=abs(energy(np.array(row['H']),5.9,15.)[1]-row['fine']['value'])
            assert err<1.e-5
            new.append(tag);labels[tag]+=1;stops[row['fine']['stop']]+=1
            errors.append(float(err));distances.append(val);steps.append(row['fine']['norm'])
            results.append([idx,row['sign'],tag,val,float(err)])
        changes['different_multiset' if sorted(new)!=sorted(old) else 'same_multiset']+=1
    result=dict(points=len(ids),descents=len(distances),orbits=labels,stops=stops,
                maximum_distance=max(distances),maximum_energy_difference=max(errors),
                maximum_fine_gradient=max(steps),initial_max_second_variation=max(curvature),
                comparisons=changes,paths=results)
    (OUT/'complete.json').write_text(json.dumps(result,indent=2)+'\n')
    print({k:v for k,v in result.items() if k!='paths'},flush=True)


def benchmark():
    h=generic()
    unit=np.linalg.cholesky(h).T
    functions=[('full_second_variation',lambda:full_jet(h,4.85,12.8)),
               ('coarse_gradient',lambda:normal_eval(np.zeros(14),unit,'E3',3.6,9.5)),
               ('fine_gradient',lambda:normal_eval(np.zeros(14),unit,'E3',5.1,13.5))]
    results={}
    for name,fn in functions:
        fn()
        times=[]
        for _ in range(9):
            start=perf_counter()
            fn()
            times.append(perf_counter()-start)
        results[name]=dict(times=times,median=float(np.median(times)))
    (OUT/'benchmark.json').write_text(json.dumps(results,indent=2)+'\n')
    print({name:r['median'] for name,r in results.items()},flush=True)


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('--jobs',type=int,default=2);p.add_argument('--join',action='store_true')
    p.add_argument('--benchmark',action='store_true')
    args=p.parse_args();ids=selected();assert len(ids)==127
    OUT.mkdir(exist_ok=True)
    if args.benchmark:
        benchmark()
    elif args.join:
        join(ids)
    else:
        with ProcessPoolExecutor(args.jobs) as pool:
            for f in as_completed([pool.submit(run,i) for i in ids if not (OUT/f'start_{i:04d}.json').exists()]):
                print(*f.result(),flush=True)
