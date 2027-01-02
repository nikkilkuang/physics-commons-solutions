"""Integer shell enumeration and Arb enclosures for values and Hessians.

Default runs the seven isolated forms. --gram reads an integral 5-by-5 Gram
matrix as JSON and certifies values at its determinant-one normalization.
"""
import argparse
import json
from functools import reduce
from math import gcd, isqrt
from pathlib import Path

import numpy as np
import sympy as sp
from flint import arb, arb_series, ctx
from numba import njit

ctx.prec = 112
PI = arb.pi()
HALF = arb(1)/2


def xi(z):
    return ((-z/2)*PI.log()).exp() * (z/2).gamma() * z.zeta()


X2, X3, X4, X5 = (xi(arb(i)) for i in range(2, 6))
XI2DER = xi(arb_series([2, 1], 2))[1]
CFP = (arb.const_euler() - (4*PI).log())/2
LIMIT = 2**63-1


def integer_multiple(m):
    den = sp.ilcm(1, *[sp.denom(t) for t in m])
    a = m * den
    return a / reduce(gcd, (abs(int(t)) for t in a))


def lattices():
    z = sp.eye(5)
    d = sp.eye(5)
    d[4,:] = sp.Matrix([[-1,-1,-1,-1,2]])
    a = sp.eye(5).col_join(sp.ones(1,5)*-1)
    w = sp.Matrix([2,2,-1,-1,-1,-1])/3
    ext = a[:,:4].row_join(w)
    def dual(b):
        return integer_multiple(b*(b.T*b).inv())
    return {'Z5':z,'D5':d,'D5dual':dual(d),'A5':a,'A5dual':dual(a),
            'A5plus2':integer_multiple(ext),'A5plus3':dual(ext)}


def directions(n):
    if n == 5:
        s = sp.zeros(5)
        s[0,1] = s[1,0] = 1
        return [sp.diag(1,-1,0,0,0), s]
    d = sp.diag(1,-1,0,0,0,0)
    p = sp.eye(6)-sp.ones(6)/6
    u,v = sp.Matrix([1,-1,0,0,0,0]), sp.Matrix([0,0,1,-1,0,0])
    return [6*p*d*p, u*v.T+v*u.T]


def ceil_upper(x):
    return int(x.upper().ceil().unique_fmpz())


def schur_tests(c):
    out = np.zeros((5,5,5), dtype=np.int64)
    for j in range(5):
        block = c[j:,j:]
        if j:
            block = block-c[j:,:j]*c[:j,:j].inv()*c[:j,j:]
        den = sp.ilcm(1,*[sp.denom(x) for x in block])
        out[j,j:,j:] = np.array(block*den,dtype=np.int64)
        yield j, out[j], int(den)


@njit(cache=True)
def integer_vectors(box, tests, cut):
    """Depth first enumeration with exact suffix Schur-complement tests."""
    rows = []
    x = -box.copy()
    j = 4
    while j < 5:
        if x[j] > box[j]:
            j += 1
            if j<5:
                x[j] += 1
            continue
        val = 0
        for k in range(j,5):
            for l in range(j,5):
                val += x[k]*tests[j,k,l]*x[l]
        if val <= cut[j]:
            if j:
                j -= 1
                x[j] = -box[j]
                continue
            for m in range(5):
                if x[m]:
                    if x[m]>0:
                        rows.append(x.copy())
                    break
        x[j] += 1
    a=np.empty((len(rows),5),dtype=np.int64)
    for k,x in enumerate(rows):
        a[k]=x
    return a


def all_vectors(c, bound):
    inv = c.inv()
    box = [isqrt(int(sp.floor(bound*inv[j,j]))) for j in range(5)]
    tests, cuts = [], []
    for _, test, den in schur_tests(c):
        assert int(abs(test).max())*sum(box)**2 < LIMIT and den*bound < LIMIT
        tests.append(test); cuts.append(den*bound)
    return integer_vectors(np.array(box), np.array(tests),np.array(cuts))


@njit(cache=True)
def add_moment(row, idx, amount):
    # Each accumulator consists of nonnegative counts or even moments.
    if amount < 0 or row[idx] > 9223372036854775807 - amount:
        raise OverflowError('integer shell moment')
    row[idx] += amount


