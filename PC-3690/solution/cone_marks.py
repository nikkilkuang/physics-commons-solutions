"""Rank-five perfect-chart comparison conditioned on an actual shortest dual charge."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,permutations,product
from math import gcd,ceil
from pathlib import Path
from time import perf_counter
import argparse,json
import numpy as np
import sympy as sp
from flint import fmpz_mat
from scipy import sparse
from scipy.optimize import linprog

from certify import lattices,all_vectors
from flat_support import DATA
from graph_marks import radial_features
from polar_heat import Polar
from polar_boxes import Stage


def canonical(v):
    w=tuple(map(int,v))
    return w if next(y for y in w if y)>0 else tuple(-k for k in w)


def vectors(G,cap,primitive):
    den=int(sp.ilcm(1,*[z.q for z in G]))
    z=all_vectors(G*den,int(sp.Rational(str(cap))*den))
    return np.array([v for v in z if not primitive or gcd(*map(int,v))==1])


@lru_cache(None)
def chart(name):
    p=sp.Matrix(json.loads((DATA/'perfect_shells.json').read_text())[name]['matrix']).applyfunc(sp.Rational)
    b=lattices()[name];inv=(b.T*b).inv()*b.T
    scale=sp.ilcm(1,*[r.q for r in inv]);bi=np.array(inv*scale,np.int64)
    n=b.rows;b=np.array(b,np.int64);k=int(scale)
    rows=[]
    for ix in permutations(range(n)):
        ar=b[list(ix)]
        ss=product((-1,1),repeat=4) if name=='D5' else [()]
        for s in ss:
            f=ar*np.array(s+(1,),np.int64)[:,None] if name=='D5' else ar
            mat=bi@f;assert not np.any(mat%k);rows.append(mat//k)
    acts=np.array(rows);invs=np.rint(np.linalg.inv(acts)).astype(np.int64)
    assert np.all(acts@invs==np.eye(5,dtype=np.int64)) and np.max(abs(acts))<50
    return p,acts,invs,vectors(p,1,True)


def orbits(rows,trans):
    ids={canonical(v):i for i,v in enumerate(rows)};rem=set(range(len(rows)));out=[]
    while rem:
        i=min(rem);v=rows[i]
        o=sorted(set(ids[canonical(r)] for r in trans@v))
        assert i in o and all(j in rem for j in o)
        rem.difference_update(o);out.append(o)
    return out


@lru_cache(None)
def mark_list(name):
    p,acts,inv,rays=chart(name);ww=vectors(p,2.999,True)
    reps=[ww[x[0]] for x in orbits(ww,acts)]
    return sorted(map(canonical,reps),key=lambda v:float((sp.Matrix(v).T*p*sp.Matrix(v))[0]))


def dual_perp(w):
    h,u=fmpz_mat([[t] for t in w]).hnf(transform=True)
    assert abs(int(u.det()))==1 and h[0,0]==1
    return np.array(u.tolist(),np.int64)[1:].T


class Domain:
    def __init__(self,name,index,cap,l,h,q,prim=None,qhi=None):
        p,acts,invs,rays=chart(name);self.p=p;self.rays=rays
        w=np.array(mark_list(name)[index]);self.w=w
        good=np.all(acts@w==w,axis=1)|np.all(acts@w==-w,axis=1)
        self.L=l;self.H=h;self.q=q;self.G=[];self.b=[]
        u=vectors(p.inv(),cap,True)
        if prim is not None:
            if isinstance(prim,(list,tuple,np.ndarray)):
                vv=np.array(prim,dtype=np.int64)
            else:
                small=u[np.einsum('ij,jk,ik->i',u,np.array(p.inv(),float),u)<=6+1.e-9]
                other=orbits(small,invs[good].transpose(0,2,1))
                vv=small[other[prim][0]]
            av=invs.transpose(0,2,1)@vv
            good &= np.all(av==vv,axis=1)|np.all(av==-vv,axis=1)
            self.prim=vv
        else:self.prim=None
        rr=orbits(rays,acts[good]);uu=orbits(u,invs[good].transpose(0,2,1))
        self.groups=rr;self.axes=np.array([np.einsum('ni,nj->ij',rays[b],rays[b])/len(b) for b in rr])
        n=self.n=len(rr);self.add(-np.ones(n),-5/l)
        if prim is not None:
            val=np.einsum('i,kij,j->k',vv,self.axes,vv);self.add(-val,-(qhi or q))
        self.fs=[]
        for orbit in uu:
            vs=u[orbit];row=vs[0];k=abs(int(w@row));sc=float(row@np.array(p.inv(),float)@row)
            assert np.all(abs(vs@w)==k)
            mat=np.einsum('vi,kij,vj->vk',vs,self.axes,vs);mu=mat[0]
            assert np.max(abs(mat-mu))<1.e-8
            self.add(mu,max(q,k*k/h))
            self.fs.append(dict(count=len(orbit),ref=sc,k=k,mean=mu,v=row))
        self.T=dual_perp(tuple(map(int,w)))
        # Draw determinant supports at projected feasible shapes and some extremal spectral gates.
        if self.feasible() is None:self.active=False;return
        self.active=True;self.separate()
        if self.feasible() is None:self.active=False;return
        # Ranges for individual lengths (without orbit averaging). All other
        # marked vectors satisfy their lower cut and the global trace constraint.
        P=(rays@u.T)**2
        gc=np.array([max(q,(z@w)**2/h) for z in u])
        A=np.vstack([np.ones(len(rays)),-P.T]);b=np.r_[5/l,-gc]
        if prim is not None:A=np.vstack([A,(rays@self.prim)**2]);b=np.r_[b,qhi or q]
        for f in self.fs:
            v=f['v'];w2=(rays@v)**2
            s=linprog(-w2,A_ub=A,b_ub=b,bounds=(0,None),method='highs')
            assert s.success
            f['lo']=max(q,f['k']**2/h);f['hi']=-s.fun+1.e-9
            if prim is not None and canonical(v)==canonical(self.prim):f['hi']=min(f['hi'],qhi or q)

    def add(self,a,b):
        self.G.append(np.array(a,dtype=float));self.b.append(float(b))

    def feasible(self,y=None):
        rs=linprog(np.zeros(self.n) if y is None else y,A_ub=-np.array(self.G),b_ub=-np.array(self.b),
                   bounds=(0,None),method='highs')
        return rs.x if rs.success else None

    def separate(self):
        w=self.w;T=self.T
        from scipy.linalg import eigh
        rng=np.random.default_rng(3690)
        goals=np.vstack([np.eye(self.n),-np.eye(self.n),rng.normal(size=(20,self.n)),np.ones(self.n)])
        for step in range(5):
            old=len(self.b);new=[]
            for y in goals:
                z=self.feasible(y)
                if z is None:return
                M=np.einsum('j,jab->ab',z,self.axes)
                for mats,ref,size in [(self.axes,1.,5),(np.einsum('ia,kij,jb->kab',T,self.axes,T),self.L,4)]:
                    m=np.einsum('k,kij->ij',z,mats);eig,V=eigh(m)
                    inv=(V/np.maximum(eig,.0001))@V.T;rhs=size*(ref*np.linalg.det(inv))**(1/size)
                    if np.trace(inv@m)<rhs+1.e-6:
                        new.append((np.einsum('ab,kba->k',inv,mats)/rhs,1.))
                val,V=eigh(M-np.outer(w,w)/self.H)
                if val[0]<-1.e-7:
                    v=V[:,0];new.append((np.einsum('i,kij,j->k',v,self.axes,v),(v@w)**2/self.H))
            for row,b in new:self.add(row,b)
            if not new:break
        g=np.column_stack([self.G,self.b]);_,idx=np.unique(np.round(g,8),axis=0,return_index=True)
        self.G=list(np.array(self.G)[idx]);self.b=list(np.array(self.b)[idx])


def solve(name,idx,obj,o,l,h,q,cap,heat,order,mixed,goal,prim,qhi,step=.38,samples=100):
    dom=Domain(name,idx,cap,l,h,q,prim,qhi);w=dom.w
    if not dom.active:return dict(infeasible_domain=True,w=w.tolist())
    aug=Polar(obj,o,l,h,q,heat,order,mixed)
    stages=[Stage(aug,s,step,5,90,[]) for s in range(4)];fs=dom.fs
    nc=len(aug.labels);offset=np.cumsum([nc]+[len(z.keys) for z in stages]);nk=int(offset[-1])
    G=np.array(dom.G);rb=np.array(dom.b)
    nv=nk+2*len(fs)+len(rb);dual0=nv-len(rb)
    def frame(y):
        mat=np.zeros((len(y),nv));mat[:,:nc]=y;return mat
    A=[];b=[]
    for i,s in enumerate(stages):
        A.append(frame(s.tail));b.append(np.full(len(s.tail),-3.e-11))
        for j,ww in enumerate(s.kerrows):
            for sign in (-1,1):
                mat=frame(sign*ww);mat[:,offset[i]+j]=-1
                A.append(mat);b.append(np.full(len(mat),sign*s.physical[j]))
    a=np.zeros((dom.n,nv))
    for i,f in enumerate(fs):a[:,nk+2*i+1]=-f['count']*f['mean']
    a[:,dual0:]=G.T
    A.append(a);b.append(np.zeros(len(a)))
    cons=[]
    for r in np.unique(np.linspace(l,h,7)):
        rc,c=aug.known(r);t=frame(-rc[None,:])[0];t[dual0:]=-rb
        for i,f in enumerate(fs):t[nk+2*i]=-f['count']
        cons.append((t,c))
    if goal:
        for t,c in cons:A.append(t[None,:]);b.append(np.array([c-goal]))
    baseA=np.vstack(A);baseb=np.hstack(b);rs=[]
    for f in fs:
        low,high=f['lo'],f['hi'];k=f['k']
        zz=np.linspace(low,high,samples)
        z=[]
        for r in np.unique(np.linspace(l,h,3)):
            use=zz>=k*k/r-1.e-11;t=zz[use];m=k*k/(r*t)
            coeff=radial_features(aug,1-o,t,m,[1,4,9],[1,1,1])
            z.append(np.column_stack([t,coeff]))
        rs.append(np.vstack(z))
    act=[set(range(0,s.rows,max(1,s.rows//140))) for s in stages];marks=[set(range(0,len(s),max(1,len(s)//12))) for s in rs]
    limits=[(-2.e4,2.e4)]*(nc-3)+[(0,2.e4)]*3+[(0,None)]*(nk-nc)+[(-20.,20.)]*(2*len(fs))+[(0,1e4)]*len(rb)
    for it in range(65):
        A=[baseA];b=[baseb]
        for i,(s,ix) in enumerate(zip(stages,act)):
            t,kk,g=s.get(np.array(sorted(ix)));aa=frame(t);aa[:,offset[i]:offset[i+1]]=kk;A.append(aa);b.append(g)
        for i,(ss,ix) in enumerate(zip(rs,marks)):
            v=ss[sorted(ix)];aa=frame(v[:,1:-1]);aa[:,nk+2*i]=1.;aa[:,nk+2*i+1]=v[:,0]
            A.append(aa);b.append(v[:,-1]-2e-7)
        M=sparse.csr_matrix(np.vstack(A));bb=np.hstack(b)
        if goal:
            I=sparse.eye(nc);zero=sparse.csr_matrix((nc,nv-nc))
            M=sparse.vstack([sparse.hstack([M,sparse.csr_matrix((len(bb),nc))]),sparse.hstack([I,zero,-I]),sparse.hstack([-I,zero,-I])])
            bb=np.r_[bb,np.zeros(2*nc)];cost=np.r_[np.zeros(nc),np.full(nk-nc,1.e-5),np.zeros(nv-nk),np.ones(nc)]
            lim=limits+[(0,None)]*nc
        else:
            M=sparse.vstack([sparse.hstack([M,sparse.csr_matrix((len(bb),1))]),*[sparse.csr_matrix(np.r_[row,1.][None,:]) for row,c in cons]])
            bb=np.r_[bb,[c for t,c in cons]];cost=np.r_[np.zeros(nv),-1.];lim=limits+[(None,None)]
        v=linprog(cost,A_ub=M,b_ub=bb,bounds=lim,method='highs',options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
        if not v.success:return dict(error=v.message,it=it,w=w.tolist(),rays=dom.n,marks=len(fs),gates=len(rb))
        co=v.x[:nc];added=0
        for i,s in enumerate(stages):
            gap=s.losses(co,v.x[offset[i]:offset[i+1]]);z=np.pad(gap,(0,(-len(gap))%300),constant_values=-np.inf).reshape(-1,300)
            ids=z.argmax(axis=1)+300*np.arange(len(z));n=len(act[i]);act[i].update(map(int,ids[gap[ids]>1.e-10]));added+=len(act[i])-n
        for i,x in enumerate(rs):
            aa,beta=v.x[nk+2*i:nk+2*i+2];gap=x[:,1:-1]@co+aa+beta*x[:,0]-x[:,-1]+2e-7
            ids=np.argsort(gap)[-8:];n=len(marks[i]);marks[i].update(map(int,ids[gap[ids]>1e-10]));added+=len(marks[i])-n
        if not added:break
    return dict(obj=obj,orientation=o,lo=l,hi=h,other=q,qhi=qhi,w=w.tolist(),primal=dom.prim.tolist() if dom.prim is not None else None,
                chart=name,index=idx,cap=cap,degree=heat,order=order,mixed=mixed,rays=dom.n,marks=len(fs),gates=len(rb),it=it,
                coeff=co.tolist(),proposal=min(c-row@v.x[:nv] for row,c in cons),lines=v.x[nk:dual0].reshape(-1,2).tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('chart');p.add_argument('--index',type=int,default=0);p.add_argument('--obj',default='Wilson')
    p.add_argument('--side',type=int,default=1);p.add_argument('--lo',type=float,default=1.30);p.add_argument('--hi',type=float)
    p.add_argument('--other',type=float,default=39/32);p.add_argument('--qhi',type=float);p.add_argument('--prim',type=int)
    p.add_argument('--cap',type=float,default=6.);p.add_argument('--heat',type=int,default=9);p.add_argument('--order',type=int,default=4);p.add_argument('--mixed',type=int,default=5)
    p.add_argument('--goal',type=float);p.add_argument('--list',action='store_true');p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.list:print(mark_list(a.chart))
    else:
        t=perf_counter();z=solve(a.chart,a.index,a.obj,a.side,a.lo,a.hi or a.lo,a.other,a.cap,a.heat,a.order,a.mixed,a.goal,a.prim,a.qhi)
        z['seconds']=perf_counter()-t
        if a.out:a.out.write_text(json.dumps(z)+'\n')
        print({k:v for k,v in z.items() if k not in ('coeff','lines')},flush=True)
