"""Finite polarized moment relaxation for the two energy comparisons on rank-five cones."""
import argparse
from collections import Counter
from itertools import combinations
import json
from math import comb,factorial
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

from cone_occupancies import Occupancy,conditional
from flat_support import DATA,REF
from frame_bernstein import DEG,OFF,UP,coeff_feature
from frame_poly_search import Charges,geometry,signature_vector,HODGE
from five_frame_trial import vertices

ALPHA=4**.2


class Rows:
    def __init__(self,n):
        self.n=n;self.indices=[];self.values=[];self.ends=[0];self.keys=[]
    def add(self,parts,key):
        cols=np.concatenate([np.asarray(i,dtype=np.int64).reshape(-1) for i,x in parts])
        vals=np.concatenate([np.asarray(x,dtype=float).reshape(-1) for i,x in parts]);good=abs(vals)>1.e-15
        self.indices.extend(cols[good].tolist());self.values.extend(vals[good].tolist());self.ends.append(len(self.indices));self.keys.append(key)
    def csr(self):
        return sparse.csr_matrix((self.values,self.indices,self.ends),shape=(len(self.keys),self.n))


class Section:
    def __init__(self,m,k,index,maxp):
        self.k=k;self.index=index;self.col=m.starts[k]+index;self.label=m.level[k][1][index].tolist()
        self.t=[];self.flagm={}
        for p in range(maxp+1):
            a,b=m.conditional(k,index,p);self.t.append((m.starts[k+p]+a,b))
    def terms(self,row,sign=1.):
        return [(cols,sign*(K@row[OFF[p]:OFF[p+1]])) for p,(cols,K) in enumerate(self.t) if np.any(row[OFF[p]:OFF[p+1]])]
    def values(self,y):
        return np.concatenate([y[cols]@K for cols,K in self.t])
    def key(self,text):
        return (self.k,self.index,text)


def conditions(m,shape,diag_upper):
    names,rows=geometry()
    filt=[i for i,k in enumerate(names) if k.startswith('distance_') or k.startswith('dual_floor') or k=='first_floor']
    named={names[i]:rows[i].copy() for i in filt}
    named['distance_0'][0]=-10-shape
    if m.kind=='equal':
        named['first_cap']=rows[names.index('first_cap')]
    if diag_upper is not None:
        for i in range(5):
            u=np.eye(5)[i];v=-ALPHA*signature_vector(0,np.outer(u,u));v[0]=diag_upper
            named[f'axis_cap_{i}']=v
    for b in [np.eye(5)[i] for i in range(5)]:
        v=ALPHA*signature_vector(0,np.outer(b,b));v[0]=-39/32;named[f'primal_{b.argmax()}']=v
    from itertools import product
    for i,s in enumerate(product((-1,1),repeat=4)):
        v=np.array([1,*s])*.5;t=ALPHA*signature_vector(0,np.outer(v,v));t[0]=-39/32
        named[f'half_floor_{i}']=t
    return named


def scale_condition(row,lo,hi,lower=False):
    # In these rows each nonconstant homogeneous part is a signed positive form.
    # The only negative scalar contractions here are upper individual-length tests.
    b=row.copy()
    for p in range(1,6):
        if b[OFF[p]:OFF[p+1]].any():b[OFF[p]:OFF[p+1]]*= (lo if lower else hi)**p
    return b


def active_key(name):
    return 'threshold' if name=='distance_0' else name.rsplit('_',1)[0]


