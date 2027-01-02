"""Check all numerical saddle launches and certify an orbit-distance upper bound for every endpoint."""
from collections import Counter, defaultdict
import json
from pathlib import Path

import numpy as np
from flint import arb, arb_mat, ctx, fmpz_mat
from scipy.linalg import eigvalsh

from ambient import bounds
from critical_three_cover import OUT
from ewald import energy
from flat_support import DATA


def amat(z):
    return arb_mat([[arb(x) for x in v] for v in z])


def detone(U):
    return all(isinstance(a,int) for row in U for a in row) and int(fmpz_mat(U).det())==1


def trace(A):
    return sum(A[i,i] for i in range(A.nrows()))


def run():
    ctx.prec=132
    B=np.zeros((5,5),dtype=int)
    for j in range(4):
        B[j,j]=1
        B[j+1,j]=-1
    B[3:,4]=1
    gram=(B.T@B).tolist()
    D=amat(gram)/arb(4).root(5)
    shapes={'D5':D,'D5dual':D.inv()}
    by_obj={}
    for obj in ('E3','Wilson'):
        rows=json.loads((OUT/f'orbits_{obj}.json').read_text())
        pts={tuple(v['ref']):v for v in rows['points']}
        by_obj[obj]={tuple(ref):pts[tuple(ref)]['full'] for ref in rows['representatives'] if isinstance(ref[0],str)}
    expected={(obj,ref,d,s) for obj,z in by_obj.items() for ref,idx in z.items() for d in [*[f'eig{j}' for j in range(idx)],*[f'mix{j}' for j in range(6)]] for s in (-1,1)}
    used=set();tally=Counter();distance=0.;norm=0.;energy_error=0.;eigen_error=0.
    for line in (DATA/'three_saddle_descents.jsonl').read_text().splitlines():
        r=json.loads(line);obj=r['objective'];tag=(obj,tuple(r['tag']),r['direction'],r['sign'])
        assert tag in expected and tag not in used
        used.add(tag)
        U=r['U'];assert detone(U) and detone(r['initial_U']) and detone(r['endpoint_U'])
        A=amat(r['H']);A=(A+A.transpose())/2
        assert A.det()>0 and abs(A.det()-1)<arb('1e-10')
        A=A/A.det().root(5)
        T=amat(U);V=T.transpose()*A*T;C=shapes[r['match']]
        # For real log eigenvalues x of the relative metric, sum x^2
        # is at most sum of 2(cosh x-1), including at a nearly exact match.
        paired=trace(C.inv()*V+C*V.inv())-10
        cap=bounds((max(arb(0),paired.upper())).sqrt())[1]
        assert cap<2.e-7
        ev=eigvalsh(np.array([[float(V[i,j].mid()) for j in range(5)] for i in range(5)]),
                    np.array([[float(C[i,j].mid()) for j in range(5)] for i in range(5)]))
        numerical=float(np.linalg.norm(np.log(ev)))
        eigen_error=max(eigen_error,abs(numerical-r['distance']))
        bound=energy(np.asarray(r['H']),5.8,15)[1+int(obj=='Wilson')]
        energy_error=max(energy_error,abs(bound-r['fine']['value']))
        distance=max(distance,cap);norm=max(norm,r['fine']['norm']);tally[obj,r['match']]+=1
    assert used==expected and eigen_error<1.e-12 and energy_error<1.e-6
    z=dict(starts=len(used),counts={o:{k:tally[o,k] for k in shapes} for o in by_obj},
           normalized_endpoint_distance_upper=distance,reported_geodesic_error=eigen_error,
           largest_final_gradient=norm,largest_value_cutoff_change=energy_error)
    (DATA/'three_saddle_check.json').write_text(json.dumps(z,indent=1)+'\n');print(z)


if __name__=='__main__':
    run()
