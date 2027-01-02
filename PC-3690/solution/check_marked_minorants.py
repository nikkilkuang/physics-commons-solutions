"""Certify scalar heat residual signs and finite global affine minorants."""
import argparse
from fractions import Fraction
import json
from pathlib import Path

import numpy as np
from flint import arb, arb_poly, ctx

from ambient import bounds
from certify import PI
from check_convex_heat import derivatives, sign_test
from marked_convex_heat import OUT
from verify_spectral import Functional, scaled


UNIT=2**25


def models(file):
    proposal=json.loads(file.read_text())
    record={k:v for k,v in proposal.items() if k not in ('lines','score','constant','coefficients')}
    source=file.with_name(file.stem+'_verified.json')
    for fraction in (1,.999,.995,.98,.95,.9,.8,.7,.5):
        record['coefficients']=[str(Fraction(str(fraction))*Fraction(str(z))) for z in proposal['coefficients']]
        record['multiplier_scale']=fraction
        source.write_text(json.dumps(record,indent=1)+'\n')
        raw=Functional(source)
        try:
            tests=[sign_test(raw,s,bounds((1+s//2)*PI)[0]) for s in range(4)]
        except ArithmeticError as err:
            print(file.stem,fraction,str(err)[:100],flush=True)
            continue
        record['positive']=tests
        record['constant']=str(raw.lower)
        break
    else:
        raise ArithmeticError('failed even after shrinking')
    ds=derivatives(raw)
    model=[]
    for s,lines in enumerate(proposal['lines']):
        p=1+s//2
        slopes={max(0,int(np.ceil(fraction*b*UNIT/p))) for r,w,y,b in lines}
        # Each entry is an envelope of R plus a linear term over [1,end].
        end=8 if p==1 else 5
        denom=512
        grid=np.arange(denom,denom*end+1)/denom
        v=np.empty(len(grid));sag=np.empty(len(grid)-1)
        poly=arb_poly(raw.apol[s])
        poly2=arb_poly(ds[2].apol[s])
        for i,t in enumerate(grid):
            x=p*PI*float(t)
            fp=(-x).exp()/arb(float(t))**(p-1)
            r=fp*(poly(x)+sum((u*scaled.__wrapped__(k,x) for k,u in raw.ker[s].items() if u),arb(0)))
            v[i]=bounds(r)[0]
            if i+1<len(grid):
                rr=arb(float(t)).union(arb(float(grid[i+1])))
                xx=p*PI*rr
                val=poly2(xx)
                for k,u in ds[2].ker[s].items():
                    if u:
                        xl,xh=bounds(xx)
                        val+=u*scaled(k,xl).union(scaled(k,xh))
                curvature=abs(val)*(-xx).exp()/rr**(p+1)
                sag[i]=bounds(curvature/(8*denom**2))[1]
        accepted=[]
        for beta in sorted(slopes):
            if not beta:continue
            d=p*beta/UNIT
            z=np.nextafter(v+np.nextafter(grid*d,-np.inf),-np.inf)
            minimum=np.nextafter(np.minimum(z[:-1],z[1:])-sag,-np.inf).min()
            alpha=min(int(np.floor(UNIT*minimum)),p*beta*end)
            if alpha>0:accepted.append([alpha,beta])
        accepted.append([0,0])
        model.append(accepted)
        print(raw.obj,s,'lines',len(accepted),'max sag',sag.max(),flush=True)
    record['supports']=model
    record['range_grid']=512
    source.write_text(json.dumps(record,indent=1)+'\n')
    return source,raw,model


def export(sources,target):
    target.mkdir(exist_ok=True,parents=True)
    tab=np.zeros((4,36*256+1,2,2),np.int64)
    base=[];refs=[]
    for o,file in enumerate(sources):
        source,raw,lines=models(file)
        assert raw.obj==('Wilson' if o else 'E3')
        refs.append(str(source.resolve().relative_to(OUT)))
        base.append(bounds(raw.lower-arb('26.231529092' if o else '68.831070127'))[0])
        for s,row in enumerate(lines):
            p=1+s//2
            pairs=np.asarray(row,np.int64)
            i=np.arange(256//p,36*256+1)
            t=np.maximum(1,i/256)**(1/p)
            pick=np.argmax(pairs[:,0]-p*t[:,None]*pairs[:,1],axis=1)
            tab[s,i,o]=pairs[pick]
    (target/'sources.json').write_text(json.dumps(refs)+'\n')
    (target/'base.txt').write_text(' '.join(repr(float(z)) for z in base)+'\n')
    with (target/'table.txt').open('w') as f:
        print(256,36,UNIT,2**18,file=f)
        np.savetxt(f,tab.reshape(-1,4),fmt='%d')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('third',type=Path);p.add_argument('wilson',type=Path);p.add_argument('target',type=Path)
    a=p.parse_args();ctx.prec=156
    export([a.third,a.wilson],a.target)
