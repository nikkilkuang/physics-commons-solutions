"""Spectral relaxation for a stationary point of the rank-five coefficient in one perfect chart."""
import argparse
import json
from fractions import Fraction
from itertools import combinations
from math import pi,comb
from pathlib import Path
from time import perf_counter
from functools import lru_cache

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack,vstack

from flat_support import DATA
from optimize_sections import tail
from perfect_envelope import representative_data
from spectral_bound import rel,sj,CONST1,CONST2,X4,X5,Z5


def shell_data(chart,side,p):
    row=representative_data()[chart]
    det=float(Fraction(row['det']))
    return [(i/j*det**((1-2*side)*p/5),N) for i,j,N in row['perfect_shells' if side else 'inverse_shells'][p-1]]


@lru_cache(None)
def moment_data(chart,side,p):
    names={'D5':'D5dual','A5':'A5dual','A5plus2':'A5plus3'}
    name=chart if side else names[chart]
    row=json.loads((DATA/'reference_variances.json').read_text())[name]
    sc=row['determinant']**(-p/5)
    return [(a['norm']*sc,a['count'],*map(lambda t:float(Fraction(t)),a['second'])) for a in row['sectors'][p-1]]


def variation(s,Q,obj):
    p=1+int(s>=2);x=p*pi*Q**(1/p)
    c1,c2=(Z5/X5,Z5*pi/(15*X4*X5)) if obj=='Wilson' else (0.,1/(X4*X5))
    if s>=2:return -c2*(np.ones_like(x) if s==2 else (1+5*sj(4,x)))
    j,m=(1,1.5) if s==0 else (1.5,1)
    a=c1*(1+2.5*sj(2.5,x)) if s==0 else c1
    return -a-c2*(1+j*sj(j,x)-.25*(1+m*sj(m,x)))


def directions(logs,p,side):
    vals,idx=np.unique(logs,return_inverse=True);m=len(vals);sgn=1-2*side
    sizes=np.bincount(idx)
    # Traceless deformations constant on repeated eigenvalue spaces.
    frame=np.vstack([np.eye(m-1),-sizes[:-1]/sizes[-1]]) if m>1 else np.zeros((1,0))
    inds=list(combinations(range(len(logs)),p))
    labels=np.array([np.bincount(idx[list(ix)],minlength=m) for ix in inds])
    c,N=np.unique(labels,axis=0,return_counts=True)
    y=np.exp(sgn*(c@vals));axes=sgn*c@frame
    return y,axes,N/len(inds)


def edges(y,floor,ng):
    v=[]
    for i in np.flatnonzero(y>=floor):
        u=np.zeros(len(y));u[i]=1.;v.append(u)
    for i,j in combinations(range(len(y)),2):
        l,h=(i,j) if y[i]<=y[j] else (j,i)
        if y[h]<floor:continue
        left=max(0.,(floor-y[l])/(y[h]-y[l])) if y[h]>y[l] else 0.
        u=np.zeros((ng+1,len(y)));u[:,h]=np.linspace(left,1.,ng+1);u[:,l]=1-u[:,h]
        v.extend(u)
    return np.unique(v,axis=0)


