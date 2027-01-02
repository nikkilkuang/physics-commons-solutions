"""Radial derivative of the six shear angles on rectangular binary/ternary blocks."""
import argparse
from itertools import product
from pathlib import Path
from time import perf_counter
import json

import numpy as np

from cubic_shear import CYCLES, basis, controls, contract, split_tensor
from parabolic23 import Expansion


def coefficient_tensor(w,weights,n):
    indices=tuple(np.abs(w).T);p=np.zeros((n+1,)*6);np.add.at(p,indices,weights)
    cyc=[]
    for ids in CYCLES:
        q=np.zeros_like(p)
        np.add.at(q,indices,weights*np.prod(np.sign(w[:,ids]),axis=1))
        cyc.append(q)
    return p,cyc


def flow_tensor(frequency,weights):
    w=np.array(frequency);coef=weights*(1-2*(np.sum(w,axis=1)%2))
    rows=[];cs=[]
    for i in range(6):
        keep=w[:,i]!=0
        for s in (-1,1):
            a=w[keep].copy();a[:,i]+=s;rows.append(a)
            cs.append(s*w[keep,i]*coef[keep]/2)
    v=np.vstack(rows);n=int(abs(v).max());p,q=coefficient_tensor(v,np.concatenate(cs),n)
    d,(T,U)=basis(n);T=T/d;U=U/d
    return contract(p,[T]*6),[contract(tab,[U if j in ids else T for j in range(6)])
                              for tab,ids in zip(q,CYCLES)]


def penalty(net,cycles,kappa):
    n=net.shape[0]-1;sq=np.array(controls([0,4,-4],n),float)
    ss=[]
    for i in range(6):
        s=[1]*6;s[i]=n+1;ss.append(sq.reshape(s))
    cycle_maj=[sum(ss[i]*ss[j] for i,j in __import__('itertools').combinations(ids,2))/6 for ids in CYCLES]
    base=net-kappa*sum(ss)
    return base,cycle_maj


def feasible(base,cycles,penalties,depth,cap):
    nn=0;lev=0;opens=0;leaves=0;least=1.e8
    def rec(A,G,M,lo,hi,d):
        nonlocal nn,lev,opens,leaves,least
        nn+=1;lev=max(lev,d)
        C=A.copy()
        for g,m in zip(G,M):
            C-=np.max(abs(g))*m
        v=C.min()
        if v>=-1.e-10:
            leaves+=1;least=min(least,v);return
        if d>=depth or nn>=cap:
            opens+=1;return
        j=np.argmax(hi-lo);x=(lo[j]+hi[j])/2;l=lo.copy();h=hi.copy();l[j]=h[j]=x
        nets=[split_tensor(t,j) for t in [A,*G,*M]]
        for step,(a,b) in enumerate([(lo,h),(l,hi)]):
            u=[z[step] for z in nets];rec(u[0],u[1:4],u[4:],a,b,d+1)
    full=[np.broadcast_to(m,base.shape) for m in penalties]
    rec(base,cycles,full,np.zeros(6),np.ones(6),0)
    return dict(nodes=nn,leaves=leaves,open=opens,depth=lev,min_control=least)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--beta',type=float,default=2*4**(-.2));p.add_argument('--cut',type=float,default=21.)
    p.add_argument('--kappa',type=float,default=.05);p.add_argument('--depth',type=int,default=24);p.add_argument('--cap',type=int,default=10000)
    p.add_argument('--out',type=Path);a=p.parse_args();tic=perf_counter()
    F=Expansion(a.beta*np.eye(2),a.beta**(2/3)*np.eye(3),a.cut,20)
    out=[]
    for i in (1,2):
        N,C=flow_tensor(F.freq,F.coeff[:,i]);base,pen=penalty(N,C,a.kappa)
        z=feasible(base,C,pen,a.depth,a.cap);out.append(z);print(i,z,flush=True)
    if a.out:a.out.write_text(json.dumps(dict(beta=a.beta,cut=a.cut,kappa=a.kappa,results=out,seconds=perf_counter()-tic),indent=2)+'\n')
