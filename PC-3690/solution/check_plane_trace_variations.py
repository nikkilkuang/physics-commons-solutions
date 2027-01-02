"""Exact geodesic second derivatives against the angular polynomials in eight local area bins."""
from fractions import Fraction
from pathlib import Path
import json

import sympy as s

from check_section_functional import trace_coeffs
from rank23_heat import circle_moment, BLOCK_TRACE_ROWS


def trace(Q, basis, z):
    total=0
    for S in basis:
        J=Q*S
        total+=(z*z*J.trace()**2+z*((J*S).trace()-(J*J).trace()))/(S*S).trace()
    return s.factor(total)


def main():
    I=s.eye(5);P=I[:,:2]*I[:,:2].T
    axis=[P-2*I/5]
    def basis(idx):
        out=[]
        for k,j in enumerate(idx):
            if k:out.append(sum((I[:,i]*I[:,i].T for i in idx[:k]),s.zeros(5))-k*I[:,j]*I[:,j].T)
            out.extend(I[:,i]*I[:,j].T+I[:,j]*I[:,i].T for i in idx[:k])
        return out
    fam=[axis,basis([0,1]),basis([2,3,4]),[I[:,i]*I[:,j].T+I[:,j]*I[:,i].T for i in range(2) for j in range(2,5)]]
    z=s.symbols('z')
    checks=0
    for p in [1,2]:
        for u in range(6):
            V=s.Matrix([[1,u],[u-2,1],[2,-1],[1,3],[u,2]])[:,:p]
            Q=V*(V.T*V).inv()*V.T
            C=Q[:2,:2]
            mom=[sum(s.Rational(c)*C.trace()**i*C.det()**j for (i,j),c in circle_moment(n).items()) for n in range(3)]
            parts=s.Matrix([trace(Q,B,z) for B in fam])
            ref=s.Matrix([[s.Rational(t) for t in row] for row in BLOCK_TRACE_ROWS])*parts
            aa,bb=trace_coeffs(p)
            for i in range(3):
                expr=sum((z*z*s.Rational(aa[i][j])+z*s.Rational(bb[i][j]))*mom[j] for j in range(3))
                assert s.expand(ref[i]-expr)==0
                checks+=1
            assert s.expand(ref[3]-parts[0]*(axis[0]**2).trace()/4)==0
            checks+=1
    folder=Path(__file__).resolve().parent/'data/plane_local_traces'
    data=json.loads((folder/'join_136.json').read_text())
    labels=set()
    smallest=[None,None]
    for r in data['rows']:
        start=Fraction(r['lo'])*128
        assert start.denominator==1 and Fraction(r['hi'])==(start+1)/128
        pair=int(start),r['side']
        assert pair not in labels;labels.add(pair)
        assert min(map(Fraction,r['hessian_weights']))>=0
        for j,v in enumerate(r['lower']):
            v=Fraction(v)
            assert v>Fraction(147,2)
            smallest[j]=min(smallest[j],v) if smallest[j] is not None else v
    assert labels=={(i,o) for i in range(128,136) for o in (0,1)}
    assert smallest==list(map(Fraction,data['lowest']))
    print(checks,'polynomial comparisons;',len(labels),'closed bins;',*[float(x) for x in smallest])


if __name__=='__main__':main()