def problem(obj,chart,logs,floors,n,marks,grid,reverse,moments=False):
    log=np.asarray(logs);nax=len(np.unique(log))-1
    nc=2*n+2;nf=nc+nax
    mrows=[];brows=[];local=[];expect=[];starts=[];infos=[];diffs=[]
    for s in range(4):
        p=1+int(s>=2);side=(s%2)^reverse
        y,axes,mu=directions(log,p,side)
        low=floors[s%2] if p==1 else max(513/512,np.sqrt(3)*floors[s%2]/2)**2
        spectra=shell_data(chart,side,p)
        marked=min(marks,len(spectra)-1)
        nextb=spectra[marked][0]
        var=moment_data(chart,side,p) if moments else ()
        lo=max(low,nextb*y.min())
        start=p*pi*lo**(1/p);starts.append(start)
        # Unmarked sign constraints after the common positive measure is removed.
        x=np.r_[np.arange(start,5*n+44,.16),np.geomspace(5*n+44,1500,40)]
        rad=x/(p*pi);A,f,_=rel((n,n),rad,s,obj)
        K=variation(s,rad**p,obj)
        for direction in axes:
            mat=np.column_stack([A,-K[:,None]*direction])
            sc=np.maximum(1,np.max(abs(mat),axis=1))
            mrows.append(csr_matrix(mat/sc[:,None]));brows.append((f-.01/(1+x))/sc-2.e-9)
        for ix,(b,N) in enumerate(spectra[:marked]):
            if b*(y@mu)+1e-11<low:return None
            u=edges(y,low/b,grid)
            if len(u)==0:return None
            if moments and len(y)>=3:
                # An affine residual with one squared linear form suffices
                # on all triangular sections at each fixed squared norm.
                # These samples propose certificates; interpolation alone
                # does not supply a sign proof on the triangles.
                pts=[u]
                K=max(3,grid//3)
                for i,j,k in combinations(range(len(y)),3):
                    pairs=np.array([(a,b0) for a in range(1,K) for b0 in range(1,K-a)])
                    tri=np.zeros((len(pairs),len(y)))
                    tri[:,i]=pairs[:,0]/K;tri[:,j]=pairs[:,1]/K;tri[:,k]=1-tri[:,i]-tri[:,j]
                    pts.append(tri[(tri@y)*b>=low]);
                u=np.vstack(pts)
            t=u@y;q=b*t;rad=q**(1/p);x=p*pi*rad
            A,f,_=rel((n,n),rad,s,obj);K=variation(s,q,obj)
            w=N*np.exp(-x)/(rad if p==2 else 1.)
            a=np.column_stack([w[:,None]*A,-(w*K/t)[:,None]*((u*y)@axes)])
            expected=list(mu);common=np.zeros(len(mu))
            v=u
            if moments:
                assert abs(var[ix][0]-b)<1e-7 and N==var[ix][1]
                ka,kb=var[ix][2:]
                h=(np.log(y)@u.T)/np.linalg.norm(log)
                v=np.column_stack([u,h*h]);expected.append(kb);common=np.r_[common,ka-kb]
            local.append((csr_matrix(a),csr_matrix(v)));expect.extend(expected);diffs.extend(common)
            infos.append((s,b,N))
            local[-1]+=(w*f,)
    pol=tail(n)
    mrows.append(csr_matrix(np.column_stack([pol,np.zeros((len(pol),nax))])))
    brows.append(-2.e-9*np.ones(len(pol)))
    from scipy.sparse import block_diag
    head=hstack([vstack(mrows),csr_matrix((sum(len(b) for b in brows),len(expect)))])
    body=hstack([vstack([row[0] for row in local]),block_diag([row[1] for row in local])])
    A=vstack([head,body],format='csr');rhs=np.r_[np.concatenate(brows),np.concatenate([row[2] for row in local])]
    c=np.r_[rel((n,n),np.ones(1),0,obj)[2],np.zeros(nax),expect]
    if moments:
        A=hstack([A,csr_matrix((A.shape[0],1))]);c=np.r_[c,1.]
        z=np.r_[np.zeros(nf),diffs]
        A=vstack([A,csr_matrix(np.r_[0*z,1.]),csr_matrix(np.r_[-z,1.])],format='csr');rhs=np.r_[rhs,0.,0.]
    return A,rhs,c,nc,nax,infos,starts


def solve(obj,chart,logs,floors,n=9,marks=12,grid=17,reverse=0,store=None,moments=False):
    t=perf_counter()
    data=problem(obj,chart,logs,floors,n,marks,grid,reverse,moments)
    if data is None:return 'impossible shell'
    A,rhs,c,nc,nax,infos,starts=data
    res=linprog(-c,A_ub=A,b_ub=rhs,
                bounds=[(-6000.,6000.)]*nc+[(-15.,15.)]*nax+[(-100.,100.)]*(len(c)-nc-nax),
                method='highs',options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
    if not res.success:return res.message
    base=CONST2/(X4*X5) if obj=='E3' else Z5/X5*(CONST1+pi*CONST2/(15*X4))
    answer=dict(objective=obj,chart=chart,logs=list(logs),systole_floors=list(floors),reverse=reverse,
                degree=n,marks=marks,grid=grid,coefficients=res.x[:nc].tolist(),gradient=res.x[nc:nc+nax].tolist(),
                support=res.x[nc+nax:len(c)-int(moments)].tolist(),marked_shells=infos,starts=starts,moments=moments,
                proposed=base-res.fun,rows=A.shape[0],seconds=perf_counter()-t)
    if store:
        store.parent.mkdir(exist_ok=True)
        store.write_text(json.dumps(answer,separators=(',',':'))+'\n')
    return answer['proposed'],answer['gradient'],answer['rows'],round(answer['seconds'],2)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('chart');p.add_argument('obj');p.add_argument('r',type=float);p.add_argument('spectrum',type=float,nargs=5)
    p.add_argument('--degree',type=int,default=9);p.add_argument('--marks',type=int,default=12);p.add_argument('--grid',type=int,default=17)
    p.add_argument('--floors',type=float,nargs=2);p.add_argument('--reverse',type=int,default=0);p.add_argument('--out',type=Path);p.add_argument('--moments',action='store_true')
    t=p.parse_args();v=np.array(t.spectrum);v-=v.mean();logs=t.r*v/np.linalg.norm(v)
    floors=t.floors or [69/64 if t.obj=='E3' else 71/64]*2
    print(solve(t.obj,t.chart,logs,floors,t.degree,t.marks,t.grid,t.reverse,t.out,t.moments),flush=True)
