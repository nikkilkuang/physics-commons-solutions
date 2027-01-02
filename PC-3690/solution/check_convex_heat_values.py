"""Numerical cross-check of the modified sums with the ordinary Ewald sums."""
from fractions import Fraction
import json
from math import pi

import numpy as np

from ewald import charges,compound,energy,examples,generic
from marked_convex_heat import OUT
from spectral_bound import rel
from verify_spectral import Functional


def compare(tag,H,table,vc,rc):
    names=json.loads((table/'sources.json').read_text())
    fun=[Functional(OUT/t) for t in names]
    total=np.array([float(t.lower.mid()) for t in fun])
    counts=[]
    for side,M in enumerate((H,np.linalg.inv(H))):
        v,z,w=charges(M,rc,vc)
        for p,(vec,metric,weight) in enumerate(((v,M,np.ones(len(v))),(z,compound(M),w)),1):
            r=np.einsum('ij,ij->i',vec@metric,vec)**(1/p)
            unique,ind=np.unique(np.round(r,12),return_inverse=True)
            mass=np.bincount(ind,weights=weight)*np.exp(-p*pi*unique)/unique**(p-1)
            for o,t in enumerate(fun):
                m,base,_=rel((7,7),unique,side+2*(p-1),t.obj)
                total[o]+=mass@(base-m@np.asarray(t.coeff,float))
            counts.append(len(vec))
    original=energy(H,area=rc,vq=vc)[1:]
    return dict(tag=tag,cutoffs=[vc,rc],rows=counts,modified=total.tolist(),
                ordinary=original.tolist(),difference=(total-original).tolist())


if __name__=='__main__':
    table=OUT/'table7';rows=[]
    mats=examples();mats['generic']=generic()
    for k in ('D5','D5dual','A5plus2','generic'):
        for vc,rc in ((15.,6.75),(21.,9.)):
            row=compare(k,mats[k],table,vc,rc);rows.append(row)
            print(k,vc,rc,row['difference'],flush=True)
            assert max(map(abs,row['difference'])) < (5e-5 if vc<20 else 1e-8)
    (table/'value_check.json').write_text(json.dumps(rows,indent=1)+'\n')
