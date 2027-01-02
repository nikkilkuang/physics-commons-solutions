"""Independent tests of the finite two-section bound and its integer spectrum enumeration."""
from itertools import combinations
import json
import numpy as np
from numba import njit
from flat_support import DATA
from spectral_bound import rel
from verify_spectral import Functional
from successive_bound import END, RD


@njit(cache=True)
def ordered(s, p, den):
    n = len(s)
    counts = np.zeros(n, np.int64)
    least = np.full(n, 1.e100)
    limit = 8 * den**5
    # Count backwards from the longest squared length. Bound each loop
    # separately by dividing out all length coordinates already assigned.
    for m in range(n):
        first = limit // (den + m)
        for l in range(min(m, first // den**3 - den) + 1):
            second = first // (den + l)
            for k in range(min(l, second // den**2 - den) + 1):
                third = second // (den + k)
                for j in range(min(k, third // den - den) + 1):
                    top = min(j, third // (den + j) - den)
                    for i in range(top + 1):
                        inds = (m, l, k, j, i)
                        total = 0.
                        for t in range(5):
                            total += s[inds[t]]
                            for u in range(t):
                                total += p[inds[t],inds[u]]
                        counts[i] += 1
                        least[i] = min(least[i],total)
    return counts,least


def residual(obj, c, slot, radii):
    rs = np.asarray(radii).ravel()
    mat, f, _ = rel((19,19),rs,slot,obj)
    return (f-mat@c)*np.exp(-np.pi*(1+(slot>=2))*rs)/(rs if slot>=2 else 1)


def check(obj,D=64,K=128):
    rng = np.random.default_rng(3690)
    src = DATA/('lower_E3_compact_19.json' if obj=='E3' else 'lower_Wilson_19.json')
    fun = Functional(src)
    c = np.array(list(map(float,fun.coeff)))
    folder = DATA/'successive'
    cond = []
    out = []
    for slot in (0,1):
        name=f'{obj}_base'
        raw=np.load(folder/f'pairs_{name}_{slot}_{D}_{K}.npz')
        for kind in (slot,slot+2):
            table=np.load(folder/f'ranges_{name}_{kind}.npy')
            a=table[0]
            # Reconstruct every maximum valid sparse-table span independently.
            for k,row in enumerate(table):
                for j in rng.integers(0,len(a)-2**k+1,96):
                    assert row[j] == min(a[j:j+2**k])
            ticks=np.arange((END-1)*RD)
            for frac in (0., .5, 1.):
                true=residual(obj,c,kind,1+(ticks+frac)/RD)
                assert np.all(true+3.e-12>=a[:-1])
        # Generate actual section sums at random endpoints and in bin interiors,
        # independently evaluating kernels through normalized Laguerre functions.
        n=len(raw['singles'])
        ii=rng.integers(n,size=512);jj=np.maximum(ii,rng.integers(n,size=512))
        av=1+(ii+rng.random(len(ii)))/D; bv=np.maximum(av,1+(jj+rng.random(len(jj)))/D)
        dot=av*rng.random(len(av))/2
        rows=np.sqrt(av*bv-dot**2)
        ok=rows>1
        av,bv,dot,rows,ii,jj=[x[ok] for x in (av,bv,dot,rows,ii,jj)]
        v=sum(residual(obj,c,slot,j*j*av) for j in range(1,5))
        assert np.all(v+1.e-11>=raw['singles'][ii])
        p=sum(sum(d for d in range(1,j+1) if j%d==0)*residual(obj,c,slot+2,j*rows) for j in range(1,5))
        for x in range(1,5):
            for y in range(1,5):
                for sign in (-1,1):
                    p+=residual(obj,c,slot,x*x*av+y*y*bv+sign*2*x*y*dot)
        assert np.all(p+1.e-10>=raw['pairs'][ii,jj])
        ct,lo=ordered(raw['singles'],raw['pairs'],D)
        assert np.all(ct==raw['counts'])
        gap=abs(lo[ct>0]-raw['conditional'][ct>0])
        assert max(gap)<1.e-11
        cond.append(raw['conditional'])
        out.append(dict(orientation=slot,count=int(ct.sum()),spectrum_discrepancy=float(max(gap)),
                        analytic_end_tests=2*3*(END-1)*RD,physical_sections=len(p)))
    rr=json.loads((folder/f'result_{obj}_base_{D}_{K}.json').read_text())
    z=min(float(fun.lower.mid())+u+v for i,u in enumerate(cond[0]) for j,v in enumerate(cond[1])
          if (D+i)*(D+j)<=2*D**2)
    assert abs(z-rr['bound'])<2.e-12
    return dict(objective=obj,orientations=out,bound=z)


if __name__=='__main__':
    rows=[check(obj) for obj in ('E3','Wilson')]
    print(json.dumps(rows,indent=2))
    (DATA/'successive'/'checks.json').write_text(json.dumps(rows,indent=2)+'\n')
