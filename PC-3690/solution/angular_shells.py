"""Propose energy bounds using coupled angular averages of the four physical shell measures."""
import argparse
import json
from functools import lru_cache
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.linalg import qr, null_space
from scipy.optimize import linprog
from scipy.sparse import block_diag, csr_matrix, hstack, vstack
from flint import arb

from ambient import am
from box_charges import enumerate_box
from certify import lattices
from optimize_sections import tail
from shell_curvature import exterior
from spectral_bound import rel, Z5, X4, X5, CONST1, CONST2
from stationary_shell import shell_data, directions, edges, variation
from moment_bound import DUAL


@lru_cache(None)
def cloud(chart, side, marks):
    name = chart if side else DUAL[chart]
    B = lattices()[name]
    G = B.T*B
    scale = 1/arb(int(G.det())).root(5)
    spectra = [shell_data(chart, side, p) for p in (1,2)]
    vc = spectra[0][min(marks, len(spectra[0])-1)-1][0]+.02
    area = np.sqrt(spectra[1][min(marks, len(spectra[1])-1)-1][0])+.02
    tr, rows = enumerate_box(am(G)*scale, vc, area)
    b = np.asarray(B, np.int64)@tr
    coord = np.eye(5) if B.rows == 5 else null_space(np.ones((1,6)))
    out = []
    for p, ((v,w), spc) in enumerate(zip(rows, spectra), 1):
        z = v@(b if p == 1 else exterior(b)).T
        n = np.einsum('ij,ij->i', z,z)
        T = coord if p == 1 else exterior(coord)
        out.append([])
        for i, nn in enumerate(sorted(np.unique(n))[:min(marks,len(spc)-1)]):
            take = n == nn
            norm, N = spc[i]
            assert abs(norm-nn*float(scale)**p)<2.e-9 and w[take].sum() == N
            out[-1].append(((z[take]@T)/np.sqrt(nn), w[take]/N))
    return out


def orientations(samples):
    rng = np.random.default_rng(369003)
    data = [np.eye(5)]
    # Give repeated-eigenvalue tests both coordinate and bisector representatives.
    for k in range(2,6):
        e = np.r_[np.ones(k)/np.sqrt(k),np.zeros(5-k)]
        e[0] -= 1
        t = np.eye(5)-2*np.outer(e,e)/(e@e)
        data.extend([t,t[:,::-1]])
    while len(data)<samples:
        q, r = np.linalg.qr(rng.normal(size=(5,5)))
        data.append(q*(np.sign(r.diagonal())[None,:]))
    return np.stack(data[:samples])


def cheb_expect(cloud, y, matrices, power):
    # y is in the canonical unsorted exterior-coordinate order.
    center = (max(y)+min(y))/2
    radius = (max(y)-min(y))/2
    M = np.einsum('rij,j,rkj->rik', matrices,(y-center)/radius,matrices)
    out = []
    for v,w in cloud:
        d = v.shape[1]
        tri = np.triu_indices(d)
        v2 = v[:,tri[0]]*v[:,tri[1]]*np.where(tri[0]==tri[1],1,2)[None,:]
        vals = v2@M[:,tri[0],tri[1]].T
        assert np.max(abs(vals))<1.0000005
        V0 = np.ones_like(vals)
        V1 = vals
        terms = []
        for _ in range(2, power+1):
            V0,V1 = V1,2*vals*V1-V0
            terms.append(w@V1)
        out.append(np.stack(terms,axis=1))
    return out


