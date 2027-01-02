"""Products of the two cone decompositions in the same five integral coordinates."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
from functools import lru_cache
import json
from pathlib import Path
from time import perf_counter

import highspy as hp
import numpy as np
from scipy.sparse import csr_matrix

from chart_intersection import base
from chart_lenses import data
from flat_support import DATA
from relative_lp import Dcenters
from certify import lattices


A=39/32
DEN=2**20
TYPES=['D5','A5plus2']
SWAP=np.eye(25).reshape(5,5,25).transpose(1,0,2).reshape(25,25)
FOLDER=DATA/'simultaneous'


def canon(Z):
    ix=np.argmax(Z!=0,axis=1);sign=np.sign(Z[np.arange(len(Z)),ix])
    return np.unique(Z*sign[:,None],axis=0)


@lru_cache(None)
def standard_centers(name):
    if name=='D5':
        B=np.linalg.inv(np.array(lattices()['D5'],float))
        return [(B@C@B.T/(np.linalg.det(B@C@B.T)**.2),.76 if i<41 else .25)
                for i,(C,r,lab) in enumerate(Dcenters())]
    # A and its dual are both known extension saddles.
    g,d,*_=base(name);T=g/d;T/=np.linalg.det(T)**.2
    return [(np.linalg.inv(T),.25)]


def quant(x):return np.rint(DEN*x).astype(np.int64)


class Problem:
    def __init__(self,names,W,objective=None,rev=0):
        P,Q,V,Z,mu,s=data(names,W)
        self.names=names;self.W=W;self.V=V;self.Z=Z;self.P=P;self.Q=Q;self.mu=mu
        self.n=len(V);self.m=len(Z);n,m=self.n,self.m;self.length=n+m+n*m
        self.Hid=slice(0,n);self.Gid=slice(n,n+m);self.pid=slice(n+m,n+m+n*m)
        self.Hr=V[:,:,None]*V[:,None,:];self.Gr=Z[:,:,None]*Z[:,None,:]
        self.U=canon(np.r_[base(names[0])[4],Z]);self.T=canon(np.r_[base(names[1])[4]@W,V])
        for side in (0,1):
            bank=self.T if side else self.U
            ref=np.linalg.inv(mu) if side else mu
            ix=np.argsort(np.sum((bank@ref)*bank,axis=1))
            if side:self.T=bank[ix]
            else:self.U=bank[ix]
        self.R=(self.U@V.T)**2;self.S=(self.T@Z.T)**2
        self.dot=V@Z.T;D=self.dot
        self.eq=np.zeros((25,self.length))
        self.eq[:,self.pid]=np.einsum('ij,ik,jl->klij',D,V,Z).reshape(25,-1)
        self.const=np.eye(5).ravel()
        self.high=np.r_[np.full(n+m,1/A),np.full(n*m,1/A**2)]
        self.ineq=[];self.tag=[];self.dens=[];self.rows=[];self.ids=set()
        self.cl=[]
        for idx,(C,cap) in enumerate(standard_centers(names[0])):self.cl.append((C,cap,(0,idx)))
        for idx,(C,cap) in enumerate(standard_centers(names[1])):self.cl.append((W.T@np.linalg.inv(C)@W,cap,(1,idx)))
        self.UC=np.stack([np.linalg.inv(c) for c,cap,tag in self.cl])
        self.VC=np.stack([c for c,cap,tag in self.cl])
        self.scaps=np.array([cap for c,cap,tag in self.cl])
        self.obj=objective;self.rev=rev;self.banked=None
        self.solver=hp.Highs();h=self.solver
        h.setOptionValue('output_flag',False);h.setOptionValue('threads',1);h.setOptionValue('solver','simplex')
        h.addVars(self.length+1,np.r_[np.zeros(self.length),-1.],np.r_[self.high,1.])
        h.changeColCost(self.length,-1.)
        E=csr_matrix(np.column_stack([self.eq,np.zeros(25)]))
        h.addRows(25,self.const,self.const,E.nnz,E.indptr,E.indices,E.data)
        self.sent=0

    def push(self,tag,b,u=None,v=None,z=None):
        key=str(tag)
        if key in self.ids:return 0
        self.ids.add(key);x=np.zeros(self.length)
        if u is not None:x[self.Hid]=u
        if v is not None:x[self.Gid]=v
        if z is not None:x[self.pid]=np.asarray(z).ravel()
        # Scales enter the proposal, never the mathematical inequality.
        scale=max(1.,abs(b),np.max(np.abs(x)))
        self.ineq.append(float(b));self.rows.append(x);self.tag.append(tag);self.dens.append(scale)
        return 1

    def marginal(self,side,i):
        n,m=self.n,self.m;z=np.zeros((n,m))
        if side:
            row=self.S[i];self.push(['len',1,i],-A,v=row)
            for j in range(n):
                z[j]=row;u=np.zeros(n);u[j]=-A
                self.push(['condlen',1,i,j],0.,u=u,z=z);z[j]=0
        else:
            row=self.R[i];self.push(['len',0,i],-A,u=row)
            for j in range(m):
                z[:,j]=row;v=np.zeros(m);v[j]=-A
                self.push(['condlen',0,i,j],0.,v=v,z=z);z[:,j]=0

    def setup(self):
        n,m=self.n,self.m;D=self.dot**2
        self.push(['trace',0],5/A,u=-np.ones(n));self.push(['trace',1],5/A,v=-np.ones(m))
        self.push(['product'],25/A**2,z=-np.ones((n,m)))
        for j in range(m):
            z=np.zeros((n,m));v=np.zeros(m);v[j]=5/A;z[:,j]=-1
            self.push(['condtrace',0,j],0.,v=v,z=z)
            z[:,j]=-D[:,j];self.push(['leverage',1,j],1.,z=z)
        for i in range(n):
            z=np.zeros((n,m));u=np.zeros(n);u[i]=5/A;z[i,:]=-1
            self.push(['condtrace',1,i],0.,u=u,z=z)
            z[i,:]=-D[i,:];self.push(['leverage',0,i],1.,z=z)
        for side in (0,1):
            for i in range(8):self.marginal(side,i)
        # Initial determinant inequalities at the midpoint of the two traces.
        self.detcut(0,np.linalg.inv(self.mu));self.detcut(1,self.mu)

    def detcut(self,side,K):
        # Positive definiteness of J must be checked on replay.
        J=quant(K);F=J/DEN;vals=np.linalg.eigvalsh(F)
        if vals[0]<=0:return 0
        low=np.floor(2**35*5*np.linalg.det(F)**.2)/2**35-2.**-32
        row=np.einsum('kij,ij->k',self.Gr if side else self.Hr,F)
        return self.push(['det',side,J.tolist(),int(round(low*2**35))],-low,
                         v=row if side else None,u=None if side else row)

    def update(self,x,step):
        n,m=self.n,self.m
        c=x[self.Hid];d=x[self.Gid];g=x[self.pid].reshape(n,m)
        H=np.einsum('i,ijk->jk',c,self.Hr);G=np.einsum('i,ijk->jk',d,self.Gr)
        cnt=len(self.rows)
        for side,(bank,dist) in enumerate(((self.U,self.R@c),(self.T,self.S@d))):
            for i in np.argsort(dist)[:4]:
                if dist[i]>=A-1.e-8:break
                self.marginal(side,int(i))
        # Add the most violated nonnegative product of the two length floors.
        # Tests of finitely many short vectors always give necessary conditions.
        R=self.R[:90];S=self.S[:90]
        delta=R@g@S.T-A*((R@c)[:,None]+(S@d)[None,:])+A*A
        for pos in np.argsort(delta.ravel())[:7]:
            i,j=divmod(int(pos),len(S))
            if delta[i,j]>=-1.e-8:break
            self.push(['rlt',i,j],A*A,u=-A*R[i],v=-A*S[j],z=R[i,:,None]*S[j])
        for side,X in enumerate((H,G)):
            e,U=np.linalg.eigh(X)
            if np.prod(e)<1.-1.e-8:
                M=(U/np.maximum(e,.003))@U.T;M=M/np.linalg.det(M)**.2
                self.detcut(side,M)
        K=np.block([[H,np.eye(5)],[np.eye(5),G]])
        e,U=np.linalg.eigh(K)
        for val,v in zip(e[:4],U.T):
            if val>=-1.e-8:break
            J=quant(v);a,b=np.split(J/DEN,2)
            self.push(['pair_psd',J.tolist()],2*a@b,u=(self.V@a)**2,v=(self.Z@b)**2)
        UZ=np.einsum('ik,jl->ijkl',self.V,self.Z).reshape(n*m,25)
        gram=UZ.T@(g.ravel()[:,None]*UZ)
        for sgn in (1,-1):
            e,U=np.linalg.eigh(gram-sgn*SWAP)
            for val,v in zip(e[:5],U.T):
                if val>=-1.e-7:break
                raw=quant(v.reshape(5,5));J=raw/DEN
                self.push(['tensor',sgn,raw.tolist()],-sgn*np.trace(J@J),z=(self.V@J@self.Z.T)**2)
        cv=(self.UC.reshape(-1,25)@H.ravel()+self.VC.reshape(-1,25)@G.ravel())-10.-self.scaps
        for i in np.argsort(cv)[:6]:
            if cv[i]>=-1.e-8:break
            U,V=self.UC[i],self.VC[i]
            self.push(['center',*self.cl[i][2]],-10.-self.scaps[i],
                      u=np.sum((self.V@U)*self.V,axis=1),v=np.sum((self.Z@V)*self.Z,axis=1))
        if self.obj is not None and (step%3==0 or len(self.rows)==cnt):
            self.energy(H,G)
        return len(self.rows)-cnt,dict(determinants=[np.linalg.det(H),np.linalg.det(G)],inverse_error=np.linalg.norm(H@G-np.eye(5)),
                product_error=np.linalg.norm(g-c[:,None]*d),sampled_q=[min(self.R@c),min(self.S@d)],H=H.tolist(),G=G.tolist())

    def energy(self,H,G):
        from area_affine import weights_table,fixed_sum,fixed_packet,PREC,UPPER,MULT
        from flat_support import CONST,REF
        # The two independent arguments locate valid affine minorants on their
        # four physical charge slots. Only the true inverse pair is a candidate.
        if min(np.linalg.eigvalsh(H)[0],np.linalg.eigvalsh(G)[0])<.001:return
        class At:
            def floating_metric(self,p,side):return [H,G][side]
        if self.banked is None:
            class Anchor:
                def floating_metric(z,p,side):return [self.mu,np.linalg.inv(self.mu)][side]
            self.banked=fixed_packet(Anchor(),None,7.5,3.4)
        co=np.zeros(2,np.int64);out=[]
        for side,Y in enumerate((H,G)):
            l=Y[UPPER]*MULT;slope=np.zeros((2,15),np.int64)
            for p in (1,2):
                a,b=fixed_sum(*self.banked[2*side+p-1],l,weights_table(),2*(p-1)+(side^self.rev))
                co+=a;slope+=b
            A0=np.zeros((5,5),np.int64);A0[UPPER]=A0[UPPER[::-1]]=slope[self.obj]
            out.append(A0)
        low=float(CONST[self.obj])+int(co[self.obj])/PREC
        T,U=out
        v=np.sum((self.V@T)*self.V,axis=1)/PREC;w=np.sum((self.Z@U)*self.Z,axis=1)/PREC
        if low-v@np.linalg.lstsq(self.Hr.reshape(self.n,25).T,H.ravel(),rcond=None)[0]-np.sum(U*G)/PREC>REF[self.obj]+1.e-7:
            self.push(['energy',self.obj,self.rev,int(co[self.obj]),T.tolist(),U.tolist(),H.tolist(),G.tolist()],REF[self.obj]-low,u=v,v=w)

    def solve(self,steps):
        self.setup();h=self.solver
        for it in range(steps):
            i=self.sent;self.sent=len(self.rows)
            rows=np.stack(self.rows[i:]);ds=np.array(self.dens[i:]);count=len(rows)
            R=csr_matrix(np.column_stack([rows/ds[:,None],-np.ones(count)]))
            h.addRows(count,-np.array(self.ineq[i:])/ds,np.full(count,hp.kHighsInf),R.nnz,R.indptr,R.indices,R.data)
            h.run();status=h.getModelStatus()
            if status!=hp.HighsModelStatus.kOptimal:return dict(status='solver',message=str(status),iteration=it,rows=self.sent)
            sol=h.getSolution();x=np.array(sol.col_value);slack=x[-1]
            if slack< -1.e-7:
                dual=np.array(sol.row_dual);wt=dual[25:]/self.dens
                unit=2**42;weights=np.rint(np.maximum(0.,wt)*unit).astype(np.int64);nu=np.rint(dual[:25]*unit).astype(np.int64)
                chosen=[(t,int(a)) for t,a in zip(self.tag,weights) if a]
                return dict(status='excluded',iterations=it+1,rows=self.sent,slack=slack,certificate=dict(weights=chosen,equalities=nu.tolist()))
            add,hist=self.update(x,it)
            if not add:return dict(status='relaxed',iterations=it+1,rows=self.sent,slack=slack,last=hist)
        return dict(status='limit',iterations=steps,rows=len(self.rows),slack=slack,last=hist)


def each(t):
    names,i,W,steps,obj,rev=t
    z=Problem(names,np.array(W,np.int64),obj,rev).solve(steps)
    return i,z


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('pair',nargs=2);p.add_argument('--start',type=int,default=0)
    p.add_argument('--count',type=int);p.add_argument('--ids',type=int,nargs='*');p.add_argument('--jobs',type=int,default=1)
    p.add_argument('--iterations',type=int,default=45);p.add_argument('--energy',type=int,choices=[0,1]);p.add_argument('--reverse',type=int,default=0)
    a=p.parse_args();tag='_'.join(a.pair);f=FOLDER/(tag+'_1521-1024.json');rows=json.loads(f.read_text())['survivors']
    mode='geometry' if a.energy is None else ['E3','Wilson'][a.energy]+str(a.reverse)
    out=FOLDER/(tag+'_joint_'+mode);out.mkdir(exist_ok=True)
    bad=json.loads((FOLDER/(tag+'_intersection_audit.json')).read_text())['records']
    ids=[i for i in (a.ids if a.ids is not None else range(a.start,len(rows))) if str(i) not in bad]
    if a.count is not None:ids=ids[:a.count]
    tasks=[(a.pair,i,rows[i]['basis'],a.iterations,a.energy,a.reverse) for i in ids if not (out/f'{i}.json').exists()]
    start=perf_counter()
    with ProcessPoolExecutor(a.jobs) as pool:
        for ff in as_completed([pool.submit(each,t) for t in tasks]):
            i,z=ff.result();dst=out/f'{i}.json';tmp=dst.with_suffix('.part')
            tmp.write_text(json.dumps(z,separators=(',',':'))+'\n');tmp.replace(dst)
            print(i,z['status'],z.get('iterations'),z.get('slack'),z['rows'],round(perf_counter()-start,1),flush=True)
