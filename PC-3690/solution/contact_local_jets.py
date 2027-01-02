"""Finite ambient shear gradients on projective simplex charts, with a complex-disk remainder."""
from functools import lru_cache
from itertools import combinations, permutations, product

import numpy as np
from flint import arb, arb_mat
from numba import njit
from scipy.linalg import eigvalsh

from ambient import bounds, chol, symm, wedge
from binary_interpolation import cell_at, node_axis
from binary_model import kernel_mass
from box_charges import enumerate_box
from certify import X4, X5
from contact_local_domain import ball_matrix, center_and_corners, mix, normalized, realfloats
from critical_three_models import kernel_data
from ewald import compound
from hermitian_chebyshev import dct
from tail_bounds import split_upper


def padded_number(x, upper):
    # Used only as a proposal for strict matrix inequalities subsequently checked with Arb.
    return (np.ceil(x*65536)+2 if upper else np.floor(x*65536)-2)/65536


def order_bounds(corners, center):
    c = realfloats(center)
    ends = [eigvalsh(realfloats(v), c) for v in corners]
    low = arb(padded_number(min(v[0] for v in ends), False))
    high = arb(padded_number(max(v[-1] for v in ends), True))
    assert low>0
    for v in corners:
        chol(v-low*center)
        chol(high*center-v)
    eig = np.linalg.eigvalsh(c)
    bottom = arb(padded_number(eig[0], False))
    top = arb(padded_number(eig[-1], True))
    ident = ball_matrix(np.eye(5))
    chol(center-bottom*ident)
    chol(top*ident-center)
    assert bottom>0
    return low, high, (high*top/(low*bottom)).sqrt().upper()


def scale_rates(vertices, lo, hi):
    rates=[]
    for j in range(len(lo)):
        pairs=[]
        for t in product(*zip(lo,hi)):
            l=list(t);h=list(t);l[j]=0;h[j]=1
            pairs.append((mix(vertices,h)-mix(vertices,l),mix(vertices,t)))
        maxnorm=max(max(abs(eigvalsh(realfloats(d),realfloats(v)))) for d,v in pairs)
        k=arb(padded_number(maxnorm,True))
        for d,v in pairs:
            chol(k*v-d);chol(k*v+d)
        rates.append(k)
    return rates


def point_matrix(m):
    a=realfloats(m)
    rad=np.array([[bounds(abs(q-arb(float(v))))[1] for q,v in zip(row,vals)]
                  for row,vals in zip(m.tolist(),a)])
    return np.ascontiguousarray(a),np.ascontiguousarray(np.nextafter(rad+abs(a)*2.**-44+2.**-800,np.inf))


@njit(cache=True)
def norms(rows, m, error):
    n=len(rows);q=np.zeros(n);r=np.zeros(n)
    for k in range(n):
        for a in range(len(m)):
            x=rows[k,a]
            if x==0:continue
            for b in range(len(m)):
                y=x*rows[k,b];q[k]+=m[a,b]*y;r[k]+=error[a,b]*abs(y)
        r[k]=r[k]*(1+2.**-44)+2.**-750
    return q,r


@njit(cache=True)
def radial_values(table,q,rad,weights):
    value=np.zeros(len(q));err=np.zeros(len(q))
    for i in range(len(q)):
        u=rad[i];v=q[i];assert v-u>.0625 and v+u<4000
        j,origin=cell_at(v);j0,_=cell_at(np.nextafter(v-u,-np.inf))
        co=table[j];z=co[5]
        for t in range(4,-1,-1):z=z*(v-origin)+co[t]
        value[i]=weights[i]*z
        err[i]=(weights[i]*(co[6]+table[j0,7]*u)+abs(value[i])*2.**-47+2.**-760)*(1+2.**-44)
    return value,err