def solve(obj,chart,logs,floors,n=9,marks=11,grid=25,reverse=0,power=4,samples=160,
          isotropic=False,derivative=0,store=None,required=None):
    t0=perf_counter()
    log=np.array(logs,float)
    kdir = len(np.unique(log))-1
    nc=2*n+2
    # Differentiate optionally a low-degree subset of both Poisson identities.
    nd = 2*derivative
    ng = kdir*(1+nd)
    nf=nc+ng
    conditions=[];right=[]
    local=[];mom=[];shells=[];starts=[];grids=[]
    R = orientations(samples)
    rotations = [R,np.stack([exterior(m) for m in R])]
    ij=np.array(list(combinations(range(5),2)))
    def d_value(s,q):
        t = q**(1/(1+int(s>=2)))
        if derivative:
            from axis_functional import radial
            return radial((1+int(s>=2))*np.pi*t,s,obj,0,derivative-1)[1]
        return variation(s,q,obj)[:,None]
    for s in range(4):
        p=1+int(s>=2)
        side = s%2 ^ reverse
        y,axes,mu=directions(log,p,side)
        orig=np.exp((1-2*side)*(log if p==1 else log[ij].sum(axis=1)))
        low = floors[s%2] if p==1 else max(513/512,np.sqrt(3)*floors[s%2]/2)**2
        spectra=shell_data(chart,side,p)
        marked=min(marks,len(spectra)-1)
        start=p*np.pi*max(low,spectra[marked][0]*min(y))**(1/p)
        starts.append(start)
        x=np.r_[np.arange(start,5*n+55,.145),np.geomspace(5*n+55,1400,55)]
        rad=x/(p*np.pi);A,f,_=rel((n,n),rad,s,obj)
        K=d_value(s,rad**p)
        # These columns divide the derivative of the physical kernel by the
        # logarithmic derivative of the squared charge norm. D_p uses x=t^(1/p).
        if derivative:K=K/p
        for direction in axes:
            mat=np.column_stack([A,-(K[:,:,None]*direction[None,None,:]).reshape(len(K),-1)])
            sc=np.maximum(1,np.max(abs(mat),axis=1))
            conditions.append(csr_matrix(mat/sc[:,None]));right.append((f-.008/(1+x))/sc-4e-9)
        av=cheb_expect(cloud(chart,side,marks)[p-1],orig,rotations[p-1],power)
        for ix,(b,N) in enumerate(spectra[:marked]):
            if b*(y@mu)<low-1.e-10:return 'impossible mean'
            u=edges(y,low/b,grid)
            if not len(u):return 'impossible members'
            z=u@y
            rad=(b*z)**(1/p);x=p*np.pi*rad;w=N*np.exp(-x)/(rad if p==2 else 1.)
            A,f,_=rel((n,n),rad,s,obj)
            K=d_value(s,b*z)
            if derivative:K=K/p
            d=((u*y)@axes)/z[:,None]
            C=np.column_stack([w[:,None]*A,-(w[:,None,None]*K[:,:,None]*d[:,None,:]).reshape(len(K),-1)])
            v=np.polynomial.chebyshev.chebvander((2*z-y.max()-y.min())/(y.max()-y.min()),power)[:,2:]
            pol=np.column_stack([u,v])
            local.append((csr_matrix(C),csr_matrix(pol),w*f))
            mom.append(np.column_stack([np.tile(mu,(len(R),1)),av[ix]]))
            shells.append((s,b,N,len(y)))
        grids.append(marked)
    nlo=sum(v.shape[1] for v in mom)
    T=tail(n);conditions.append(csr_matrix(np.column_stack([T,np.zeros((len(T),ng))])))
    right.append(-4e-9*np.ones(len(T)))
    head=hstack([vstack(conditions),csr_matrix((sum(len(x) for x in right),nlo+1))])
    body=hstack([vstack([v[0] for v in local]),block_diag([v[1] for v in local]),
                 csr_matrix((sum(len(v[2]) for v in local),1))])
    orientation = np.hstack(mom)
    eq = None; beq = None
    if isotropic:
        centered=orientation-orientation.mean(axis=0)
        _,tri,ip=qr(centered.T,pivoting=True,mode='economic')
        rk=np.sum(abs(tri.diagonal())>2.e-9)
        eq=hstack([csr_matrix((rk,nf)),csr_matrix(centered[ip[:rk]]),csr_matrix((rk,1))])
        beq=np.zeros(rk)
        orientation=orientation[:1]
    bottom=hstack([csr_matrix((len(orientation),nf)),csr_matrix(-orientation),np.ones((len(orientation),1))])
    A=vstack([head,body,bottom],format='csr')
    rhs=np.r_[np.concatenate(right),np.concatenate([v[2] for v in local]),np.zeros(len(orientation))]
    cost=np.r_[rel((n,n),np.ones(1),0,obj)[2],np.zeros(ng+nlo),1.]
    bounds=[(-4000.,4000.)]*nc+[(-60.,60.)]*ng+[(-80.,80.)]*nlo+[(None,None)]
    base=CONST2/(X4*X5) if obj=='E3' else Z5/X5*(CONST1+np.pi*CONST2/(15*X4))
    if required is not None:
        A=vstack([A,csr_matrix(-cost)]);rhs=np.r_[rhs,base-required]
        cost*=0
    ans=linprog(-cost,A_ub=A,b_ub=rhs,A_eq=eq,b_eq=beq,bounds=bounds,method='highs',
                options=dict(primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
    if not ans.success:return ans.message
    rec=dict(objective=obj,chart=chart,reverse=reverse,degree=n,derivative=derivative,marks=marks,grid=grid,
             floors=floors,power=power,samples=samples,isotropic=isotropic,logs=log.tolist(),starts=starts,
             coefficients=ans.x[:nc].tolist(),gradient=ans.x[nc:nf].tolist(),support=ans.x[nf:-1].tolist(),
             shells=shells,proposed=float(base-ans.fun) if required is None else required,rows=A.shape[0],seconds=perf_counter()-t0)
    if store:
        store=Path(store);store.parent.mkdir(exist_ok=True);store.write_text(json.dumps(rec,separators=(',',':'))+'\n')
    return rec['proposed'],rec['rows'],grids,round(rec['seconds'],2)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('chart');ap.add_argument('obj');ap.add_argument('r',type=float)
    ap.add_argument('spectrum',nargs=5,type=float);ap.add_argument('--marks',default=11,type=int);ap.add_argument('--degree',type=int,default=9)
    ap.add_argument('--power',default=4,type=int);ap.add_argument('--samples',default=160,type=int);ap.add_argument('--grid',default=25,type=int)
    ap.add_argument('--reverse',type=int,default=0);ap.add_argument('--isotropic',action='store_true');ap.add_argument('--derivative',type=int,default=0)
    ap.add_argument('--q',type=float,nargs=2);ap.add_argument('--out',type=Path)
    v=ap.parse_args();a=np.asarray(v.spectrum);a-=a.mean();a*=v.r/np.linalg.norm(a)
    q=v.q or [69/64 if v.obj=='E3' else 71/64]*2
    print(solve(v.obj,v.chart,a,q,v.degree,v.marks,v.grid,v.reverse,v.power,v.samples,v.isotropic,v.derivative,v.out),flush=True)
