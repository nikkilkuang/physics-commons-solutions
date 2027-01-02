"""Exchange angular support points and fit small multipliers on a geodesic annulus."""
import argparse
import json
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from scipy.sparse import block_diag,csr_matrix,eye,hstack,vstack
from axis_functional import radial
from flat_support import DATA
from geodesic_shell import grids,indices
from geodesic_gaps import Lines
from optimize_sections import tail
from spectral_bound import rel,CONST1,CONST2,X4,X5,Z5
from stationary_shell import shell_data,variation


@lru_cache(16)
def tensor_data(chart):
    return json.loads((DATA/'geodesic_tensors'/f'{chart}_24_4.json').read_text())


def relations(chart,reverse,keys,shells):
    table=tensor_data(chart);nk=len(keys);dim=nk*len(shells)
    pos={(s//2*2+(s%2^reverse),j,tuple(k)):i*nk+jk
         for i,(s,b,N,j) in enumerate(shells) for jk,k in enumerate(keys)}
    mats=[];gks=[]
    for k in range(2,max(a+2*b+3*c for a,b,c in keys)+1):
        row=table['tensors'][str(k)]
        entries=[(s,i,tuple(ki)) for s,i,ki in row['entries']]
        juse=[j for j,t in enumerate(entries) if t in pos]
        glob=[pos[entries[j]] for j in juse]
        fac=np.array([(np.sqrt((1+int(entries[j][0]>=2))*(4-int(entries[j][0]>=2))/5))**(-k) for j in juse])
        M=np.zeros((len(row['orbits']),dim+2*(k%2==0)))
        for g,(alpha,num,vals) in enumerate(row['orbits']):
            M[g,glob]=[float(F(vals[j]))*f for j,f in zip(juse,fac)]
            if k%2==0:M[g,-2:]=[-float(F(v)) for v in vals[-2:]]
        mats.append(M);gks.append(k)
    ne=2*sum(k%2==0 for k in gks)
    all_eq=[];i=0
    for M,k in zip(mats,gks):
        S=np.zeros((len(M),dim+ne));S[:,:dim]=M[:,:dim]
        if k%2==0:S[:,dim+i:dim+i+2]=M[:,dim:];i+=2
        mag=np.max(abs(S),axis=1);use=mag>1.e-14
        normalized=S[use]/mag[use,None]
        _,tr,ii=qr(normalized.T,pivoting=True,mode='economic')
        count=np.sum(abs(tr.diagonal())>2.e-10)
        all_eq.extend(normalized[ii[:count]])
    return np.array(all_eq),ne


class Fit:
    def __init__(self,obj,chart,rmin,rmax,reverse,n,dg,marks,K,sense,sos=False,sector=None):
        self.obj=obj;self.chart=chart;self.rmin=rmin;self.rmax=rmax;self.reverse=reverse
        self.n=n;self.dg=dg;self.marks=marks;self.K=K;self.sense=sense
        self.keys=indices(K);nk=len(self.keys);self.nf=2*n+2+2*dg+1
        self.sos=sos;self.sector=sector
        self.q=([37/32 if obj=='E3' else 75/64]*2 if sense=='energy' else [69/64 if obj=='E3' else 71/64]*2)
        from angular_spectrum import sector as sector_limits
        self.limits=sector_limits(sector)
        self.starts=[];self.shells=[]
        for s in range(4):
            p=1+(s>=2);side=s%2^reverse;bp=np.sqrt(p*(5-p)/5)
            low=self.q[s%2] if p==1 else max(513/512 if sense=='energy' else 0.,np.sqrt(3)*self.q[s%2]/2)**2
            tab=shell_data(chart,side,p);m=min(marks,len(tab)-1)
            self.starts.append(p*np.pi*max(low,tab[m][0]*np.exp(bp*rmax*self.limits[2*(p-1)+side][0]))**(1/p))
            self.shells.extend([(s,b,N,j) for j,(b,N) in enumerate(tab[:m])])
        if sos:
            from geodesic_moments import problem, shell_matrix
            self.direction=problem(chart)
            self.ne=1
            tmp=dict(chart=chart,reverse=reverse,features=self.keys,shells=[t[:3] for t in self.shells],power=K)
            self.averages=shell_matrix(tmp)
            mm=np.zeros((0,len(self.shells)*nk+self.ne))
        else:
            mm,self.ne=relations(chart,reverse,self.keys,self.shells)
        self.nl=len(self.shells)*nk;self.dim=self.nf+self.nl+self.ne
        self.eq=hstack([csr_matrix((len(mm),self.nf)),csr_matrix(mm)])
        self.base=0. if sense=='zero' else (CONST2/(X4*X5) if obj=='E3' else Z5/X5*(CONST1+np.pi*CONST2/(15*X4)))
        self.boundcost=np.r_[rel((n,n),np.ones(1),0,obj)[2],np.zeros(2*dg+1),
                             np.tile([1.]+[0.]*(nk-1),len(self.shells)),np.tile([1.,0.],self.ne//2)]
        if sos:
            self.boundcost=np.r_[rel((n,n),np.ones(1),0,obj)[2],np.zeros(2*dg+1+self.nl),1.]
        self.fixed,self.fixed_rhs=self.ordinary()

    def spec(self,x):
        return dict(objective=self.obj,chart=self.chart,reverse=self.reverse,degree=self.n,derivative=self.dg,
                    radius=(self.rmin+self.rmax)/2,annulus=[self.rmin,self.rmax],marks=self.marks,power=self.K,
                    floors=self.q,sense=self.sense,features=self.keys,starts=self.starts,
                    shells=[list(z[:3]) for z in self.shells],coefficients=x[:2*self.n+2].tolist(),
                    gradient=x[2*self.n+2:self.nf].tolist(),
                    support=x[self.nf:self.nf+self.nl].reshape(-1,len(self.keys)).tolist(),
                    invariant=x[-self.ne:].tolist(),isotropic=not self.sos,angular_sos=self.sos,spectral_cell=self.sector)

    def ordinary(self):
        blocks=[];right=[];n=self.n
        for s,start in enumerate(self.starts):
            p=1+(s>=2);bp=np.sqrt(p*(5-p)/5)
            x=np.r_[np.arange(start,6*n+52,.1),np.geomspace(6*n+52,1800,62)]
            rad=x/(p*np.pi)
            if self.dg:
                mat,D,f,_=radial(x,s,self.obj,n,self.dg-1);D/=p
            else:
                mat,f,_=rel((n,n),rad,s,self.obj);D=variation(s,rad**p,self.obj)[:,None]
            if self.sense=='zero':f=np.zeros_like(f)
            for z in (bp*y for y in self.limits[s//2*2+(s%2 ^ self.reverse)]):
                M=np.column_stack([mat,-z*D]);sc=np.maximum(1,np.max(abs(M),axis=1))
                blocks.append(csr_matrix(M/sc[:,None]));right.append((f-.008/(1+x))/sc-2.e-8)
        T=tail(n);blocks.append(csr_matrix(np.column_stack([T,np.zeros((len(T),2*self.dg+1))])))
        right.append(-4.e-8*np.ones(len(T)))
        return vstack(blocks),np.concatenate(right)

    def initial_rows(self,L,radii,mesh):
        constraints=[[] for i in self.shells];rhs=[[] for i in self.shells]
        ht=grids(*mesh)
        for r in radii:
            for s in range(4):
                p=1+(s>=2);z=L.packet(s,r,ht)
                low=self.q[s%2] if p==1 else max(513/512 if self.sense=='energy' else 0.,np.sqrt(3)*self.q[s%2]/2)**2
                for i,(ss,b,N,_) in enumerate(self.shells):
                    if ss!=s:continue
                    yl,yh,dl,dh,P=z;use=yh*b>=low-1e-11
                    if not use.any():continue
                    yl=np.maximum(yl,low/b)
                    for Y in (yl[use],yh[use]):
                        t=(b*Y)**(1/p);x=p*np.pi*t
                        if self.dg:
                            mat,D,f,_=radial(x,s,self.obj,self.n,self.dg-1);D/=p
                        else:
                            mat,f,_=rel((self.n,self.n),t,s,self.obj);D=variation(s,t**p,self.obj)[:,None]
                        W=N*np.exp(-x)/t**(p-1)
                        for dd in (dl[use]/Y,dh[use]/Y):
                            constraints[i].append(np.column_stack([W[:,None]*mat,-(W*dd)[:,None]*D,P[use]]))
                            rhs[i].append(W*f if self.sense=='energy' else 0.*W)
        return [np.vstack(a) for a in constraints],[np.hstack(a) for a in rhs]

    def fit(self,target,margin,dense,iterations,verbose=False):
        nf=self.nf;nk=len(self.keys);dim=self.dim;te=perf_counter()
        x=np.zeros(dim);L=Lines(self.spec(x))
        radii=list(np.unique([self.rmin,self.rmax,(self.rmin+self.rmax)/2]))
        loc,rhs=self.initial_rows(L,radii if self.rmin!=self.rmax else radii[:1],(12,3,2))
        ordinary=hstack([self.fixed,csr_matrix((self.fixed.shape[0],dim-nf))])
        if self.sos:
            costs=self.boundcost[None,:]
            ys=list(self.direction.samples())
        else:
            costs=np.stack([self.boundcost.copy(),self.boundcost.copy()])
            costs[1,-self.ne+1::2]=1.
        glob=vstack([ordinary,csr_matrix(-costs)])
        gr=np.r_[self.fixed_rhs,[self.base-target-margin]*len(costs)]
        # A small absolute reserve in each marked shell leaves room for directed verification.
        reserve=min(margin/8,.0003)/len(loc)
        Z=eye(dim,format='csr')
        bounds=[(-1600.,1600.)]*(2*self.n+2)+[(-50.,50.)]*(2*self.dg+1)+[(-80.,80.)]*(self.nl+self.ne)
        l1=np.r_[np.full(2*self.n+2,.025),np.ones(2*self.dg+1),np.ones(self.nl),np.ones(self.ne)*.01]
        for it in range(iterations):
            cells=hstack([vstack([csr_matrix(a[:,:nf]) for a in loc]),block_diag([csr_matrix(a[:,nf:]) for a in loc]),
                          csr_matrix((sum(map(len,loc)),self.ne))])
            M=vstack([glob,cells]);b=np.r_[gr,np.concatenate(rhs)-reserve]
            if self.sos:
                ang=np.asarray(ys)@self.averages.T
                w=hstack([csr_matrix((len(ang),nf)),csr_matrix(-ang),np.ones((len(ang),1))])
                M=vstack([M,w]);b=np.r_[b,np.zeros(len(ang))]
            full=vstack([hstack([M,csr_matrix(M.shape)]),hstack([Z,-Z]),hstack([-Z,-Z])],format='csr')
            eq=hstack([self.eq,csr_matrix(self.eq.shape)],format='csr')
            res=linprog(np.r_[np.zeros(dim),l1],A_ub=full,b_ub=np.r_[b,np.zeros(2*dim)],A_eq=eq if eq.shape[0] else None,b_eq=np.zeros(eq.shape[0]) if eq.shape[0] else None,
                        bounds=bounds+[(0.,None)]*dim,method='highs',options=dict(primal_feasibility_tolerance=2.e-9,dual_feasibility_tolerance=2.e-9))
            if not res.success:return res.message
            x=res.x[:dim];rec=self.spec(x);L=Lines(rec)
            best=np.full(len(loc),np.inf);add=0
            ht=grids(*dense)
            for r in np.unique(np.linspace(self.rmin,self.rmax,5)):
                for s in range(4):
                    packet=L.packet(s,r,ht)
                    for i,(ss,b0,N,j) in enumerate(self.shells):
                        if s!=ss:continue
                        gap,mat,frac=L.calc(i,packet,True,True)
                        idx=np.flatnonzero(gap< -reserve/2)
                        best[i]=min(best[i],gap.min())
                        if len(idx):
                            # Exchange separated violations, including the worst angular point.
                            idx=idx[np.argsort(gap[idx])]
                            chosen=idx[np.linspace(0,len(idx)-1,min(len(idx),8)).astype(int)]
                            loc[i]=np.vstack([loc[i],mat[chosen]]);rhs[i]=np.r_[rhs[i],frac[chosen]];add+=len(chosen)
            value=self.base+min(costs@x)
            orient_loss=0.
            if self.sos:
                direction_value,y=self.direction.minimum(x[nf:nf+self.nl]@self.averages)
                orient_loss=min(0.,direction_value-x[-1])
                if orient_loss < -1.e-8:
                    ys.append(y)
            loss=sum(np.minimum(0.,best))+orient_loss
            if verbose:print('iteration',it,round(value,7),round(loss,7),add,round(res.fun,2),round(orient_loss,6),flush=True)
            if value+loss>target+margin*.55 or (add==0 and orient_loss>=-1.e-7):break
        rec.update(proposed=value,sampled_loss=loss,objective_threshold=target,margin=margin,exchange=it+1,
                   rhs_reserve=reserve,norm1=float(res.fun),seconds=perf_counter()-te)
        return rec


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('chart');p.add_argument('obj');p.add_argument('lo',type=float);p.add_argument('hi',type=float)
    p.add_argument('--degree',type=int,default=7);p.add_argument('--derivative',type=int,default=0);p.add_argument('--marks',type=int,default=12)
    p.add_argument('--power',type=int,default=3);p.add_argument('--reverse',type=int,default=0);p.add_argument('--margin',type=float,default=.012)
    p.add_argument('--mesh',type=int,nargs=3,default=[33,9,5]);p.add_argument('--iterations',type=int,default=10)
    p.add_argument('--sector');p.add_argument('--sos',action='store_true');p.add_argument('--sense',choices=['energy','zero'],default='energy');p.add_argument('--out',type=Path);p.add_argument('--verbose',action='store_true')
    c=p.parse_args();z=Fit(c.obj,c.chart,c.lo,c.hi,c.reverse,c.degree,c.derivative,c.marks,c.power,c.sense,c.sos,c.sector)
    target=(26.231529092 if c.obj=='Wilson' else 68.831070127) if c.sense=='energy' else 0.
    v=z.fit(target,c.margin,c.mesh,c.iterations,c.verbose)
    if isinstance(v,dict):
        if c.out:c.out.parent.mkdir(exist_ok=True);c.out.write_text(json.dumps(v,separators=(',',':'))+'\n')
        print(v['proposed'],v['sampled_loss'],v['seconds'],flush=True)
    else:print(v,flush=True)
