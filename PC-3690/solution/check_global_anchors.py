"""Recompute both D comparison levels by Plücker enumeration and upper incomplete gamma."""
import json
from pathlib import Path

import numpy as np
import sympy as sp
from flint import arb,ctx

from ambient import am,bounds
from box_charges import enumerate_box
from certify import CFP,PI,X2,X4,X5,XI2DER
from ewald import compound
from tail_bounds import split_upper

DATA=Path(__file__).resolve().parent/'data'


def j(s,x):
    return x.gamma_upper(arb(s))/x**arb(s)


def lattice(g,vc,rc):
    scale=arb(int(round(np.linalg.det(g))))**(-arb(1)/5)
    assert int(round(np.linalg.det(g)))==sp.Matrix(g).det()
    U,packet=enumerate_box(am(g)*scale,vc,rc)
    sectors=[]
    for k,(q,w) in enumerate(packet,1):
        a=U.T@g@U
        a=a if k==1 else compound(a)
        assert q.shape[1]**2*int(np.max(abs(q)))**2*int(np.max(abs(a)))<2**60
        norm=((q@a)*q).sum(axis=1);assert np.all(norm>0) and int(w.max())*len(w)<2**50
        histogram=np.bincount(norm,weights=w).astype(np.int64)
        assert histogram.sum()==w.sum()
        sectors.append([(int(i)*scale**k,int(histogram[i])) for i in np.flatnonzero(histogram)])
    return sectors


def run(vc=20,rc=9.5):
    ctx.prec=192
    prior=json.loads((DATA/'certificates.json').read_text())['forms']
    # The integral dual is the adjugate, which has the reciprocal normalized metric.
    g=np.array(prior['D5']['shells'][0]['gram'],dtype=np.int64)
    gs=[g,np.array(sp.Matrix(g).adjugate(),dtype=np.int64)]
    chart=[lattice(m,vc,rc) for m in gs]
    mass=[sum((int(w)/q**3 for sectors in chart for q,w in sectors[p]),arb(0)) for p in (0,1)]
    v,a=split_upper(*mass,vc,rc)
    out={}
    for ind,label in enumerate(('D5','D5dual')):
        off1=-arb(1)/5-CFP
        off3=-arb(5)/8-X2*(arb(1)/5+CFP)-XI2DER
        for du in (0,1):
            vectors,planes=chart[du^ind]
            for q,w in vectors:
                x=PI*q
                off1+=w*j(0 if du else 2.5,x)
                u,b=j(1,x),j(1.5,x)
                off3+=w*((b-u/4) if du else (u-b/4))
            for q,w in planes:
                r=q.sqrt()
                off3+=2*w*j(4 if du else -1,2*PI*r)/r
        e1=(off1+arb(0,v.upper()))/X5
        e3=(off3+arb(0,(arb(5)*v/4+a).upper()))/(X4*X5)
        W=arb(5).zeta()*(e1+PI*e3/15)
        vals={'E1':e1,'E3':e3,'Wilson':W}
        for k,u in vals.items():
            assert u.overlaps(arb(prior[label][k][0])) and u.rad()<arb('1e-13')
        out[label]={k:str(z) for k,z in vals.items()}
    E=arb(out['D5dual']['E3']);W=arb(out['D5']['Wilson'])
    assert E<arb('68.831070127') and W<arb('26.231529092')
    assert E<arb(out['D5']['E3']) and W<arb(out['D5dual']['Wilson'])
    result=dict(vector=vc,area=rc,unoriented_masses=[[sum(w for _,w in s) for s in c] for c in chart],
                levels=out,absolute_bare_tail=[str(v),str(a)])
    (DATA/'marked_tree/comparison_anchors.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result,flush=True)


if __name__=='__main__':run()
