"""Check the D ellipse masses from pair eigenphases and direct incomplete gamma sums."""
from fractions import Fraction as Q
from pathlib import Path
import json

from flint import arb, ctx

from ambient import bounds
from check_local_contour import exact, mass, quadratic_min

DIR = Path(__file__).resolve().parent / 'data/local_d_annuli'
SOURCE = DIR / 'blade_contour_2_1_3_2_48_44_14.json'


def minimum_abs(a, b):
    return Q(0) if a <= 0 <= b else min(abs(a), abs(b))


def run():
    doc = json.loads(SOURCE.read_text())
    bins, phases, diffs, grid = (doc[k] for k in ['bins','phases','diffs','grid'])
    A, B = exact(doc['a']), exact(doc['b'])
    assert A > 0 and 0 < B and B*(arb(4)/5).sqrt() < arb.pi()/2
    assert B*arb(2).sqrt() < arb.pi()
    result = {str(ob):[] for ob in (0,2)}
    ledgers = {1:0, 2:0}; discrepancies = []
    for k, rows in enumerate(doc['rows']):
        lo = arb.pi()*k/(2*bins); hi = arb.pi()*(k+1)/(2*bins)
        x = [A*hi.cos(), A*lo.cos()]; y = (B*hi.sin()).upper()
        for center in (0,2):
            total = arb(0)
            for rank, cert in enumerate(rows[center//2],1):
                phase = (arb(rank*(5-rank))/5).sqrt()
                b, c, d = [Q(cert.get(key,0),cert['den']) for key in ('b','c','d')]
                intercept = None; visited = 0
                for i in range(phases):
                    l,h = Q(2*i-phases,phases),Q(2*i+2-phases,phases)
                    near,far = minimum_abs(l,h),max(abs(l),abs(h))
                    cos_sum = (y*phase*exact(far)).cos().lower()
                    ex = [[(sgn*v*phase*exact(t)).exp().lower() for v in x for t in (l,h)] for sgn in (1,-1)]
                    for j in range(diffs if rank==2 else 1):
                        u,w = Q(j,diffs),Q(j+1,diffs)
                        if rank==2 and u*u+near*near>1: continue
                        if rank==1: product_cos=cos_sum
                        else:
                            wmax=min(exact(w),(1-exact(near)**2).sqrt().upper())
                            c0=(cos_sum+(y*arb(2).sqrt()*wmax).cos())/2
                            c1=(y*(arb(4)/5).sqrt()).cos()**2
                            product_cos=max(c0.lower(),c1.lower())
                        assert product_cos>0
                        added=arb(0)
                        for side in range(2):
                            raw=min(ex[side])*product_cos
                            idx=cert['indices'][visited][side]
                            if not raw>=arb(idx)/grid:
                                # Recompute a safe knot and charge its independent mass.
                                safe=int((raw*grid).lower().floor().unique_fmpz())
                                discrepancies.append([center,k,rank,i,j,side,idx,safe]); idx=safe
                            assert 0<idx<=10000
                            added+=mass(center,rank,side,idx,grid)
                        shift=quadratic_min(b,c,l,h)+exact(min(d*u*u,d*w*w))
                        bound=(added-shift).upper()
                        intercept=bound if intercept is None else max(intercept,bound)
                        visited+=1
                assert visited==len(cert['indices']); ledgers[rank]+=visited
                # The fitted dyadic coefficients are just proposals. Recompute its intercept.
                total+=intercept+exact((c+d)/4)
            result[str(center)].append(bounds(total)[1])
        if k%8==7: print(k+1,bins,mass.cache_info().currsize,flush=True)
    out=dict(ellipse=SOURCE.name,arcs=bins,mass_knots=mass.cache_info().currsize,
             cells=ledgers,adjusted=len(discrepancies),adjustments=discrepancies,values=result)
    (DIR/'blade_contour_independent.json').write_text(json.dumps(out,indent=1)+'\n')
    print(out['cells'],len(discrepancies),flush=True)


if __name__=='__main__':
    ctx.prec=150
    run()
