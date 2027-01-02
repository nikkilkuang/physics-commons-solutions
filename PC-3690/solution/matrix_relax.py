"""Physical-matrix moment proposals for the two rank-five energy comparisons."""
import argparse
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,combinations_with_replacement,permutations,product
from math import comb,gcd
from pathlib import Path
from time import perf_counter
import json

import numpy as np
from scipy import sparse
from scipy.linalg import qr
from scipy.optimize import linprog

from geodesic_tensors import action
from matrix_shells import charges
from flat_support import DATA
from shell_curvature import kernel
from stationary_shell import shell_data
from spectral_bound import CONST1,CONST2,X4,X5,Z5


def plus(*terms):
    d=Counter()
    for c,t in terms:
        for k,v in t.items():d[k]+=c*v
    return {k:v for k,v in d.items() if v}


def times(P,Q):
    out=Counter()
    for a,c in P.items():
        for b,d in Q.items():out[tuple(sorted(a+b))]+=c*d
    return {k:v for k,v in out.items() if v}


def elem(T,degree):
    ans=Counter()
    for ids in combinations(range(len(T)),degree):
        for perm in permutations(range(degree)):
            p={():1}
            for i,j in enumerate(perm):p=times(p,T[ids[i]][ids[j]])
            sign=(-1)**sum(a>b for i,a in enumerate(perm) for b in perm[i+1:])
            for k,v in p.items():ans[k]+=sign*v
    return {k:v for k,v in ans.items() if v}


def matrix_of_forms(dim,color):
    co=action(dim)[0]
    M=[[{} for j in range(dim)] for i in range(dim)]
    for k,(i,j) in enumerate(co):
        M[i][j]=M[j][i]={(k+15*color,):1}
    if dim==6:
        for i in range(dim):M[i][i]=plus(*[(-1,P) for P in M[i]])
    return M


def scalar_form(T,v):
    return plus(*[(int(v[i])*int(v[j]),T[i][j]) for i in range(len(v)) for j in range(len(v))])


