"""Check the reduced real/Hermitian chart census, and independent Arb comparisons on sample boxes."""
import argparse
import gzip
import json
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path

import numpy as np
import sympy as sp
from flint import arb, arb_mat, ctx
from scipy.optimize import linprog
from sympy.matrices.normalforms import hermite_normal_form

from ambient import bounds, wedge
from binary_support import am
from box_charges import enumerate_box
from check_higher_comparisons import tangent, TARGET
from certify import CFP, PI, X2, X4, X5, XI2DER
from ewald import compound
from flat_support import DATA
from four_charts import Geometry, action, base_data, block_metrics, missing
from lines import ball

RADIUS=arb(51)/256


def dyad(x):
    return sp.Rational(*float(x).as_integer_ratio())


def exact_charts(row, iso, cat):
    B,blocks,units=base_data(cat)
    n=blocks[0].rows
    poles=block_metrics(blocks)
    sl=[B.T*p*B for p in poles]+[B.T*(poles[0]*action(u)+action(u).T*poles[0])*B for u in units]
    s=sp.Matrix.hstack(*(x.reshape(25,1) for x in sl))
    c=sp.Matrix.hstack(*(sp.Matrix(x).reshape(25,1) for x in cat['forms']))
    assert s.rank()==s.row_join(c).rank()==c.rank()==cat['dim']+1
    matrices=list(map(sp.Matrix,row['orbit']))
    assert matrices[0]==hermite_normal_form(B)
    rot=sp.eye(5)
    rot[:2*n,:2*n]=sp.zeros(2*n);rot[:n,n:2*n]=-sp.eye(n);rot[n:2*n,:n]=sp.eye(n)
    generators=[rot]+[sp.eye(5)+action(u) for u in units]
    for g,k in zip(generators,zip(*row['transitions'])):
        assert set(k)==set(range(len(matrices)))
        for a,j in zip(matrices,k):
            z=(g*a).inv()*matrices[j]
            assert abs(z.det())==1 and all(v.is_Integer for v in z)
    # Every stored isometry preserves the independent block scales up to a permutation,
    # and induces an integral isometry of the shape-shift lattice.
    Q=sp.Matrix(len(units),len(units),lambda i,j:(units[i].inv()*units[j]).trace()/n)
    for j,z in enumerate(iso):
        i=z['representative'];g=sp.Matrix(z['physical']);u=sp.Matrix(z['integral']);M=sp.Matrix(z['shear'])
        assert all(v.is_Integer for v in list(u)+list(g)+list(M)) and all(abs(v.det())==1 for v in (u,g,M))
        assert matrices[j]==g*matrices[i]*u
        images=[g.T*p*g for p in poles]
        assert images[:2]==poles[:2] and {tuple(v) for v in images[2:]}=={tuple(v) for v in poles[2:]}
        for k,v in enumerate(units):
            target=sum((M[a,k]*action(w) for a,w in enumerate(units)),sp.zeros(5))
            assert g.inv()*action(v)*g==target
        assert M.T*Q*M==Q
    return sorted({v['representative'] for v in iso})


