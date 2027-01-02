"""Reconstruct a paired-matrix shell inequality with rational coefficient arithmetic."""
import argparse
import json
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from pathlib import Path

import numpy as np
from flint import arb, ctx, fmpz_mat, fmpq_mat
from matrix_conic import character_grams, local_grams, sample
from matrix_relax import (PhysicalProblem, PositiveBlock, chart_constraints, plus, scalar_form, times)
from geodesic_verify import normalized_b
from verify_spectral import A

DEN = 2**32


def up_rational(x, den=2**44):
    return F(int((x*den).upper().ceil().unique_fmpz()),den)


def row(m, poly):
    ans=Counter()
    for key,c in poly.items():
        i=m.tag.get(key)
        if i is not None:ans[i]+=c
    return {i:v for i,v in ans.items() if v}


def exact_moments(m):
    out={}
    for table in m.table.values():
        for j,(s,sh,k,n) in enumerate(table['entries']):
            v=out.setdefault((s,sh,k),Counter())
            for key,values in table['orbits']:
                i=m.tag[tuple(a+15*(s%2) for a in key)]
                v[i]+=m.groups[i]*F(values[j])
    return out


def derivative(m):
    C=plus((F(1,5),m.traces[0]),(-F(1,5),m.traces[1]))
    directions=[]
    for side,T in enumerate((m.X,m.Y)):
        for i,j in m.coord:
            identity=F(int(i==j))-(F(1,6) if m.dim==6 else 0)
            directions.append(plus((2,T[i][j]),*[(1,times(T[i][l],T[l][j])) for l in range(m.dim)],
                (2*side-1,times(C,plus((1,{():identity}),(1,T[i][j]))))))
    out=[]
    for key in m.keys:
        if len(key)==4:
            out.append(None)
        else:
            out.append(row(m,plus(*[(1,times({key[:i]+key[i+1:]:1},directions[k])) for i,k in enumerate(key)])))
    return out


def invariant_rows(m, description):
    traces=[]
    for T in (m.X,m.Y):
        P=T
        for k in range(4):
            traces.append(plus(*[(1,P[i][i]) for i in range(m.dim)]))
            if k<3:
                P=[[plus(*[(1,times(P[i][l],T[l][j])) for l in range(m.dim)]) for j in range(m.dim)] for i in range(m.dim)]
    for keys,coeff in description:
        P={():F(1)}
        for i in keys:P=times(P,traces[i])
        yield F(str(coeff)),row(m,P)


def chart_rows(m):
    if m.chart=='D5':
        return [{k:F(v) for k,v in P.items()} for P in chart_constraints(m)]
    if m.chart=='A5':
        return [plus((F(1),{():F(1,6)}),(-1,m.X[0][1]))]
    # The 15 projected second weights are extreme rank-one generators.
    co=list(combinations(range(6),2))
    Z=[[2 if a in k else -1 for a in range(6)] for k in co]
    M=fmpq_mat([[v[i]*v[j] for v in Z] for i,j in co])
    w=[F(str(v)) for v in M.inv().tolist()[0]]
    return [plus((1,{():-sum(w)/6}),*[(a,m.X[i][j]) for a,(i,j) in zip(w,co)])]


def gates(prob,z):
    m=prob.M
    cc=chart_rows(m)
    lo,hi=map(lambda v:F(str(v)),z['shape'])
    params=list(map(lambda v:F(str(v)),z['floors']))
    gamma=({'D5':arb(8),'A5':arb(16)/3,'A5plus2':arb(512)/81}[m.chart]).root(5)
    for tag in prob.gate_types:
        if tag[0]=='lower':yield plus((1,m.shape),(1,{():-lo}))
        elif tag[0]=='upper':yield plus((-1,m.shape),(1,{():hi}))
        elif tag[0]=='trace':
            yield plus((-1,m.traces[0]),(1,{():up_rational(5*gamma/A(params[1^z['reverse']])-5)}))
        elif tag[0]=='chart':yield cc[tag[1]]
        elif tag[0]=='center':
            from center_matrix import center_gates
            yield center_gates(m,z['center_mode'])[tag[1]]
        elif tag[0]=='axis_cap':
            cap=A(F(str(z['frame']['axis_cap'])))/arb(4).root(5)-1
            yield plus((1,{():up_rational(cap)}),(-1,m.X[0][0]))
        elif tag[0]=='frame':
            assert m.dim==5 and z.get('frame')
            if tag[1]==0:
                yield plus((1,{():1}),(1,scalar_form(m.X,[1]*5)),(-4,m.X[0][0]))
            else:
                assert tag[1]==1
                yield plus((1,{():1}),(1,m.X[0][0]),(-2,m.X[0][1]))
        else:
            name,s,j,v,norm=tag
            side=s^z['reverse']
            assert name=='short' and s in (0,1) and sum(x*x for x in v)==norm
            b,_=normalized_b(m.chart,side,1,j)
            P=scalar_form([m.X,m.Y][side],v)
            yield plus((1,{():up_rational(1-A(params[s])/b)}),(F(1,norm),P))