@lru_cache(2)
def exterior_directions(p):
    units=np.eye(25,dtype=int).reshape(25,5,5)
    if p==1:return units.reshape(25,25)
    I=np.eye(5,dtype=int)
    return np.array([(compound(I+a)-compound(I-a))//2 for a in units]).reshape(25,100)


def join_directions(x,err,du):
    if du:x,err=-x.T,err.T
    keys=[(i,j) for i in range(5) for j in range(5) if i!=j]
    small=[x[i,j] for i,j in keys]+[x[i,i]-x[4,4] for i in range(4)]
    wide=[err[i,j] for i,j in keys]+[err[i,i]+err[4,4]+(abs(x[i,i])+abs(x[4,4]))*2.**-48 for i in range(4)]
    return np.array(small),np.asarray(wide)*(1+2.**-43)+2.**-750


class Packet:
    def __init__(self,center,lower,upper,cond,vc,rc):
        H=normalized(center);self.sectors=[];table,self.kinds,self.weights,t=kernel_data()
        self.table=table
        self.first=t[:,0]
        qsum=[arb(0),arb(0)]
        self.condition=cond
        self.ratio=upper/lower
        for du,gram in enumerate([H,symm(H.inv())]):
            floor=gram/self.ratio
            u,rows=enumerate_box(floor,vc,rc)
            for p,(z,w) in enumerate(rows,1):
                ch=u if p==1 else compound(u)
                assert len(ch)*int(abs(ch).max())*int(abs(z).max())<2**20
                y=np.ascontiguousarray(z@ch.T,dtype=np.float64)
                ab=abs(y)
                assert len(y)<2**24 and int(w.max())<2**24
                m0=floor if p==1 else wedge(floor)
                q,er=norms(y,*point_matrix(m0));fl=np.nextafter(q-er,-np.inf)
                assert np.min(fl)>.0625
                levels=np.frexp(fl)[1]-1
                qsum[p-1]+=sum(int(w[levels==k].sum())*arb(2)**(-3*int(k)) for k in np.unique(levels))
                self.sectors.append((du,p,y,ab,w,fl))
        v,a=split_upper(*qsum,vc,rc)
        self.tail=bounds(4*cond*6*(arb(5)*v/4+a)/(X4*X5))[1]

    def analytic_size(self,rho):
        sums=[arb(0),arb(0)]
        for du,p,y,ab,w,fl in self.sectors:
            power=arb(p)*(1-arb(p)/5)
            factor=((1+rho)/(1-rho))**power
            real=((2*power*rho.asin()).cos()/factor).lower()
            assert real>0
            # The kernel mass is taken at a proved lower norm; Q*(-f'(bQ))
            # decreases by the positive-integral and integration-by-parts formulas.
            for o in (0,1):
                k=2*(p-1)+(du^o)
                ki=np.array(self.kinds[k],np.int64)
                z=kernel_mass(self.table,ki,self.weights[0,k],w,fl,bounds(real)[0])
                sums[o]+=2*p*self.condition*factor*arb(z)
        return max(z.upper() for z in sums)

    def gradient(self,V):
        h=normalized(V);metrics=[h,symm(h.inv())]
        total=np.zeros((2,24));gross=np.zeros_like(total);error=np.zeros_like(total)
        for du,p,y,ab,w,_ in self.sectors:
            mat=metrics[du] if p==1 else wedge(metrics[du])
            m,em=point_matrix(mat);q,r=norms(y,m,em)
            basis=exterior_directions(p)
            for orient in (0,1):
                s=2*(p-1)+(du^orient)
                weight,ew=radial_values(self.first[s],q,r,w)
                moment=y.T@(weight[:,None]*y)
                mass=ab.T@((abs(weight)+ew)[:,None]*ab)
                e=(ab.T@(ew[:,None]*ab)+(len(y)+40)*2.**-49*mass+2.**-750)*(1+2.**-44)
                pull=m@moment
                er=(abs(m)@e+em@(abs(moment)+e)+2.**-43*(abs(m)@mass)+2.**-750)*(1+2.**-42)
                coeff=2*(basis@pull.ravel()).reshape(5,5)
                rad=2*(abs(basis)@(er+abs(pull)*2.**-43).ravel()).reshape(5,5)
                z,ez=join_directions(coeff,rad,du)
                total[orient]+=z;gross[orient]+=abs(z);error[orient]+=ez
        return total,(error+2.**-45*gross+2.**-750)*(1+2.**-43)


def parameters(vertices,lo,hi,n,vc,rc):
    center,corners=center_and_corners(vertices,lo,hi)
    low,high,condition=order_bounds(corners,center)
    rates=scale_rates(vertices,lo,hi)
    pack=Packet(center,low,high,condition,vc,rc)
    leb=(arb(2*n-1)).sqrt()
    candidates=[[] for _ in lo]
    for rho0 in (0.15625,.21875,.28125,.34375,.40625):
        rho=arb(rho0)
        L=pack.analytic_size(rho)
        for j,rate in enumerate(rates):
            e=2*L*((arb(hi[j])-arb(lo[j]))*rate/(4*rho))**n
            candidates[j].append(e.upper())
    errors=[min(v) for v in candidates]
    rem=min(sum(errors[j]*leb**i for i,j in enumerate(order)).upper()
            for order in permutations(range(len(lo))))
    return pack,bounds(rem)[1]


def polynomial(vertices,lo,hi,n,pack,rem):
    ns=(n,)*len(lo);values=np.empty((*ns,48));err=np.zeros(48)
    axes=[node_axis(a,b,n) for a,b in zip(lo,hi)]
    for index in np.ndindex(ns):
        v=mix(vertices,[ax[i] for ax,i in zip(axes,index)])
        g,e=pack.gradient(v);values[index]=g.ravel();err=np.maximum(err,e.ravel())
    # Convert the exact-node interpolant, propagating nodal errors separately
    # with the supremum Lebesgue bound for the product grid.
    B=values.copy();E=np.zeros_like(B);m,r=dct(n)
    for j in range(len(lo)):
        x=np.moveaxis(B,j,0);e=np.moveaxis(E,j,0);shape=x.shape
        x=x.reshape(n,-1);e=e.reshape(n,-1)
        y=m@x;de=(abs(m)@(e+2.**-44*abs(x))+r@(abs(x)+e)+2.**-750)*(1+2.**-42)
        B=np.moveaxis(y.reshape(shape),0,j);E=np.moveaxis(de.reshape(shape),0,j)
    axes=tuple(range(len(lo)))
    loss=(E.sum(axis=axes)*(1+(n**len(lo)+2)*2.**-49)+
          err*bounds(arb(2*n-1)**(arb(len(lo))/2))[1]+rem+pack.tail+2.**-740)*(1+2.**-42)
    return B,loss
