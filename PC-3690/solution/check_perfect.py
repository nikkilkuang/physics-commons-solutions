"""Independent counts, shell identities, and scalar-envelope checks for the perfect charts."""
import json
from fractions import Fraction
from math import isqrt
import numpy as np
import sympy as sp
from scipy.optimize import linprog
from scipy.linalg import eigvalsh
from certify import all_vectors,collect,lattices
from flat_support import DATA
from perfect_envelope import eigen_range,hull_value,RD
from successive_bound import END
from spectral_bound import rel


def alternate_counts(g):
    den=int(sp.ilcm(1,*[z.q for z in g]))
    c=g*den
    short=all_vectors(c,min(int(c[k,k]) for k in range(5)))
    mat=np.array(c,np.int64);qmin=int(((short@mat)*short).sum(axis=1).min())
    nd=(10*den)**2;nv=16*den
    cap=max(nv,(4*nd+qmin**2)//(4*qmin),isqrt(4*nd//3))
    v=all_vectors(c,cap)
    assert 25*int(abs(v).max())**2*int(abs(mat).max())<2**60
    assert 10*cap*cap<2**60
    a,b=collect(v,np.array([mat]),nv,nd)
    res=[]
    for j,z in enumerate([a[:,0],b[:,0]],1):
        assert np.all(z%6==0)
        res.append({Fraction(int(i),den**j):int(z[i]//6) for i in np.flatnonzero(z)})
    return res


def check():
    rows=json.loads((DATA/'perfect_shells.json').read_text())
    samples=[]
    rng=np.random.default_rng(3690)
    qcount=0
    for label,row in rows.items():
        P=sp.Matrix(row['matrix'])
        assert P.det()==sp.Rational(row['det'])
        for g,k in ((P,'perfect_shells'),(P.inv(),'inverse_shells')):
            ans=alternate_counts(g)
            for p,tab in enumerate(row[k]):
                expect={Fraction(i,j):n for i,j,n in tab}
                assert expect==ans[p]
                qcount+=len(expect)
        # Use a non-diagonal SPD matrix expressed as a positive sum of perfect rays.
        den=int(sp.ilcm(1,*[z.q for z in P]))
        z=all_vectors(P*den,den);C=np.asarray(P,float)
        for _ in range(8):
            w=rng.uniform(.05,3.,len(z))
            H=z.T@(w[:,None]*z);H/=np.linalg.det(H)**.2
            G=np.linalg.inv(H)
            # min of this explicit list is just an upper bound on q_G. The
            # trace argument already holds for this upper bound by its proof.
            q=float(np.min(((z@G)*z).sum(axis=1)))
            assert np.trace(C@H)<=5/q+1.e-12
            eigen=eigvalsh(H,np.linalg.inv(C))
            for rank in (1,2,3,4):
                lo,hi=eigen_range(row['det'],q-1.e-12,rank)
                assert lo<=np.prod(eigen[:rank]) and hi>=np.prod(eigen[-rank:])
            samples.append(list(eigen))
    tests=0;near=0.
    for obj in ('E3','Wilson'):
        for slot in range(4):
            vals=np.load(DATA/'successive'/f'ranges_{obj}_base_{slot}.npy')[0];r=1+(slot>=2)
            for j in range(24):
                lo=rng.uniform(1.01,3.);hi=lo+rng.uniform(.05,1.5)
                mean=rng.uniform(lo**r,hi**r)
                a=int(np.floor((lo-1)*RD));b=int(np.floor((hi-1)*RD))
                x=(1+np.arange(a,b+1)/RD)**r
                # Dual two-variable LP with the radius grid quoted in physical units.
                A=np.column_stack([np.ones(len(x)),x-mean])
                lp=linprog([-1.,0.],A_ub=A,b_ub=vals[a:b+1],bounds=[(None,None),(None,0.)],method='highs',
                           options=dict(primal_feasibility_tolerance=1.e-10,dual_feasibility_tolerance=1.e-10))
                cert=hull_value(vals,lo,hi,mean,r,RD)
                assert lp.success and lp.x[0]>=cert-3.e-9
                near=max(near,abs(lp.x[0]-cert));tests+=1
    records={}
    for obj,low in (('E3',69),('Wilson',71)):
        info=json.loads((DATA/f'perfect_bounds_{obj}_1.json').read_text())
        boxes={(a,b) for a,b,m in info['results']}
        # Derive the allowed integer bin range using the Hermite inequality itself.
        hi=max(k for k in range(64,128) if k**5<=8*64**5)
        expected={(i-64,j-64) for i in range(low,hi+1) for j in range(low,hi+1) if i*j<=2*64**2}
        assert boxes==expected
        threshold,arg=min((v,[i,j,k]) for i,j,mm in info['results'] for k,v in mm.items())
        assert all(set(mm)=={a+'/'+b for a in rows for b in rows} for i,j,mm in info['results'])
        records[obj]=dict(boxes=len(boxes),bound=threshold,arg=arg)
    out=dict(complete_shell_counts=qcount,test_cone_forms=len(samples),alternative_LPs=tests,
             largest_LP_difference=near,results=records)
    (DATA/'perfect_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out,flush=True)


if __name__=='__main__':check()
