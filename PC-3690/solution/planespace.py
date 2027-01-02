"""Coordinates and parabolic exclusion on the 39 two-dimensional fixed cones."""
from functools import lru_cache
from itertools import combinations,permutations,product
from fractions import Fraction
from math import gcd
from pathlib import Path
import json
import numpy as np
import sympy as sp
from flint import arb,arb_mat,fmpz_mat

from certify import PI,X2,X4,X5,XI2DER,CFP,integer_multiple,xi
from lines import DATA,levi,lll,ball,key
from ambient import am,bounds


def models(row):
    c=sp.Matrix(row['base']); fs=list(map(sp.Matrix,row['forms']))
    for j in range(2,26):
        d=c.inv()*sum((z*j**i for i,z in enumerate(fs)),sp.zeros(5))
        vals=d.eigenvals()
        if len(vals)==3:break
    assert len(vals)==3
    eig=sorted(vals,key=lambda t:(not bool(t.is_Rational),vals[t],float(t)))
    ranks=[vals[t] for t in eig]
    proj=[]
    for t in eig:
        p=sp.eye(5)
        for v in eig:
            if v!=t:p=p*(d-v*sp.eye(5))/(t-v)
        proj.append(p.applyfunc(sp.simplify))
    assert sum(proj,sp.zeros(5))==sp.eye(5)
    # A single element with three eigenvalues alone does not prove the whole
    # invariant cone is diagonal in its eigenspaces. Verify all given forms.
    for f in fs:
        op=c.inv()*f
        for pp,rr in zip(proj,ranks):
            assert (op*pp-sp.trace(op*pp)*pp/rr).applyfunc(sp.simplify)==sp.zeros(5)
    roots=set().union(*(t.atoms(sp.Pow) for t in eig))
    rad=[p for p in roots if p.exp==sp.Rational(1,2)]
    D=int(rad[0].base) if rad else 0
    if D:
        assert ranks==[1,2,2]
        lambdas=[(Fraction(-8,5),0),(Fraction(2,5),1),(Fraction(2,5),-1)]
        period=None
        # Search norm-one or minus-one units, including the half-integer order.
        for b in range(1,1001):
            for norm in (1,-1):
                a2=D*b*b+4*norm
                if a2<=0:continue
                a=sp.integer_nthroot(a2,2)
                if not a[1]:continue
                a=int(a[0])
                u=(a+b*sp.sqrt(D))/2
                ur=(a-b*sp.sqrt(D))/2
                if u<=1:continue
                z=(proj[0]+u*proj[1]+ur*proj[2]).applyfunc(sp.simplify)
                if all(v.is_Integer for v in z):
                    assert abs(z.det())==1
                    period=(int(a),int(b),z)
                    break
            if period:break
        assert period
    else:
        lambdas=[tuple(Fraction(2*(5*int(i==h)-ranks[h]),5) for h in (0,1)) for i in range(3)]
        period=None
    raw=[]
    for dual in (False,True):
        ms=[(p*c.inv() if dual else c*p).applyfunc(sp.expand) for p in proj]
        az=[m.applyfunc(lambda t:t.coeff(sp.sqrt(D),0) if D else t) for m in ms]
        bz=[m.applyfunc(lambda t:t.coeff(sp.sqrt(D)) if D else 0) for m in ms]
        assert all(a+(sp.sqrt(D)*b if D else sp.zeros(5))==m for m,a,b in zip(ms,az,bz))
        den=sp.ilcm(1,*[sp.denom(t) for m in az+bz for t in m])
        div=gcd(*(int(t*den) for m in az+bz for t in m))
        raw.append([(a*den/div,b*den/div) for a,b in zip(az,bz)])
    return ranks,D,raw,[tuple(Fraction(t) for t in r) for r in lambdas],period


def sub_sum(raw,ids):
    a=sum((raw[i][0] for i in ids),sp.zeros(5));b=sum((raw[i][1] for i in ids),sp.zeros(5))
    assert b==sp.zeros(5)
    return a


