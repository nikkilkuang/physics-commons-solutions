"""Propose and test polynomial shell minorants for the two physical energies in one perfect chart."""
import argparse
import json
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack,block_diag,lil_matrix

from flat_support import DATA
from optimize_perfect import divisor
from optimize_sections import weighted,tail
from perfect_envelope import eigen_range,representative_data
from spectral_bound import rel,X5,X4,Z5,CONST1,CONST2

DUAL={'D5':'D5dual','A5':'A5dual','A5plus2':'A5plus3'}


@lru_cache(32)
def records(name,p,K):
    data=json.loads((DATA/'primitive_moments'/f'{name}.json').read_text())
    rec=data['groups'][p-1]
    q=np.array(rec['norms']);N=np.array(rec['counts'])
    b=q*data['determinant']**(-p/5)
    mats={}
    for k in range(2,K+1):
        row=rec['orders'][str(k)]
        cols=np.array(row['columns'],float).T/(N*q.astype(float)**k)[:,None]
        h=np.array([float(Fraction(t)) for t in row['haar']]) if row['haar'] else None
        mats[k]=cols,h
    return b,N,mats


def logsec(x):
    if abs(x)<.005:return sum(x**k/float(__import__('math').factorial(k+2)) for k in range(8))
    return (np.expm1(x)-x)/x**2


def detsec(x):
    z=x-1
    if abs(z)<.005:return sum((-z)**k/(k+2) for k in range(8))
    return (z-np.log(x))/z**2


@dataclass
class Slot:
    name:str
    p:int
    L:float
    H:float
    scale:float
    urange:tuple
    haar:tuple
    floor:float
    b:np.ndarray
    counts:np.ndarray
    tensors:dict


def domain(chart,obj,q,rad,reverse,K,cap):
    d=float(Fraction(representative_data()[chart]['det']))
    opp=q[1-reverse]
    vals=[]
    for s in range(4):
        p=1+int(s>=2);side=(s%2)^reverse;rr=5-p if side else p
        span=eigen_range(str(Fraction(representative_data()[chart]['det'])),opp,rr)
        if span is None:return None
        # Actual X has determinant one. The log-spectrum on exterior degree p
        # has supremum norm at most bp times the Frobenius log distance.
        bp=np.sqrt(p*(5-p)/5)
        L=max(span[0]/d**(rr/5),np.exp(-rad[1]*bp))
        H=min(span[1]/d**(rr/5),np.exp(rad[1]*bp))
        scale=max(1-L,H-1)
        if scale<1e-9:raise ArithmeticError('use the center values at zero radius')
        ht=p*(5-p)/20
        mlo=1+logsec(np.log(L))*ht*rad[0]**2
        mhi=min(1+logsec(np.log(H))*ht*rad[1]**2,(d**(-.2)/opp)**rr)
        if mlo>mhi+1e-12:return None
        ul,uh=(mlo-1)/scale,(mhi-1)/scale
        ka=2/7 if p==1 else 1/7;kb=2/7
        # Lower and upper lines for the Haar second moment at given mean u.
        # A tangent to the convex square below, and its secant above.
        center=(ul+uh)/2
        lower=(-center**2*(1-ka),ka/(scale*detsec(L))+2*center*(1-ka))
        upper=(-ul*uh*(1-kb),kb/(scale*detsec(H))+(ul+uh)*(1-kb))
        floor=q[s%2] if p==1 else max(513/512,np.sqrt(3)*q[s%2]/2)**2
        name=chart if side else DUAL[chart]
        b,N,tens=records(name,p,K)
        if np.any(b*mhi<floor-1e-9):return None
        mask=b*L<=cap**p
        if not np.any(mask):raise ValueError('no marked shell')
        vals.append(Slot(name,p,L,H,scale,(ul,uh),(lower,upper),floor,b[mask],N[mask],
                         {k:(c[mask],h) for k,(c,h) in tens.items()}))
    return vals


