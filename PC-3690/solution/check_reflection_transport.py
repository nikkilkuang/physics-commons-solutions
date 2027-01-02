"""Check the quartic identities, reflected lengths, four radial records and a fixed patch."""
from fractions import Fraction as Q
from itertools import combinations
from math import factorial,gcd
from pathlib import Path
import json

import numpy as np
import sympy as sp
from flint import arb,ctx
from scipy.linalg import eigh,expm,logm

from ambient import bounds
from certify import all_vectors
from flat_support import DATA
from reflection_quartic import D2,D4,FOLDER,MON
from validated_value import evaluate_ball,input_ball


def symbolic():
    h,s,e=sp.symbols('h s e');c=sp.symbols('c:5')
    a=sum(s*(e if k%2 else 1)*h**k/(sp.sqrt(2)**k*factorial(k)) for k in range(1,5))
    p=sum(c[j]*a**j/factorial(j) for j in range(1,5)).expand()
    for n,ops in [(2,D2),(4,D4)]:
        direct=sp.expand(p.coeff(h,n)*factorial(n))
        form=sum(c[k]*sp.Rational(d)*s**MON[i][0]*e**(2*MON[i][1]) for k,terms in enumerate(ops) for i,d in terms)
        assert sp.expand(direct-form)==0
    # Two by two normal form for an integral rank-one involution in an H-frame.
    b=sp.symbols('b',real=True);R=sp.Matrix([[-1,-b],[0,1]])
    assert R*R==sp.eye(2) and sp.trace(R.T*R)==2+b*b and (R.T*R).det()==1
    return 2


def isometry_trials():
    rng=np.random.default_rng(369045);I=np.eye(5,dtype=int);u=I[:,0];v=np.array([2,1,0,0,0]);R=I-np.outer(u,v)
    err=0.
    for _ in range(48):
        S=rng.normal(size=(5,5));S=(S+S.T)/5;S-=np.trace(S)*I/5;H=expm(S)
        div=np.linalg.cholesky(H).T;Bi=np.linalg.inv(div);G=R.T@H@R;K=Bi.T@G@Bi;l,U=eigh(K)
        M=div.T@(U*np.sqrt(l))@U.T@div
        r=np.linalg.norm(np.log(l))/2
        val=np.sqrt(2)*np.arcsinh(np.sqrt(max(0.,(u@H@u)*(v@np.linalg.inv(H)@v)/4-1)))
        err=max(err,abs(r-val),np.max(abs(R.T@M@R-M)),np.max(abs(np.sort(np.log(l))[1:4])))
    assert err<1.e-9
    return err


def rank_patch(K,raw):
    H=input_ball(K.tolist());values,counts=evaluate_ball(H,13,5.5,log_radius=raw)
    return dict(lower=[bounds(z)[0] for z in values],upper=[bounds(z)[1] for z in values],counts=counts)


def run():
    ctx.prec=180;nf=symbolic();err=isometry_trials();rec=[]
    for tag,bound in [('Wilson',200),('E3',531),('thick_Wilson',149),('thick_E3',399)]:
        w=json.loads((FOLDER/(tag+'.json')).read_text());a=json.loads((FOLDER/(tag+'_audit.json')).read_text());b=json.loads((FOLDER/(tag+'_check.json')).read_text())
        assert max(a['upper'],b['upper'])<bound
        assert w['objective']==a['objective']==b['objective']
        if tag.startswith('thick'):
            assert w['q']==w['area']=='8/7'
            assert Q(w['ceiling'])==(Q(2677,100) if w['objective']=='Wilson' else Q(703,10))
        else:assert w['q']==w['area']=='1' and w['ceiling'] is None
        rec.append(dict(tag=tag,bound=bound,first=b['upper'],second=a['upper'],primary_cells=sum(z['radial'] for z in b['rows']),audit_cells=sum(z['radial'] for z in a['slots'])))
    c=(arb(1)/(2*arb(2).sqrt())).cosh();q=arb(39)/32/c;t=arb(151)/128/c.sqrt();assert min(q,t)>arb(8)/7
    for ref,M,level in [('26.231529092',200,'26.77'),('68.831070127',531,'70.3')]:assert arb(ref)+arb(M)/384<arb(level)
    record=dict(symbolic_derivatives=nf,metric_trials=48,max_numerical_error=err,floors=[bounds(q)[0],bounds(t)[0]],radial=rec)
    f=FOLDER/'examples.json'
    if f.exists():
        candidates=json.loads(f.read_text());best=max(candidates,key=lambda z:min((z['value'][1]-68.831070127)*149/399,z['value'][2]-26.231529092))
        K=np.array(best['K'],int);R=np.array(best['R'],int);assert np.array_equal(R.T@K@R,K)
        u,v=np.array(best['u']),np.array(best['v']);assert u@v==2 and gcd(*u)==gcd(*v)==1 and np.array_equal(R,np.eye(5,dtype=int)-np.outer(u,v))
        for r in [Q(1,128),Q(1,256),Q(1,512),Q(1,1024)]:
            data=rank_patch(K,arb(r.numerator)/r.denominator)
            if data['lower'][1]>68.831070127+399/384 and data['lower'][2]>26.231529092+149/384:break
        else:raise RuntimeError('no patch of the proposed width',data)
        record['patch']=dict(u=u.tolist(),v=v.tolist(),K=K.tolist(),radius=str(r),**data)
    return record


if __name__=='__main__':
    z=run();(FOLDER/'transport.json').write_text(json.dumps(z,indent=2)+'\n');print(z,flush=True)