class End:
    def __init__(self,model,ids):
        self.ranks,D,raw,self.lam,_=model
        self.js=tuple(ids);self.hs=tuple(i for i in range(len(self.ranks)) if i not in ids)
        short=sub_sum(raw[0],self.js);long=sub_sum(raw[0],self.hs)
        k=short.rank();l=5-k
        self.k=k
        h,t=fmpz_mat(np.array(long.T,dtype=int).tolist()).hnf(transform=True)
        order=sorted(range(5),key=lambda i:any(h[i,j] for j in range(5)))
        u=sp.Matrix(t.tolist())[order,:].T
        assert abs(u.det())==1 and long*u[:,:k]==sp.zeros(5,k)
        c=u.T*(short+long)*u
        a=c[:k,:k]; b=c[k:,k:]-c[k:,:k]*a.inv()*c[:k,k:]
        # Exact squared coordinate lengths on short primal and long dual
        # blocks in the adapted integral basis, before volume normalization.
        ui=u.inv()
        scalar=(sub_sum(raw[0],range(len(self.ranks)))*sub_sum(raw[1],range(len(self.ranks))))[0,0]
        self.blocks=[]
        for ids0,du,tr in [(self.js,0,u[:,:k]),(self.hs,1,ui.T[:,k:])]:
            pieces=[]
            for i in ids0:
                ra,rb=raw[du][i]
                den=scalar if du else 1
                pieces.append(tuple(tr.T*m*tr/den for m in (ra,rb)))
            self.blocks.append(pieces)
        self.surd=D
        self.ratio=ball(b.det()).root(2*l)/ball(a.det()).root(2*k)
        aa=lll(a);bi=lll(b.inv())
        self.d0=(ball(max(aa[i,i] for i in range(k)))*ball(max(bi[j,j] for j in range(l)))).sqrt()
        a=integer_multiple(aa);b=integer_multiple(bi.inv())
        self.positive=[];self.target=[]
        for p,twos in [(1,6),(4,6),(2,6),(3,6),(1,5),(3,5)]:
            group=[]
            for j in range(max(0,p-l),min(p,k)+1):
                h=p-j
                e=Fraction((5*j-k*p)*twos,5)+(k-j)*h
                if twos==5 and not e:continue
                coeff=arb(1)
                for i in range(h):coeff*=xi(arb(twos-k+j-i))/xi(arb(twos-i))
                coeff*=levi(k,j,twos-h,key(a))*levi(l,h,twos-k+j,key(b))
                group.append((arb(e.numerator)/e.denominator,coeff,j,twos-h,h,twos-k+j))
            (self.positive if twos==6 else self.target).append(group)

    @lru_cache(maxsize=256)
    def coeffs(self,du,indices):
        from optimize import integer_reduce
        pieces=self.blocks[du]
        ids=self.hs if du else self.js
        logs=np.array(indices)/4.
        ms=[np.array(a+b*sp.sqrt(self.surd),float) for a,b in pieces]
        ref=sum(mat*np.exp((-2 if du else 2)*x) for mat,x in zip(ms,logs))
        tr=sp.Matrix(integer_reduce(ref)[1])
        assert abs(tr.det())==1
        diag=[]
        for a,b in pieces:
            ca,cb=tr.T*a*tr,tr.T*b*tr
            diag.append([ball(ca[j,j])+arb(self.surd).sqrt()*ball(cb[j,j]) for j in range(ca.rows)])
        return diag

    def shear_product(self,vertices):
        ds=[]
        for du,ids in [(0,self.js),(1,self.hs)]:
            ref=[sum(float(v[i].mid()) for v in vertices)/len(vertices) for i in ids]
            off=sum(ref)/len(ref)
            co=self.coeffs(du,tuple(round(4*(w-off)) for w in ref))
            at=[]
            for v in vertices:
                scales=[(v[i]*(-2 if du else 2)).exp() for i in ids]
                at.append(max(sum(f*a for f,a in zip(scales,col)).upper() for col in zip(*co)))
            ds.append(at)
        return max((a*b).upper() for a,b in zip(*ds)).sqrt()

    def geometry(self,vertices):
        # vertices specify uncentered log LENGTHS; every quantity below uses differences.
        js,hs=self.js,self.hs
        r=self.ranks;k=self.k;l=5-k
        a=[sum(v[j]*r[j] for j in js)/k for v in vertices]
        b=[sum(v[j]*r[j] for j in hs)/l for v in vertices]
        def high(vals):return max(t.upper() for t in vals)
        def low(vals):return min(t.lower() for t in vals)
        gap=low([v[j]-v[i] for v in vertices for i in js for j in hs])
        logs=[u-t for t,u in zip(a,b)]
        Rlo=self.ratio*low(logs).exp();Rhi=self.ratio*high(logs).exp()
        al=high([t-v[i] for v,t in zip(vertices,a) for i in js])
        ah=high([v[i]-t for v,t in zip(vertices,a) for i in js])
        bl=high([t-v[i] for v,t in zip(vertices,b) for i in hs])
        bh=high([v[i]-t for v,t in zip(vertices,b) for i in hs])
        return gap,Rlo,Rhi,al,ah,bl,bh

    def test(self,vertices,global_end=False):
        gap,Rlo,Rhi,al,ah,bl,bh=self.geometry(vertices)
        k=self.k;l=5-k
        if global_end:
            gap_factor=gap.exp()/self.d0
            if not 2*PI*arb('.6')*gap_factor>50:return [-1e300,-1e300]
        else:
            if gap<arb(-1):return [-1e300,-1e300]
            gap_factor=1/self.shear_product(vertices)
            if not 2*PI*gap_factor>4:return [-1e300,-1e300]
        t=[]
        for ts in self.positive:
            total=arb(0)
            # The maximal-intersection orbit is independent of every shear.
            # Its Fourier coefficients at nonzero frequencies vanish.
            for e,cf,j,sa,h,sb in ts[:-1]:
                grow=sa*min((j*al).upper(),((k-j)*ah).upper())+sb*min((h*bl).upper(),((l-h)*bh).upper())
                total+=cf*(Rhi if e>=0 else Rlo)**e*grow.exp()
            t.append(total)
        ve=2*arb(6).zeta()*(t[0]+t[1])/PI**3
        pe=48*arb(6).zeta()*arb(5).zeta()*(t[2]+t[3])/(2*PI)**5
        losses=[]
        opts=[('.6',32)] if global_end else [('.56',16),('.69',32),('.8',64),('.88',128),('.94',256)]
        for th,disk in opts:
            theta=arb(th)
            b=1-theta**2-(1+theta**2)*((arb('3.2')/disk).exp()-1)
            assert b>0
            z=2*PI*theta*gap_factor
            q=(-z).exp()
            # Exact sup-norm mode-count series, for all 0<q<1.
            from math import comb,factorial
            from sympy.functions.combinatorial.numbers import stirling
            n=k*l
            shell=arb(0)
            for j in range(n):
                c=comb(n,j)*2**j*(1-(-1)**(n-j))
                if not c:continue
                sj=q/(1-q) if j==0 else sum(int(stirling(j,i,kind=2))*factorial(i)*q**i/(1-q)**(i+1) for i in range(1,j+1))
                shell+=c*sj
            losses.append((disk*shell/b**3).upper())
        loss=min(losses)
        err1=loss*ve/X5
        err3=loss*(arb(5)/4*ve+pe)/(X4*X5)
        pos=[]
        herm=(arb(3).sqrt()/2)**15
        for ts in self.target:
            e,cf,*_=ts[-1]
            lower=e*Rlo**e*herm
            if not global_end:
                val=arb(0)
                for e,cf,j,sa,h,sb in ts:
                    lost=sa*min((j*ah).upper(),((k-j)*al).upper())+sb*min((h*bh).upper(),((l-h)*bl).upper())
                    val+=e*cf*Rlo**e*(-lost).exp()
                lower=max(val.lower(),lower.lower())
            pos.append(lower)
        w1=pos[0]-arb(k)/(5*X5)-err1
        w3=pos[1]-arb([3,6,4,2][k-1])*X2/(5*X4*X5)-err3
        return [bounds(w3)[0],bounds(arb(5).zeta()*(w1+PI*w3/15))[0]]


