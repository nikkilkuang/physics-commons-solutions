"""Validated first and second directional derivatives on the three-scale flat."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product
import numpy as np
import sympy as sp
from flint import arb, arb_mat
from numba import njit

from ambient import am, bounds
from box_charges import enumerate_box
from certify import PI,X4,X5
from ewald import compound
from flat_support import Flat,PAIR
from kernel_table import FILE,phi,up,down,mul
from lines import ball
from planespace import End
from tail_bounds import split_upper


@lru_cache(16384)
def ex(x):
    return bounds(arb(x).exp())


def exact_logs(model,x):
    return list(x)+[-sum(arb(v)*int(r) for v,r in zip(x,model.ranks[:-1]))/int(model.ranks[-1])]


def ranges(model,lo,hi):
    a=exact_logs(model,lo);b=exact_logs(model,hi)
    return list(zip(a[:-1],b[:-1]))+[(b[-1],a[-1])]


def interval(lo,hi):
    return arb(lo).union(arb(hi))


class Derivatives:
    def __init__(self,flat):
        self.f=flat
        self.table=np.load(FILE,mmap_mode='r')
        self.nd=flat.dim
        self.pairs=list(combinations_with_replacement(range(flat.dim),2))
        self.weights=np.empty((2,4,3,2))
        for s in range(4):
            du=s%2
            if s<2:
                c3=[arb(-1 if du else 4)/(4*X4*X5),arb(4 if du else -1)/(4*X4*X5),arb(0)]
                c1=[arb(0),arb(0),1/X5]
            else:c3=[1/(X4*X5),arb(0),arb(0)];c1=[arb(0)]*3
            for j in range(3):
                self.weights[0,s,j]=bounds(c3[j]) if c3[j] else 0.
                cw=arb(5).zeta()*(c1[j]+PI*c3[j]/15)
                self.weights[1,s,j]=bounds(cw) if cw else 0.
        self.kinds=np.array([[1,2,3],[1,2,0],[4,-1,-1],[5,-1,-1]],dtype=np.int64)
        self.ends_model=(flat.ranks,0,[[(m,sp.zeros(5)) for m in raw[0]] for raw in flat.raw],flat.lam,None)
        self.ends={}

    def parabolic(self,lo,hi):
        vertices=[[arb(v)/2 for v in exact_logs(self.f,t)] for t in product(*zip(lo,hi))]
        center=exact_logs(self.f,(lo+hi)/2);n=len(center);order=sorted(range(n),key=lambda j:float(center[j]))
        groups=sorted([tuple(sorted(order[:i])) for i in range(1,n)],
                      key=lambda g:float(min(center[j] for j in range(n) if j not in g)-max(center[j] for j in g)),
                      reverse=True)
        for g in groups:
            gap=min((v[j]-v[i]).lower() for v in vertices for i in g for j in range(n) if j not in g)
            if gap<arb('.25'):continue
            if g not in self.ends:self.ends[g]=End(self.ends_model,g)
            z=self.ends[g].test(vertices)
            if z[0]>0 or z[1]>0:yield g,z

    def packet(self,lo,hi,vc,rc):
        data=[None]*4;total=[arb(0),arb(0)];iv=ranges(self.f,lo,hi)
        for du,(ms,sc,vs,pl) in enumerate(self.f.raw):
            lower=sum((am(m)*sc*(arb(l) if not du else -arb(r)).exp() for m,(l,r) in zip(ms,iv)),arb_mat(5,5))
            u,qs=enumerate_box(lower,vc,rc)
            for p,(rows,wt) in enumerate(qs,1):
                mats=vs if p==1 else pl
                t=np.asarray(u,dtype=object) if p==1 else compound(np.asarray(u,dtype=object))
                norms=[]
                for mat in mats:
                    m=t.T@mat@t
                    assert len(m)**2*int(abs(m).max())*int(abs(rows).max())**2<2**61
                    norms.append(((rows@np.asarray(m,np.int64))*rows).sum(axis=1))
                labels,idx=np.unique(np.column_stack(norms),axis=0,return_inverse=True)
                assert labels.min()>=0 and labels.max()<2**49 and int(wt.max())*len(wt)<2**50
                weights=np.zeros(len(labels),np.int64);np.add.at(weights,idx,wt)
                dl,dr=bounds(sc**p)
                a=np.maximum(0,np.nextafter(labels*dl,-np.inf))
                b=np.nextafter(labels*dr,np.inf);b[labels==0]=0
                slot=2*(p-1)+du
                es=get_scales(self.f,slot,lo,hi)
                q=np.zeros(len(weights))
                for j,f in enumerate(es):q=np.nextafter(q+np.nextafter(a[:,j]*f[0],-np.inf),-np.inf)
                assert np.min(q)>0
                powers=np.frexp(q)[1]-1
                total[p-1]+=sum(int(weights[powers==k].sum())*arb(2)**(-3*int(k)) for k in np.unique(powers))
                data[slot]=(a,b,weights)
        vs,ps=split_upper(*total,vc,rc)
        first=6*vs;second=10*(PI*(vc+1)+1)*vs
        e3=[(5*first/4+6*ps)/(X4*X5),(5*second/4+250*ps)/(X4*X5)]
        ew=[arb(5).zeta()*(a/X5+PI*z/15) for a,z in zip([first,second],e3)]
        return data,np.array([[bounds(v)[1] for v in t] for t in (e3,ew)])

    def eval(self,pack,lo,hi,order=1):
        p,err=pack;nv=self.nd+(len(self.pairs) if order==2 else 0)
        out=np.zeros((2,nv,2))
        for s,(a,b,w) in enumerate(p):
            es=get_scales(self.f,s,lo,hi)
            slopes=self.f.slopes[s]
            scal=np.zeros((len(es),1+nv,2))
            for j,((v,z),r) in enumerate(zip(es,slopes)):
                scal[j,0]=v,z
                coeff=list(r)+([r[i]*r[k] for i,k in self.pairs] if order==2 else [])
                for k,h in enumerate(coeff,1):
                    if h:scal[j,k]=bounds(interval(v,z)*h.numerator/h.denominator)
            val=slot_sum(self.table,self.kinds[s],self.weights[:,s].copy(),a,b,w,scal,self.nd,np.array(self.pairs),order)
            out[:,:,0]=np.nextafter(out[:,:,0]+val[:,:,0],-np.inf)
            out[:,:,1]=np.nextafter(out[:,:,1]+val[:,:,1],np.inf)
        for k in range(nv):
            rad=err[:,int(k>=self.nd)]
            out[:,k,0]=np.nextafter(out[:,k,0]-rad,-np.inf)
            out[:,k,1]=np.nextafter(out[:,k,1]+rad,np.inf)
        return out


def get_scales(f,slot,lo,hi):
    iv=ranges(f,lo,hi);du=slot%2
    w=[(arb(a),arb(b)) if not du else (-arb(b),-arb(a)) for a,b in iv]
    if slot>=2:w=[(w[i][0]+w[j][0],w[i][1]+w[j][1]) for i,j in PAIR(f.n)]
    return np.array([[bounds(a.exp())[0],bounds(b.exp())[1]] for a,b in w])


@njit(cache=True)
def slot_sum(table,kinds,coef,a,b,wt,scal,dim,pairs,order):
    count=scal.shape[1]-1;out=np.zeros((2,count,2));q=np.zeros((count+1,2))
    for n in range(len(wt)):
        q[:,:]=0.
        for j in range(a.shape[1]):
            l,r=a[n,j],b[n,j]
            if r==0.:continue
            for k in range(count+1):
                x,y=scal[j,k]
                q[k,0]=down(q[k,0]+down(x*(l if x>=0 else r)))
                q[k,1]=up(q[k,1]+up(y*(r if y>=0 else l)))
        f=np.zeros((2,2,2))
        for j in range(3):
            kind=kinds[j]
            if kind<0:break
            for k in range(order):
                vl=phi(table,kind,k+1,q[0,1],False);vr=phi(table,kind,k+1,q[0,0],True)
                for ob in (0,1):
                    ll,rr=mul(coef[ob,j,0],coef[ob,j,1],vl,vr)
                    f[ob,k,0]=down(f[ob,k,0]+ll);f[ob,k,1]=up(f[ob,k,1]+rr)
        for o in range(2):
            for i in range(count):
                l,r=mul(-f[o,0,1],-f[o,0,0],q[1+i,0],q[1+i,1])
                if i>=dim:
                    v,z=pairs[i-dim]
                    aa,bb=mul(q[v+1,0],q[v+1,1],q[z+1,0],q[z+1,1])
                    if v==z:aa=max(0.,aa)
                    u,w=mul(aa,bb,f[o,1,0],f[o,1,1])
                    l=down(l+u);r=up(r+w)
                out[o,i,0]=down(out[o,i,0]+down(wt[n]*l));out[o,i,1]=up(out[o,i,1]+up(wt[n]*r))
    return out


def select_packet(g,master,lo,hi,vc,rc):
    data=[];total=[arb(0),arb(0)]
    for s,(a,b,w) in enumerate(master[0]):
        scales=get_scales(g.f,s,lo,hi)[:,0]
        q=np.zeros(len(w))
        for j,v in enumerate(scales):
            q=np.nextafter(q+np.nextafter(a[:,j]*v,-np.inf),-np.inf)
        keep=q<=(rc**2 if s>=2 else vc)
        aa,bb,ww=a[keep],b[keep],w[keep];data.append((aa,bb,ww))
        assert len(ww)>0 and np.min(q[keep])>0
        powers=np.frexp(q[keep])[1]-1
        total[int(s>=2)]+=sum(int(ww[powers==j].sum())*arb(2)**(-3*int(j)) for j in np.unique(powers))
    vs,ps=split_upper(*total,vc,rc)
    first=6*vs;second=10*(PI*(vc+1)+1)*vs
    e3=[(5*first/4+6*ps)/(X4*X5),(5*second/4+250*ps)/(X4*X5)]
    ew=[arb(5).zeta()*(a/X5+PI*z/15) for a,z in zip([first,second],e3)]
    return data,np.array([[bounds(v)[1] for v in t] for t in (e3,ew)])


@njit(cache=True)
def shear_slot(table,kinds,coef,a,b,wt,es,sect,pairs,ranks,plane):
    n=len(ranks);result=np.zeros(len(pairs))
    for i in range(len(wt)):
        lower=np.zeros(n);upper=np.zeros(n)
        sec0=np.empty(len(es));sec1=sec0.copy();ql=0.;qh=0.
        for j in range(len(es)):
            x=max(0.,down(a[i,j]*es[j,0]));y=up(b[i,j]*es[j,1])
            sec0[j]=x;sec1[j]=y
            ql=down(ql+x);qh=up(qh+y)
            r,t=sect[j];lower[r]=down(lower[r]+x);upper[r]=up(upper[r]+y)
            if plane:lower[t]=down(lower[t]+x);upper[t]=up(upper[t]+y)
        lo1=0.;hi1=0.;lo2=0.;hi2=0.
        for j,k in enumerate(kinds):
            if k<0:break
            u,v=mul(coef[j,0],coef[j,1],phi(table,k,1,qh,False),phi(table,k,1,ql,True))
            lo1=down(lo1-v);hi1=up(hi1-u)
            u,v=mul(coef[j,0],coef[j,1],phi(table,k,2,qh,False),phi(table,k,2,ql,True))
            lo2=down(lo2+u);hi2=up(hi2+v)
        for j in range(len(pairs)):
            r,t,idx=pairs[j]
            pl=sec0[idx] if plane else 0.;ph=sec1[idx] if plane else 0.
            # Products of nonnegative interval endpoints; clamp tiny adverse zeros.
            l=max(0.,lower[r]);u=max(0.,lower[t])
            if r!=t:
                t0=max(0.,down(2*down(down(l*u)-up(qh*ph))))
                t1=up(2*up(up(upper[r]*upper[t])-down(ql*pl)))
                u0=max(0.,down(down(down(down(ranks[t]*l)+down(ranks[r]*u))/2)-ph))
                u1=up(up(up(up(ranks[t]*upper[r])+up(ranks[r]*upper[t]))/2)-pl)
            else:
                # Each rational three-flat has ranks 1,1,1,2. This formula is for rank two.
                t0=max(0.,down(down(.5*down(l*l))-up(2*up(qh*ph))))
                t1=up(up(.5*up(upper[r]*upper[r]))-down(2*down(ql*pl)))
                u0=max(0.,down(l-up(2*ph)));u1=up(upper[r]-down(2*pl))
            _,pos=mul(lo2,hi2,t0,t1);_,neg=mul(lo1,hi1,u0,u1)
            result[j]=up(result[j]+up(wt[i]*up(pos+neg)))
    return result


def transverse(g,pack,lo,hi):
    blocks=PAIR(g.f.n);r=np.array(g.f.ranks)
    assert sorted(r.tolist())==[1,1,1,2]
    pairs=np.array([(i,j,k) for k,(i,j) in enumerate(blocks) if i!=j or r[i]==2])
    total=np.zeros(len(pairs))
    for s,(a,b,w) in enumerate(pack[0]):
        es=get_scales(g.f,s,lo,hi)
        sect=np.array(blocks if s>=2 else [(i,i) for i in range(len(r))])
        z=shear_slot(g.table,g.kinds[s],g.weights[0,s],a,b,w,es,sect,pairs,r,s>=2)
        total=np.nextafter(total+z,np.inf)
    dims=np.array([int(r[i]*r[j]) if i!=j else 2 for i,j,_ in pairs])
    return pairs[:,:2],np.nextafter(total+np.nextafter(pack[1][0,1]*dims,np.inf),np.inf)
