"""Join the two four-section covers and verify their physical and arithmetic hypotheses."""
import argparse
import json
import subprocess
from collections import Counter
from fractions import Fraction as F
from itertools import product

import sympy as sp
from flint import arb

from check_orthogonal_pair import ternary_test
from flat_support import DATA


def A(x):
    q=F(x)
    return arb(q.numerator)/q.denominator


def symbolic():
    B=sp.Matrix([[1,1,1,-1],[1,0,0,0],[0,1,0,0],[0,0,1,1]])
    G=B.T*B
    U=sp.diag(sp.Matrix([[1,1],[1,-1]]),sp.Matrix([[1,1],[1,-1]]))
    T=B.inv()*U*B.inv().T
    assert abs(B.det())==2 and all(v.is_Integer for v in T) and abs(T.det())==1
    assert T.T*G*T==2*G.inv() and all(t.is_Integer for t in 2*G.inv()) and all(t.is_Integer for t in G.inv().diagonal())
    X0=sp.Matrix([[1,-1],[1,-1]])/3
    N=sp.eye(4);N[:2,2:]=X0
    Z=sp.Matrix([[2,1],[1,2]])
    assert N.T*sp.diag(Z,2*Z/3)*N==G
    k,l,x,y,a=sp.symbols('k l x y a',positive=True)
    H=lambda k,x:sp.Matrix([[k,k*x],[k*x,1/k+k*x*x]])
    P=H(k,x);M=H(l,y)
    s=sp.Matrix(2,2,sp.symbols('s0:4'));det=s.det()
    mixed=sp.trace(M.inv()*s.T*P*s)
    f=(s[0,0]+x*s[1,0])**2*k/l+s[1,0]**2/(k*l)+l*k*(s[0,1]-y*s[0,0]+x*(s[1,1]-y*s[1,0]))**2+l/k*(s[1,1]-y*s[1,0])**2
    assert sp.expand(mixed-f)==0
    assert sp.expand((a*s.T*P*s+M/a).det()-a**-2-mixed-a*a*det*det)==0
    assert sp.simplify(sp.trace(M.inv()*P)-2-(k-l)**2/(k*l)-k*l*(x-y)**2)==0
    # Check full shear contribution to the symmetric trace over general rank-two blocks.
    t0=sp.symbols('a0',positive=True)
    N=sp.eye(4);N[:2,2:]=s
    H0=sp.diag(t0*Z,Z.inv()/t0);D=sp.diag(a*P,M/a);F0=N.T*D*N
    Ei=sp.eye(4);Ei[:2,2:]=-s
    inv=Ei*sp.diag(P.inv()/a,a*M.inv())*Ei.T
    adjust=a*t0*(sp.trace(Z*s.T*P*s)+sp.trace(M.inv()*s.T*Z*s))
    assert sp.expand(sp.trace(H0.inv()*F0+inv*H0-H0.inv()*D-D.inv()*H0)-adjust)==0
    return dict(root_gram=G.tolist(),dual_congruence=T.tolist())


def alternate_ternary(target):
    # Deliberately different boxes and rounding. Use geometric length factors
    # in Arb for all 26 signed tests and postpone the Gauss inequalities.
    rows=[v for v in product((-1,0,1),repeat=3) if any(v)]
    stack=[([1.20,.90,0.,-.5,0.],[1.334,1.125,.5,.5,.5],0)]
    assert A(target)>arb(1.20) and A(3*target/4)>arb(.90) and arb(1.334)>A(F(4,3))
    n=0;leaves=Counter()
    while stack:
        lo,hi,d=stack.pop();n+=1
        a,b,x,y,z=[arb(l).union(arb(h)) for l,h in zip(lo,hi)]
        c=1/(a*b)
        if c+b*z*z<arb(lo[1]) or b+a*x*x<arb(lo[0]):
            leaves['reduction']+=1;continue
        for i,j,k in rows:
            primal=a*(i+x*j+y*k)**2+b*(j+z*k)**2+c*k*k
            dual=i*i/a+(j-x*i)**2/b+(k-z*j+(x*z-y)*i)**2/c
            if primal<arb(lo[0]) or primal<A(target) or dual<A(target):
                leaves['length']+=1;break
        else:
            assert d<90 and n<1000000
            m=max(range(5),key=lambda j:(hi[j]-lo[j])*(9,7,5,5,6)[j])
            v=(hi[m]+lo[m])/2;left=hi.copy();right=lo.copy();left[m]=v;right[m]=v
            stack.extend([(right,hi,d+1),(lo,left,d+1)])
    assert n==2*sum(leaves.values())-1
    return dict(nodes=n,leaves=leaves)


def join(binary=None):
    area=F(327,250);upper=F(11313,8000);prod=F(49,25);target=F(121,100)
    assert area**6>target**3*prod*upper
    tr=ternary_test(target);assert tr['closed']
    alt=alternate_ternary(target)
    bins=[4*area**4/9,F(27,20),F(69,50),F(7,5),upper]
    keys=[(1213450,226000),(1206800,258000),(1202470,277000),(1199460,290000)]
    checks=[]
    for l,h,(low,rad) in zip(bins,bins[1:],keys):
        a,r=F(low,10**6),F(rad,10**6)
        assert area**4>=h*a**4 and A(r)<(A(3).sqrt()/2)*A(l).log()
        ir=json.loads((DATA/f'pair4_exact_{low}_{rad}.json').read_text())
        fl=json.loads((DATA/f'pair4_bin_1.308_{float(l):.3f}_{float(h):.3f}.json').read_text())
        if binary:
            raw=subprocess.check_output([str(binary),str(low),str(rad)],text=True)
            assert json.loads(raw)==ir
        assert ir['area_millionths']==low and ir['radius_millionths']==rad
        assert ir['nodes']==2*ir['leaves']-1 and ir['leaves']==sum(ir['counts'])
        assert abs(fl['amin']-float(a))<2**-48 and fl['amax']**2>1.5 and fl['radius']==float(r) and fl['closed']
        checks.append(dict(low_q=str(l),high_q=str(h),area=str(a),radius=str(r),integer_nodes=ir['nodes'],floating_nodes=fl['nodes']))
    largest=F(max(v for _,v in keys),10**6)
    d=A(3).sqrt()/2*A(prod).log()+2*A(largest)
    assert d.cosh()<2
    assert A(3).sqrt()/A(4).root(5)>A(area) and A(3).sqrt()/A(4).root(5)<A(4).root(5)
    return dict(area=str(area),orthogonal_integer=tr,orthogonal_arb=alt,unit_pairs=checks,
                max_distinct_center_distance_upper=float(d.upper())+1.e-14)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--symbolic',action='store_true');p.add_argument('--binary');a=p.parse_args()
    r=join(a.binary)
    if a.symbolic:r['identity_checks']=symbolic()
    (DATA/'paired_sections_census.json').write_text(json.dumps(r,default=int,indent=2)+'\n')
    print(r,flush=True)