def all_ends(model):
    ids=[(i,) for i in range(3)]+list(combinations(range(3),2)) if not model[1] else [(0,),(1,2)]
    return {i:End(model,i) for i in ids}


def r_vertices(lam,box):
    l,r,b,t=box
    return [[sum(arb(z)*f.numerator/f.denominator for z,f in zip(coords,row))/2 for row in lam]
            for coords in product([l,r],[b,t])]


def domain(model,ends):
    ranks,D,_,lam,period=model
    if D:
        a,b,z=period
        half=((a+b*arb(D).sqrt())/2).log()
        Y=math_ceil(float(half.upper())*32)/32
        assert arb(Y)>=half
        s=[]
        for sign,ids in [(1,(0,)),(-1,(1,2))]:
            for n in range(1,65):
                u=n/4
                verts=r_vertices(lam,(sign*u,sign*u,-Y,Y))
                if min(ends[ids].test(verts,True))>0:break
            else:raise ArithmeticError('cusp cutoff')
            s.append(sign*u)
        return (s[1],s[0],-Y,Y),dict(unit=[a,b],radicand=D,matrix=np.array(z,int).tolist(),half_period=str(half),edges=s)
    tests=[]
    for perm in permutations(range(3)):
        for sep in (1,2):
            ids=tuple(sorted(perm[:sep]));end=ends[ids]
            for n in range(1,65):
                g=arb(n)/4
                verts=[]
                for w in [arb(0),g]:
                    v=[0]*3
                    for i,z in zip(perm,[arb(0),g if sep==1 else w,g+w]): v[i]=z
                    verts.append(v)
                if min(end.test(verts,True))>0:break
            else:raise ArithmeticError('cusp cutoff')
            tests.append(dict(order=perm,split=sep,edge=n/4))
    B=2*max(x['edge'] for x in tests)
    return (-B,B,-B,B),tests


def math_ceil(x):
    import math
    return math.ceil(x)


if __name__=='__main__':
    rows=[r for r in json.loads((DATA/'strata_catalogue.json').read_text()) if r['dim']==2]
    out={}
    for i,r in enumerate(rows):
        model=models(r);ends=all_ends(model)
        box,detail=domain(model,ends)
        out[r['id']]=dict(box=box,details=detail)
        print(i,r['id'],box,flush=True)
        (DATA/'plane_domains.json').write_text(json.dumps(out,indent=2)+'\n')
