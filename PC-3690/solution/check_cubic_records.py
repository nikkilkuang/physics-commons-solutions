"""Coverage, matrix identities and independent numerical checks for the two shear results."""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
import sympy as sp
from flint import arb,ctx

from cubic_audit import a,bk
from cubic_certificate import chi,chi_moments,section
from cubic_audit import sector
from flat_support import DATA


def main():
    ctx.prec=256
    summary=[]
    for dual,tag in [(False,''),(True,'dual_')]:
        for tail in ('','_audit'):
            name=f'cubic_{tag}bands{tail}.json'
            r=json.loads((DATA/name).read_text());at=Q(11,8)
            k='lower' if tail else 'derivative_lower'
            worst=[1.,1.]
            for rec in r['records']:
                lo,hi=map(Q,rec['beta'])
                assert lo==at and lo<hi;at=hi
                assert (r['radius']=='1/2048' if tail else rec['radius']=='1/2048')
                worst=[min(w,row[k]) for w,row in zip(worst,rec['results'],strict=True)]
            assert at==Q(5,3) and min(worst)>.001 and r['dual']==dual
            summary.append([name,len(r['records']),*worst])
    beta=arb(2)**(arb(3)/5)
    radius=max(abs((a(Q(v))/beta).log()).upper() for v in ('11/8','5/3'))*(arb(10)/3).sqrt()+arb(5).sqrt()/2048
    assert radius<arb(51)/256 and arb(5).sqrt()/512<arb(51)/256
    e=sp.eye(5)
    V=sp.Matrix.hstack(e[:,0]+e[:,1],e[:,0]-e[:,1],*[e[:,0]+e[:,i] for i in (2,3,4)])
    N=sp.eye(5);N[:2,2:]=sp.ones(2,3)/2
    assert abs(V.det())==2 and V.T*V==N.T*sp.diag(2,2,1,1,1)*N
    t,s=sp.symbols('t s',real=True);h=sp.sqrt(1+t*t)
    f=sp.diff(t*sp.exp(-s*h)/h,t)
    assert sp.simplify(f-(h**-3+s/h**2-s)*sp.exp(-s*h))==0
    xx,yy=sp.symbols('x y',positive=True);z=xx+yy
    dg=sp.diff(z*sp.besselk(1,z)+xx*yy*sp.besselk(0,z),xx)
    assert sp.simplify(sp.expand_func(dg+xx*sp.besselk(0,z)+xx*yy*sp.besselk(1,z)))==0
    for ax in [(0,0,1),(0,1,3),(1,2,3)]:
        for p in (3,4):
            assert section(ax,p).overlaps(sector(ax,p))
    for x,y in ((4.4,4.4),(2.45,8.5),(1.25,9.75)):
        h=chi(arb(x),arb(y),24);v=chi_moments(arb(x),arb(y))
        assert h.overlaps(v)
    for z in (1.2,3,5,21,41):
        for j in (0,1):assert bk(j,arb(z)).contains(arb(z).bessel_k(j))
    rec={'covers':summary,'all_half_distance_upper':str(radius.upper()),'area_transform':'exact','D_frame':V.tolist()}
    rec['D_frame']=[[int(v) for v in row] for row in rec['D_frame']]
    print(summary,str(radius))
    (DATA/'cubic_records_check.json').write_text(json.dumps(rec,indent=2)+'\n')


if __name__=='__main__':main()
