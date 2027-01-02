"""Sample the two-column Poisson identities at fixed binary shapes in the minimum problem."""
import argparse
from functools import lru_cache
from itertools import product
import json
from math import gcd, pi
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.optimize import linprog
from scipy import sparse

from paired_polar import controls
from quotient_heat import MarkedSection, OUT, section_features
from spectral_bound import laguerres


def binary(a,u):
    return np.array([[a,a*u],[a*u,1/a+a*u*u]])


@lru_cache(30)
def binary_labels(span):
    # Representatives of primitive row vectors and full unimodular bases modulo -1.
    rows=[(a,b) for a,b in product(range(-span,span+1),repeat=2)
          if gcd(a,b)==1 and (a>0 or (a==0 and b>0))]
    full=[(a,b,c,d) for a,b in rows for c,d in product(range(-span,span+1),repeat=2)
          if abs(a*d-b*c)==1]
    return np.asarray(rows),np.asarray(full).reshape(-1,2,2)


class ShapeHeat:
    def __init__(self,degree,types,span=6):
        self.degree=degree
        self.sign=(-1.)**np.arange(degree+1)
        self.forms=[];self.bank=[]
        choices={'square':(1.,0.),'hex':(2/np.sqrt(3),.5),'rhombus':(np.sqrt(16/15),.25),
                 'oblique':(1.04,.42),'mild':(1.,.35)}
        v,U=binary_labels(span)
        for name in types:
            a,u=choices[name];S=binary(a,u);self.forms.append((a,u))
            norms=np.einsum('ai,ij,aj->a',v,S,v)
            tensor=U@S@U.transpose(0,2,1)
            self.bank.append((norms,np.stack([tensor[:,0,0],2*tensor[:,0,1],tensor[:,1,1]],axis=0)))
        self.n=len(self.bank)*(degree+1)

    def sum(self,exponents,x):
        # Only a numerical proposal. Small terms are dropped in the optimization.
        y=exponents.reshape(-1);m=len(y)//len(x)
        k,=np.where(y-np.repeat(x,m)<55+2*self.degree)
        out=np.zeros((len(x),self.degree+1))
        if len(k):
            cid=k//m
            z=laguerres(y[k],self.degree,5)*np.exp(x[cid]-y[k])[:,None]
            for j in range(self.degree+1):
                out[:,j]=np.bincount(cid,weights=z[:,j],minlength=len(x))
        return out

    def vectors(self,x,side):
        return np.column_stack([self.sum(x[:,None]*norm,x)*(1 if side==0 else -self.sign)
                                for norm,_ in self.bank])

    def planes(self,x,floor,side,mesh):
        area=x/(2*pi);minimum=floor/area
        a=np.minimum(2/np.sqrt(3),minimum)
        samples=[]
        for z in np.linspace(0,1,mesh):
            # Uniform and geometric grids need the near-square shapes at large area.
            k=np.exp((1-z)*np.log(a)+z*np.log(2/np.sqrt(3)))
            root=np.sqrt(np.maximum(0,1-1/k**2))
            for t in np.linspace(0,1,mesh):
                samples.append((k,root+t*(.5-root)))
        samples.extend([(np.maximum(a,k),np.full(len(a),t)) for k,t in self.forms])
        result=[]
        for k,t in samples:
            b=np.stack([k,k*t,1/k+k*t*t],axis=1)
            row=[]
            for _,U in self.bank:
                tr=b@U
                values=self.sum((x/2)[:,None]*tr,x)*area[:,None]
                row.append(values if side==0 else values*(-self.sign))
            result.append(np.column_stack(row))
        return np.stack(result,axis=1)

    def rhs(self):
        return np.tile((self.sign-1)/2,len(self.bank))


