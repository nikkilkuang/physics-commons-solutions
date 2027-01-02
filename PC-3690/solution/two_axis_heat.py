"""Joint heat and stationarity bounds at the two marked shortest directions."""
import argparse
from functools import lru_cache
from math import comb
from pathlib import Path
import json
from time import perf_counter

from flint import ctx
import numpy as np
from scipy.optimize import linprog

from flat_support import DATA
from parity_heat import C,coset_radials
from polar_heat import Polar


@lru_cache(20000)
def controls(l,h,d):
    if l==h:return np.array([[l**j for j in range(d+1)]])
    return np.array([[sum(comb(k,j)*comb(i,j)/comb(d,j)*(h-l)**j*l**(k-j) for j in range(min(i,k)+1))
                      for k in range(d+1)] for i in range(d+1)])


def windows(m,s,x,sub,parity):
    t=x/(np.pi*(1+s//2))
    if s<2 and s!=m.o:
        ls=[]
        for n in range(int(np.sqrt(m.hi*t)+1.e-9)+1):
            l=n*n/(m.hi*t);h=min(1.,n*n/(m.lo*t))
            if l<=h+1.e-10:ls.append((min(l,h),h,(-1)**n))
    else:
        ranges=m.angles(s,x)
        ls=[(a,b,0) for a,b in ranges]
        if s==m.o and parity and t>=3*m.lo:
            for a,b in ranges:
                upper=min(b,(t-3*m.lo)**2/(4*m.lo*t)) if a<1 else 1.
                if a<=upper:ls.append((a,upper,1))
    out=[]
    for l,h,tag in ls:
        n=max(1,int(np.ceil((h-l)*sub)))
        edges=np.linspace(l,h,n+1)
        out.extend((a,b,tag) for a,b in zip(edges,edges[1:]))
    return out


def compatible(s,A,B,c):
    l,h=A[:2];v,w=B[:2];cl,ch=c
    if s<2:
        return l+v-2*ch*np.sqrt(h*w)<=1-cl*cl+2.e-10
    return np.sqrt(h*w)+np.sqrt((1-l)*(1-v))>=cl-2.e-10


class Joint:
    def __init__(self,a):
        self.args=a
        lo=[a.q,a.r];hi=np.array(lo)+a.width;self.lo=lo;self.hi=hi
        self.c=(a.pair/np.sqrt(hi.prod()),a.pair/np.sqrt(np.prod(lo)))
        self.ms=[Polar(a.obj,d,lo[d],hi[d],lo[1-d],a.degree,a.order,a.mixed) for d in range(2)]
        for m in self.ms:m.areas=np.maximum(m.areas,151/128)
        self.cols=[]
        self.labels=[]
        self.bounds=[]
        self.rhs=[]
        for d,m in enumerate(self.ms):
            ids=[i for i,k in enumerate(m.labels) if d==0 or not isinstance(k,tuple) or k[0]>0]
            self.cols.append(np.array(ids))
            self.labels.extend([['physical',d,k] for k in (m.labels[i] for i in ids)])
            self.bounds.extend([(0,a.limit) if i>=len(m.labels)-3 else (-a.limit,a.limit) for i in ids])
            self.rhs.extend(m.rhs_float[ids])
        self.thermal=[]
        if a.parity>=0:
            ls,self.polys=coset_radials(min(a.parity_order,a.order),a.parity)
            for side in range(2):
                for kind in (0,1,2):
                    for i,(k,j) in enumerate(ls):
                        if kind in (1,2) and k==0 and side:continue
                        self.thermal.append((side,kind,k,j,i))
                        self.labels.append(['parity',side,kind,k,j])
                        self.bounds.append((-a.limit,a.limit))
                        self.rhs.append((C*(-1)**j/2 if kind==0 else ((-1)**j/C-1)/2) if k==0 else 0.)
        self.rhs=np.array(self.rhs)
        self.n=len(self.rhs)
        self.cut=[0,len(self.cols[0]),len(self.cols[0])+len(self.cols[1])]
        self.slots=[[] for _ in range(2)]
        for i,(side,kind,k,j,ix) in enumerate(self.thermal,self.cut[2]):
            self.slots[side].append((i,kind,k,j,ix))

    def make(self,s,x,tail=False):
        degree=self.ms[0].S;K=len(x)
        ar=np.zeros((2,K,degree+1,self.n));par=np.zeros_like(ar)
        slow=np.exp(-x/2) if s<2 and self.thermal and not tail else np.ones(K)
        for d,m in enumerate(self.ms):
            old,f=m.radial(s,x)
            ar[d,:,:,self.cut[d]:self.cut[d+1]]=old[:,:,self.cols[d]]*slow[:,None,None]
            if s>=2 or tail:continue
            for i,kind,k,j,ix in self.slots[d]:
                pp,z=self.polys[ix]
                if kind==0:
                    fac=1. if s==d else -C*(-1)**j
                    y=x/2;v=par
                elif kind-1==s:
                    fac=1.;y=x/2;v=ar
                else:
                    fac=-(-1)**j/C*np.exp(-1.5*x);y=x*2;v=ar
                rad=(fac*np.polynomial.polynomial.polyval(y,np.array(pp,float))*(1-2*s)**k/(j+k+1)**k)
                v[d,:,:len(z),i]=rad[:,None]*np.array(z,float)
        return ar,par,f*slow,slow

    def records(self,s,x,tail=False):
        ar,pr,f,slow=self.make(s,x,tail)
        out=[];cs=[];m0,m1=self.ms;d=m0.S
        for j,z in enumerate(x):
            choose=[]
            for side,m in enumerate(self.ms):
                wins=[(0.,1.,0)] if tail else windows(m,s,z,self.args.sub,bool(self.thermal))
                cache=[]
                for w in wins:
                    cache.append((w,controls(w[0],w[1],d)@(ar[side,j]+w[2]*pr[side,j])))
                choose.append(cache)
            for ai,A in choose[0]:
                for bi,B in choose[1]:
                    if not tail and not compatible(s,ai,bi,self.c):continue
                    m=(A[:,None,:]+B[None,:,:]).reshape(-1,self.n)
                    scale=np.maximum.reduce([np.full(len(m),1.e-10),np.abs(m).max(axis=1),np.full(len(m),abs(f[j]))])
                    out.append(m/scale[:,None]);cs.append((f[j]-self.args.margin*slow[j]/(1+z))/scale)
        return np.vstack(out),np.hstack(cs)

    def known(self,q,r):
        C0=self.rhs.copy()
        off=float(self.ms[0].base.mid());ang=(self.args.pair**2)/(q*r)
        for s,t in enumerate((q,r)):
            x=np.pi*t*np.arange(1,self.ms[s].N+1)**2;ar,pr,f,sl=self.make(s,x)
            units=np.exp(-x)/sl
            off+=units@f
            for d,m in enumerate(self.ms):
                mu=1 if d==s else ang
                theta=mu**np.arange(m.S+1)
                tag=np.arange(1,m.N+1)%2 if d==s else (-1)**(self.args.pair*np.arange(1,m.N+1))
                C0-=units@np.einsum('jkn,k->jn',ar[d]+pr[d]*tag[:,None,None],theta)
        return C0,off

    def run(self):
        a=self.args;constraints=[];rhs=[]
        for s in range(4):
            m=self.ms[s%2];p=1+s//2;start=p*np.pi*(m.floors[s] if s<2 else m.areas[s%2])
            br=[]
            if s<2:
                br.extend(np.pi*k*k/self.hi[1-s] for k in range(1,10))
                br.extend([3*np.pi*self.lo[s],16*np.pi*self.lo[s]])
            for grid,tail in [(np.unique(np.r_[start,np.arange(start,30,a.step),np.arange(30,a.tail,1.15),a.tail,[v for v in br if start<=v<=a.tail]]),False),
                              (np.r_[a.tail,np.arange(a.tail+2,138,4.),np.geomspace(139,1200,10)],True)]:
                M,b=self.records(s,grid,tail)
                constraints.append(M);rhs.append(b)
        A=np.vstack(constraints);del constraints;b=np.hstack(rhs)
        vs=[self.known(q,r) for q in np.unique(np.linspace(self.lo[0],self.hi[0],3)) for r in np.unique(np.linspace(self.lo[1],self.hi[1],3))]
        extra=np.array([np.r_[-v,1.] for v,c in vs]);upper=np.array([c for v,c in vs])
        active=set(range(0,len(b),max(1,len(b)//1600)))
        for it in range(60):
            ids=sorted(active);mat=np.vstack([np.column_stack([A[ids],np.zeros(len(ids))]),extra]);rc=np.r_[b[ids],upper]
            bd=self.bounds+([(20,32)] if a.obj=='Wilson' else [(58,83)])
            sol=linprog(np.r_[np.zeros(self.n),-1.],A_ub=mat,b_ub=rc,bounds=bd,method='highs',options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
            if not sol.success:
                sol=linprog(np.r_[np.zeros(self.n),-1.],A_ub=mat,b_ub=rc,bounds=bd,method='highs-ipm',options=dict(presolve=False))
            if not sol.success:return dict(status=sol.message,iteration=it)
            loss=A@sol.x[:-1]-b
            if loss.max()<5.e-8:break
            before=len(active)
            for j in range(0,len(b),max(140,len(b)//300)):
                k=j+int(np.argmax(loss[j:j+max(140,len(b)//300)]))
                if loss[k]>5.e-9:active.add(k)
            if len(active)==before:break
        return dict(status='sampled',iterations=it,proposal=-sol.fun,maximum_scaled_residual=float(loss.max()),
                    rows=len(b),active=len(ids),weights=sol.x[:-1].tolist(),labels=self.labels)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('obj',choices=('E3','Wilson'));p.add_argument('q',type=float);p.add_argument('r',type=float);p.add_argument('pair',type=int,choices=(0,1))
    p.add_argument('--width',type=float,default=0.);p.add_argument('--degree',type=int,default=8);p.add_argument('--order',type=int,default=3);p.add_argument('--mixed',type=int,default=4)
    p.add_argument('--parity',type=int,default=-1);p.add_argument('--parity-order',type=int,default=1);p.add_argument('--sub',type=int,default=2)
    p.add_argument('--step',type=float,default=.59);p.add_argument('--tail',type=float,default=80.);p.add_argument('--margin',type=float,default=.006)
    p.add_argument('--limit',type=float,default=100.);a=p.parse_args();ctx.prec=128;start=perf_counter()
    m=Joint(a);o=m.run();o['seconds']=perf_counter()-start;o['arguments']=vars(a)
    dest=DATA/'two_axis_heat';dest.mkdir(exist_ok=True)
    (dest/f'{a.obj}_{a.q:g}_{a.r:g}_{a.width:g}_{a.pair}_{a.parity}_{a.degree}_{a.order}.json').write_text(json.dumps(o)+'\n')
    print({k:v for k,v in o.items() if k not in ('labels','weights')},flush=True)