class Relaxation:
    def __init__(self,m,lo,hi,shape,qt):
        self.m=m;self.lo=lo;self.hi=hi;n=m.variables
        self.eq=Rows(n);self.ub=Rows(n)
        self.eq.add([(0,1)],'mass')
        raw=conditions(m,shape,qt)
        self.names=list(raw);self.cond=np.stack([scale_condition(v,lo,hi,k.startswith('axis_cap') or k=='first_cap') for k,v in raw.items()])
        self.seen=set();self.sections=[]
        self.geom_log=[];self.extra_log=[]
        signs=np.column_stack([np.ones(m.n),m.characters.T])
        for k in range(m.d):
            for j,seq in enumerate(m.level[k][1]):
                ids,co=conditional(seq,m.level[k][2][j],m.gamma[1],signs,m.level[k+1][0],m.level[k+1][2],m.C,m.factorials,m.n)
                cols=m.starts[k+1]+ids
                self.eq.add([(m.starts[k]+j,-1),(cols,co[:,0])],('marginal',k,j))
                seen=set()
                for u in range(1,co.shape[1]):
                    key=tuple(np.round(co[:,u],12))
                    if max(abs(co[:,u]))<1.e-14 or key in seen:continue
                    seen.update([key,tuple(-v for v in key)])
                    self.eq.add([(cols,co[:,u])],('sign',k,j,u))
                if k+4<=m.d:
                    sec=Section(m,k,j,min(5,m.d-k));self.sections.append(sec)
                    if k+5<=m.d:
                        col,K=sec.t[5]
                        self.ub.add([(col,lo**5*K[:,0]),(sec.col,-1)],sec.key('det_upper'))
                        self.ub.add([(col,-hi**5*K[:,0]),(sec.col,1)],sec.key('det_lower'))
        self.geomN=0
        for sec in self.sections:
            for z in ('distance_0',):
                i=self.names.index(z);self.add_geometry(sec,i)
        self.Aeq=self.eq.csr();self.rhs=np.zeros(self.Aeq.shape[0]);self.rhs[0]=1.
        self.squarebanks=[]
        self.null=None

    def eliminate(self):
        from scipy.linalg import qr
        m=self.m;directions,R,pivots=qr(self.Aeq.toarray().T,mode='full',pivoting=True)
        rank=int(np.sum(abs(R.diagonal())>2.e-11))
        self.null=np.ascontiguousarray(directions[:,rank:])
        self.center=np.zeros(m.variables)
        for k,(_,reps,sizes) in enumerate(m.level):
            for j,b in enumerate(reps):
                weight=factorial(k)
                for v in np.bincount(b,minlength=m.n):weight//=factorial(v)
                self.center[m.starts[k]+j]=sizes[j]*weight/m.n**k
        assert np.max(abs(self.Aeq@self.center-self.rhs))<2.e-11
        if self.null.size:assert np.max(abs(self.Aeq@self.null))<2.e-10
        return self

    def add_geometry(self,sec,i):
        key=sec.key(self.names[i])
        if key in self.seen:return 0
        self.seen.add(key);self.geomN+=1
        self.ub.add(sec.terms(self.cond[i],-1),key);return 1

    def add_squares(self,power):
        m=self.m
        for k in range(m.d-2*power+1):
            gamma=m.gamma[power]
            N=len(gamma)
            for j,seq in enumerate(m.level[k][1]):
                a,b=moment_ids(m,k,j,power)
                self.squarebanks.append((k,j,a,b))
        return self

    def separate_squares(self,y,limit,eps):
        out=[]
        for k,j,ids,co in self.squarebanks:
            mass=y[self.m.starts[k]+j]
            if mass<1.e-11:continue
            gram=(y[ids]*co)/mass
            l,U=np.linalg.eigh(gram)
            for i in range(min(len(l),3)):
                if l[i]>-eps:break
                v=U[:,i]
                out.append((-l[i],k,j,ids,co,v))
        out.sort(key=lambda a:-a[0])
        for gap,k,j,ids,co,v in out[:limit]:
            coeff=-(v[:,None]*v[None,:]*co).ravel();col,inv=np.unique(ids.ravel(),return_inverse=True)
            self.ub.add([(col,np.bincount(inv,weights=coeff))],(k,j,'square',len(v)))
            self.extra_log.append(dict(kind='square',k=k,j=j,v=v.tolist()))
        return len(out[:limit]),float(out[0][0]) if out else 0.

    def solve(self,bank,obj,rev,steps,gradient,log_file=None):
        logs=[];status='iterations'
        for it in range(steps):
            tab=self.ub.csr();nc=self.m.variables
            opt=dict(primal_feasibility_tolerance=2.e-9,dual_feasibility_tolerance=2.e-9)
            if self.null is not None:
                mat=np.vstack((-self.null,tab@self.null));rhs=np.r_[self.center,-tab@self.center]
                sol=linprog(np.zeros(mat.shape[1]),A_ub=mat,b_ub=rhs,
                            bounds=(None,None),method='highs-ipm',options=opt)
            else:
                sol=linprog(np.zeros(nc),A_ub=tab,b_ub=np.zeros(tab.shape[0]),A_eq=self.Aeq,b_eq=self.rhs,
                            bounds=(0,None),method='highs-ipm',options=opt)
            record=dict(iteration=it,inequalities=tab.shape[0],solver=str(sol.message));logs.append(record)
            if not sol.success:
                status='infeasible' if sol.status==2 else 'solver';break
            y=sol.x if self.null is None else self.center+self.null@sol.x
            adds=[];weak=0.;least=1.e10;gcount=0
            for sec in self.sections:
                if y[sec.col]<1.e-10:continue
                vals=np.zeros(len(DEG));v=sec.values(y);vals[:len(v)]=v/y[sec.col]
                gv=self.cond@vals;weak=min(weak,float(gv.min()))
                mask=np.argsort(gv)
                for i in mask[:8]:
                    if gv[i]>=-1.e-6:break
                    gcount+=self.add_geometry(sec,int(i))
                if bank is None:continue
                point=vals*self.hi**DEG
                row=bank.tangent(point,rev,obj)
                gap=row@point;least=min(least,REF[obj]-gap)
                if gap<-.000015:
                    h=scale_condition(row,self.lo,self.hi);adds.append((-gap,sec,h,row))
            adds.sort(key=lambda a:-a[0])
            for gap,sec,r,raw in adds[:gradient]:
                self.ub.add(sec.terms(r,-1),sec.key('energy'))
                self.extra_log.append(dict(kind='energy',k=sec.k,j=sec.index,raw=raw.tolist()))
            n,neg=self.separate_squares(y,220,2.e-7)
            record.update(geometric_added=gcount,max_geometry_violation=-weak,energy_cuts=len(adds[:gradient]),square_cuts=n,max_psd_violation=neg,
                          smallest_conditional_energy=None if bank is None else least)
            if log_file:log_file.write_text(json.dumps(logs)+'\n')
            if not (adds[:gradient] or gcount or n):
                status='feasible';break
        return dict(status=status,rounds=logs)


