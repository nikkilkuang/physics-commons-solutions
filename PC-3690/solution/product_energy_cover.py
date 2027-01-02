"""Test the physical energy on the two high-product polytopes, retaining the determinant scale."""
import argparse
from collections import Counter
from functools import lru_cache
import json
from pathlib import Path
from time import perf_counter

from flint import fmpq as Q
import numpy as np
from scipy.optimize import linprog

from area_affine import packet
from ewald import compound, PAIRS
from flat_support import CONST, DATA, REF
from product_cover import Bounds, CAP, array, split_cell
from product_geometry import Section, bases, physical, DPoly, FACETS, sign_classes

OUT=DATA/'product_energy'
TABLE=DATA/'pivot_charts'/'tangent_table.txt'
UNIT=1<<20


@lru_cache(1)
def scalar_table():
    with TABLE.open() as f:
        grid,cap,unit,_=map(int,next(f).split())
        value=np.loadtxt(f,dtype=np.int64).reshape(4,1+cap*grid,2,2)
    return grid,cap,unit,value


class Pair:
    def floating_metric(self, point, side):return point[side]


class EnergyBounds(Bounds):
    def __init__(self,chart,p,index,mode):
        super().__init__(chart,p)
        self.mode=mode
        self.coordinates=list(map(array,bases(chart)))
        self.radii=np.array([.85 if r==9/16 else r for _,r in self.centers])
        self.dscale=(4/np.linalg.det(self.C))**.2
        self.cids=np.array([k for k,(_,r) in enumerate(self.centers) if r==9/16])
        self.labels=list(self.rows)
        self.labels += [['center_stationary',int(k)] for k in self.cids]
        ids=[0] if chart=='Aext' else [0,1+index,18+index]
        banks=[{} for _ in range(4)]
        J,D=self.coordinates
        for k in ids:
            A=self.C[k];q=(4/np.linalg.det(A))**.2
            H=J.T@A@J*q;G=D.T@np.linalg.inv(A)@D/q
            for bank,(vectors,weights) in zip(banks,packet(Pair(),[H,G],8.,3.35)):
                for v,mult in zip(vectors,weights):bank[tuple(map(int,v))]=int(mult)
        self.banks=[(np.array(sorted(book),dtype=np.int64),np.array([book[v] for v in sorted(book)],dtype=np.int64)) for book in banks]
        self.skew={}
        for j in (1,3):
            vs=self.banks[j][0]
            Z=np.zeros((len(vs),5,5),np.int64)
            Z[:,PAIRS[:,0],PAIRS[:,1]]=vs
            self.skew[j]=Z-Z.transpose(0,2,1)
        self.us=np.array([1/self.high,1/self.low])
        self.row_cache={}
        self.energy_calls=0
        self.leaf_count=0

    @lru_cache(16000)
    def coordinate_point(self,m,d):
        V=array(physical(self.chart,m,d))
        det=np.linalg.det(V);assert np.linalg.eigvalsh(V)[0]>0
        S=np.linalg.inv(V);J,D=self.coordinates
        H=J.T@V@J;G=D.T@S@D
        n=np.einsum('bi,ij,bj->b',self.axes[0],V,self.axes[0])
        r=np.einsum('bi,ij,bj->b',self.axes[1],S,self.axes[1])
        a=np.einsum('cij,ji->c',self.Ci,V)
        b=np.einsum('cij,ji->c',self.C,S)
        C=a-(5+self.radii**2/2)**2/b
        out=[]
        for t in self.us:
            row=np.r_[n-1,1/self.p-1/r,4**.2*t-det**.2,C]
            if self.chart=='D':
                row=np.r_[row,np.trace(V)/(t*4**.2)+t*4**.2*np.trace(S)-10.76]
            row=np.r_[row,(a/self.dscale/t+b*self.dscale*t)[self.cids]-10.76]
            assert len(row)==len(self.labels)
            out.append(row)
        return V,S,H,G,np.array(out)

    def energy_tangent(self,H,G):
        # An exact integral positive matrix is selected separately on each side.
        Rs=[np.rint(64*np.linalg.cholesky(M).T).astype(np.int64) for M in (H,G)]
        assert all((R.diagonal()>0).all() for R in Rs)
        refs=tuple(tuple(map(int,R.ravel())) for R in Rs)
        if refs in self.row_cache:return refs,self.row_cache[refs]
        grid,cap,one,tab=scalar_table()
        offset=CONST.copy()
        tensor=np.zeros((2,2,5,5))
        for s,R in enumerate(Rs):
            K=R.T@R
            for p in (1,2):
                idx=2*s+p-1
                rows,wt=self.banks[idx]
                E=K if p==1 else compound(K)
                assert 100*int(abs(E).max())*int(abs(rows).max())**2<2**52
                A=((rows@E)*rows).sum(1)
                knots=np.maximum(grid if p==1 else grid//2,np.rint(grid*A/64.**(2*p)).astype(int))
                keep=(knots<=cap*grid)
                cs=tab[2*(p-1)+s,knots[keep]]
                raw=rows[keep];weights=wt[keep]
                if p==1:Ts=raw[:,:,None]*raw[:,None,:]
                else:
                    Z=self.skew[idx][keep]
                    Ts=Z@K@Z.transpose(0,2,1)
                for o in (0,1):
                    alpha,beta=cs[:,o,:].T
                    offset[o]+=float(np.dot(alpha,weights))/one
                    slope=beta.astype(float)/one
                    if p==2:slope/=np.sqrt(A[keep])
                    tensor[o,s]+=np.einsum('k,kij->ij',weights*slope,Ts)
        self.row_cache[refs]=offset,tensor
        self.energy_calls+=1
        return refs,(offset,tensor)

    def check(self,sec,rounds):
        V,S,F,G,rows=[np.stack(v) for v in zip(*(self.coordinate_point(m,d) for m in sec.m for d in sec.d))]
        # Repeating the two scale endpoints retains the same coefficient in every row.
        t=np.tile(self.us,len(V));V=np.repeat(V,2,axis=0);S=np.repeat(S,2,axis=0)
        F=np.repeat(F,2,axis=0)/t[:,None,None];G=np.repeat(G,2,axis=0)*t[:,None,None]
        matrix=rows.reshape(len(t),-1).T
        labels=self.labels.copy()
        def add_support(w):
            H=(w@F.reshape(-1,25)).reshape(5,5);g=(w@G.reshape(-1,25)).reshape(5,5)
            rr,(cs,T)=self.energy_tangent(H,g)
            vals=np.einsum('oij,kji->ok',T[:,0],F)+np.einsum('oij,kji->ok',T[:,1],G)+(REF-cs)[:,None]
            row=vals[0] if self.mode=='E3' else vals[1] if self.mode=='Wilson' else np.maximum(vals[0]/3,vals[1])
            return row,['energy',[list(r) for r in rr]]
        row,entry=add_support(np.full(len(t),1/len(t)))
        matrix=np.vstack([matrix,row]);labels.append(entry)
        for iteration in range(rounds+1):
            maxima=matrix.max(1);k=int(maxima.argmin())
            if maxima[k]<-1.e-8:return [[1,labels[k]]],maxima[k],None
            sel=np.flatnonzero(matrix.min(1)<1.e-9)
            scales=np.maximum(.0001,abs(matrix[sel]).max(1))
            M=matrix[sel]/scales[:,None]
            # Dual formulation has one variable per useful inequality.
            A=np.column_stack((M.T,-np.ones(len(t))))
            lp=linprog(np.r_[np.zeros(len(sel)),1.],A_ub=A,b_ub=np.zeros(len(t)),
                       A_eq=np.r_[np.ones(len(sel)),0.][None],b_eq=[1.],
                       bounds=[(0,None)]*len(sel)+[(None,None)],method='highs')
            if not lp.success:raise ArithmeticError(lp.message)
            w=-lp.ineqlin.marginals
            if lp.fun < -1.e-9:
                r=self.witness(lp.x[:-1]/scales,matrix[sel],[labels[k] for k in sel])
                if r is not None:return *r,None
            if iteration==rounds:return None,lp.fun,w.reshape(-1,2).sum(1)
            new=[];tags=[]
            row,entry=add_support(w)
            if entry not in labels and w@row<-.000001:new.append(row);tags.append(entry)
            for kk,bank in enumerate((V,S)):
                avg=(w@bank.reshape(-1,25)).reshape(5,5)
                ints=np.rint((np.linalg.inv(avg)+np.linalg.inv(avg).T)*2**19).astype(np.int64)
                Z=ints.astype(float)/2**20
                tr=np.einsum('ij,kji->k',Z,bank)
                if kk==0: row=tr-5*(4*np.linalg.det(Z))**.2*t
                else:
                    mid=float(w@t)
                    row=tr-5*(np.linalg.det(Z)/4)**.2*(2/mid-t/mid**2)
                tag=['det_scaled',kk,ints.tolist(),float(w@t)]
                if w@row<-.000001:new.append(row);tags.append(tag)
            if not new:return None,lp.fun,w.reshape(-1,2).sum(1)
            matrix=np.vstack([matrix,*new]);labels.extend(tags)
        raise AssertionError


def chamber(index):
    from basis_sign_chambers import classes
    try:
        import ppl
    except ImportError:
        import sys
        sys.path.append(str(DATA.parents[1]/'.build'/'polyhedra'))
        import ppl
    pattern = sign_classes()[index][0]
    meta = next(z for z in classes() if tuple(z['sign']) == pattern)
    inequalities = [(1, [-2*v for v in normal]) for normal in FACETS]
    for i, sign in enumerate(pattern):
        v = [0]*10
        v[i] = sign
        inequalities.append((0, v))
    for i,j in meta['order']:
        v = [0]*10
        v[i],v[j] = pattern[i],-pattern[j]
        inequalities.append((0, v))
    body = ppl.C_Polyhedron(10,'universe')
    for c, v in inequalities:
        body.add_constraint(ppl.Linear_Expression(v,c)>=0)
    hall=[]
    for g in body.minimized_generators():
        assert g.is_point()
        vv=tuple(Q(int(q),int(g.divisor())) for q in g.coefficients())
        act=sum(1<<j for j,(c,v) in enumerate(inequalities) if c+sum(x*y for x,y in zip(v,vv))==0)
        assert all(c+sum(x*y for x,y in zip(v,vv))>=0 for c,v in inequalities)
        hall.append((vv,act))
    hall.sort()
    return DPoly(tuple(x for x,a in hall),tuple(a for x,a in hall))


def run(a,i):
    at=perf_counter();p=Q(a.floor)
    model=EnergyBounds(a.chart,p,i,a.objective);tally=Counter();scores=[]
    def visit(section,k):
        proof,score,weights=model.check(section,a.rounds)
        if proof is not None:
            tally['closed']+=1
            return dict(w=proof,score=float(score))
        if k>=a.depth:
            tally['open']+=1;scores.append(score)
            return dict(open=float(score))
        cut=split_cell(section,weights,True)
        return dict(split=cut,children=[visit(Section.from_child(a.chart,s),k+1) for s in section.children(cut)])
    initial=Section(a.chart,i,p)
    if a.chamber and a.chart=='D':
        initial.mod=chamber(i);initial.m=initial.mod.vertices
    tree=visit(initial,0)
    z=dict(chart=a.chart,index=i,objective=a.objective,floor=str(p),depth=a.depth,rounds=a.rounds,
           chamber=a.chamber,initial_m=len(initial.m),cap=str(CAP),counts=dict(tally),support_count=model.energy_calls,seconds=perf_counter()-at,
           charge_counts=[len(v) for v,w in model.banks],tree=tree)
    dest=OUT/f'{a.floor.replace("/","-")}_{a.objective}'
    dest.mkdir(exist_ok=True,parents=True)
    (dest/f'{a.chart}_{i}_d{a.depth}_c{int(a.chamber)}.json').write_text(json.dumps(z,separators=(',',':'))+'\n')
    print(a.chart,i,a.floor,a.objective,tally,model.energy_calls,len(scores) and (min(scores),max(scores)),round(z['seconds'],3),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('chart',choices=['D','Aext']);p.add_argument('indices',type=int,nargs='+')
    p.add_argument('--floor',default='19/10');p.add_argument('--objective',choices=['E3','Wilson','both'],default='both')
    p.add_argument('--depth',type=int,default=4);p.add_argument('--rounds',type=int,default=5)
    p.add_argument('--chamber',action='store_true')
    a=p.parse_args()
    for j in a.indices:run(a,j)
