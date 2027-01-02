"""Sample the necessary full-space geometric conditions at the physical comparison energies."""
import argparse,json
from collections import Counter
from functools import lru_cache
from itertools import combinations
from time import perf_counter

import numpy as np
from scipy.linalg import eigh

from distance_search import nearby
from ewald import charges,compound,energy,lattice_vectors
from flat_support import DATA
from reflection_distance import initial
from rank23_survey import shortest


def survey(n,seed):
    count=Counter();kept=[]
    for j in range(n):
        H=initial(j+seed);G=np.linalg.inv(H)
        qq=[shortest(z)[0] for z in [H,G]]
        count['total']+=1
        if min(qq)<=39/32 or max(qq)>=1.414125 or np.prod(qq)>=49/25:continue
        count['length']+=1
        areas=[]
        for z in (H,G):
            _,pl,_=charges(z,1.36,2)
            areas.append(np.sqrt(np.min(np.einsum('ij,ij->i',pl@compound(z),pl))) if len(pl) else 1.36)
        if not 151/128<min(areas)<327/250:continue
        count['area']+=1
        cs,_=nearby(H,.875)
        def shape(c):
            l=eigh(c['H'],H,eigvals_only=True)
            return np.sum(l+1/l)-10
        sd=min((shape(c) for c in cs),default=10.)
        if sd<=19/25:continue
        count['D']+=1
        if len(kept)<40:
            vals=energy(H,4.75,10.)
            kept.append(dict(seed=j+seed,H=H.tolist(),q=list(map(float,qq)),areas=list(map(float,areas)),nearest_D_shape=float(sd),values=vals.tolist()))
    return dict(count=dict(count),retained=kept)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--n',type=int,default=3000);p.add_argument('--seed',type=int,default=913690);a=p.parse_args()
    t=perf_counter();z=survey(a.n,a.seed);z['seconds']=perf_counter()-t
    (DATA/f'geometry_survey_{a.seed}_{a.n}.json').write_text(json.dumps(z)+'\n')
    print(z['count'],z['seconds'],[(v['seed'],v['q'],v['values'][1:]) for v in z['retained'][:4]],flush=True)
