"""Heat identities and a commuting gradient in the paired physical-matrix relaxation."""
import argparse,json
from pathlib import Path
from time import perf_counter
import numpy as np
from scipy import sparse

from axis_functional import radial
from matrix_relax import (PhysicalProblem, PureBlock, plus, times, spectral_samples)
from spectral_bound import rel
from stationary_shell import shell_data


def derivation(m):
    C=plus((.2,m.traces[0]),(-.2,m.traces[1]))
    directions=[]
    I=np.eye(m.dim) if m.dim==5 else np.eye(6)-np.ones((6,6))/6
    for side,T in enumerate((m.X,m.Y)):
        for i,j in m.coord:
            directions.append(plus((2,T[i][j]),*[(1,times(T[i][k],T[k][j])) for k in range(m.dim)],
                       ((-1)**(1+side),times(C,plus((1,{():I[i,j]}),(1,T[i][j]))))))
    rows=[]
    for key in m.keys:
        if len(key)>=4:
            rows.append(np.zeros(m.n))
            continue
        P=plus(*[(1,times({tuple(key[:i]+key[i+1:]):1},directions[k])) for i,k in enumerate(key)])
        rows.append(m.row(P))
    return np.stack(rows)


def variation_bounds(y,p,shi):
    """Bounds on the unscaled y' throughout the full permitted spectral interval."""
    l,h=np.exp(np.array([-1,1])*np.sqrt(.8*shi))
    cm=shi/5
    if p==1:
        return y*y-1-cm*y,(l+h)*y-l*h-1+cm*y
    low,high=np.exp(np.array([-1,1])*np.sqrt(1.2*shi))
    ch=np.cosh(np.sqrt(shi/2))
    G=lambda q:2*np.sqrt(q)*(q-1)
    a=G(y)-(ch-1)*4/(3*np.sqrt(3))-2*cm*y
    b=(G(low)*(high-y)+ch*G(high)*(y-low))/(high-low)+2*cm*y
    return a,b


