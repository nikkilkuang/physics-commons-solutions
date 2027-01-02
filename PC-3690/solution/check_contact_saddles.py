"""Close the thirty residual boxes at the A5 corner by exact matrix inequalities."""
from argparse import ArgumentParser
from fractions import Fraction
from hashlib import sha256
from itertools import product
import gzip
import json

import numpy as np
from scipy.linalg import eigvalsh
import sympy as sp

from certify import all_vectors, lattices
from contact_local_domain import OUT, mix


def root_basis(c):
    b=lattices()['A5'];reference=2*b.T*b
    roots=all_vectors(c,4)
    roots=np.vstack([roots,-roots]);a=np.array(c,np.int64)
    roots=roots[np.sum((roots@a)*roots,axis=1)==4]
    products=roots@a@roots.T
    def search(chosen,possible):
        if len(chosen)==5:
            u=sp.Matrix(roots[chosen].T)
            if abs(u.det())==1 and u.T*c*u==reference:return u
            return None
        for ix,j in enumerate(possible):
            tail=possible[ix+1:]
            res=search(chosen+[j],tail[products[j,tail]==2])
            if res is not None:return res
        return None
    u=search([],np.arange(len(roots)))
    assert u is not None
    return [[int(x) for x in row] for row in u.tolist()]


def pd(a):
    return all(a[:j,:j].det()>0 for j in range(1,6))


def check(section,cell):
    root=OUT/'n10_13'/f'{section:03d}_{cell:03d}.json.gz'
    data=json.loads(gzip.decompress(root.read_bytes()))
    dom=json.loads((OUT/'domain_13.json').read_text())[section]
    assert data['vertices']==dom['simplices'][cell]
    opens=[r for r in data['records'] if r[1]=='open']
    assert opens
    verts=[sp.Matrix(dom['matrices4'][i]) for i in data['vertices']]
    c,=[v for j,v in zip(data['vertices'],verts,strict=True) if dom['types'][j]==-1]
    u=root_basis(c)
    physical={}
    for name in ('gauss','plucker'):
        f=OUT/f'a5_negative_{name}.json';rows=json.loads(f.read_text())
        r=rows[-1];upper=r.get('upper') or [x[1] for x in r['curvature']]
        assert max(upper)<0
        physical[name]=dict(sha256=sha256(f.read_bytes()).hexdigest(),rho=r['rho'],upper=upper)
    radius=min(Fraction(r['rho']) for r in physical.values())
    low=[min(q) for q in zip(*(r[2] for r in opens),strict=True)]
    high=[max(q) for q in zip(*(r[3] for r in opens),strict=True)]
    corners=[mix(verts,[sp.Rational(float(x)) for x in ws]) for ws in product(*zip(low,high,strict=True))]
    limits=[eigvalsh(np.array(v,float),np.array(c,float)) for v in corners]
    unit=2**24
    lo=sp.Rational(int(np.floor(unit*min(w[0] for w in limits)))-1,unit)
    hi=sp.Rational(int(np.ceil(unit*max(w[-1] for w in limits)))+1,unit)
    assert lo>0 and hi/lo<radius
    for v in corners:
        assert pd(v-lo*c) and pd(hi*c-v)
    out=dict(section=section,cell=cell,sha256=sha256(root.read_bytes()).hexdigest(),
             open_cells=[[r[0],r[4]] for r in opens],lo=low,hi=high,
             center=c.tolist(),basis=u,relative_limits=[str(lo),str(hi)],
             ratio=str(hi/lo),physical=physical)
    out['center']=[[int(x) for x in row] for row in out['center']]
    (OUT/f'saddles_{section}_{cell}.json').write_text(json.dumps(out,indent=2)+'\n')
    print(section,cell,len(opens),str(hi/lo),radius,flush=True)


if __name__=='__main__':
    p=ArgumentParser();p.add_argument('section',type=int);p.add_argument('cell',type=int)
    a=p.parse_args();check(a.section,a.cell)
