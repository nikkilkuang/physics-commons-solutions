"""Verify convex residuals on half-lines and export their directed finite supporting lines."""
import argparse
from copy import copy
from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

from certify import PI
from marked_convex_heat import OUT
from verify_spectral import A, Functional, scaled


def derivatives(raw):
    result=[raw]
    for order in range(2):
        old=result[-1];new=copy(old);ps=[];ks=[]
        for s,poly in enumerate(old.pol):
            m=s//2
            q=[Fraction(0)]*(len(poly)+1)
            for j,v in enumerate(poly):
                q[j]+=(m+order-j)*v
                q[j+1]+=v
            # The constant from differentiating each S_a has generally irrational coefficient.
            # Keep it separately, with the identical Taylor shift bounds.
            ks.append({t:(m+order+t)*v for t,v in old.ker[s].items()})
            ps.append(q)
        new.pol=ps;new.ker=ks;new.apol=[[A(v) for v in q] for q in ps]
        for s in range(4):
            offset=[x-A(y) for x,y in zip(old.apol[s],old.pol[s])]
            for j,v in enumerate(offset):
                new.apol[s][j]+=(s//2+order-j)*v
                new.apol[s][j+1]+=v
            new.apol[s][0]+=sum(old.ker[s].values(),arb(0))
        result.append(new)
    return result


def sign_test(view,s,left):
    from math import comb
    def shifted(t):
        p=view.apol[s]
        return [sum((p[j]*comb(j,h)*arb(t)**(j-h) for j in range(h,len(p))),arb(0)) for h in range(len(p))]
    for T in (32,48,64,96,128,256):
        a=shifted(T)
        ker=view.ker[s]
        if all(v>=0 for v in a[1:]) and a[0]+sum(c*scaled(k,T) for k,c in ker.items() if c<0)>0:break
    else:raise ArithmeticError(('tail',s))
    work=[(float(left),float(T))]
    cells=0;least=1e300;small=T
    while work:
        l,h=work.pop();test=view.residual_lower(s,l,h)
        if test>0:
            cells+=1;least=min(least,float(test.lower()));small=min(small,h-l)
            continue
        if h-l<1e-10:raise ArithmeticError(('finite',s,l,h,str(test)))
        m=(h+l)*.5;work.extend(((l,m),(m,h)))
    return dict(cells=cells,end=T,min_scaled=least,min_width=small)


def select(source):
    proposal=json.loads(source.read_text())
    for scale in (1.,.999,.995,.98,.95,.9,.8):
        dest=OUT/(source.stem+'_certified.json')
        raw={k:v for k,v in proposal.items() if k not in ('coefficients','lower_proposal')}
        raw['scale']=scale
        raw['coefficients']=[str(Fraction(str(v))*Fraction(str(scale))) for v in proposal['coefficients']]
        dest.write_text(json.dumps(raw,indent=1)+'\n')
        func=Functional(dest);ds=derivatives(func);tests=[]
        try:
            for order,t in enumerate(ds):
                for s in range(4):
                    left=float(((1+s//2)*PI*arb(proposal['minimum'])).lower())
                    left=np.nextafter(left,-np.inf)
                    tests.append(dict(order=order,slot=s,**sign_test(t,s,left)))
        except ArithmeticError as e:
            print(source.stem,scale,str(e)[:114],flush=True)
            continue
        raw['signs']=tests;raw['constant']=str(func.lower)
        dest.write_text(json.dumps(raw,indent=1)+'\n')
        return dest,ds
    raise ArithmeticError(('convex fit',source))


def radial(view,s,x):
    q=arb(0)
    for t in reversed(view.apol[s]):q=q*x+t
    return q+sum((a*scaled.__wrapped__(k,x) for k,a in view.ker[s].items() if a),arb(0))


def knots(models,where):
    den,cap,unit=256,36,2**25
    table=np.zeros((4,cap*den+1,2,2),np.int64)
    for s in range(4):
        p=1+s//2
        for j in range(den//p,cap*den+1):
            # At norm knots below the range, the tangent at the first admissible point is valid.
            t=arb(max(j,den))/den
            if p==2:t=t.sqrt()
            x=p*PI*t;w=(-x).exp()/t**(p-1)
            for o,ds in enumerate(models):
                k0=radial(ds[0],s,x);k1=radial(ds[1],s,x)
                assert k0>0 and k1>0
                a=(unit*w*(k0+k1)).lower().floor().unique_fmpz()
                b=(unit*w*k1/(p*t)).upper().ceil().unique_fmpz()
                table[s,j,o]=int(a),int(b)
    with (where/'table.txt').open('w') as fp:
        print(den,cap,unit,2**18,file=fp);np.savetxt(fp,table.reshape(-1,4),fmt='%d')
    print('knots',len(table.reshape(-1,2)),int(table.max()),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('sources',type=Path,nargs='+')
    p.add_argument('--export',type=Path)
    a=p.parse_args();ctx.prec=164;certs=[];models=[]
    for s in a.sources:
        dest,ds=select(s)
        print(dest.name,str(ds[0].lower),flush=True)
        certs.append(dest);models.append(ds)
    if a.export:
        assert [m[0].obj for m in models]==['E3','Wilson']
        a.export.mkdir(exist_ok=True,parents=True)
        refs=[arb('68.831070127'),arb('26.231529092')]
        intercepts=[float(np.nextafter(float((s[0].lower-v).lower()),-np.inf)) for s,v in zip(models,refs)]
        (a.export/'base.txt').write_text(' '.join(map(repr,intercepts))+'\n')
        knots(models,a.export)
        (a.export/'sources.json').write_text(json.dumps([t.name for t in certs])+'\n')
