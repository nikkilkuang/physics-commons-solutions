"""Supporting hyperplanes excluding simultaneous interiors of two perfect cones."""
import argparse
from fractions import Fraction
from functools import reduce
from math import gcd,lcm
import json

import numpy as np
import sympy as sp
from scipy.optimize import linprog

from chart_lenses import data
from check_chart_intersections import geometry
from check_simultaneous_charts import FOLDER


def reduce_integer(vec):
    dens=lcm(*(q.denominator for q in vec))
    rows=[int(q*dens) for q in vec]
    g=reduce(gcd,rows)
    return np.array([x//g for x in rows],object).reshape(5,5) if g else None


def positive_support(E,I):
    e=np.column_stack([E,E.sum(axis=1)]);c=np.r_[np.zeros(E.shape[1]),-1.]
    r=linprog(c,A_eq=e,b_eq=I,bounds=[(0,None)]*E.shape[1]+[(0,1)])
    assert r.success
    if r.x[-1]>1.e-8:return None
    coeff=r.eqlin.marginals
    for den in (2**10,2**20,2**30):
        nu=reduce_integer([Fraction(float(f)).limit_denominator(den) for f in coeff])
        if nu is None:continue
        for N in (nu,-nu):
            v=N.ravel()@E.astype(object)
            if np.trace(N)==0 and min(v)>=0 and max(v)>0:
                return [[int(q) for q in row] for row in N]
    raise ArithmeticError('floating supporting face needs rational reconstruction')


def generate(names):
    tag='_'.join(names)
    rows=json.loads((FOLDER/(tag+'_1521-1024.json')).read_text())['survivors']
    ids=json.loads((FOLDER/(tag+'_joint_audit.json')).read_text())['remaining']
    out={}
    for i in ids:
        _,_,v,z,_,_=data(names,np.array(rows[i]['basis'],np.int64))
        E=np.einsum('ij,ik,jl->klij',v@z.T,v,z).reshape(25,-1)
        N=positive_support(E,np.eye(5).ravel())
        if N is not None:
            out[str(i)]=N
    return dict(pair=names,interior_exclusions=out,remaining=[i for i in ids if str(i) not in out])


def check(names,z):
    # Start with physical minimal rays, including the intrinsic extension
    # coordinates, and transform the opposite columns with an exact inverse.
    tag='_'.join(names)
    rows=json.loads((FOLDER/(tag+'_1521-1024.json')).read_text())['survivors']
    ids=json.loads((FOLDER/(tag+'_joint_audit.json')).read_text())['remaining']
    assert z['pair']==names and sorted(z['remaining']+list(map(int,z['interior_exclusions'])))==ids
    V=geometry(names[0])[1];U=geometry(names[1])[1];checks=[]
    for i,saved in z['interior_exclusions'].items():
        N=sp.Matrix(saved);W=sp.Matrix(rows[int(i)]['basis']);Z=U*W.inv().T
        assert N.trace()==0 and all(v.is_Integer for v in Z)
        bilinear=V*Z.T;vert=V*N*Z.T
        vals=[int(x*y) for x,y in zip(bilinear,vert,strict=True)]
        assert min(vals)>=0 and max(vals)>0
        checks.append(dict(id=int(i),positive=sum(x>0 for x in vals),maximum=max(vals)))
    return checks


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('pair',nargs=2)
    ap.add_argument('--replay',action='store_true')
    a=ap.parse_args();f=FOLDER/('_'.join(a.pair)+'_interior.json')
    if a.replay:
        z=json.loads(f.read_text())
        assert z['checks']==check(a.pair,z)
    else:
        z=generate(a.pair);z['checks']=check(a.pair,z)
        f.write_text(json.dumps(z,separators=(',',':'))+'\n')
    print(a.pair,len(z['checks']),z['remaining'])
