"""Cover the closed radial intervals between the checked degree-eight Gram endpoints."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json
from collections import Counter
from itertools import combinations_with_replacement

from flint import arb,ctx

from ambient import bounds
from check_curvature_annuli import integral,kernel_identity
from check_eighth_angular import endpoints,fq
from local_eighth_annuli import arc_bound,high_loss

DIR=Path(__file__).resolve().parent/'data/local_d_annuli'


def read(f):return json.loads(f.read_text())


def frobenius(k,center):
    axes=list(combinations_with_replacement(range(5),2))
    total=arb(0)
    for item in read(DIR.parent/f'radial_polynomial_{k}.json')['orbits']:
        key=item['key'];multiplicity=factorial(k)
        for count in Counter(key).values():multiplicity//=factorial(count)
        off=sum(axes[j][0]!=axes[j][1] for j in key)
        lo,hi=item['coeff'][center]
        total+=item['multiplicity']*(arb(lo).union(arb(hi)).abs_upper())**2/(multiplicity*2**off)
    return total.sqrt().upper()


def join():
    mu=Q(1,10);kernel_identity(10)
    ca=read(DIR/'blade_contour_2_1_3_2_48_44_14.json'); masses=read(DIR/'blade_contour_independent.json')
    assert masses['arcs']==ca['bins'] and (ca['a'],ca['b'])==('2','3/2')
    en=read(DIR/'eight_angular/endpoint_checks.json'); tail=read(DIR.parent/'radial_tensor_8.json')['omitted_mass']
    trace=read(DIR/'curvature_check_9_32.json')['radii']
    rows=[]
    for ob in (0,2):
        ks=sorted(endpoints(ob));assert Q(trace[str(ob)])==ks[0]
        ep={Q(v['radius']):v for v in en[str(ob)]};assert set(ep)==set(ks)
        powers={k:arb(read(DIR/f'operator_power_{k}.json')['upper'][str(ob)]) for k in range(4,11)}
        coarse={k:frobenius(k,ob) for k in range(4,9)}
        for l,h in zip(ks,ks[1:]):
            p=min(ep[l]['primary'],ep[h]['primary']);q=min(ep[l]['independent'],ep[h]['independent'])
            curvature={k:fq(h**(k-4)*(k-2)*(k-3)*(1-(k-1)*mu)/factorial(k-1)) for k in range(4,9)}
            factor=fq((h-l)**2/8)
            c1=factor*sum(powers[k]*v for k,v in curvature.items());c2=factor*sum(coarse[k]*v for k,v in curvature.items())
            sh1=high_loss(ob,h,mu)
            omitted=min((arb(v[1][ob])*sum(fq(k*(1-(k-1)*mu)*h**(k-2)/Q(R)**k) for k in range(4,11))).upper() for R,v in tail.items())
            sh2=omitted+sum(powers[k]*fq((1-(k-1)*mu)*h**(k-2)/factorial(k-1)) for k in (9,10))
            a1=arc_bound(ca,ob,l,h,mu,sub=4)
            a2=integral(masses['values'],ob,fq(l),fq(h),10,arb(2),fq(Q(3,2)),ca['bins'])
            u=bounds(arb(p)-c1-sh1-a1)[0];v=bounds(arb(q)-c2-sh2-a2)[0]
            row=dict(center=ob,l=str(l),h=str(h),primary=u,secondary=v,secant=[bounds(x)[1] for x in (c1,c2)],
                     finite_and_omitted=[bounds(x)[1] for x in (sh1,sh2)],contour=[bounds(x)[1] for x in (a1,a2)])
            print(row,flush=True);rows.append(row)
    z=dict(radii={str(ob):str(max(endpoints(ob))) for ob in (0,2)},bins=len(rows),
           minimum=min(min(row['primary'],row['secondary']) for row in rows),records=rows)
    assert z['minimum']>0,z['minimum']
    (DIR/'eighth_radial_join.json').write_text(json.dumps(z,indent=1)+'\n')


if __name__=='__main__':
    ctx.prec=170;join()