@njit(cache=True)
def collect(rows, matrices, nv, nd):
    # The five matrices are C,C'_1,C''_1,C'_2,C''_2 (or C alone).
    prods = np.empty((len(matrices),len(rows),5),np.int64)
    vals = np.zeros((len(matrices),len(rows)),np.int64)
    for k in range(len(matrices)):
        for i in range(len(rows)):
            for j in range(5):
                val = 0
                for l in range(5):
                    val += rows[i,l]*matrices[k,l,j]
                prods[k,i,j]=val
                vals[k,i]+=val*rows[i,j]
    order = np.argsort(vals[0])
    vec = np.zeros((nv+1,len(matrices)),np.int64)
    plane = np.zeros((nd+1,len(matrices)),np.int64)
    for ii,i in enumerate(order):
        a=vals[0,i]
        if a<=nv:
            add_moment(vec[a],0,6)
            for k in range(1,len(matrices),2):
                add_moment(vec[a],k,6*vals[k,i]**2)
                add_moment(vec[a],k+1,6*vals[k+1,i])
        if 3*a*a>4*nd:
            continue
        for j in order[ii:]:
            b=vals[0,j]
            if 4*a*b>4*nd+a*a:
                break
            if i==j:
                continue
            dot=0
            for l in range(5):
                dot+=prods[0,i,l]*rows[j,l]
            if 2*abs(dot)>a:
                continue
            det=a*b-dot*dot
            if det>nd:
                continue
            # Only one ordering is visited for a=b. Each choice of u is counted
            # by the general reduced-basis rule, so double its weight here.
            equal=a==b
            edge=2*abs(dot)==a
            w=2 if equal and edge else (3 if edge else 6)
            add_moment(plane[det],0,w)
            for k in range(1,len(matrices),2):
                d1,d2=0,0
                for l in range(5):
                    d1+=prods[k,i,l]*rows[j,l]
                    d2+=prods[k+1,i,l]*rows[j,l]
                a1,b1=vals[k,i],vals[k,j]
                q1=a1*b+a*b1-2*dot*d1
                q2=vals[k+1,i]*b+a*vals[k+1,j]+2*a1*b1-2*d1*d1-2*dot*d2
                add_moment(plane[det],k,w*q1*q1)
                add_moment(plane[det],k+1,w*q2)
    return vec,plane


