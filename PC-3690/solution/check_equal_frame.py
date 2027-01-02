"""Check the five-coordinate equal-length exclusion and both orientations of its certificates."""
import argparse
from fractions import Fraction as Q
from itertools import combinations, product
import json
from math import prod

import mpmath as mp
import numpy as np
from flint import arb,ctx

from ambient import bounds
from check_annular_scalars import functions
from check_matrix_physical import spectrum_test
from certify import PI
from flat_support import DATA
from geodesic_verify import normalized_b
from matrix_scalar_bound import setup
from matrix_verify import TARGET
from verify_spectral import A


def geometry():
    signs=list(product((-1,1),repeat=5))
    verts=[]
    for i,j,k in combinations(range(5),3):
        remaining=sorted(set(range(5))-{i,j,k})
        for a,b in product((-1,1),repeat=2):
            u=np.array([1,a,b])
            F=np.zeros((5,5),int)
            for m,n in combinations(range(3),2):
                w=np.zeros(5,int);w[[[i,j,k][m],[i,j,k][n]]]=u[[m,n]]
                F+=2*np.outer(w,w)
            for s in (-1,1):
                w=np.zeros(5,int);w[remaining]=[1,s];F+=2*np.outer(w,w)
            verts.append(F)
    for ss in signs:
        if ss[0]<0:continue
        F=np.zeros((5,5),int)
        for i,j in combinations(range(5),2):
            w=np.zeros(5,int);w[[i,j]]=ss[i],ss[j];F+=np.outer(w,w)
        verts.append(F)
    from index_two_survey import vertices
    assert {tuple(v.flat) for v in verts}=={tuple(v.flat) for v in np.rint(4*vertices()).astype(int)}
    for V in verts:
        assert np.all(V.diagonal()==4)
        assert min(np.array(q)@V@np.array(q) for q in signs)>=16
        assert all(2*abs(V[i,j])<=V[i,i] for i,j in combinations(range(5),2))
    traces={}
    for s,test in [(Q(17,25),Q('1.393')),(Q(181,200),Q('1.414125'))]:
        minvals=[]
        for k in range(1,5):
            def mean(t):return (k*t**(k-5)+(5-k)*t**k)/5
            l=Q(1);h=Q(2)
            for _ in range(76):
                t=(l+h)/2
                if 5*(mean(t)+mean(1/t)-2)<=s:l=t
                else:h=t
            assert 5*(mean(l)+mean(1/l)-2)<=s<5*(mean(h)+mean(1/h)-2)
            assert 4*mean(l)**5>test**5
            minvals.append(bounds(arb(4).root(5)*A(mean(l)))[0])
        traces[str(s)]=minvals
    return dict(vertices=len(verts),trace_lower=traces)


def check_scalar(z):
    cert=dict(z,coefficients=[str(-Q(str(t))) for t in z['heat']],derivative=z['derivative']+1)
    n=0
    for s,(f,g) in enumerate(setup(z)[1]):
        p=1+s//2;b,N=normalized_b('D5',s%2^z['reverse'],p,0);v,d=functions(cert,s,0)
        for q in [Q(109,128),Q(177,128)]:
            y=A(q);x=p*PI*(b*y).root(p);wt=N*(-x).exp()/((b*y).root(p))**(p-1)
            xx=bounds(x);yy=mp.mpf(q.numerator)/q.denominator;bp=mp.sqrt(mp.mpf(p*(5-p))/5)
            for inter,true in [(wt*f.range(*xx),v(yy)),(wt*g.range(*xx)/(p*y),d(yy)/bp)]:
                l,h=bounds(inter);assert mp.mpf(l)<=true<=mp.mpf(h);n+=1
    return n


def audit():
    ctx.prec=192;mp.mp.dps=55
    folder=DATA/'equal_matrix';cert=folder/'certified';rows=[];mats=0;scalars=0
    for obj,r in product(TARGET,range(2)):
        for a,b,grid in [('.68','.72',129),('.72','.76',129),('.76','.905',63)]:
            f=next(folder.glob(f'{obj}_{r}_{float(a):g}_{float(b):g}_1.393_1.41413_{grid}_7_*_dual.json'))
            z=json.loads(f.read_text());key=f.stem
            floors=[Q('1.393'),Q(39,32)]
            assert z['chart']=='D5' and z['objective']==obj and z['reverse']==r and not z['sector']
            assert list(map(lambda v:Q(str(v)),z['shape']))==[Q(a),Q(b)]
            assert list(map(lambda v:Q(str(v)),z['floors']))==(floors[::-1] if r else floors)
            assert Q(str(z['area_floor']))==Q(151,128) and list(z['frame'])==['axis_cap'] and Q(str(z['frame']['axis_cap']))==Q('1.414125')
            get=lambda suffix:json.loads((cert/(key+'_'+suffix+'.json')).read_text())
            total=get('all');moment=get('moment');sc=get('scalar')
            sp=next(t for p in cert.glob(key+'_spectrum_*.json') if not (t:=json.loads(p.read_text()))['open'] and t['lower']==total['spectral_lower'])
            assert total['witness']==f.name and sp['nodes']==2*(sp['positive']+sp['outside'])-1 and sp['depth']<=39
            assert Q(moment['lower'])==Q(moment['constant'])-Q(moment['loss'])
            assert len(sc['tails'])==4 and all(len(t)==2 and all(len(v)==2 and v[1]>0 for v in t) for t in sc['tails'])
            assert Q(float(sc['lower']))<=sum(Q(float(t['lower'])) for t in sc['shells'])
            lower=Q(float(sc['base'][0]))+Q(float(sc['lower']))+Q(moment['lower'])+Q(sp['lower'])
            assert lower==Q(total['lower']) and lower>TARGET[obj]
            mats+=spectrum_test(z);scalars+=check_scalar(z)
            rows.append(dict(objective=obj,orientation=r,band=[a,b],record=f.name,nodes=sp['nodes'],shift=sp.get('initial_shift',0),lower=bounds(A(lower))[0]))
    return dict(geometry=geometry(),records=rows,nodes=sum(z['nodes'] for z in rows),spectral_terms=mats,direct_gamma=scalars)


if __name__=='__main__':
    z=audit();(DATA/'equal_frame_census.json').write_text(json.dumps(z,indent=2)+'\n')
    print(z['geometry'],len(z['records']),z['nodes'],z['spectral_terms'],z['direct_gamma'],flush=True)
