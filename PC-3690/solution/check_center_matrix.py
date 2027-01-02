"""Audit the unconditional paired-shape cover about the union of D centers."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
import json
import mpmath as mp
import sympy as sp
from flint import arb,ctx

from check_equal_frame import check_scalar
from check_matrix_physical import spectrum_test
from flat_support import DATA
from matrix_verify import TARGET
from ambient import bounds
from verify_spectral import A


def audit_geometry():
    from center_matrix import center_gates
    from check_d_cone_radius import evaluate
    from itertools import combinations
    from matrix_relax import matrix_of_forms
    from types import SimpleNamespace
    from geodesic_tensors import action
    d = evaluate()
    assert list(sorted(d['counts'].values())) == [40,40,80,240]
    # Signed switching of the six edges on four vertices makes the three
    # at the first vertex positive, leaving just eight switched matrices.
    x=sp.symbols('x')
    polynomials=Counter()
    for mask in product((-1,1),repeat=3):
        k=sp.ones(4)
        for (i,j),v in zip(combinations(range(1,4),2),mask):
            k[i,j]=k[j,i]=v
        polynomials[sp.factor((x+1)*k.charpoly(x).as_expr())]+=1
    assert sorted(polynomials.values())==[1,1,6]
    Astar=sp.Matrix([[2,-1],[-1,1]])
    Xstar=sp.Matrix([[2,1],[1,3]])/sp.sqrt(5)
    assert Xstar*Xstar==Astar.inv() and sp.trace((Astar-sp.eye(2))*Xstar)==0
    assert sp.simplify(sp.trace(Xstar+Xstar.inv())-4)==2*sp.sqrt(5)-4
    L=sp.eye(5);L[:,4]=sp.ones(5,1)/2
    R=sp.eye(5);R[4,:]=sp.Matrix([[-1,-1,-1,-1,2]])
    basis=sp.eye(5)
    for j,(i,k) in enumerate([(0,1),(1,2),(0,2),(3,4),(3,4)]):
        col=sp.zeros(5,1);col[i]=1;col[k]=-1 if j==4 else 1;basis[:,j]=col
    V=sp.eye(5);V[0,1]=V[0,2]=1
    for A0 in [R.inv()*basis*L,L.inv()*V*L]:
        assert all(v.is_Integer for v in A0) and abs(A0.det())==1
    pent=(3*sp.eye(5)+sp.ones(5))/4
    endpoint=json.loads((DATA/'dual_peak_19.json').read_text())['endpoints'][2]
    assert endpoint['lattice']=='A5plus2' and L.T*pent*L==sp.Matrix(endpoint['gram']).applyfunc(sp.Rational)
    m=SimpleNamespace(chart='D5',X=matrix_of_forms(5,0),Y=matrix_of_forms(5,1),coord=action(5)[0])
    Gs=center_gates(m,'nearest')
    for i,P in enumerate([basis.T*basis,V.T*V,pent]):
        a,b=[sp.Rational(sp.ceiling(2**36*q),2**36) for q in [P.det()**sp.Rational(1,5),P.det()**sp.Rational(-1,5)]]
        expected={():Q(sp.trace(a*P.inv()+b*P)-10)-(Q(1,4) if i==2 else 0)}
        for t,H in enumerate([a*P.inv(),b*P]):
            K=H-sp.eye(5) if i<2 else H
            for j,(u,v) in enumerate(m.coord):
                c=Q(K[u,v])*(1+(u!=v))
                if c:expected[(j+15*t,)]=c
        assert {k:v for k,v in expected.items() if v}==Gs[i]
    return dict(halfspaces=d['facets'],switched_matrices=8,congruences=2,linear_gates=len(Gs))


def audit():
    ctx.prec=180;mp.mp.dps=55
    geometry=audit_geometry();folder=DATA/'center_matrix';cdir=folder/'certified';rows=[]
    for obj,rev,(lo,hi) in product(TARGET,range(2),[('.47','.54'),('.54','.60'),('.60','.68')]):
        f=next(folder.glob(f'nearest_{obj}_{rev}_{float(lo):g}_{float(hi):g}_97_7_*_dual.json'))
        z=json.loads(f.read_text());key=f.stem
        assert (z['chart'],z['center_mode'],z['objective'],z['reverse'])==('D5','nearest',obj,rev)
        assert not z.get('frame') and not z.get('physical_sector') and not z.get('sector')
        assert [Q(str(v)) for v in z['shape']]==[Q(lo),Q(hi)]
        assert [Q(str(v)) for v in z['floors']]==[Q(39,32)]*2 and Q(str(z['area_floor']))==Q(151,128)
        get=lambda k:json.loads((cdir/(key+'_'+k+'.json')).read_text())
        sc,m,c=get('scalar'),get('moment'),get('all')
        spc=next(r for q in cdir.glob(key+'_spectrum_*.json')
                 if not (r:=json.loads(q.read_text()))['open'] and Q(r['lower'])==Q(c['spectral_lower']))
        assert spc['nodes']==2*(spc['outside']+spc['positive'])-1 and spc['depth']<=39
        assert Q(m['lower'])==Q(m['constant'])-Q(m['loss'])
        assert len(sc['tails'])==4 and all(len(t)==2 and all(len(v)==2 and v[1]>0 for v in t) for t in sc['tails'])
        assert Q(sc['lower'])<=sum(Q(e['lower']) for e in sc['shells'])
        val=Q(sc['base'][0])+Q(sc['lower'])+Q(m['lower'])+Q(spc['lower'])
        assert Q(c['lower'])==val and val>TARGET[obj]
        rows.append(dict(objective=obj,orientation=rev,band=[lo,hi],witness=f.name,nodes=spc['nodes'],
                         gamma_tests=check_scalar(z),spectral_terms=spectrum_test(z),lower=bounds(A(val))[0]))
    s=arb(17)/25;r=arb(5).sqrt()/2*(1+2*s/5).acosh()
    return dict(geometry=geometry,records=rows,log_radius=str(r),nodes=sum(k['nodes'] for k in rows),
                direct_gamma=sum(k['gamma_tests'] for k in rows),spectral_terms=sum(k['spectral_terms'] for k in rows))


if __name__=='__main__':
    z=audit();(DATA/'center_matrix_census.json').write_text(json.dumps(z,indent=2)+'\n')
    print(z['geometry'],len(z['records']),z['nodes'],z['log_radius'],z['direct_gamma'],z['spectral_terms'])