def coord_bounds(model):
    # Reconstruct an exact nonnegative dual combination for each edge of the
    # initial log rectangle. At all right-hand sides, take exact binary64 rationals.
    A=sp.Matrix([list(v) for v,t in model.bounds_poly])
    mat=np.array(A,float);rhs=np.array([t for v,t in model.bounds_poly])
    choices=[]
    for i in range(model.n):
        for sign in (1,-1):
            e=sp.eye(model.n)[:,i]*sign
            target=sign*model.box[(1-sign)//2,i]
            # Require enough dual value; a small cushion is optional.
            bl=[F(0)]*len(rhs)
            for cost in [-rhs,np.ones(len(rhs)),np.zeros(len(rhs))]:
                a=linprog(cost,A_eq=mat.T,b_eq=np.array(e,float).ravel(),bounds=(0,None),method='highs')
                if not a.success:continue
                ids=np.flatnonzero(a.x>1.e-8).tolist()
                sol=list(sp.linsolve((A[ids,:].T,e)))
                if not sol or not all(z.is_Rational and z>=0 for z in sol[0]):continue
                val=sum(F(x)*F(float(rhs[k])) for x,k in zip(sol[0],ids))
                if val>=F(float(target)):
                    choices.append([[k,str(x)] for k,x in zip(ids,sol[0])]);break
            else:raise ArithmeticError(('initial rectangle',i,sign,target))
    return choices


def check_centers(model,centers):
    D=sp.eye(5)
    for i in range(4):D[i+1,i]=-1
    D[:,4]=sp.Matrix([0,0,0,1,1])
    result=[]
    for center in centers:
        T=sp.Matrix(center['basis']);A=sp.Matrix(center['raw'])
        assert abs(T.det())==1 and T.T*A*T==D.T*D and A.det()==4
        geom=A.inv() if center['dual'] else A
        x=[sp.Rational(v) for v in center['shear']]
        N=sp.eye(5)+sum((q*action(V) for q,V in zip(x,model.units)),sp.zeros(5))
        c=[sp.Rational(v) for v in center['coeff']]
        assert all(v>0 for v in c)
        assert geom==(N*model.b).T*sp.diag(*[v*K for v,K in zip(c,model.blocks)])*(N*model.b)
        logs=[(ball(v)*(ball(model.det)/ball(geom.det())).root(5)).log() for v in c]
        assert all(arb(a)<=z and z<=arb(b) for (a,b),z in zip(center['logs'],logs))
        result.append((logs,list(map(ball,x))))
    return result


def split(model,lo,hi):
    weight=np.r_[np.sqrt(model.ranks[:-1]*(1+model.ranks[:-1])),np.full(model.t,np.sqrt(2*model.r))]
    j=np.argmax((hi-lo)*weight)
    a=lo.copy();b=hi.copy();a[j]=b[j]=(lo[j]+hi[j])/2
    return (lo,b),(a,hi)


def region(model,code):
    lo,hi=model.box
    for c in code:lo,hi=split(model,lo,hi)[int(c)]
    return lo,hi


def true_dist(model,lo,hi,mark):
    logs,x=mark;n=model.n;k=model.ranks
    dl=[arb(float(l)).union(arb(float(h))) for l,h in zip(lo,hi)]
    w=dl[:n]+[-sum((int(r)*dw for r,dw in zip(k,dl[:n])),arb(0))]
    v=sum((int(r)*abs(z-c).upper()**2 for z,c,r in zip(w,logs,k)),arb(0)).sqrt()
    u=arb(0)
    for ctr in product(*zip(lo[n:],hi[n:])):
        Z=sum(((arb(t)-b)*am(a) for t,b,a in zip(ctr,x,model.units)),arb_mat(model.r,model.r))
        # tr(K^-1 Z^t K Z), valid also in the nonorthonormal Eisenstein basis.
        K=am(model.blocks[0])
        A=K.inv()*Z.transpose()*K*Z
        square=sum((A[i,i] for i in range(model.r)),arb(0))
        u=max(u,square.upper())
    return v+(2*u*(logs[0]-logs[1]).exp()).sqrt()


def direct(model,lo,hi):
    # A fresh charge list, direct quotient basis/Gram matrix, and the original
    # incomplete-gamma differentiation code. All final ordinates are Arb balls.
    center=(lo+hi)/2
    c1=(-arb(1)/5-CFP)/X5
    c3=(-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER)/(X4*X5)
    const=[c3,arb(5).zeta()*(c1+PI*c3/15)]
    mats=[]
    for du in range(2):
        H=model.direct(center,du)
        U,Q=enumerate_box(H,11,4.8)
        for p,(z,w) in enumerate(Q,1):
            tr=U if p==1 else compound(U)
            vectors=z@tr.T
            assert int(abs(tr).max())*tr.shape[0]*int(abs(z).max())<2**50
            metric=H if p==1 else wedge(H)
            N=metric.nrows()
            prop=np.array([[float(metric[i,j].mid()) for j in range(N)] for i in range(N)])
            idx=np.maximum(256 if p==1 else 128,np.rint(256*((vectors@prop)*vectors).sum(axis=1)).astype(int))
            ts=[arb_mat(N,N),arb_mat(N,N)]
            for k in np.unique(idx):
                ii=idx==k
                v=vectors[ii];m=w[ii]
                assert int(abs(v).max())**2*int(m.sum())<2**53
                t=am((v.T*m)@v);fac=int(m.sum())
                for obj,(a,b) in enumerate(tangent(2*(p-1)+du,int(k))):
                    const[obj]+=fac*a;ts[obj]+=b*t
            mats.append((du,p,ts))
    # Interpolate exact degree-four tensors at an equispaced grid, by inversion
    # of the Bernstein collocation matrix independently of the power-basis method.
    xx=[sp.Rational(i,4) for i in range(5)]
    inverse=sp.Matrix([[comb(4,j)*x**j*(1-x)**(4-j) for j in range(5)] for x in xx]).inv()
    inv=am(inverse) if model.t==1 else am(sp.kronecker_product(inverse,inverse))
    allv=[]
    for w in product(*zip(lo[:model.n],hi[:model.n])):
        values=[]
        for s in product(range(5),repeat=model.t):
            u=[arb(l)+(arb(h)-arb(l))*i/4 for l,h,i in zip(lo[model.n:],hi[model.n:],s)]
            V=list(const);metrics=[model.direct([*w,*u],du) for du in range(2)]
            for du,p,ts in mats:
                G=metrics[du] if p==1 else wedge(metrics[du])
                for o in range(2):
                    V[o]+=sum((G[i,j]*ts[o][i,j] for i in range(G.nrows()) for j in range(G.nrows())),arb(0))
            values.append(V)
        res=inv*arb_mat(values)
        allv.extend([[res[i,j] for j in range(2)] for i in range(res.nrows())])
    return [min(bounds(z[i])[0] for z in allv) for i in range(2)]


def verify(task):
    dim,i,j,row,samples,folder=task
    ctx.prec=160
    model=Geometry(row,j)
    rec=json.load(gzip.open(Path(folder)/f'chart_{i:02d}_{j:02d}_root.json.gz','rt'))
    assert rec['id']==row['id'] and rec['index']==j and rec['prefix']=='' and rec.get('dim',4)==dim
    assert np.array_equal(np.array(rec['box']),model.box) and np.max(np.abs(model.box))<8
    coord=coord_bounds(model);centers=check_centers(model,rec['centers']);leaves=rec['leaves']
    if len(leaves)==0:assert rec['nodes']==0 and (model.box[0]>model.box[1]).any()
    else:
        codes=sorted(v[0] for v in leaves);D=max(map(len,codes))
        assert sum(1<<(D-len(c)) for c in codes)==1<<D and all(not b.startswith(a) for a,b in zip(codes,codes[1:]))
        assert rec['nodes']==2*len(leaves)-1
    thresholds=[arb(v) for a,v in model.bounds_poly]
    ind=[sp.Matrix(v) for v,t in model.bounds_poly]
    counts=Counter();good=[];closest=[1.e9,1.e9]
    for l in leaves:
        code,kind=l[:2];counts[kind]+=1
        if kind=='value':
            assert all(arb(x)>t for x,t in zip(l[2:],TARGET))
            closest=[min(a,b) for a,b in zip(closest,l[2:])]
            if all(float(t)+.05<x for x,t in zip(l[2:],TARGET)):good.append(code)
            continue
        lo,hi=region(model,code)
        if kind=='stable':
            k=l[2];v=ind[k]
            m=sum((int(y)*arb(h if y>=0 else a) for y,a,h in zip(v,lo,hi)),arb(0))
            assert m<=thresholds[k],(row['id'],j,code,k)
        elif kind=='hexagon':
            a,b=((2,-1),(-1,2),(1,1))[l[2]]
            z=a*arb(lo[-2]).union(arb(hi[-2]))+b*arb(lo[-1]).union(arb(hi[-1]))
            assert z>1 or z< -1
        elif kind=='D':assert true_dist(model,lo,hi,centers[l[2]])<RADIUS and arb(l[3])<RADIUS
        else:raise ArithmeticError((code,kind))
    checked=[]
    rng=np.random.default_rng(2753+i*91+j)
    for idx in rng.choice(len(good),min(samples,len(good)),replace=False):
        code=good[idx];lo,hi=region(model,code);stack=[(lo,hi,0)];lows=[]
        while stack:
            a,b,d=stack.pop();q=direct(model,a,b)
            if all(arb(v)>t for v,t in zip(q,TARGET)):lows.append(q);continue
            assert d<5,(row['id'],j,code,q)
            stack.extend((x,y,d+1) for x,y in split(model,a,b))
        checked.append(dict(code=code,pieces=len(lows),lower=np.min(lows,axis=0).tolist()))
    return dict(family=i,chart=j,id=row['id'],counts=dict(counts),nodes=rec['nodes'],boxes=checked,
                centers=len(centers),coordinate_witnesses=coord,value_minima=closest)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--dim',type=int,choices=(4,5),default=4);p.add_argument('--jobs',type=int,default=2)
    p.add_argument('--samples',type=int,default=2);p.add_argument('--families',type=int,nargs='*');p.add_argument('--out',type=Path);a=p.parse_args()
    tag='four' if a.dim==4 else 'five';folder=DATA/(tag+'_covers')
    rows=json.loads((DATA/(tag+'_factors.json')).read_text());iso=json.loads((DATA/(tag+'_isometries.json')).read_text())
    cat=missing(a.dim);assert [r['id'] for r in rows]==[r['id'] for r in cat] and len(rows)==len(iso)
    todo=[];total=0;classes=[]
    for i in (a.families or range(len(rows))):
        reps=exact_charts(rows[i],iso[i],cat[i]);total+=len(iso[i]);classes.append(rows[i]['id'])
        todo.extend((a.dim,i,j,rows[i],a.samples,str(folder)) for j in reps)
    with ProcessPoolExecutor(a.jobs) as pool:
        result=[]
        for z in pool.map(verify,todo):
            print(z['family'],z['chart'],z['counts'],len(z['boxes']),flush=True);result.append(z)
    cnt=Counter()
    for z in result:cnt.update(z['counts'])
    stats=dict(classes=classes,total_charts=total,representatives=len(result),leaves=dict(cnt),nodes=sum(r['nodes'] for r in result),
               center_witnesses=sum(r['centers'] for r in result),other_boxes=sum(len(r['boxes']) for r in result),records=result)
    (a.out or DATA/(tag+'_comparison_check.json')).write_text(json.dumps(stats,indent=2)+'\n')
    print({k:v for k,v in stats.items() if k!='records'},flush=True)
