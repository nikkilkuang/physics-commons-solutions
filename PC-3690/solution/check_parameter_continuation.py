"""Join every parameter continuation path and certify its endpoint's distance to a D orbit."""
from collections import Counter, defaultdict
from pathlib import Path
import json

import numpy as np
from flint import arb,ctx
from scipy.linalg import eigvalsh

from ambient import bounds
from check_three_descents import amat,detone,trace
from ewald import energy

DIR=Path(__file__).resolve().parent/'data/parameter_continuation'


def run(count):
    unit=np.zeros((5,5),dtype=int)
    for i in range(4): unit[i,i]=1;unit[i+1,i]=-1
    unit[3:,4]=1
    D=amat((unit.T@unit).tolist())/arb(4).root(5)
    reference={'D5':D,'D5dual':D.inv()}
    rows=Counter();origins=defaultdict(Counter); residual=gap=distance=error=0.
    stages=defaultdict(list);calls=Counter(); stopped=Counter();null=[]
    for seed in range(count):
        z=json.loads((DIR/f'chain_{seed:05}.json').read_text());assert z['seed']==seed
        assert [a['ell'] for a in z['stages']]==[25,17,11,8,6,5]
        for a in z['stages']:
            ell=a['ell'];assert len(a['iterates'])>=1
            stages[ell].append(a['iterates'][-1]['grad'])
            calls[ell]+=sum(v['calls'] for v in a['iterates'])
            stopped[ell]+=sum(v['it']>=65 for v in a['iterates'])
        if z['match'] is None:
            null.append(seed);continue
        U=z['change']; assert detone(U) and detone(z['minkowski'])
        H=amat(z['H']);H=(H+H.transpose())/2
        assert all(amat([[H[i,j] for j in range(k)] for i in range(k)]).det()>0 for k in range(1,6))
        assert abs(H.det()-1)<arb('1e-10'); H/=H.det().root(5)
        C=reference[z['match']];T=amat(U);V=T.transpose()*H*T
        terms=trace(C.inv()*V+C*V.inv())-10
        r=bounds(max(arb(0),terms.upper()).sqrt())[1]
        distance=max(distance,r)
        direct=energy(np.array(z['H']),5.8,15)[1]
        delta=abs(direct-z['fine']['value']);gap=max(gap,delta)
        Hn=np.array([[float(V[i,j].mid()) for j in range(5)] for i in range(5)])
        Cn=np.array([[float(C[i,j].mid()) for j in range(5)] for i in range(5)])
        e=np.linalg.norm(np.log(eigvalsh(Hn,Cn)))
        error=max(error,abs(float(e)-z['distance']))
        residual=max(residual,z['fine']['norm']);origins[z['family']][z['match']]+=1;rows[z['match']]+=1
    assert distance<1.e-5 and gap<1.e-6 and error<1.e-12
    out=dict(paths=count,counts=dict(rows),unmatched=null,origins=origins,endpoint_distance_upper=distance,
             max_final_gradient=residual,max_value_difference=gap,max_distance_discrepancy=error,
             stage_calls=dict(calls),iteration_caps=dict(stopped),max_stage_scaled_grad={k:max(v) for k,v in stages.items()})
    (DIR/'joined.json').write_text(json.dumps(out,indent=1)+'\n');print(out)


if __name__=='__main__':
    from argparse import ArgumentParser
    a=ArgumentParser();a.add_argument('--count',type=int,default=128);ctx.prec=150
    run(a.parse_args().count)