def make_rows(obj,n,K,s,slot,ng,extra):
    allA=[];allb=[];pol=[];points=[]
    for ix,(b,N) in enumerate(zip(slot.b,slot.counts)):
        lo=max(slot.L,slot.floor/b)
        z=np.linspace((lo-1)/slot.scale,(slot.H-1)/slot.scale,ng)
        if extra is not None:z=np.unique(np.r_[z,extra[ix]])
        x=(b*(1+slot.scale*z))**(1/slot.p)
        value=0.
        for j in range(1,5):
            value=value+(divisor(j) if s>=2 else 1)*weighted(x*(j if s>=2 else j*j),s,n,obj)
        allA.append(-N*value[:,1:]);allb.append(N*value[:,0]);points.append(z)
        pol.append(csr_matrix(np.vander(z,N=K+1,increasing=True)))
    return csr_matrix(np.concatenate(allA)),np.concatenate(allb),block_diag(pol,format='csr'),points


def optimize(obj,chart,q,rad,reverse=0,K=3,n=11,cap=3.75,grid=65,store=None,joint=False):
    start=perf_counter();slots=domain(chart,obj,q,rad,reverse,K,cap)
    if slots is None:return 'impossible'
    nc=2*(n+1)
    # Each marked primitive reference shell has one polynomial in its own
    # normalized squared norm. At orders 2 and above the shell expressions
    # in the unknown deformation share the exact angular moment tensors.
    nloc=[len(v.b)*(K+1) for v in slots]
    loc0=nc+np.r_[0,np.cumsum(nloc)[:-1]];offset=nc+sum(nloc)
    if joint:
        from joint_spectrum import grid as shape_grid
        samples=shape_grid(slots,rad,reverse,K,q,float(Fraction(representative_data()[chart]['det'])))
        slope_ids=np.arange(4*(K-1)).reshape(4,K-1)+offset
        nglobal=4*(K-1)+1
    else:
        slope_ids=np.arange(4)[:,None]+offset;nglobal=8
    dim=offset+nglobal
    cost=np.zeros(dim);cost[:nc]=rel((n,n),np.ones(1),0,obj)[2]
    if joint:cost[-1]=1
    else:cost[-4:]=1
    ordinary=[];rhs=[];eq=[]
    for s,v in enumerate(slots):
        p=v.p;startx=p*np.pi*v.floor**(1/p)
        x=np.r_[np.arange(startx,5*n+50,.12),np.geomspace(5*n+50,1400,55)]
        A,f,_=rel((n,n),x/(p*np.pi),s,obj)
        sc=np.maximum(1.,np.max(abs(A),axis=1));mat=csr_matrix(A/sc[:,None])
        ordinary.append(hstack([mat,csr_matrix((len(x),dim-nc))]));rhs.append((f-.015/(1+x))/sc-1.e-8)
        base=loc0[s]+(K+1)*np.arange(len(v.b))
        for k,(T,h) in v.tensors.items():
            M=np.zeros((T.shape[1],dim));M[:,base+k]=T.T
            if joint or k==2:
                assert h is not None
                M[:,slope_ids[s,k-2]]=-h
            norm=np.max(abs(M),axis=1);M=M[norm>0]/norm[norm>0,None]
            if len(M):
                # Row dependencies do not add information to the proposal.
                _,R,ip=qr(M.T,pivoting=True,mode='economic')
                rank=np.sum(abs(R.diagonal())>1e-10)
                eq.append(csr_matrix(M[ip[:rank]]))
        if joint:continue
        for u in v.urange:
            for a,b in v.haar:
                row=np.zeros(dim);row[base]=-1;row[base+1]=-u;row[offset+s]=-a-b*u;row[offset+4+s]=1
                ordinary.append(csr_matrix(row));rhs.append(np.array([0.]))
    if joint:
        mat=np.zeros((len(samples),dim));mat[:,-1]=1.
        for s,slot in enumerate(slots):
            which=loc0[s]+(K+1)*np.arange(len(slot.b))
            mat[:,which]=-1;mat[:,which+1]=-samples[:,s*K:s*K+1]
            mat[:,slope_ids[s]]=-samples[:,s*K+1:(s+1)*K]
        ordinary.append(csr_matrix(mat));rhs.append(np.zeros(len(mat)))
    T=tail(n);ordinary.append(hstack([csr_matrix(T),csr_matrix((len(T),dim-nc))]));rhs.append(-5.e-9*np.ones(len(T)))
    ordinary=vstack(ordinary,format='csr');rhs=np.concatenate(rhs)
    eq=vstack(eq,format='csr')
    extra=[[[] for b in v.b] for v in slots]
    bound=[(-1000.,1000.)]*nc+[(-100.,100.)]*sum(nloc)+([(-100.,100.)]*(nglobal-1)+[(None,None)] if joint else [(-100.,100.)]*4+[(None,None)]*4)
    for it in range(4):
        rows=[make_rows(obj,n,K,s,v,grid,extra[s]) for s,v in enumerate(slots)]
        body=hstack([vstack([r[0] for r in rows]),block_diag([r[2] for r in rows]),csr_matrix((sum(len(r[1]) for r in rows),nglobal))])
        AA=vstack([ordinary,body],format='csr');bb=np.r_[rhs,np.concatenate([r[1] for r in rows])]
        ans=linprog(-cost,A_ub=AA,b_ub=bb,A_eq=eq,b_eq=np.zeros(eq.shape[0]),bounds=bound,method='highs',
                    options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
        if not ans.success:return ans.message
        C=ans.x[:nc];maximum=0.
        for s,v in enumerate(slots):
            mat,f,poly,pts=make_rows(obj,n,K,s,v,grid*4-3,None)
            slopes=ans.x[loc0[s]:loc0[s]+nloc[s]]
            err=mat@C+poly@slopes-f
            offset2=0
            for i,z in enumerate(pts):
                e=err[offset2:offset2+len(z)];j=e.argmax();maximum=max(maximum,e[j])
                if e[j]>2e-8:extra[s][i].append(z[j])
                offset2+=len(z)
        if maximum<2e-8:break
    base=CONST2/(X4*X5) if obj=='E3' else Z5/X5*(CONST1+np.pi*CONST2/(15*X4))
    rec=dict(obj=obj,chart=chart,reverse=reverse,floors=q,radius=rad,power=K,degree=n,cap=cap,grid=grid,
             objective=obj,coefficients=C.tolist(),polynomials=[ans.x[a:a+b].reshape(-1,K+1).tolist() for a,b in zip(loc0,nloc)],
             joint=joint,haar=ans.x[slope_ids].tolist(),proposed=base-ans.fun,remaining_grid_violation=float(maximum))
    if store:
        store=Path(store);store.parent.mkdir(exist_ok=True);store.write_text(json.dumps(rec,separators=(',',':'))+'\n')
    return round(rec['proposed'],8),[len(v.b) for v in slots],round(maximum,8),round(perf_counter()-start,2)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('obj');ap.add_argument('chart');ap.add_argument('r',type=float,nargs=2)
    ap.add_argument('--joint',action='store_true');ap.add_argument('--q',type=float,nargs=2);ap.add_argument('--reverse',type=int,default=0);ap.add_argument('--degree',type=int,default=11)
    ap.add_argument('--power',type=int,default=3);ap.add_argument('--grid',type=int,default=65);ap.add_argument('--cap',type=float,default=3.75);ap.add_argument('--out',type=Path)
    v=ap.parse_args();q=v.q or [71/64 if v.obj=='Wilson' else 69/64]*2
    print(optimize(v.obj,v.chart,q,v.r,v.reverse,v.power,v.degree,v.cap,v.grid,v.out,v.joint),flush=True)
