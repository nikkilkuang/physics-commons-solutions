"""Verify the full Hessian trace identity and close each least-plane interval."""
from argparse import ArgumentParser
from fractions import Fraction as F
import json
from pathlib import Path

from flint import ctx
import sympy as sp

from check_plane_angles import audit as audit_angles
from check_plane_shapes import audit as audit_shapes
from plane_angle_check import cert
from plane_shape_batch import run as pure_cover
from rank23_heat import BLOCK_TRACE_ROWS


def trace_identity():
    unit = sp.eye(5)
    projected = sum((unit[:, j]*unit[:, j].T for j in range(2)), sp.zeros(5))
    def rank_one(a):
        flat = a.reshape(25, 1)
        return flat*flat.T / (flat.T*flat)[0]
    def symmetric(u, v):
        return u*v.T + v*u.T
    scale = rank_one(projected - sp.Rational(2, 5)*unit)
    def traceless(indices):
        basis = []
        for k,j in enumerate(indices):
            if k:
                basis.append(sum((unit[:,i]*unit[:,i].T for i in indices[:k]), sp.zeros(5))
                             - k*unit[:,j]*unit[:,j].T)
            basis.extend(symmetric(unit[:,i],unit[:,j]) for i in indices[:k])
        return sum(map(rank_one,basis), sp.zeros(25))
    binary = traceless([0,1])
    ternary = traceless([2,3,4])
    mixed = sum((rank_one(symmetric(unit[:,i],unit[:,j])) for i in range(2) for j in range(2,5)), sp.zeros(25))
    parts = [scale, binary, ternary, mixed]
    total = sum(parts, sp.zeros(25))
    assert total == traceless(list(range(5)))
    assert [x.trace() for x in parts] == [1,2,5,6]
    axis = sp.zeros(25)
    shear = sp.zeros(25)
    for raw in ([1,0],[1,1],[0,1],[1,-1]):
        e = sp.Matrix([*raw,0,0,0])
        e = e/e.norm()
        orthogonal = [sp.Matrix([-e[1],e[0],0,0,0])] + [unit[:,j] for j in range(2,5)]
        axis += rank_one(e*e.T - unit/5)/4
        shear += sum((rank_one(symmetric(e,v)) for v in orthogonal), sp.zeros(25))/4
    t = projected - sp.Rational(2,5)*unit
    flat = t.reshape(25,1)
    original = [axis, shear, total-axis-shear, flat*flat.T/4]
    for expected, row in zip(original, BLOCK_TRACE_ROWS):
        assert expected == sum((sp.Rational(r)*v for r,v in zip(row,parts)), sp.zeros(25))
    return [x.trace() for x in original]


def verify(f):
    ctx.prec=184
    z=json.loads(f.read_text())
    if 'coeff' not in z: return
    out=f.parent/'verified'
    out.mkdir(exist_ok=True)
    s=f.with_name(f.stem+'_sign.json')
    if not s.exists():
        result=cert(f,72,'.008')
        s.write_text(json.dumps(result)+'\n')
    audit_angles((f,out))
    for d,loss in [(2,F(17,100)),(3,F(26,100))]:
        records=f.parent/'shapes'
        records.mkdir(exist_ok=True)
        name, *rest = pure_cover((f,d,loss,512,700000,records))
        first=json.loads((records/name).read_text())
        if any('open' in row for row in first['orders']):
            raise ArithmeticError(('shape',d,rest))
        audit_shapes((f,records/name,out,700000))
        assert json.loads((out/name).read_text())['ok']


def main():
    p=ArgumentParser()
    p.add_argument('files',type=Path,nargs='*')
    z=p.parse_args()
    print('trace ranks',trace_identity(),flush=True)
    for f in z.files:
        try:
            verify(f)
        except (ArithmeticError, AssertionError, ValueError, RuntimeError) as e:
            print('incomplete',f.name,repr(e),flush=True)
        else:
            print('processed',f.name,flush=True)


if __name__=='__main__':
    main()