class ChartMoments:
    def __init__(self,chart):
        self.chart=chart
        self.dim=5 if chart=='D5' else 6
        co,M,mask=action(self.dim);self.coord=co
        self.perms=np.hstack((M,M+15))
        self.mask=np.tile(mask,2)
        self.tag={};self.groups=[];self.keys=[]
        for k in range(5):
            pool={i for i in combinations_with_replacement(range(30),k) if not k or np.bitwise_xor.reduce(self.mask[list(i)])==0}
            while pool:
                key=min(pool)
                orbit=set(map(tuple,np.sort(self.perms[:,key],axis=1).tolist()))
                for x in orbit:self.tag[x]=len(self.keys)
                self.keys.append(key);self.groups.append(len(orbit));pool-=orbit
        self.n=len(self.keys)
        self.monomials=[(),*[(i,) for i in range(30)],*combinations_with_replacement(range(30),2)]
        self.X,self.Y=[matrix_of_forms(self.dim,b) for b in (0,1)]
        self.traces=[elem(M,1) for M in (self.X,self.Y)]
        self.shape=plus(*[(1,p) for p in self.traces])
        self.eqs=self.identities()
        self.table=json.loads((DATA/'matrix_shells'/f'{chart}.json').read_text())['tensors']
        self.mom=self.shell_moments()

    def row(self,P):
        v=np.zeros(self.n)
        for k,z in P.items():
            j=self.tag.get(k)
            if j is not None:v[j]+=float(z)
        return v

    def identities(self):
        mats=[self.X,self.Y];d=self.dim
        base=[]
        for i,j in [(0,0),(0,1)]:
            P=plus((1,self.X[i][j]),(1,self.Y[i][j]),*[(1,times(self.X[i][k],self.Y[k][j])) for k in range(d)])
            base.append((P,self.monomials))
        ES=[[elem(M,k) for k in range(1,5)] for M in mats]
        self.elementary=ES
        for e,f in [(ES[0],ES[1]),(ES[1],ES[0])]:
            base.append((plus((6,e[0]),(-4,f[0]),(3,e[1]),(-1,f[1]),(1,e[2])),[m for m in self.keys if len(m)<=1]))
            base.append((plus((4,e[0]),(-1,f[0]),(3,e[1]),(2,e[2]),(1,e[3])),[()]))
        rows={}
        for P,mons in base:
            for m in mons:
                t=Counter()
                for k,v in P.items():
                    j=self.tag.get(tuple(sorted(m+k)))
                    if j is not None:t[j]+=v
                pairs=sorted((i,v) for i,v in t.items() if v)
                if pairs:
                    g=gcd(*(abs(v) for i,v in pairs))*int(np.sign(pairs[0][1]))
                    kk=tuple((i,v//g) for i,v in pairs)
                    if kk not in rows:
                        a=np.zeros(self.n)
                        for i,v in kk:a[i]=v
                        rows[kk]=a
        allrows=np.stack(list(rows.values()))
        _,R,idx=qr(allrows.T,pivoting=True,mode='economic')
        return allrows[sorted(idx[:sum(abs(R.diagonal())>1.e-9)])]

    def shell_moments(self):
        out={}
        for degree,t in self.table.items():
            d=int(degree)
            for j,(s,sh,k,n) in enumerate(t['entries']):
                v=out.setdefault((s,sh,k),np.zeros(self.n))
                for key,values in t['orbits']:
                    i=self.tag[tuple(a+15*(s%2) for a in key)]
                    v[i]+=self.groups[i]*float(F(values[j]))
        return out

    def rotation_invariants(self):
        # Products of pure power traces span the joint rotational invariants
        # needed here through order four. XY=I reduces any mixed trace.
        traces=[]
        for e in self.elementary:
            p=[{():5}]
            for k in range(1,5):
                v=plus(*[((-1)**(j-1),times(e[j-1],p[k-j])) for j in range(1,k)],
                       ((-1)**(k-1)*k,e[k-1]))
                p.append(v);traces.append(v)
        tags=[()];rows=[self.row({():1})]
        for n in range(1,5):
            for ky in combinations_with_replacement(range(8),n):
                if sum(1+j%4 for j in ky)>4:continue
                P={():1}
                for j in ky:P=times(P,traces[j])
                tags.append(ky);rows.append(self.row(P))
        return tags,np.stack(rows)

    def ordinary_blocks(self):
        sectors={}
        for k in self.monomials:
            chi=0
            for i in k:chi^=int(self.mask[i])
            sectors.setdefault(chi,[]).append(k)
        seen=set()
        for chi,mons in sectors.items():
            if chi.bit_count() in seen:continue
            seen.add(chi.bit_count())
            tags=np.array([[self.tag[tuple(sorted(k+l))] for l in mons] for k in mons])
            yield tags


def chart_constraints(model):
    d=model.dim;T=model.X;P=np.eye(d) if d==5 else np.eye(6)-np.ones((6,6))/6
    if model.chart=='D5':
        out=[plus((1,{():1}),(1,T[0][0]),*[(-1,T[0][i]) for i in range(1,5)])]
        es=list(combinations(range(1,5),2))
        seen=set()
        for sign in product((-1,1),repeat=6):
            triangles=tuple(sorted(sign[es.index((i,j))]*sign[es.index((j,k))]*sign[es.index((i,k))]
                                   for i,j,k in combinations(range(1,5),3)))
            if triangles in seen:continue
            seen.add(triangles)
            out.append(plus((1,{():3}),(1,model.traces[0]),(-2,T[0][0]),
                            *[(-2*b,T[i][j]) for (i,j),b in zip(es,sign)]))
        return out
    if model.chart=='A5':return [plus((1,{():1/6}),(-1,T[0][1]))]
    # The fifteen second weights generate this simplicial perfect cone.
    co=list(combinations(range(6),2))
    Z=np.array([[2 if a in k else -1 for a in range(6)] for k in co])
    A=np.array([[v[i]*v[j] for v in Z] for i,j in co])
    w=np.linalg.inv(A)[0]
    return [plus((1,{():w@np.array([P[i,j] for i,j in co])}),*[(float(w[k]),T[i][j]) for k,(i,j) in enumerate(co)])]


class PositiveBlock:
    def __init__(self,model,poly,mons):
        # M_ij=sum_c g_c m_(c+i+j). Every actual orbit has M positive semidefinite.
        self.n=model.n;self.name=str(next(iter(poly),''))
        ks=[tuple(sorted(i+j)) for i in mons for j in mons]
        l=len(mons)
        self.terms=[]
        for k,v in poly.items():
            ids=np.array([model.tag.get(tuple(sorted(k+a)),model.n) for a in ks],dtype=int).reshape(l,l)
            self.terms.append((v,ids))
        self.l=l

    def evaluate(self,y):
        yp=np.r_[y,0.]
        return sum(v*yp[ids] for v,ids in self.terms)

    def cut(self,q):
        prod=(q[:,None]*q[None,:]).ravel()
        return sum(v*np.bincount(ids.ravel(),weights=prod,minlength=self.n+1)[:self.n] for v,ids in self.terms)


class PureBlock:
    def __init__(self,model,ids):
        self.n=model.n;self.ids=ids
    def evaluate(self,y):return y[self.ids]
    def cut(self,q):return np.bincount(self.ids.ravel(),weights=np.outer(q,q).ravel(),minlength=self.n)


def spectral_samples(tags,lo,hi,resolution,code=None):
    from angular_spectrum import vertices
    vertices0=np.array(vertices(code or ''),float)
    points=np.array([(i,j,k,resolution-i-j-k) for i in range(resolution+1)
                     for j in range(resolution+1-i) for k in range(resolution+1-i-j)])
    lam=points@vertices0
    lam/=np.linalg.norm(lam,axis=1)[:,None]
    tables=[]
    for t in np.linspace(lo,hi,5):
        a=np.zeros(len(lam));b=np.full(len(lam),np.sqrt(t)+1.e-7)
        for it in range(52):
            r=(a+b)/2;large=4*np.sum(np.sinh(r[:,None]*lam/2)**2,axis=1)>t
            b=np.where(large,r,b);a=np.where(large,a,r)
        x=(a+b)[:,None]*lam/2
        ts=np.stack([(np.expm1(sign*x)**k).sum(axis=1) for sign in (1,-1) for k in range(1,5)],axis=1)
        tables.append(np.stack([np.prod(ts[:,ky],axis=1) if ky else np.ones(len(lam)) for ky in tags]))
    return np.hstack(tables)

def frame_inequalities(model):
    # All signs and coordinate choices follow by the signed-permutation average.
    T=model.X
    return [plus((1,{():1}),(1,model.traces[0]),(-4,T[0][0]),
                 *[(2,T[i][j]) for i,j in combinations(range(5),2)]),
            plus((1,{():1}),(1,T[0][0]),(-2,T[0][1]))]


class PhysicalProblem:
    def __init__(self,chart,obj,reverse,slo,shi,marks,grid,floors=None,chart_gate=True,spectral=0,sector=None,supports=None,area_floor=513/512,frame=False,center_mode=None):
        self.M=m=ChartMoments(chart);self.obj=obj;self.reverse=reverse;self.range=(slo,shi)
        self.base=CONST2/(X4*X5) if obj=='E3' else Z5/X5*(CONST1+np.pi*CONST2/(15*X4))
        floor=(37/32 if obj=='E3' else 75/64)
        q=floors or (floor,floor)
        self.area_floor=area_floor;self.frame=frame
        self.rows=[];self.shells=[];self.blocks=[PureBlock(m,ids) for ids in m.ordinary_blocks()]
        self.static=[]
        eps=1.e-10
        gamma={'D5':8**.2,'A5':(16/3)**.2,'A5plus2':(512/81)**.2}[chart]
        self.center_mode=center_mode
        gates=[plus((1,m.shape),(1,{():-slo})),plus((-1,m.shape),(1,{():shi}))]
        self.gate_types=[('lower',),('upper',)]
        if center_mode is None:
            gates.append(plus((-1,m.traces[0]),(1,{():5*gamma/q[1^reverse]-5})))
            self.gate_types.append(('trace',))
            if chart_gate:
                cc=chart_constraints(m)
                gates.extend(cc)
                self.gate_types.extend(('chart',i) for i in range(len(cc)))
        elif center_mode in ('nearest','just_d','frame_centers'):
            from center_matrix import center_gates
            cc=center_gates(m,center_mode)
            gates.extend(cc)
            self.gate_types.extend(('center',i) for i in range(len(cc)))
        else:
            assert center_mode=='free'
        if frame:
            assert chart=="D5"
            extra=frame_inequalities(m)
            gates.extend(extra);self.gate_types.extend(("frame",i) for i in range(len(extra)))
            if isinstance(frame,dict) and 'axis_cap' in frame:
                cap=frame['axis_cap']/4**.2-1
                gates.append(plus((1,{():cap}),(-1,m.X[0][0])))
                self.gate_types.append(('axis_cap',))
        self.bounds=[]
        r=np.sqrt(shi)
        for s in range(4):
            side=s%2 ^ reverse;p=1+s//2;vp=2*(p-1)+side
            bstep=np.sqrt(p*(5-p)/5)*r
            amin=q[s%2] if p==1 else max(area_floor,np.sqrt(3)*q[s%2]/2)**2
            spec=shell_data(chart,side,p);K=4 if p==1 else 2
            geom=charges(chart,side,marks)[p-1]
            for j,(b,N) in enumerate(spec[:min(marks,len(spec)-1)]):
                edge=(np.exp(-bstep),np.exp(bstep)) if supports is None else (float(supports[vp].lo),float(supports[vp].hi))
                lo=max(edge[0],amin/b);hi=edge[1]
                if hi<=lo:raise ValueError('impossible shell')
                # Include the reference point and Chebyshev mesh endpoints in every scalar fit.
                arr=np.unique(np.r_[np.linspace(lo,hi,grid),np.clip(1.,lo,hi)])
                z=arr-1
                value=kernel(b*arr,s,obj)[0]*N
                moments=np.stack([m.mom[vp,j,k] for k in range(1,K+1)])
                self.shells.append((s,j,b,N,arr,value,moments))
                if p==1 and lo==amin/b:
                    U,wt,norm=geom[j];seen=set()
                    for v in U:
                        key=tuple(sorted(abs(v))) if m.dim==5 else min(tuple(sorted(v)),tuple(sorted(-v)))
                        if key in seen:continue
                        seen.add(key)
                        lin=scalar_form([m.X,m.Y][side],v)
                        gates.append(plus((1,{():1-amin/b}),(1/norm,lin)))
                        self.gate_types.append(('short',s,j,tuple(map(int,v)),int(norm)))
            self.bounds.append([float(np.exp(-bstep)),float(np.exp(bstep))])
        for P in gates:
            self.static.append(m.row(P))
            self.blocks.append(PositiveBlock(m,P,[()]+[(i,) for i in range(30)]))
        # Eigenvalues in a fixed moderate interval also bound all physical matrix entries.
        vmax=np.expm1(np.sqrt(4*shi/5))+eps
        ybounds=[(1.,1.)]+[(-vmax**len(k),vmax**len(k)) for k in m.keys[1:]]
        self.ybounds=ybounds
        rows1=[sparse.csr_matrix(m.eqs)];ms=[];values=[];rhs=[np.zeros(len(m.eqs))]
        for s,j,b,N,arr,val,coef in self.shells:
            K=len(coef);z=arr-1
            zscale=max(abs(z).max(),.2)
            ck=np.array([zscale**(-k) for k in range(1,K+1)])
            rows1.append(sparse.csr_matrix(np.vstack([np.zeros(m.n),-ck[:,None]*coef])))
            ms.append(sparse.csr_matrix(np.stack([(z/zscale)**k for k in range(K+1)])))
            rhs.append(np.r_[1.,np.zeros(K)])
            values.append(val)
        right=sparse.vstack([sparse.csr_matrix((len(m.eqs),sum(map(len,values)))),sparse.block_diag(ms,format='csr')])
        self.eq=sparse.hstack([sparse.vstack(rows1,format='csr'),right],format='csr')
        self.rhs=np.concatenate(rhs);self.cost=np.r_[np.zeros(m.n),np.concatenate(values)]
        self.boundsLP=ybounds+[(0.,None)]*(len(self.cost)-m.n)

        if spectral:
            tags,I=m.rotation_invariants()
            T=spectral_samples(tags,slo,shi,spectral,sector)
            # Sampled spectral atoms propose a dual inequality; the final
            # continuum spectral inequality needs a separate validation.
            n=len(self.cost);old=self.eq
            si=np.maximum(np.max(abs(T),axis=1),.005)
            extra=sparse.hstack([sparse.csr_matrix(I/si[:,None]),sparse.csr_matrix((len(I),n-m.n)),
                                 sparse.csr_matrix(-T/si[:,None])])
            self.eq=sparse.vstack([sparse.hstack([old,sparse.csr_matrix((old.shape[0],T.shape[1]))]),extra],format='csr')
            self.rhs=np.r_[self.rhs,np.zeros(len(I))]
            self.cost=np.r_[self.cost,np.zeros(T.shape[1])]
            self.boundsLP.extend([(0.,None)]*T.shape[1])

    def solve(self,steps=80,verbose=True,stop=None):
        m=self.M;cuts=list(self.static);fixed=len(cuts)
        # PSD implies all diagonal entries of every localizing matrix are nonnegative.
        for B in self.blocks:
            n=len(B.evaluate(np.zeros(m.n)))
            for j in range(n):
                q=np.zeros(n);q[j]=1
                v=B.cut(q)
                if np.any(v):cuts.append(v)
        cuts=np.unique(np.round(np.stack(cuts),13),axis=0).tolist()
        ids=[];history=[]
        for it in range(steps):
            C=np.array(cuts);mag=np.max(abs(C),axis=1);C=C[mag>0]/mag[mag>0,None]
            A=sparse.hstack([-sparse.csr_matrix(C),sparse.csr_matrix((len(C),len(self.cost)-m.n))],format='csr')
            res=linprog(self.cost,A_ub=A,b_ub=np.zeros(len(C)),A_eq=self.eq,b_eq=self.rhs,bounds=self.boundsLP,
                        method='highs',options=dict(primal_feasibility_tolerance=1.e-9,dual_feasibility_tolerance=1.e-9))
            if not res.success:return dict(message=res.message,history=history)
            y=res.x[:m.n];value=res.fun+self.base
            worst=0.;fresh=0
            for bi,B in enumerate(self.blocks):
                V=B.evaluate(y)
                # A diagonal congruence makes cuts from small higher moments visible.
                scale=np.sqrt(np.maximum(abs(V.diagonal()),1.e-5));D=V/np.outer(scale,scale)
                eig,U=np.linalg.eigh(D)
                worst=min(eig[0],worst)
                for j in np.flatnonzero(eig< -1.e-6)[:10]:
                    q=U[:,j]/scale
                    cut=B.cut(q)
                    cut/=max(1.e-20,np.max(abs(cut)))
                    if cut@y < -1.e-10:
                        cuts.append(cut);fresh+=1
            history.append([it,value,len(C),worst,fresh])
            if verbose:print(it,round(value,9),len(C),round(worst,5),fresh,flush=True)
            if not fresh or stop is not None and value>stop:break
        return dict(chart=m.chart,objective=self.obj,reverse=self.reverse,shape=self.range,variables=m.n,
                    equalities=len(m.eqs),value=value,history=history,moments=y.tolist())


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('chart');p.add_argument('objective');p.add_argument('lo',type=float);p.add_argument('hi',type=float)
    p.add_argument('--reverse',type=int,default=0);p.add_argument('--marks',type=int,default=12)
    p.add_argument('--grid',type=int,default=61);p.add_argument('--steps',type=int,default=35)
    p.add_argument('--spectral',type=int,default=0);p.add_argument('--sector');p.add_argument('--floor',type=float,nargs=2);p.add_argument('--out',type=Path);p.add_argument('--stop',type=float)
    a=p.parse_args();t=perf_counter()
    prob=PhysicalProblem(a.chart,a.objective,a.reverse,a.lo,a.hi,a.marks,a.grid,a.floor,spectral=a.spectral,sector=a.sector)
    print('built',prob.M.n,len(prob.M.eqs),[len(b.ids) for b in prob.blocks if isinstance(b,PureBlock)],len(prob.blocks),round(perf_counter()-t,2),flush=True)
    rec=prob.solve(a.steps,stop=a.stop);rec['seconds']=perf_counter()-t
    if a.out:a.out.parent.mkdir(exist_ok=True);a.out.write_text(json.dumps(rec,separators=(',',':'))+'\n')
    print(rec.get('message',rec.get('value')),rec['seconds'],flush=True)