class SiegelTrial(MarkedSection):
    def __init__(self,spec):
        super().__init__(spec.objective,spec.orientation,spec.lo,spec.hi,spec.other or spec.lo,
                         spec.heat,spec.order,spec.mixed,spec.section,spec.scales)
        self.sg=ShapeHeat(spec.siegel,spec.forms,spec.span)

    def problem(self,step,sub,margin,mesh):
        m=self.polar;rows=[];rhs=[];radial=[];genus=[];offset=0
        self.known_old=len(m.labels)+self.extra
        for s in range(4):
            rank=1+s//2;start=rank*pi*(m.floors[s] if rank==1 else m.areas[s%2])
            jump=[pi*j*j/m.hi for j in range(1,11)] if rank==1 else []
            x=np.unique(np.r_[np.arange(start,64,step),np.arange(64,110,2),np.geomspace(112,650,18),
                              [v for v in jump if v>=start]])
            mat,physical=m.radial(s,x)
            graph=(self.sg.vectors(x,s%2)[:,None] if rank==1 else self.sg.planes(x,m.floors[s%2],s%2,mesh))
            if rank==1:graph=np.broadcast_to(graph,(len(x),mesh**2+len(self.sg.forms),self.sg.n))
            genus.append(graph)
            for active in (False,True):
                dom=[(k,a,b) for k,w in enumerate(x) for a,b in m.angles(s,w)
                     if active==((s==1-m.o and a==b==0.) or (s==2+m.o and a==b==1.))]
                if not dom:continue
                ids,aa,bb=zip(*dom);ids=np.array(ids)
                ang=controls(aa,bb,m.S,1 if active else sub)
                old=np.einsum('bmk,bkn->bmn',ang,mat[ids]);rep=old.shape[1]
                base=np.broadcast_to((physical[ids]-margin/(1+x[ids]))[:,None],old.shape[:2]).ravel()
                qs=np.linspace(m.lo,m.hi,3) if active and rank==2 and self.extra else [m.lo]
                for q in qs:
                    extra=section_features(s,m.o,x,q,self.section,self.scales)[ids] if active and self.extra else np.zeros((len(ids),self.extra))
                    rows.append(np.column_stack([old.reshape(-1,len(m.labels)),np.repeat(extra,rep,axis=0)]))
                    rhs.append(base);radial.append(np.repeat(ids+offset,rep))
            offset+=len(x)
        return np.vstack(rows),np.concatenate(rhs),np.concatenate(radial),np.concatenate(genus)

    def propose(self,step,sub,margin,mesh,goal):
        A,b,slot,G=self.problem(step,sub,margin,mesh);m=self.polar
        old=np.maximum(1,np.max(abs(A),axis=1));gnorm=np.max(abs(G),axis=2)
        allnorm=np.maximum(old,gnorm.max(axis=1)[slot])
        b=b-2e-11*allnorm
        known=[];offset=[]
        for q in np.linspace(m.lo,m.hi,13):
            a,c=self.known(q);x=pi*q*np.arange(1,m.N+1)**2
            known.append(-np.r_[a,self.sg.rhs()-np.exp(-x)@self.sg.vectors(x,m.o)])
            offset.append(c)
        dim=len(known[0]);bound=m.optbounds+[(-1.e4,1.e4)]*(self.extra+self.sg.n)
        active={(i,j) for i in np.linspace(0,len(b)-1,350,dtype=int) for j in [0,G.shape[1]//2,G.shape[1]-1]}
        for it in range(85):
            ids,sh=np.asarray(sorted(active)).T
            coeff=np.column_stack([A[ids],G[slot[ids],sh]])
            scale=np.maximum(old[ids],gnorm[slot[ids],sh])
            sig=np.vstack([coeff/scale[:,None],known]);rhs=np.r_[b[ids]/scale,offset]
            if goal is None:
                M=np.column_stack([sig,np.r_[np.zeros(len(ids)),np.ones(len(known))]])
                cost=np.r_[np.zeros(dim),-1.];bd=bound+[(None,None)]
            else:
                rhs[-len(known):]-=goal;I=sparse.eye(dim)
                M=sparse.vstack([sparse.hstack([sig,sparse.csr_matrix(sig.shape)]),sparse.hstack([I,-I]),sparse.hstack([-I,-I])])
                rhs=np.r_[rhs,np.zeros(2*dim)];cost=np.r_[np.zeros(dim),np.ones(dim)];bd=bound+[(0,None)]*dim
            result=linprog(cost,A_ub=M,b_ub=rhs,bounds=bd,method='highs',
                           options=dict(dual_feasibility_tolerance=1.e-9,primal_feasibility_tolerance=1.e-9))
            if not result.success:return dict(error=result.message,iterations=it)
            co=result.x[:dim]
            term=G@co[self.known_old:];pick=np.argmax(term,axis=1)
            loss=(A@co[:self.known_old]+term[np.arange(len(G)),pick][slot]-b)/allnorm
            size=160;z=np.pad(loss,(0,(-len(b))%size),constant_values=-np.inf).reshape(-1,size)
            hits=z.argmax(1)+np.arange(len(z))*size
            last=len(active);active.update((i,pick[slot[i]]) for i in hits[loss[hits]>6.e-10])
            if last==len(active):break
        return dict(coefficients=co.tolist(),sampled_minimum=float(min(np.array(offset)-np.array(known)@co)),
                    angular_rows=len(b),shape_rows=G.shape[:2],active=len(active),iterations=it,violation=float(loss.max()))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('objective',choices=('Wilson','E3'));p.add_argument('orientation',type=int);p.add_argument('lo',type=float);p.add_argument('hi',type=float)
    p.add_argument('--other',type=float);p.add_argument('--heat',type=int,default=9);p.add_argument('--order',type=int,default=4);p.add_argument('--mixed',type=int,default=5)
    p.add_argument('--section',type=int,default=5);p.add_argument('--scales',nargs='+',type=float,default=[1.]);p.add_argument('--siegel',type=int,default=4)
    p.add_argument('--forms',nargs='+',default=['square','hex']);p.add_argument('--mesh',type=int,default=4);p.add_argument('--span',type=int,default=6)
    p.add_argument('--step',type=float,default=.4);p.add_argument('--sub',type=int,default=3);p.add_argument('--margin',type=float,default=.014)
    p.add_argument('--goal',type=float);p.add_argument('--out',type=Path);v=p.parse_args();start=perf_counter()
    r=SiegelTrial(v).propose(v.step,v.sub,v.margin,v.mesh,v.goal)
    r['parameters']={k:x for k,x in vars(v).items() if k!='out'};r['seconds']=perf_counter()-start
    if v.out:v.out.write_text(json.dumps(r,indent=1)+'\n')
    print({k:w for k,w in r.items() if k!='coefficients'},flush=True)