def moment_ids(m,k,index,p):
    gam=m.gamma[p];n=len(gam);beta=m.level[k][1][index];t=k+2*p
    seq=np.empty((n,n,t),np.uint8);seq[:,:,:k]=beta
    seq[:,:,k:k+p]=gam[:,None,:];seq[:,:,k+p:]=gam[None,:,:];seq.sort(axis=2)
    idx=m.C[seq+np.arange(t),np.arange(1,t+1)].sum(axis=2)
    col=m.level[t][0][idx];ct=np.stack([(seq==i).sum(axis=2) for i in range(m.n)],axis=2)
    sizes=m.level[t][2][col]
    from math import factorial
    ds=factorial(k)
    for v in np.bincount(beta,minlength=m.n):ds//=factorial(v)
    scale=ds*m.level[k][2][index]*np.prod(m.factorials[ct],axis=2)/(float(factorial(t))*sizes)
    return m.starts[t]+col,scale


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--kind',default='equal');p.add_argument('--degree',type=int,default=8)
    p.add_argument('--t',nargs=2,type=float,required=True)
    p.add_argument('--shape',type=float,default=.68);p.add_argument('--upper',type=float)
    p.add_argument('--energy',choices=['E3','Wilson']);p.add_argument('--reverse',type=int,default=0)
    p.add_argument('--squares',nargs='*',type=int,default=[]);p.add_argument('--steps',type=int,default=20)
    p.add_argument('--cut-count',type=int,default=40);p.add_argument('--save',action='store_true');p.add_argument('--eliminate',action='store_true');a=p.parse_args()
    at=perf_counter();m=Occupancy(a.kind,a.degree);lp=Relaxation(m,*a.t,a.shape,a.upper)
    if a.eliminate:lp.eliminate()
    for degree in a.squares:lp.add_squares(degree)
    folder=DATA/'cone_probability';folder.mkdir(exist_ok=True)
    name=f'{a.kind}_{a.degree}_{a.t[0]:g}_{a.t[1]:g}_{a.shape:g}_{a.energy}_{a.reverse}_'+''.join(map(str,a.squares));stem=folder/name
    print('ready',lp.Aeq.shape,len(lp.sections),len(lp.squarebanks),round(perf_counter()-at,2),flush=True)
    anchors=[np.eye(5),vertices()[0],vertices()[-1]]
    bank=Charges(anchors,8.,3.65) if a.energy else None
    z=lp.solve(bank,int(a.energy=='Wilson'),a.reverse,a.steps,a.cut_count,Path(str(stem)+'_rounds.json'))
    z.update(seconds=perf_counter()-at,params=vars(a),variables=int(m.variables),levels=[len(x[1]) for x in m.level])
    if a.save:
        z['geometry_cuts']=list(sorted(lp.seen));z['extra']=lp.extra_log
    Path(str(stem)+'.json').write_text(json.dumps(z)+'\n')
    print(z['status'],len(z['rounds']),z['rounds'][-1],z['seconds'],flush=True)
