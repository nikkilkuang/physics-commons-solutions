"""Cauchy--Binet relaxation of the two reciprocal rank-five perfect cones."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import combinations,permutations
import json
from math import gcd
from time import perf_counter

import numpy as np
import sympy as sp
from scipy import sparse
from scipy.optimize import linprog

from chart_lenses import data
from check_marked_products import physical_marks,oriented
from check_simultaneous_charts import FOLDER
from flat_support import TABLE,CONST,DEN,MAXQ,REF
from marked_products import chart_data
from product_refinements import references
from area_affine import packet

FLOOR=39/32
AREA=151/128
TOP=11313/8000
LEVEL=[1,FLOOR,AREA**2,AREA**2,FLOOR,1]
COORD=[list(combinations(range(5),k)) for k in range(6)]
UPPER=[np.triu_indices(len(c)) for c in COORD]
UNIT=1/FLOOR


@lru_cache(None)
def parity(t):
    return (-1)**sum(t[i]>t[j] for i,j in combinations(range(len(t)),2))


def minors(V,subs,coord):
    vi=V[subs]
    out=np.zeros((len(vi),len(coord)),np.int64)
    n=subs.shape[1]
    for j,col in enumerate(coord):
        for perm in permutations(range(n)):
            out[:,j]+=parity(perm)*vi[:,np.arange(n),np.array(col)[list(perm)]].prod(axis=1)
    return out


def complementary(k):
    d=[];s=[]
    for i in COORD[k]:
        j=tuple(t for t in range(5) if t not in i)
        d.append(COORD[5-k].index(j))
        s.append(parity((*i,*j)))
    return np.array(d),np.array(s)


def line_perms(V,g):
    loc={oriented(v):i for i,v in enumerate(V)}
    return np.array([[loc[oriented(row)] for row in V@h.T] for h in g])


def actions(s,t,W,mark):
    from check_chart_intersections import geometry
    _,U,D=physical_marks(s)
    S=sp.Matrix(W).T*geometry(t)[0]*sp.Matrix(W)
    den=int(sp.ilcm(1,*[sp.denom(k) for k in S]))
    B=np.array(den*S,np.int64)
    ix=np.all(U@B@U.transpose(0,2,1)==B,axis=(1,2))
    if mark:
        for group,v in [(D,mark['x']),(U,mark['y'])]:
            z=group@v
            ix&=(z==v).all(1)|(z==-np.array(v)).all(1)
    return U[ix],D[ix]


class Cone:
    def __init__(self,V,group):
        self.V=V;self.size=len(V)
        self.perm=line_perms(V,group)
        self.parts=[None];self.dirs=[None];self.mom=[None]
        self.hulls=[None];self.ids=[None];self.masks=[None];self.lists=[None]
        for k in range(1,6):
            sets=np.array(list(combinations(range(len(V)),k)),np.int64)
            masks=(np.left_shift(1,sets)).sum(1)
            lookup={int(m):i for i,m in enumerate(masks)}
            orbit=np.full(len(sets),-1,np.int64);sample=[]
            for idx in range(len(sets)):
                if orbit[idx]>=0:continue
                other=np.unique((np.left_shift(1,self.perm[:,sets[idx]])).sum(1))
                orbit[[lookup[int(i)] for i in other]]=len(sample)
                sample.append(idx)
            W=minors(V,sets,COORD[k])
            packed=W[:,UPPER[k][0]]*W[:,UPPER[k][1]]
            mat=np.zeros((len(sample),packed.shape[1]),np.int64)
            np.add.at(mat,orbit,packed)
            self.parts.append(np.array(sample));self.dirs.append(W);self.mom.append(orbit)
            self.hulls.append(mat);self.masks.append(masks);self.lists.append(sets)
            self.ids.append({int(a):int(b) for a,b in zip(masks,orbit)})
        # For fixed I the sum of the determinant masses of bases that contain I.
        self.margins=[None]+[[] for k in range(5)]
        for k in range(1,5):
            for u in self.parts[k]:
                subset=self.masks[k][u]
                ix=np.flatnonzero((self.masks[5]&subset)==subset)
                ds=self.dirs[5][ix,0]
                marg=Counter()
                for h,v in zip(self.mom[5][ix],ds*ds):
                    if v:marg[int(h)]+=int(v)
                self.margins[k].append(marg)


class Rows:
    def __init__(self,n):
        self.n=n;self.data=[];self.cols=[];self.ptr=[0];self.rhs=[];self.tags=[]
    def add(self,ix,val,b,tag):
        idx=np.asarray(ix,np.int32);vs=np.asarray(val,float)
        nz=vs!=0
        self.data.extend(vs[nz]);self.cols.extend(idx[nz]);self.ptr.append(len(self.cols))
        self.rhs.append(float(b));self.tags.append(tag)
    def matrix(self):
        matrix=sparse.csr_matrix((self.data,self.cols,self.ptr),shape=(len(self.rhs),self.n))
        matrix.sum_duplicates();matrix.eliminate_zeros();matrix.sort_indices()
        return matrix


class Model:
    def __init__(self,s,t,i,j,orientation,objective):
        self.names=[s,t];self.key=i;self.j=j;self.orientation=orientation;self.objective=objective
        tag=s+'_'+t
        row=json.loads((FOLDER/(tag+'_1521-1024.json')).read_text())['survivors'][i]
        self.W=W=np.array(row['basis'],np.int64);self.P,self.Q,V,Z,self.M,_=data((s,t),W)
        marks=json.loads((FOLDER/(tag+'_marks.json')).read_text())[str(i)]
        self.mark=marks['reps'][j] if j>=0 else None
        U,D=actions(s,t,W,self.mark)
        self.C=[Cone(V,U),Cone(Z,D)]
        self.group=len(U)
        self.off=[];n=0;self.ix=[]
        for C in self.C:
            ix=[None];off=[0]
            for k in range(1,6):
                m=len(C.parts[k])
                off.append(n);ix.append(np.arange(n,n+m));n+=m
            self.ix.append(ix);self.off.append(off)
        self.n=n
        self.banks=chart_data(s,t,i)[2]
        self.eq=Rows(n);self.ine=Rows(n)
        self.u=np.concatenate([np.full(len(C.parts[k]),UNIT**k) for C in self.C for k in range(1,6)])
        self.kernels=np.load(TABLE,mmap_mode='r')
        self.finite=[]
        self.log=[]
        self.new=set()

    def setup(self,boxes,central,conditional):
        a,b=self.C
        for r,C in enumerate(self.C):
            self.eq.add(self.ix[r][5],C.hulls[5][:,0],1,['det',r])
        for k in range(1,5):
            rev,sign=complementary(k)
            H=b.hulls[5-k];ii,jj=UPPER[k];ik=UPPER[5-k]
            inv=np.empty((len(rev),len(rev)),int)
            inv[ik]=np.arange(len(ik[0]));inv[ik[1],ik[0]]=np.arange(len(ik[0]))
            targ=inv[rev[ii],rev[jj]]
            for z,other in enumerate(targ):
                self.eq.add(np.r_[self.ix[0][k],self.ix[1][5-k]],
                            np.r_[a.hulls[k][:,z],-sign[ii[z]]*sign[jj[z]]*H[:,other]],0,['link',k,z])
        for r,C in enumerate(self.C):
            for k in range(1,5):
                for h,sub in enumerate(C.parts[k]):
                    inds=C.lists[k][sub];mask=int(C.masks[k][sub]);mid=self.off[r][k]+h
                    sep=C.margins[k][h];w=C.dirs[k][sub]
                    g=gcd(*map(int,w));keys=list(sep.keys())
                    if g:
                        self.ine.add(np.r_[mid,self.off[r][5]+np.array(keys,int)],
                                     [LEVEL[k]*g*g,*[-sep[x] for x in keys]],0,['lev',r,k,h])
                    children=[self.off[r][k+1]+C.ids[k+1][mask|(1<<v)] for v in range(C.size) if not mask&(1<<v)]
                    self.ine.add([mid,*children],[-5/FLOOR,*[1]*len(children)],0,['sum',r,k,h])
                    for co in set(children):
                        self.ine.add([mid,co],[-UNIT,1],0,['upper',r,k,h,int(co)])
                    if conditional:
                        V=C.V;vec=self.banks[r][:75];R=(vec@V.T)**2
                        keep=np.array([v for v in range(C.size) if not mask&(1<<v)])
                        for v in np.flatnonzero(R[:,inds].sum(1)==0)[:12]:
                            self.ine.add([mid,*children],[FLOOR,*(-R[v,keep])],0,['conditional',r,k,h,int(v)])
            self.ine.add(self.ix[r][1],C.hulls[1][:,0]*0+np.bincount(C.mom[1]),5/FLOOR,['sum0',r])
            bank=self.banks[r][:170]
            if self.mark:
                z=np.array(self.mark['y' if r else 'x'])
                v=self.coeff(r,1,z[None])[0]
                for u in self.coeff(r,1,bank):
                    self.ine.add(self.ix[r][1],v-u,0,['shortest',r])
                for sign,bound in [(-1,-boxes[r][0]),(1,boxes[r][1])]:
                    self.ine.add(self.ix[r][1],sign*v,bound,['bin',r])
            else:
                for u in self.coeff(r,1,bank):
                    self.ine.add(self.ix[r][1],-u,-FLOOR,['floor',r])
        if central:
            for side,name in enumerate(self.names):
                for j,(P,kind) in enumerate(references(name)):
                    if side:P=sp.Matrix(self.W).T*P.inv()*sp.Matrix(self.W)
                    G=np.array(P,float);G/=np.linalg.det(G)**.2
                    src=np.r_[self.ix[0][1],self.ix[1][1]]
                    co=np.concatenate([self.trace(r,1,C) for r,C in enumerate((np.linalg.inv(G),G))])
                    self.ine.add(src,-co,-10-(.25 if kind else .76),['center',side,j])
        class Shape:
            def floating_metric(sh,point,du):
                return np.linalg.inv(self.M) if du else self.M
        for idx,(z,w) in enumerate(packet(Shape(),None,9,3.9)):
            r,k=divmod(idx,2);k+=1
            C=self.coeff(r,k,z)
            self.finite.append((r,k,z,w,C))
            if k==2:
                for u in C[:80]:
                    self.ine.add(self.ix[r][2],-u,-AREA**2,['plane',r])
        self.Aeq=self.eq.matrix();self.beq=np.array(self.eq.rhs)

    def coeff(self,side,k,z):
        ii,jj=UPPER[k]
        e=z[:,ii]*z[:,jj]*(1+(ii!=jj))
        return e@self.C[side].hulls[k].T

    def trace(self,side,k,C):
        ii,jj=UPPER[k]
        return self.C[side].hulls[k]@(C[ii,jj]*(1+(ii!=jj)))

    def energy_cut(self,raw):
        row=np.zeros(self.n);cost=CONST[self.objective];orientation=self.orientation
        for r,k,z,w,C in self.finite:
            slot=2*(k-1)+(r^orientation)
            ix=self.ix[r][k];q=C@raw[ix]
            levels=np.clip(np.rint(q*DEN).astype(int),DEN if k==1 else DEN//2,MAXQ*DEN)
            intercept,slope=self.kernels[slot,levels,self.objective,:].T
            take=(intercept-slope*q)>0.
            cost+=(intercept[take]*w[take]).sum()
            row[ix]+=C[take].T@(slope[take]*w[take])
        return row,cost,cost-row@raw

    def solve(self,steps,maxtime):
        import highspy as hp
        start=perf_counter()
        h=hp.Highs();h.setOptionValue('output_flag',False);h.setOptionValue('threads',1)
        h.setOptionValue('time_limit',maxtime);h.setOptionValue('solver','simplex')
        assert h.addVars(self.n+1,np.r_[np.zeros(self.n),-200.],np.r_[self.u,400.])==hp.HighsStatus.kOk
        if self.objective is not None:h.changeColCost(self.n,1.)
        def push(M,lo,hi):
            M=M.tocsr()
            rc=h.addRows(M.shape[0],np.asarray(lo,float),np.asarray(hi,float),M.nnz,M.indptr,M.indices,M.data)
            assert rc in (hp.HighsStatus.kOk,hp.HighsStatus.kWarning),rc
        push(self.Aeq,self.beq,self.beq)
        M=self.ine.matrix()
        push(M,np.full(M.shape[0],-hp.kHighsInf),self.ine.rhs)
        def tangent(raw):
            row,c,v=self.energy_cut(raw)
            push(sparse.csr_matrix(np.r_[-row,-1.][None]),[-hp.kHighsInf],[-c])
            return v
        if self.objective is not None:
            trial=np.zeros(self.n)
            for r,C in enumerate(self.C):
                for k in (1,2):trial[self.ix[r][k]]=(3.8/C.size)**k
            tangent(trial)
        for it in range(steps):
            h.run();st=h.getModelStatus()
            if st!=hp.HighsModelStatus.kOptimal:
                return dict(status=str(st),seconds=perf_counter()-start,history=self.log)
            vals=np.array(h.getSolution().col_value)
            assert abs(self.Aeq@vals[:-1]-self.beq).max()<2.e-6 and (M@vals[:-1]-self.ine.rhs).max()<2.e-6
            if self.objective is None:
                return dict(status='feasible',history=self.log,seconds=perf_counter()-start)
            value=tangent(vals[:-1]);lower=vals[-1]
            self.log.append([float(lower),float(value)])
            if it<6 or it%10==0:print('iteration',it,round(lower,9),round(value,9),perf_counter()-start,flush=True)
            if lower>REF[self.objective]+1.e-7 or value<REF[self.objective]-1.e-7 or value-lower<1.e-7:
                return dict(status='excluded' if lower>REF[self.objective]+1.e-7 else 'relaxed',
                            lower=lower,at_proposal=value,seconds=perf_counter()-start,history=self.log)
        return dict(status='limit',history=self.log,seconds=perf_counter()-start)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('s');p.add_argument('t');p.add_argument('i',type=int)
    p.add_argument('--mark',type=int,default=-1);p.add_argument('--objective',type=int,choices=[0,1]);p.add_argument('--orientation',type=int,default=0)
    p.add_argument('--conditional',action='store_true');p.add_argument('--no-centers',action='store_true');p.add_argument('--steps',type=int,default=20)
    p.add_argument('--seconds',type=float,default=100);a=p.parse_args()
    start=perf_counter();m=Model(a.s,a.t,a.i,a.mark,a.orientation,a.objective)
    m.setup([(FLOOR,TOP)]*2,not a.no_centers,a.conditional)
    print('group',m.group,'columns',m.n,'equalities',len(m.eq.rhs),'inequalities',len(m.ine.rhs),'seconds',perf_counter()-start,flush=True)
    result=m.solve(a.steps,a.seconds);result.update(arguments=vars(a),group=m.group,variables=m.n,inequalities=len(m.ine.rhs))
    print(result,flush=True)
    out=FOLDER/'cofactor_moments';out.mkdir(exist_ok=True)
    (out/f'{a.s}_{a.t}_{a.i}_{a.mark}_{a.objective}_{a.orientation}_{int(a.conditional)}.json').write_text(json.dumps(result)+'\n')