def shells(c, derivatives, vector_cut, area_cut):
    c=sp.Matrix(c)
    scale=1/arb(int(c.det())).root(5)
    nv=ceil_upper(vector_cut/scale)
    nd=ceil_upper((area_cut/scale)**2)
    small=all_vectors(c, min(int(c[i,i]) for i in range(5)))
    ci=np.array(c,dtype=np.int64)
    amin=int(((small@ci)*small).sum(axis=1).min())
    # b<=D/a+a/4 decreases until a=2 sqrt(D), beyond the range for u.
    col=max(nv,(4*nd+amin**2)//(4*amin),isqrt(4*nd//3))
    rows=all_vectors(c,col)
    mats=np.array([np.array(a,dtype=np.int64) for a in [c]+derivatives])
    # Bound intermediate dot products, determinant derivatives and their squares.
    max_x=int(abs(rows).max())
    max_entry=int(abs(mats).max())
    assert 25*max_x**2*max_entry < LIMIT
    # The following bound uses |S|op<=12 for the stated directions, and
    # det<=nd when its derivatives are accumulated.
    assert 10*(300*col)**2 < LIMIT
    assert 6*(24*nd)**2 < LIMIT
    assert 6*(12*col)**2 < LIMIT
    vec,plane=collect(rows,mats,nv,nd)
    return scale, (amin*scale).sqrt(), vec,plane


def J(seq,x):
    ex=(-x).exp()
    if seq == -1:
        j0=-(-x).ei()
        return [ex-x*j0,j0,ex/x]
    if seq == 0:
        return [-(-x).ei(),ex/x,ex*(1+1/x)/x]
    if seq in (1.5,2.5):
        p=.5
        v=(PI/x).sqrt()*x.sqrt().erfc()
    else:
        p=1
        v=ex/x
    out=[]
    while p<=seq+2:
        if p>=seq:
            out.append(v)
        v=(ex+arb(p)*v)/x
        p+=1
    return out


def vec_kernel(q,dual):
    f1=J(0 if dual else 2.5,PI*q)
    v,w=J(1,PI*q),J(1.5,PI*q)
    f2=[a-b/4 for a,b in (zip(w,v) if dual else zip(v,w))]
    return [(x[0],-PI*x[1],PI**2*x[2]) for x in (f1,f2)]


def pl_kernel(q,dual):
    a=q.sqrt()
    y=2*PI*a
    j,k,l=J(4 if dual else -1,y)
    return 2*j/a,-(j+y*k)/a**3,(3*(j+y*k)+y*y*l)/(2*a**5)


def tails(ell,v,r):
    """Absolute truncation bounds for value and unit-Frobenius second derivative."""
    v,r=arb(v),arb(r)
    assert v>=4 and r>=3
    def nv(t):
        return (1+2*t.sqrt()/ell)**5
    def npairs(t):
        return (1+4*t.sqrt()/ell)**5*(1+2*t/ell**2+2*t.sqrt()/ell)**5
    vec=2*nv(v+1)*(-PI*v).exp()
    plane=2*npairs(r+1)*(-2*PI*r).exp()
    return [vec,2*(PI*(v+1)+1)*vec],[plane,50*plane]


def calculate(cases,dirs,vc,rc):
    n=len(dirs)
    v1=[-arb(1)/5-CFP]+[arb(0) for _ in dirs]
    v2=[-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER]+[arb(0) for _ in dirs]
    counts=[]
    for dual,(c,derivs) in enumerate(cases):
        scalar,ell,vec,pl=shells(c,derivs,vc,rc)
        counts.append({'gram':np.array(c,dtype=int).tolist(), 'vector_mass':int(vec[:,0].sum())//6,
                       'plane_mass':int(pl[:,0].sum())//6,'min_length':str(ell)})
        for p,arr in enumerate((vec,pl),1):
            scale=scalar**p
            for norm in np.flatnonzero(arr[:,0]):
                row=arr[norm]
                q=int(norm)*scale
                kernels=[pl_kernel(q,dual)] if p==2 else vec_kernel(q,dual)
                for acc,(f,df,ddf) in zip([v2] if p==2 else [v1,v2],kernels):
                    acc[0]+=int(row[0])*f/6
                    for j,b in enumerate(dirs):
                        acc[j+1]+=(int(row[2*j+1])*scale**2*ddf+
                                   int(row[2*j+2])*scale*df)/(6*b)
        vb,pb=tails(ell,vc,rc)
        for j in range(n+1):
            k=int(j>0)
            v1[j]+=arb(0,vb[k])
            v2[j]+=arb(0,arb(5)/4*vb[k]+pb[k])
    v1=[x/X5 for x in v1]
    v2=[x/(X4*X5) for x in v2]
    wil=[arb(5).zeta()*(a+PI*b/15) for a,b in zip(v1,v2)]
    return {'E1':list(map(str,v1)),'E3':list(map(str,v2)),
            'Wilson':list(map(str,wil)),'shells':counts}


def certify_lattice(b,vc,rc):
    dd=directions(b.rows)
    cases=[]
    for basis in [b,integer_multiple(b*(b.T*b).inv())]:
        c=basis.T*basis
        ds=[basis.T*m*basis for s in dd for m in (s,s*s)]
        div=reduce(gcd,(abs(int(x)) for a in [c]+ds for x in a))
        cases.append((c/div,[m/div for m in ds]))
    return calculate(cases,[int((m*m).trace()) for m in dd],vc,rc)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--gram',type=Path)
    ap.add_argument('--area',type=int,default=9)
    ap.add_argument('--vector',type=int,default=18)
    ap.add_argument('--out',type=Path,required=True)
    ap.add_argument('--lattice',choices=list(lattices()),action='append')
    args=ap.parse_args()
    out={'area':args.area,'vector':args.vector,'precision':ctx.prec,'forms':{}}
    if args.gram:
        c=sp.Matrix(json.loads(args.gram.read_text()))
        if c.shape!=(5,5) or c!=c.T or not all(sp.denom(x)==1 for x in c) or not c.is_positive_definite:
            raise ValueError('supply a positive definite integral symmetric matrix of size five')
        out['forms']['input']=calculate([(integer_multiple(c),[]),(integer_multiple(c.inv()),[])],
                                        [],args.vector,args.area)
        args.out.write_text(json.dumps(out,indent=2)+'\n')
    else:
        for name,b in lattices().items():
            if args.lattice and name not in args.lattice:
                continue
            data=certify_lattice(b,args.vector,args.area)
            out['forms'][name]=data
            args.out.write_text(json.dumps(out,indent=2)+'\n')
            print(name,data['E3'],data['Wilson'],flush=True)
