"""Exact simultaneous shortest-vector orbit census and rational product certificates."""
import argparse
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations, product
import json

import numpy as np
import sympy as sp

from check_chart_intersections import geometry
from check_cone_flags import frames
from check_simultaneous_charts import FOLDER
from flat_support import DATA
from chart_lenses import data

A=Q(39,32)
CAP=Q(49,25)
UNIT=25600  # common denominator of both product thresholds


def oriented(x):
    v=tuple(map(int,x))
    return v if next(i for i in v if i)>0 else tuple(-i for i in v)


def mark(x,y):
    return oriented(x),oriented(y)


@lru_cache(None)
def physical_marks(name):
    rec,=[x for x in json.loads((DATA/'cone_flags_checked.json').read_text())['charts'] if x['chart']==name]
    B,_,J=frames(name)
    n=B.rows;unit=3 if n==6 else 1
    b=np.array(B.T*unit,np.int64);assert sp.Matrix(b.tolist())==B.T*unit
    j=np.array(2*J.T,np.int64);assert sp.Matrix(j.tolist())==2*J.T
    inds=np.array(list(permutations(range(n))))
    signs=[np.array((*s,1)) for s in product((-1,1),repeat=4)] if n==5 else [np.ones(6,np.int64)]
    family=set();act=[];invtr=[]
    for s in signs:
        R=s[None,:,None]*np.eye(n,dtype=np.int64)[inds]
        # U=B^+ R B changes the physical column of the covector on the inverse side.
        u=j@R@b.T;v=b@R@j.T
        assert not (u%(2*unit)).any() and not (v%(2*unit)).any()
        u=u//(2*unit);v=v//(2*unit)
        assert np.all(u@v.transpose(0,2,1)==np.eye(5,dtype=int));act.append(u);invtr.append(v)
        for z in rec['remaining']:
            vx=np.array(z['v_2'])[inds]*s;wy=np.array(z['w_scaled'])[inds]*s
            x=vx@b.T;y=wy@j.T
            assert not (x%(2*unit)).any() and not (y%(2*unit)).any()
            family.update(mark(r,t) for r,t in zip(x//(2*unit),y//(2*unit)))
    return family,np.concatenate(act),np.concatenate(invtr)


def orbit_check(s,t,W,z):
    A0,U,V=physical_marks(s);B0,_,_=physical_marks(t)
    w=sp.Matrix(W);assert abs(w.det())==1
    I=np.array(w.inv(),np.int64);W=np.array(W,np.int64)
    # Forward test of each left mark in the native coordinates of the right chart.
    both={x for x in A0 if mark(I.T@x[1],W@x[0]) in B0}
    gram=w.T*geometry(t)[0]*w
    den=int(sp.ilcm(1,*[sp.denom(i) for i in gram]));G=np.array(den*gram,np.int64)
    sel=np.all(U@G@U.transpose(0,2,1)==G,axis=(1,2))
    hv,hu=V[sel],U[sel];assert len(hu)==z['group'] and len(both)==z['ordered']
    seen=set()
    for r in z['reps']:
        orb={mark(a,b) for a,b in zip(hv@r['x'],hu@r['y'])}
        assert len(orb)==r['size'] and orb<=both and not (seen&orb)
        seen.update(orb)
    assert seen==both


def ray_arrays(s,t,W):
    # Preserve the numerical file's indexing only after comparing against the two
    # unordered physical root sets with an exact inverse change of variables.
    V,Z=data((s,t),np.array(W,np.int64))[2:4]
    W=sp.Matrix(W);expected=[geometry(s)[1],geometry(t)[1]*W.inv().T]
    for obs,ref in zip((V,Z),expected):
        assert len(obs)==ref.rows and set(map(oriented,obs))==set(map(oriented,ref.tolist()))
    return V.astype(object),Z.astype(object)


def verify(V,Z,m,record):
    x=np.array(m['x'],object);y=np.array(m['y'],object)
    R=(V@x)**2;S=(Z@y)**2;dot=V@Z.T
    nu=np.array(record['equalities'],object).reshape(5,5)
    assert all(type(k) is int for k in nu.flat)
    C=-UNIT*int(np.trace(nu))
    T=UNIT*dot*(V@nu@Z.T);weight=0;types=Counter()
    for tag,w in record['weights']:
        assert type(w) is int and w>0
        weight+=w;types[tag[0]]+=1
        u=w*UNIT;k=tag[0]
        if k=='lower':C-=w*int(UNIT*A*A);T+=u*R[:,None]*S
        elif k=='upper':C+=w*int(UNIT*CAP);T-=u*R[:,None]*S
        elif k=='trace':C+=5*u;T-=u*(S if tag[1]==0 else R[:,None])
        elif k=='lev':
            side,j=tag[1:];C+=u
            if side==0:T[j]-=u*dot[j]**2
            else:T[:,j]-=u*dot[:,j]**2
        elif k=='cmp':
            side,v,j=tag[1:];v=np.array(v,object);assert np.any(v)
            if side==0:T[:,j]+=u*((V@v)**2-R)
            else:T[j]+=u*((Z@v)**2-S)
        elif k=='mark':
            side,v=tag[1:];v=np.array(v,object)
            if side==0:C-=u*int(v@y)**2;T+=u*((V@v)**2)[:,None]*S
            else:C-=u*int(v@x)**2;T+=u*R[:,None]*(Z@v)**2
        elif k=='both':
            v,b=[np.array(p,object) for p in tag[1:]];assert np.any(v) and np.any(b)
            T+=u*(((V@v)**2-R)[:,None])*((Z@b)**2-S)
        else:raise ValueError(k)
    upper=(C+sum(max(0,k) for k in T.flat)/(A*A))/(UNIT*max(1,weight))
    return upper,types


def run(s,t):
    tag=s+'_'+t
    marks=json.loads((FOLDER/(tag+'_marks.json')).read_text())
    rr=json.loads((FOLDER/(tag+'_1521-1024.json')).read_text())['survivors']
    ids=json.loads((FOLDER/(tag+'_interior.json')).read_text())['remaining']
    assert sorted(map(int,marks))==sorted(ids) and (UNIT*A*A).denominator==(UNIT*CAP).denominator==1
    totals=Counter();types=Counter();cases={};worst=None
    for i in ids:
        z=marks[str(i)];W=rr[i]['basis'];orbit_check(s,t,W,z);V,Z=ray_arrays(s,t,W)
        left=[];excluded={};actual=0;unconfirmed=[]
        for k,m in enumerate(z['reps']):
            rec=json.loads((FOLDER/(tag+'_marked_product')/f'{i}_{k}.json').read_text())
            if rec['status']=='excluded':
                value,tr=verify(V,Z,m,rec)
                if value>=0:
                    unconfirmed.append(k);left.append(k);continue
                types.update(tr);excluded[k]=str(value)
                worst=value if worst is None else max(worst,value);actual+=m['size']
            else:left.append(k)
        cases[i]=dict(remaining=left,excluded=excluded,ordered=z['ordered'],ordered_excluded=actual,uncertified=unconfirmed)
        totals.update(positions=1,representatives=len(z['reps']),excluded=len(excluded),ordered=z['ordered'],ordered_excluded=actual,uncertified=len(unconfirmed))
    out=dict(pair=[s,t],counts=dict(totals),worst=str(worst),types=dict(types),cases=cases)
    (FOLDER/(tag+'_marked_check.json')).write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(tag,totals,float(worst),flush=True)


if __name__=='__main__':
    pa=argparse.ArgumentParser();pa.add_argument('pair',nargs=2);args=pa.parse_args();run(*args.pair)