def exact_factor(raw,scales):
    scales=[F(float(x)) for x in scales]
    ints=[[round(F(str(t))*DEN) for t in line] for line in raw]
    L=fmpz_mat(ints)
    assert L.nrows()==len(scales)
    P=(L*L.transpose()).tolist()
    for i in range(len(P)):
        for j in range(i+1):
            val=F(int(P[i][j]),DEN**2)*scales[i]*scales[j]*(1+(i!=j))
            if val:yield i,j,val


def gram_subtract(res,m,polys,raw,scales,gate):
    for i,j,q in exact_factor(raw,scales):
        poly=times(polys[i],polys[j])
        if gate!={():1}:poly=times(poly,gate)
        for k,v in row(m,poly).items():res[k]-=q*v


def run(z, free_chart=False):
    ctx.prec=160
    marks=max(sum(x[0]==s for x in z['shells']) for s in range(4))
    lo,hi=z['shape']
    from matrix_sector import rate_supports
    supp=rate_supports(z.get('physical_sector'),z['sector'],lo,hi)
    p=PhysicalProblem(z['chart'],z['objective'],z['reverse'],lo,hi,marks,12,z['floors'],supports=supp,area_floor=z.get('area_floor',513/512),frame=z.get('frame',False),center_mode=z.get('center_mode'))
    m=p.M
    J=derivative(m)
    mom=exact_moments(m)
    R=Counter()
    for s,j,coeff in z['shells']:
        rank=s//2+1;K=4//rank
        raw=2*(s//2)+(s%2^z['reverse'])
        c=list(map(lambda x:F(str(x)),coeff))
        R[0]+=c[0]
        for k in range(1,K+1):
            for t,v in mom[raw,j,k].items():R[t]+=c[k]*v
        for k,coef in enumerate(c[K+1:]):
            for t,v in mom[raw,j,k+1].items():
                if not v:continue
                assert J[t] is not None
                for l,h in J[t].items():R[l]+=coef*v*h/(k+1)
    assert len(z['equality'])==len(m.eqs)
    # Identities constructs primitive integer rows before rank-revealing row selection.
    for a,erow in zip(z['equality'],m.eqs):
        for i in np.flatnonzero(erow):
            c=int(erow[i]);assert c==erow[i] and abs(c)<2**48
            R[int(i)]+=F(str(a))*c
    for a,rows in invariant_rows(m,z['spectral']):
        for k,v in rows.items():R[k]-=a*v
    yp=sample(m);block=0
    for polys,scales in character_grams(m,yp,describe=True):
        gram_subtract(R,m,polys,z['factors'][block],scales,{():1});block+=1
    local=[b for b in p.blocks if isinstance(b,PositiveBlock)]
    gc=list(gates(p,z)); assert len(local)==len(gc)
    mons=[{():1}]+[{(i,):1} for i in range(30)]
    for B,g,tag in zip(local,gc,p.gate_types):
        for ix,scales in local_grams(B,m,yp,describe=True):
            if not free_chart or tag[0] not in ('chart','trace'):
                gram_subtract(R,m,[mons[i] for i in ix],z['factors'][block],scales,g)
            block+=1
    assert block==len(z['factors'])
    mag=up_rational((4*A(F(str(hi)))/5).sqrt().exp()-1)
    if z.get('tight_moments'):
        from moment_sizes import bounds_for
        bounds=bounds_for(m,hi)
        loss=sum(abs(R[j])*bounds[j] for j in range(1,m.n))
    else:
        loss=sum(abs(R[j])*mag**len(m.keys[j]) for j in range(1,m.n))
    return dict(blocks=block,moments=m.n,free_chart=free_chart,entry_bound=str(mag),constant=str(R[0]),loss=str(loss),
                lower=str(R[0]-loss),residuals=[str(R[i]) for i in range(m.n)])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--free-chart',action='store_true')
    a=p.parse_args();r=run(json.loads(a.file.read_text()),a.free_chart);a.out.write_text(json.dumps(r)+'\n')
    print(r['blocks'],r['moments'],float(F(r['constant'])),float(F(r['loss'])),float(F(r['lower'])),flush=True)
