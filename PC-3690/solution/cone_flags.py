"""Rational necessary inequalities for actual shortest primal-dual flags in the two remaining cones."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from pathlib import Path
from time import perf_counter

import numpy as np
import sympy as sp
from flint import arb,ctx
from scipy.optimize import linprog

from cone_marks import chart, dual_perp, mark_list, orbits, vectors, canonical
from flat_support import DATA
from verify_spectral import A

FLOOR=F(39,32)
PROD=FLOOR**2
CEIL=F(49,25)


@lru_cache(8)
def skeleton(name,index):
    p,act,inv,ray=chart(name)
    w=np.array(mark_list(name)[index])
    cap={'D5':13,'A5plus2':10}[name]
    u=vectors(p.inv(),cap,True)
    keep=((act@w==w).all(1)|(act@w==-w).all(1))
    actions=inv[keep].transpose(0,2,1)
    sub=orbits(u,actions)
    return p,ray,w,u,actions,sub


def common(flag):
    name,iw,i=flag
    p,ray,w,u,actions,subs=skeleton(name,iw);v=u[subs[i][0]]
    keep=((actions@v==v).all(1)|(actions@v==-v).all(1))
    acts=actions[keep]
    def tests(t):
        return np.array(sorted({canonical(z) for z in acts@t}))
    e=tests(v)
    assert len(e)==1
    ru=orbits(u,acts)
    D=[np.asarray((ray@g.T)**2,np.int64).sum(1)/len(g) for g in (u[ids] for ids in ru)]
    # All entries computed from exact integer pairings below; floating means guide the proposals.
    return ray,w,v,u,acts,tests,ru,np.array(D)


def lower_det(J,target):
    n=len(J);Z=sp.Matrix(J);ds=F(Z.det())
    assert ds>0 and all(Z[:i,:i].det()>0 for i in range(1,n))
    # Round down after a certified absolute determinant root.
    root=n*A(ds*target).root(n)
    return F(int((root*2**32).lower().floor().unique_fmpz()),2**32)


def run(flag,determinants=True,steps=18):
    name,iw,i=flag
    z0=perf_counter();ray,w,v,u,acts,tests,ru,D=common(flag)
    paired=abs(int(w@v))
    ans=dict(chart=name,dual_index=iw,primal_index=i,w=w.tolist(),v=v.tolist(),pair=paired)
    if paired>=2:
        return dict(**ans,kind='pairing')
    rv=(ray@v)**2
    T=dual_perp(tuple(map(int,w)))
    dl=list(D-rv);cost=[0.]*len(dl)
    info=[('v',u[g[0]].tolist()) for g in ru]
    norms=[]
    for ids,d in zip(ru,D):
        t=u[ids[0]]
        if (b:=int(t@w)**2):
            dl.append(d);cost.append(b);info.append(('t',t.tolist()))
    extra=set()
    def realtest(t):
        tt=tuple(map(int,t));sg=canonical(tt)
        if sg in extra:return
        extra.add(sg)
        orbit=tests(np.array(sg))
        dl.append(((ray@orbit.T)**2).mean(1));cost.append(int(w@t)**2);info.append(('t',list(sg)))
    def determinant_gate(K,kind):
        e,V=np.linalg.eigh(K)
        # Rational SPD integer matrix, followed by an exact determinant check.
        J=(V/np.maximum(e,.002))@V.T
        J=np.rint(2900*J/abs(J).max()).astype(np.int64)
        J+=max(0,1-int(np.linalg.eigvalsh(J)[0]//1))*np.eye(len(K),dtype=np.int64)
        tr=ray if kind=='d5' else ray@T
        dg=np.einsum('ni,ij,nj->n',tr,J,tr)
        const=lower_det(J,FLOOR**5)
        return J,dg,const
    rs=None
    for it in range(steps):
        G=np.array(dl);rhs=np.array(cost)
        # If the target is already impossible, select a sparse, moderate-weight dual.
        rows=np.column_stack([G.T,-np.ones(len(ray))]); bound=-rv
        R=np.vstack([rows,np.r_[-rhs,5.]])
        d=np.r_[bound,float(PROD)-.0003]
        dual=linprog(np.r_[np.ones(len(dl)),.01],A_ub=R,b_ub=d,bounds=(0,None),method='highs')
        if dual.success:
            inds=np.flatnonzero(dual.x[:-1]>0)
            selected=[]
            for j in inds:
                f,td=info[j];b=F(max(0.,dual.x[j])).limit_denominator(2**33)
                if b:selected.append([f,td,str(b)])
            return dict(**ans,kind='dual',inequalities=selected,iteration=it,seconds=perf_counter()-z0)
        sol=linprog(-rv,A_ub=np.vstack([np.ones(len(ray)),-G]),b_ub=np.r_[5.,-rhs],bounds=(0,None),method='highs')
        if not sol.success:
            return dict(**ans,kind='open',reason=sol.message)
        opt=sol.x
        # The original optimization can choose an asymmetric extremal ray. Averaging
        # its form over the common stabilizer keeps every imposed invariant constraint.
        M=(ray.T*opt)@ray
        ib=np.rint(np.linalg.inv(acts)).astype(np.int64).transpose(0,2,1)
        M=(ib@M@ib.transpose(0,2,1)).mean(0)
        e,V=np.linalg.eigh(M-np.outer(w,w))
        added=0
        for val,t in zip(e,V.T):
            if val<-.000001:
                for k in (3,12,512):
                    x=np.rint(k*t).astype(np.int64)
                    if np.any(x):
                        x//=gcd(*map(int,x));pre=len(dl);realtest(x);added+=len(dl)-pre
        if determinants:
            # Test the mean. Concavity of det^(1/n) preserves its lower floor.
            for kind,Q in [('d5',M),('d4',T.T@M@T)]:
                if np.linalg.det(Q) >= float(FLOOR**5)*(1.-1.e-7):continue
                J,dg,bb=determinant_gate(Q,kind)
                tag=(kind,tuple(J.ravel()))
                if tag in extra:continue
                extra.add(tag);added+=1
                # Average each tangent over the stabilizer; construction in the checker is exact.
                M5=J if kind=='d5' else T@J@T.T
                trans=ib.transpose(0,2,1)@M5@ib
                dg=np.einsum('ni,ij,nj->n',ray,trans.mean(0),ray)
                dl.append(dg);cost.append(float(bb));info.append((kind,J.tolist()))
        if added==0:break
    return dict(**ans,kind='open',proposal=float(-sol.fun),iteration=it,seconds=perf_counter()-z0)


def audit(record):
    ray,w,v,u,acts,tests,ru,D=common((record['chart'],record['dual_index'],record['primal_index']))
    assert v.tolist()==record['v'] and w.tolist()==record['w']
    if record['kind']=='pairing':
        assert int(w@v)**2>=4>CEIL
        return None
    if record['kind']=='open':return None
    T=dual_perp(tuple(map(int,w)))
    ib=np.rint(np.linalg.inv(acts)).astype(np.int64).transpose(0,2,1)
    assert np.all(ib@acts.transpose(0,2,1)==np.eye(5))
    rv=(ray@v)**2
    val=list(map(F,map(int,rv)));bb=F(0)
    for tag,raw,weight in record['inequalities']:
        t=np.array(raw,np.int64);amount=F(weight);assert amount>=0
        if tag in ('v','t'):
            assert any(t)
            vv=tests(t)
            r=[F(sum(int(j)**2 for j in vv@k),len(vv)) for k in ray]
            c=F(0)
            if tag=='v':r=[b-int(d) for b,d in zip(r,rv)]
            else:
                c=F(int(w@t)**2);assert all(int(d)**2==c for d in vv@w)
        else:
            assert t.tolist()==t.T.tolist() and tag in ('d4','d5')
            c=lower_det(t,FLOOR**5);K=t if tag=='d5' else T@t@T.T
            assert int(abs(ib).max())**2*int(abs(K).max())*int(abs(ray).max())**2*625*len(ib)<2**60
            mat=(ib.transpose(0,2,1)@K@ib).sum(0)
            r=[F(int(k@mat@k),len(ib)) for k in ray]
        bb+=amount*c;val=[x+amount*y for x,y in zip(val,r)]
    bound=5*max(F(0),*val)-bb
    assert bound<PROD,(bound,float(bound),record)
    return str(bound)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--jobs',type=int,default=3);p.add_argument('--replay',action='store_true')
    p.add_argument('--out',type=Path,default=DATA/'cone_flags.json')
    a=p.parse_args();ctx.prec=180
    if a.replay:r=json.loads(a.out.read_text())
    else:
        fs=[(n,j,i) for n,j in [('D5',0),('A5plus2',0),('A5plus2',1)] for i in range(len(skeleton(n,j)[-1]))]
        with ProcessPoolExecutor(a.jobs) as pool:r=list(pool.map(run,fs))
    for row in r:
        row['upper']=audit(row)
    if not a.replay:a.out.write_text(json.dumps(r,separators=(',',':'))+'\n')
    for n,j in [('D5',0),('A5plus2',0),('A5plus2',1)]:
        sub=[s for s in r if s['chart']==n and s['dual_index']==j]
        print(n,j,len(sub),[s['primal_index'] for s in sub if s['kind']=='open'],
              max([float(F(s['upper'])) for s in sub if s['upper']] or [0]),flush=True)
