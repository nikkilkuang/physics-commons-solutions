"""Independently join all edge intervals and check the exact metric polynomials."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
import json
from itertools import combinations

import sympy as sp

from check_contact_edge import Edge
from contact_local_domain import OUT


def read(path):return json.loads(path.read_text())


def run():
    src=OUT/'edge_direct.json';atlas=OUT/'joined_14.json'
    joined=read(atlas);assert joined['cutoff']==14 and len(joined['roots'])==1
    zs=read(src);sdom=read(OUT/'domain_13.json')[0]
    assert sdom['lines']==14 and sdom['simplices']==[[0,1]] and sdom['types']==[0,0]
    left,right=map(sp.Matrix,sdom['matrices4']);edge=Edge()
    tally=Counter();last=-1;minimum=None;corners=0
    for lo,hi,reason,wit in zs['cells']:
        lo,hi=Q(lo),Q(hi);assert lo==last and lo<hi<=1;last=hi;tally[reason]+=1
        if reason=='D':
            C=(left,right)[wit]
            for t in (lo,hi):
                M=left+right+t*(right-left)
                J=(C.inv()*M).trace()*(C*M.inv()).trace()
                assert J<25+5*Q(19,32)**2
                corners+=1
        else:
            assert reason=='sign' and len(wit)==2
            for j,a,b in wit:
                a,b=Q(a),Q(b);assert j in (0,1) and a<=b and (a>0 or b<0)
                gap=min(abs(a),abs(b));minimum=gap if minimum is None else min(gap,minimum)
    assert last==1 and dict(tally)==zs['tally']
    # Jacobi's identity is checked here by first inverting M over Q, in both ranks.
    checks=0
    for t in (Q(-5,8),Q(-1,7),Q(4,9)):
        M=left+right+t*(right-left);det=M.det();assert det>0
        assert sum(z*t**k for k,z in enumerate(edge.determinant))==det
        for dual,p,r,coeff in edge.sectors:
            G=M.inv() if dual else M
            ix=list(combinations(range(5),p));w=sp.Matrix([[G.extract(i,j).det() for j in ix] for i in ix])
            v=sum((t**k*sp.Matrix(z) for k,z in enumerate(coeff)),sp.zeros(len(ix)))
            assert w*(det if dual else 1)==v
            for a in (1,3):
                d=sp.diag(*[(1-2*dual)*(int(a in u)-int(4 in u)) for u in ix]);h=d*v+v*d
                for z in (sp.Matrix(range(1,len(ix)+1)),sp.Matrix([(-1)**j for j in range(len(ix))])):
                    assert (z.T*h*z)[0]==2*(z.T*v*d*z)[0]
                    checks+=1
    out=dict(atlas_sha256=sha256(atlas.read_bytes()).hexdigest(),edge_sha256=sha256(src.read_bytes()).hexdigest(),
             labelled={k:v['labelled'] for k,v in joined['atlas'].items()},tally=dict(tally),
             center_corners=corners,positive_margin=float(minimum),polynomial_derivative_tests=checks)
    (OUT/'edge_join.json').write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)


if __name__=='__main__':run()
