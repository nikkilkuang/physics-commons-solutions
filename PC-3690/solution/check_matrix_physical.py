"""Independent checks of shell differentiation, spectral expansion, and attainable shape traces."""
import argparse
import json
from fractions import Fraction as F
from itertools import combinations
from math import prod
from pathlib import Path

import numpy as np
import sympy as sp
from flint import arb,ctx
from matrix_relax import ChartMoments
from matrix_shells import charges,ext
from matrix_moment_bound import derivative,exact_moments,invariant_rows
from matrix_spectrum_bound import laurent
from ambient import bounds
from verify_spectral import A
from flat_support import DATA


def moment_test(z):
    m=ChartMoments('D5');mm=exact_moments(m);jac=derivative(m)
    # Rational determinant-one basis of a genuinely nondiagonal and nonsymmetric deformation.
    V=sp.eye(5)
    for i,j,v in [(0,1,F(1,4)),(3,0,F(-1,5)),(3,4,F(1,3)),(1,2,F(-1,6)),(4,2,F(2,9))]:
        V[:,j]+=sp.Rational(v)*V[:,i]
    H=V.T*V;G=H.inv()
    U=[np.array(v-sp.eye(5),dtype=object) for v in (H,G)]
    C=(H.trace()-G.trace())/5
    D=[np.array(v*v-sp.eye(5)+(2*s-1)*C*v,dtype=object) for s,v in enumerate([H,G])]
    x=[F(T[i,j]) for T in U for i,j in m.coord]
    means=[F(0) for key in m.keys]
    for key,index in m.tag.items():means[index]+=prod(x[i] for i in key)
    means=[v/n for v,n in zip(means,m.groups)]
    def value(P):return sum(c*means[j] for j,c in P.items())
    pairs=list(combinations(range(5),2))
    every=0
    for side,L in enumerate([H,G]):
        U1,Q2=charges('D5',side,12)
        for rank,cc in enumerate([U1,Q2],1):
            if rank==1:W=np.array(L,dtype=object);DD=D[side]
            else:
                W=np.array([[L[i,k]*L[j,l]-L[i,l]*L[j,k] for k,l in pairs] for i,j in pairs],object)
                J=D[side]
                DD=np.array([[J[i,k]*L[j,l]+L[i,k]*J[j,l]-J[i,l]*L[j,k]-L[i,l]*J[j,k] for k,l in pairs] for i,j in pairs],object)
            def intmat(R):
                den=int(sp.ilcm(*[sp.denom(c) for c in R.ravel()]))
                return np.array([[int(den*t) for t in row] for row in R],dtype=object),den
            wm,wd=intmat(W);dm,dd=intmat(DD)
            for j,(cloud,wt,norm) in enumerate(cc):
                v=cloud.astype(object);n=int(wt.sum())
                q=(v*(v@wm)).sum(axis=1)-norm*wd;dq=(v*(v@dm)).sum(axis=1)
                for k in range(1,4//rank+1):
                    tab=mm[2*(rank-1)+side,j,k]
                    true=F(int(sum(wt.astype(object)*q**k)),n*(norm*wd)**k)
                    assert true==value(tab)
                    every+=1
                    if k*rank<4:
                        rate=F(int(k*sum(wt.astype(object)*dq*q**(k-1))),n*(norm*dd)*(norm*wd)**(k-1))
                        alt=sum(t*value(jac[h]) for h,t in tab.items() if t)
                        assert rate==alt
                        every+=1
    for row in m.eqs:
        assert sum(int(c)*v for c,v in zip(row,means))==0
    # Independently take matrix traces without passing through eigenvalues or the elementary invariants.
    trs=[F((t**k).trace()) for t in (H-sp.eye(5),G-sp.eye(5)) for k in range(1,5)]
    for (keys,c),(_,row) in zip(z['spectral'],invariant_rows(m,z['spectral'])):
        assert prod(trs[i] for i in keys)==value(row)
    return every,len(m.eqs),len(z['spectral'])


def spectrum_test(z):
    r=[F(5,7),F(11,13),F(16,15),F(9,8)];rr=r+[1/prod(r)]
    power=[sum(((val if side==0 else 1/val)-1)**k for val in rr) for side in [0,1] for k in range(1,5)]
    direct=sum(F(str(v))*prod(power[i] for i in tag) for tag,v in z['spectral'])
    P=laurent(z['spectral'],F(0))
    alt=sum(P[tag]*prod(r[i]**(j-4) for i,j in enumerate(tag)) for tag in np.ndindex(P.shape) if P[tag])
    assert alt==direct
    return len(z['spectral'])


def geometry(shape=F(17,25),rad=F(3,8)):
    ctx.prec=176
    ds=[];aa=[]
    for k in range(1,5):
        def mean(t):
            return (k*(-(5-k)*t/5).exp()+(5-k)*(k*t/5).exp())/5
        def fun(t):return (mean(t)+mean(-t)-2)*5
        l=F(0);h=F(4)
        assert fun(A(h))>A(shape)>fun(A(l))
        for step in range(72):
            t=(l+h)/2
            if fun(A(t))<A(shape):l=t
            elif fun(A(t))>A(shape):h=t
            else:break
        ds.append(bounds(arb(8).root(5)/mean(A(l)))[1])
        a=A(rad)*(arb(5-k)/(5*k)).sqrt();b=A(rad)*(arb(k)/(5*(5-k))).sqrt()
        aa.append(bounds((arb(512)/81).root(5)*5/(k*(-a).exp()+(5-k)*b.exp()))[1])
    return ds,aa


def census():
    charts=DATA/'matrix_survey';dest=charts/'certified';pilot=DATA/'matrix_pilot';res={}
    spec_checks=0
    sides={}
    for obj in ['Wilson','E3']:
        target=F('26.231529092' if obj=='Wilson' else '68.831070127')
        for rev in (0,1):
            end=F(81,256);kept=[]
            for a,b in [('.316','.38'),('.38','.46'),('.46','.53'),('.53','.6'),('.6','.68')]:
                tag=f'D5_{obj}_{rev}_{float(a):g}_{float(b):g}_dual'
                zpath=charts/(tag+'.json')
                if obj=='Wilson' and rev==0 and a=='.6':
                    zpath=pilot/'d_raw_dual.json'
                    S=json.loads((pilot/'d_spectral_barrier.json').read_text())
                    R=json.loads((pilot/'d_scalar.json').read_text())
                    M=json.loads((pilot/'d_moment.json').read_text())
                else:
                    full=json.loads((dest/(tag+'_all.json')).read_text())
                    assert full['witness']==zpath.name
                    S=next(S for fn in sorted(dest.glob(tag+'_spectrum_*.json')) if not (S:=json.loads(fn.read_text()))['open'] and S['lower']==full['spectral_lower'])
                    R=json.loads((dest/(tag+'_scalar.json')).read_text())
                    M=json.loads((dest/(tag+'_moment.json')).read_text())
                z=json.loads(zpath.read_text());spec_checks+=spectrum_test(z)
                assert z['chart']=='D5' and z['objective']==obj and z['reverse']==rev and not z['sector']
                assert [F(str(x)) for x in z['shape']]==[F(a),F(b)] and F(a)<=end
                assert all(F(str(q))==F(75 if obj=='Wilson' else 74,64) for q in z['floors'])
                assert len(R['tails'])==4 and all(len(t)==2 and all(len(v)==2 and v[1]>0 for v in t) for t in R['tails'])
                assert S['open']==0 and S['nodes']==2*(S['positive']+S['outside'])-1 and S['depth']<=39
                assert F(M['lower'])==F(M['constant'])-F(M['loss'])
                assert F(float(R['lower']))<=sum(F(float(t['lower'])) for t in R['shells'])
                lower=F(float(R['base'][0]))+F(M['lower'])+F(S['lower'])+F(float(R['lower']))
                assert lower>target
                kept.append(dict(record=str(zpath.relative_to(DATA)),value=bounds(A(lower))[0],nodes=S['nodes']))
                end=F(b)
            res[f'{obj}_{rev}']=kept
            reach=F(0)
            for lo,hi in [(0,2),(2,4),(4,6)]:
                fn=f'A5plus2_{obj}_{rev}_{lo}_{hi}_16_0.json'
                rec=json.loads((DATA/'annular'/'outward'/fn).read_text())
                inp=json.loads((DATA/'annular'/'proposals'/fn).read_text())
                assert inp['objective']==obj and inp['chart']=='A5plus2' and inp['reverse']==rev and inp['sense']=='energy' and not inp.get('spectral_cell')
                assert rec['source']==fn and rec['annulus']==inp['annulus']
                assert all(F(str(t))==F(e,16) for t,e in zip(inp['annulus'],(lo,hi)))
                assert F(lo,16)==reach and F(float(rec['lower']))>target
                reach=F(hi,16)
            sides[f'{obj}_{rev}']=str(reach)
    ds,aa=geometry()
    return dict(D_bands=res,extension_radius=sides,spectral_checks=spec_checks,
                D_systole_caps=ds,extension_systole_caps=aa,direct_moment_tests=moment_test(json.loads((pilot/'d_raw_dual.json').read_text())))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=DATA/'matrix_census.json')
    a=p.parse_args();r=census();a.out.write_text(json.dumps(r)+'\n')
    print(r['D_systole_caps'],r['extension_systole_caps'],r['direct_moment_tests'],r['spectral_checks'],flush=True)