class VariationalMatrix(PhysicalProblem):
    def __init__(self,chart,obj,reverse,slo,shi,marks,grid,floors=None,spectral=5,sector=None,heat=7,dg=2,physical_sector=False,area_floor=513/512,frame=False,center_mode=None):
        from matrix_sector import rate_supports
        self.physical_sector=physical_sector
        supp=rate_supports(physical_sector,sector,slo,shi)
        super().__init__(chart,obj,reverse,slo,shi,marks,grid,floors,spectral=0,supports=supp,area_floor=area_floor,frame=frame,center_mode=center_mode)
        m=self.M;D=derivation(m)
        self.heat=heat;self.dg=dg;self.mark_scales=[];self.spectral_sector=sector;self.floor_pair=floors or [(75/64 if obj=="Wilson" else 37/32)]*2
        use=dg>=0
        ys=[sparse.csr_matrix(m.eqs)]
        blocks=[];rhs=[np.zeros(len(m.eqs))];cost=[];heatblocks=[]
        nheat=2*(heat+1)
        ng=2*(dg+1)+1 if use else 0
        for s,j,b,N,arr,val,coef in self.shells:
            p=s//2+1
            raw=2*(s//2)+(s%2^reverse)
            if physical_sector == 'conditioned_mesh' and j < 5:
                from conditional_rates import proposal_knots
                from shell_curvature import kernel
                edge = np.geomspace(1.e-8,.045,36)*(arr[-1]-arr[0])
                knots = np.array(proposal_knots(supp[raw]))
                arr = np.unique(np.r_[arr,arr[0]+edge,arr[-1]-edge,knots[(knots>arr[0])&(knots<arr[-1])]])
                val = kernel(b*arr,s,obj)[0]*N
            K=len(coef);J=4//p
            J=(3 if p==1 else 1) if use else 0
            if use:
                low,high=variation_bounds(arr,p,shi)
                if supp is not None:
                    dl,dh=supp[raw].bounds(arr)
                    low=np.maximum(low,dl);high=np.minimum(high,dh)
                yd=np.r_[low,high]
                arr=np.tile(arr,2);val=np.tile(val,2)
            t=(b*arr)**(1/p);z=arr-1;xx=p*np.pi*t
            R=radial(xx,s,obj,heat,max(0,dg))
            w=N*np.exp(-xx)/t**(p-1)
            H=w[:,None]*R[0]
            mom=np.stack([z**k for k in range(K+1)])
            U=np.vstack([np.zeros(m.n),-coef])
            if use:
                G=np.stack([yd*z**k for k in range(J)])
                M=np.stack([m.mom[raw,j,k+1] @D/(k+1) for k in range(J)])
                mom=np.vstack([mom,G]);U=np.vstack([U,-M])
                H=np.column_stack([H,(w*yd/(p*arr))[:,None]*R[1]])
            sc=np.maximum(.015,np.max(abs(mom),axis=1))
            self.mark_scales.append(sc)
            ys.append(sparse.csr_matrix(U/sc[:,None]))
            blocks.append(sparse.csr_matrix(mom/sc[:,None]))
            rhs.append(np.r_[1.,np.zeros(len(mom)-1)]/sc)
            cost.append(val);heatblocks.append(H.T)
        tail_mats=[];tail_values=[]
        q=floors or [(75/64 if obj=='Wilson' else 37/32)]*2
        for s in range(4):
            p=1+s//2;side=s%2^reverse
            spec=shell_data(chart,side,p)
            nb=spec[min(marks,len(spec)-1)][0]
            floor=q[s%2] if p==1 else max(area_floor,np.sqrt(3)*q[s%2]/2)**2
            raw=2*(s//2)+side
            ymin=np.exp(-np.sqrt(p*(5-p)*shi/5)) if supp is None else float(supp[raw].lo)
            lower=max(floor,nb*ymin)
            lo=p*np.pi*lower**(1/p)
            x=np.r_[np.arange(lo,6*heat+50,.18),np.geomspace(6*heat+50,1800,45)]
            if use:x=np.tile(x,2)
            A,G,f,_=radial(x,s,obj,heat,max(0,dg))
            if use:
                v=2*np.sinh(np.sqrt(4*shi/5))+shi/5
                ml,mh=(-v,v) if supp is None else (max(-v,float(supp[raw].rate_lo)/p),min(v,float(supp[raw].rate_hi)/p))
                d=np.r_[np.full(len(x)//2,ml),np.full(len(x)//2,mh)]
                A=np.column_stack([A,d[:,None]*G])
            sc=1/np.maximum(1.,np.max(abs(A),axis=1))
            tail_mats.append((sc[:,None]*A).T);tail_values.append(sc*f)
        count=sum(map(len,cost))
        ext=sum(map(len,tail_values))
        eq=sparse.hstack([sparse.vstack(ys),sparse.vstack([sparse.csr_matrix((len(m.eqs),count)),sparse.block_diag(blocks)]),
                          sparse.csr_matrix((sum(map(len,rhs)),ext))],format='csr')
        hr=rel((heat,heat),np.array([1.]),0,obj)[2]
        eq=sparse.vstack([eq,sparse.hstack([sparse.csr_matrix((nheat+ng,m.n)),sparse.csr_matrix(np.hstack(heatblocks+tail_mats))])],format='csr')
        rhs=np.r_[np.concatenate(rhs),hr,np.zeros(ng)]
        cost=np.r_[np.zeros(m.n),np.concatenate(cost+tail_values)]
        self.extra={}
        if spectral:
            tags,I=m.rotation_invariants()
            T=spectral_samples(tags,slo,shi,spectral,sector)
            sc=np.maximum(.005,np.max(abs(T),axis=1))
            ext=sparse.hstack([sparse.csr_matrix(I/sc[:,None]),sparse.csr_matrix((len(I),len(cost)-m.n)),sparse.csr_matrix(-T/sc[:,None])])
            eq=sparse.vstack([sparse.hstack([eq,sparse.csr_matrix((len(rhs),T.shape[1]))]),ext],format='csr')
            rhs=np.r_[rhs,np.zeros(len(I))];cost=np.r_[cost,np.zeros(T.shape[1])]
            self.extra=dict(tags=tags,scale=sc)
        self.eq,self.rhs,self.cost=eq,rhs,cost
        self.boundsLP=self.ybounds+[(0.,None)]*(len(cost)-m.n)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('chart');p.add_argument('obj');p.add_argument('lo',type=float);p.add_argument('hi',type=float)
    p.add_argument('--reverse',type=int,default=0);p.add_argument('--marks',type=int,default=12);p.add_argument('--grid',type=int,default=43)
    p.add_argument('--heat',type=int,default=7);p.add_argument('--derivative',type=int,default=2);p.add_argument('--spectral',type=int,default=5)
    p.add_argument('--floor',nargs=2,type=float);p.add_argument('--sector');p.add_argument('--steps',type=int,default=75)
    p.add_argument('--stop',type=float);p.add_argument('--out',type=Path)
    a=p.parse_args();at=perf_counter()
    M=VariationalMatrix(a.chart,a.obj,a.reverse,a.lo,a.hi,a.marks,a.grid,a.floor,a.spectral,a.sector,a.heat,a.derivative)
    print('built',M.eq.shape,M.M.n,len(M.blocks),round(perf_counter()-at,2),flush=True)
    rec=M.solve(a.steps,stop=a.stop)
    rec['seconds']=perf_counter()-at
    if a.out:a.out.parent.mkdir(exist_ok=True);a.out.write_text(json.dumps(rec,separators=(',',':'))+'\n')
    print(rec.get('message',rec.get('value')),rec['seconds'],flush=True)
