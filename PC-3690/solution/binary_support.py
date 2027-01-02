"""Positive finite-sum lower support in the nine three-dimensional binary families."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import comb

import numpy as np
import sympy as sp
from flint import arb, arb_mat

from ambient import bounds
from box_charges import enumerate_box
from ewald import compound
from flat_support import CONST, DEN, MAXQ, STABLE, TABLE, saturated_basis
from lines import ball
from reduce_search import match_d


def am(matrix):
    return arb_mat([[ball(t) for t in row] for row in matrix.tolist()])


def wedge(a):
    return sp.Matrix(compound(np.array(a, dtype=object)).tolist())


def polynomial_sectors(matrices):
    """Integer nodes recover the exact shear polynomials of the exterior metrics."""
    vandermonde = sp.Matrix([[x**j for j in range(5)] for x in range(5)])
    interpolation = vandermonde.inv()
    values = [[], []]
    for x in range(5):
        m = [a + x*b + x*x*c for a,b,c in matrices]
        values[0].append(m)
        squares = [wedge(g) for g in m]
        values[1].append([squares[i] if i == j else wedge(m[i]+m[j])-squares[i]-squares[j]
                          for i,j in combinations_with_replacement(range(3), 2)])
    result = []
    for p, vals in enumerate(values):
        shape = vals[0][0].rows
        coeff = [[sum((interpolation[j, x]*vals[x][k] for x in range(5)), sp.zeros(shape))
                  for j in range(5)] for k in range(len(vals[0]))]
        den = sp.ilcm(1, *[t.q for h in coeff for m in h for t in m])
        result.append((int(den), [[np.asarray(m*den, dtype=object) for m in h] for h in coeff]))
    return result


class Chart:
    def __init__(self, row, chart, local_systole=None, strict_stable=False):
        self.name = row['id']
        self.s = int(row['scalar'])
        self.r = int(row['copies'])
        self.chart = chart
        self.lattice = sp.Matrix(row['orbit'][chart])
        self.K0, self.K = sp.Matrix(row['K0']), sp.Matrix(row['K'])
        self.Kall = sp.diag(self.K0, self.K, self.K)
        s,r = self.s,self.r
        self.det = self.lattice.det()**2*self.Kall.det()
        self.scale = 1/ball(self.det).root(5)
        self.ranks = np.array([s,r,r])
        self.base = []
        self.sectors = [None]*4
        self.poly = []
        self.linear = [(-Fraction(r,s),-Fraction(r,s)),(Fraction(1),Fraction(0)),(Fraction(0),Fraction(1))]
        axis_limits = {}
        for du in (0, 1):
            l = self.lattice if not du else self.lattice.inv().T
            k = self.Kall if not du else self.Kall.inv()
            scale = self.scale if not du else 1/self.scale
            n = sp.zeros(5)
            if not du:
                n[s:s+r,s+r:]=sp.eye(r)
            else:
                n[s+r:,s:s+r]=-sp.eye(r)
            mats=[]
            for indices in [slice(0,s),slice(s,s+r),slice(s+r,5)]:
                a=sp.zeros(5)
                a[indices,indices]=k[indices,indices]
                mats.append((l.T*a*l,l.T*(a*n+n.T*a)*l,l.T*n.T*a*n*l))
            self.base.append((scale,mats))
            for p,(den,coeff) in enumerate(polynomial_sectors(mats)):
                self.sectors[2*p+du]=(scale**(p+1)/den,coeff)
            # Scalar and either the first primal or last dual copy are shear-independent.
            for j in (0, 1+du):
                others=sum((g[0] for i,g in enumerate(mats) if i!=j),sp.zeros(5))
                b=saturated_basis(others,int(self.ranks[j]))
                g=b.T*mats[j][0]*b
                assert n*l*b==sp.zeros(5,b.cols)
                sqdet=ball(g.det())*scale**b.cols
                vol=STABLE**2 if local_systole is None else (arb(local_systole) if b.cols in (1,4) else 3*arb(local_systole)**2/4)
                if strict_stable:
                    vol=max(arb(1),vol)
                threshold=(vol.log()-sqdet.log())/b.cols
                low=bounds(threshold)[0]
                lin=[(1-2*du)*t for t in self.linear[j]]
                self.poly.append((lin,low))
                axis_limits[j,du]=low
        # In a reduced binary form exp(w2-w1) + x^2 >= 1, |x| <= 1/2.
        self.gap=bounds((arb(3)/4).log())[0]
        amin=axis_limits[1,0]
        bmax=-axis_limits[2,1]
        self.box=np.array([[np.floor(64*t)/64 for t in (amin,np.nextafter(amin+self.gap,-np.inf),-.5)],
                           [np.ceil(64*t)/64 for t in (np.nextafter(bmax-self.gap,np.inf),bmax,.5)]])
        self.poly.append(([-1,1],self.gap))
        self.slope_lower = bounds(arb(r)/s)[0]
        self.slope_upper = bounds(arb(r)/s)[1]
        # Store rational coefficients as interval endpoints (r/s may be 1/3).
        self.ineq = [(np.array([bounds(ball(sp.Rational(v))) for v in a]),z) for a,z in self.poly]
        self.candidates=self.make_candidates()
        self.table=np.load(TABLE,mmap_mode='r')

    def metric(self,w1,w2,x,du):
        scale,mats=self.base[du]
        a,b,u = arb(w1),arb(w2),arb(x)
        logw=[-self.r*(a+b)/self.s,a,b]
        return sum(((am(m[0])+u*am(m[1])+u*u*am(m[2]))*((1-2*du)*w).exp()
                    for m,w in zip(mats,logw)),arb_mat(5,5))*scale

    def lower_pair(self,lo,hi):
        """Loewner lower metrics retaining the scalar block and the two binary scales."""
        mid=(lo[2]+hi[2])*.5
        shear=max(abs(arb(lo[2])-arb(mid)).upper(),abs(arb(hi[2])-arb(mid)).upper())
        out=[]
        for du in (0,1):
            r,s=self.r,self.s
            logs=([-arb(r)*(arb(hi[0])+arb(hi[1]))/s,arb(lo[0]),arb(lo[1])] if du==0
                  else [arb(r)*(arb(lo[0])+arb(lo[1]))/s,-arb(hi[0]),-arb(hi[1])])
            d=shear*((logs[1+du]-logs[2-du])/2).exp()
            fac=1/((1+d*d/4).sqrt()+d/2)**2
            scale,mats=self.base[du]
            out.append(sum(((am(m[0])+arb(mid)*am(m[1])+arb(mid)**2*am(m[2]))*
                       w.exp()*(fac if j else 1) for j,(m,w) in enumerate(zip(mats,logs))),arb_mat(5,5))*scale)
        return out

    def packet(self,center,vc=9,rc=4,lower_factor=1,lower_pair=None):
        packet=[None]*4
        for du in (0,1):
            lower=self.metric(*center,du)*lower_factor if lower_pair is None else lower_pair[du]
            u,charges=enumerate_box(lower,vc,rc)
            for p,(q,wt) in enumerate(charges):
                scale,coeff=self.sectors[2*p+du]
                t=compound(np.array(u,dtype=object)) if p else np.array(u,dtype=object)
                cols=[];nonzero=[]
                for i,g in enumerate(coeff):
                    for j,m in enumerate(g):
                        if np.any(m):
                            a=t.T@m@t
                            assert len(a)**2 * int(abs(a).max())*int(abs(q).max())**2 < 2**60
                            nums=((q@np.asarray(a,dtype=np.int64))*q).sum(axis=1)
                            cols.append(nums);nonzero.append((i,j))
                data,idx=np.unique(np.column_stack(cols),axis=0,return_inverse=True)
                assert int(abs(data).max())<2**48 and int(wt.max())*len(wt)<2**45
                weights=np.zeros(len(data),np.int64)
                np.add.at(weights,idx,wt)
                packet[2*p+du]=(data.astype(float),abs(data).astype(float),weights,np.array(nonzero),
                                 float(scale.mid()),bounds(scale)[1],len(coeff))
        return packet

    def make_candidates(self):
        # Rational unnormalized D Gram matrices, integral on the chart lattice.
        d=sp.eye(5)
        for j in range(4):d[j+1,j]=-1
        d[:,4]=sp.Matrix([0,0,0,1,1]);g=d.T*d
        candidates=[]
        small,large=self.box
        if any(small>large):return []
        log0hi=-self.r*(arb(small[0])+arb(small[1]))/self.s
        li=self.lattice.inv()
        steps=[int(sp.ilcm(1,*[z.q for z in li[:,j]])) for j in range(5)]
        first=min(range(self.s),key=lambda i:steps[i]**2*self.K0[i,i])
        copy=min(range(self.r),key=lambda i:steps[self.s+i]**2*self.K[i,i])
        c0=steps[first]**2*self.K0[first,first]
        c1=steps[self.s+copy]**2*self.K[copy,copy]
        c12=steps[self.s+copy]*steps[self.s+self.r+copy]*self.K[copy,copy]
        for du,target in enumerate((g,4*g.inv())):
            cs=1/ball(target.det()).root(5)
            scal=self.scale/cs
            hi0=int((ball(c0)*scal*log0hi.exp()).upper().ceil().unique_fmpz())
            hi1=int((ball(c1)*scal*arb(large[0]).exp()).upper().ceil().unique_fmpz())
            for v0 in range(1,hi0+1):
                a0=sp.Rational(v0,c0)
                for v1 in range(1,hi1+1):
                    a1=sp.Rational(v1,c1)
                    a2=(target.det()/(self.det*a0**self.s))**sp.Rational(1,self.r)/a1
                    if not a2.is_Rational:continue
                    pars=[list(bounds((ball(v)/scal).log())) for v in (a0,a1,a2)]
                    if any(pars[j+1][0]>large[j] or pars[j+1][1]<small[j] for j in range(2)):continue
                    mx=int(sp.floor(a1*c12/2))
                    for v12 in range(-mx,mx+1):
                        x=sp.Rational(v12,c12)/a1
                        k=sp.diag(a0*self.K0,sp.kronecker_product(sp.Matrix([[a1,a1*x],[a1*x,a2+a1*x*x]]),self.K))
                        m=self.lattice.T*k*self.lattice
                        if not all(v.is_Integer for v in m):continue
                        u,_=match_d(np.asarray(m,float)*float(cs.mid()),du)
                        if u is None:continue
                        u=sp.Matrix(u)
                        assert abs(u.det())==1 and u.T*m*u==target
                        candidates.append(dict(dual=du,scalars=list(map(str,(a0,a1,a2,x))),
                                               basis=[[int(t) for t in row] for row in u.tolist()],
                                               parameters=pars+[list(bounds(ball(x)))]))
        return candidates


@lru_cache(65536)
def exp_at(a,b,c,d,e,f):
    return bounds((arb(a)*c/d+arb(b)*e/f).exp())[1]


def log_scales(chart,coords,du,p):
    slopes=chart.linear if not p else [tuple(a+b for a,b in zip(chart.linear[i],chart.linear[j]))
                                      for i,j in combinations_with_replacement(range(3),2)]
    sf=1-2*du
    return np.array([exp_at(*coords,sf*a.numerator,a.denominator,sf*b.numerator,b.denominator)
                     for a,b in slopes])


def tangent(chart,packet,center):
    intercept=CONST.copy()
    all_lo=[];all_hi=[]
    for n,(labels,absolute,weights,pos,sc,upper,ns) in enumerate(packet):
        p,du=divmod(n,2)
        es=log_scales(chart,tuple(center[:2]),du,p)
        q=labels@(sc*es[pos[:,0]]*center[2]**pos[:,1])
        index=np.maximum(DEN if not p else DEN//2,np.minimum(2*MAXQ*DEN,q*DEN+.5).astype(int))
        # Omitting any positive kernel on the stable sublevel is legitimate.
        mask=index<=MAXQ*DEN
        ii=np.minimum(index,MAXQ*DEN)
        const=chart.table[n,ii,:,0]*weights[:,None]
        const[~mask]=0
        # Round all positive summands down before a summation with a standard
        # product/sum roundoff envelope. Only their lower sum is needed.
        factor=np.ldexp(len(q)+2.,-49)
        assert factor<1e-6
        c=np.nextafter(np.sum(const,axis=0)*(1-factor),-np.inf)
        intercept=np.nextafter(intercept+c,-np.inf)
        w=np.nextafter(np.nextafter(chart.table[n,ii,:,1]*weights[:,None],np.inf)*upper,np.inf)
        w[~mask]=0
        mat=w.T@labels
        radii=np.nextafter((w.T@absolute)*factor+2.**-800,np.inf)
        clo=np.zeros((2,ns,5));chi=np.zeros_like(clo)
        clo[:,pos[:,0],pos[:,1]]=np.nextafter(mat-radii,-np.inf)
        chi[:,pos[:,0],pos[:,1]]=np.nextafter(mat+radii,np.inf)
        all_lo.append(clo);all_hi.append(chi)
    return intercept,np.concatenate(all_lo,axis=1),np.concatenate(all_hi,axis=1)


@lru_cache(32768)
def bernstein(left,right):
    # Degree-four Bernstein coefficients of x^k on the parameter interval.
    a,b=Fraction(left),Fraction(right);span=b-a
    def iv(v):
        n=float(v)
        return np.nextafter(n,-np.inf),np.nextafter(n,np.inf)
    return np.array([[iv(sum(Fraction(comb(k,j)*comb(i,j),comb(4,j))*span**j*a**(k-j)
                             for j in range(min(i,k)+1))) for k in range(5)] for i in range(5)])


def low_bound(chart,support,lo,hi):
    # Spectral beta_j(x) are positive; hence using upper logarithmic weights is safe
    # before the conversion to Bernstein coefficients.
    const,clo,chi=support
    e=np.array([np.concatenate([log_scales(chart,w,du,p) for p in (0,1) for du in (0,1)])
                for w in product(*zip(lo[:2],hi[:2]))])
    a=e@clo
    b=e@chi
    rad=(e@np.maximum(abs(clo),abs(chi)))*2.**-44+2.**-800
    lower=np.nextafter(a-rad,-np.inf);upper=np.nextafter(b+rad,np.inf)
    weights=bernstein(lo[2],hi[2])
    ev=np.maximum.reduce([u[:,:,None,:]*weights[None,None,:,:,k]
                          for u in (lower,upper) for k in (0,1)])
    mags=np.maximum(abs(lower),abs(upper))[:,:,None,:]*np.max(abs(weights),axis=2)
    costs=np.sum(ev,axis=-1)+np.sum(mags,axis=-1)*2.**-46+2.**-800
    return np.nextafter(const-np.nextafter(costs.max(axis=(1,2)),np.inf),-np.inf)


def poly_out(chart,lo,hi):
    xy=np.array([lo[:2],hi[:2]])
    for i,(a,t) in enumerate(chart.ineq):
        m=np.amax([xy*a[:,0],xy*a[:,1]],axis=(0,1))
        if np.nextafter(np.nextafter(m[0],np.inf)+np.nextafter(m[1],np.inf),np.inf)<=t:
            return i
    max_shear=max(abs(lo[2]),abs(hi[2]))
    if (arb(hi[1])-arb(lo[0])).exp()+arb(max_shear)**2<1:return len(chart.ineq)
    return -1


def ball_test(chart,lo,hi):
    best=1e60;jbest=-1
    a,b=arb(lo[0]).union(arb(hi[0])),arb(lo[1]).union(arb(hi[1]))
    x=arb(lo[2]).union(arb(hi[2]))
    for i,c in enumerate(chart.candidates):
        v0,v1,v2,u=[arb(t).union(arb(z)) for t,z in c['parameters']]
        shift=[-chart.r*(a+b)/chart.s-v0,a-v1,b-v2]
        radial=sum(int(r)*abs(v).upper()**2 for r,v in zip(chart.ranks,shift)).sqrt()
        shear=(2*arb(chart.r)).sqrt()*((v1-v2)/2).exp()*abs(x-u)
        up=bounds(radial+shear)[1]
        if up<best:best=up;jbest=i
    return jbest,best
