"""Independent scalar and small-grid checks for the normalized gap integration."""
import json
from itertools import combinations, product

import numpy as np
import sympy as sp
from scipy.special import gamma,zeta

from flag_measure import preparation, run, pair_factor, DATA, SDEN, TDEN, TMIN
from flag_functionals import fixed
from flat_support import REF
from flint import arb
from spectral_bound import rel
from verify_spectral import Functional


def arc(u,v,a,b):
    radii=[np.sqrt(max(0.,1-np.exp(-a-b)-np.exp(-a)*w*w)) for w in (v,1-v)]
    if max(radii)>=.5:return 0.
    seg=[]
    for center,rad in zip([0.,u],radii):
        for n in (-1,0,1):
            l=max(-.5,center+n-rad);r=min(.5,center+n+rad)
            if r>l:seg.append((l,r))
    right=-.5;loss=0.
    for l,r in sorted(seg):
        loss+=max(0.,r-max(l,right));right=max(right,r)
    return 1-loss


def main():
    n=5
    C=sp.Matrix(4,4,lambda i,j:sp.Rational(min(i+1,j+1)*5-(i+1)*(j+1),5))
    L=sp.Matrix.vstack(C[0,:],*(C[j,:]-C[j-1,:] for j in range(1,4)),-C[-1,:])
    assert L[:4,:].det()==sp.Rational(1,5)
    assert (sp.Matrix([2,1,0,-1,-2]).T*L)==sp.Matrix([[2,3,3,2]])
    assert sp.Matrix.vstack(*(L[j,:]-L[j+1,:] for j in range(4)))==sp.eye(4)
    assert sp.Matrix.ones(1,5)*L==sp.zeros(1,4)
    grid=32;info=run(grid,1)
    left,right,_,_,weight,arcs,bins,planes,base,norm=preparation(grid)
    h=np.log(np.array([4/3,2,4,8]));coef=np.asarray(C,float)
    counts=np.zeros(3,dtype=np.int64);mass=np.zeros((3,),dtype=np.longdouble)
    zz=np.array(list(product(range(left,right),repeat=3)))
    for low0 in range(left,right):
        cells=np.column_stack([np.full(len(zz),low0),zz])
        valid=np.ones(len(zz),bool)
        for p in range(2,6):
            for j in range(6-p):
                value=cells[:,j:j+p-1]@np.arange(p-1,0,-1)
                valid&=value<=np.ceil(h[p-2]*grid)
        upper=((cells+1)@np.asarray(5*C,dtype=np.int64))
        valid&=np.all(upper>np.floor(5*grid*2*np.log(513/512)),axis=1)
        cells=cells[valid];upper=upper[valid]
        di=(upper*SDEN+5*grid-1)//(5*grid)
        a,b,c,d=(cells-left).T
        m=(weight[0,a]*weight[1,b]*weight[1,c]*weight[0,d]*arcs[a,b]*arcs[b,c]*arcs[c,d]*norm)
        counts[2]+=len(m);mass[2]+=np.sum(m,dtype=np.longdouble)
        for o in range(2):
            possible=np.ones(len(m),bool)
            for j in range(2):
                i1=(cells[:,0]*TDEN)//grid-int(TMIN*TDEN);i4=(cells[:,3]*TDEN)//grid-int(TMIN*TDEN)
                val=(base[o,j]+bins[o,j,0,di[:,0],i1]+bins[o,j,1,di[:,3],i4]
                     +planes[o,j,0,di[:,1]]+planes[o,j,1,di[:,2]])
                possible &= val<REF[o]
            counts[o]+=possible.sum();mass[o]+=np.sum(m[possible],dtype=np.longdouble)
    assert np.all(counts==info['counts'][1:])
    assert max(abs(mass-info['volume_upper']))<1e-12
    rng=np.random.default_rng(3690);arcgap=1.;resgap=1.e50
    for _ in range(64):
        a,c=rng.uniform(-.44,np.log(4/3),2);wa,wb=rng.uniform(.001,.016,2)
        cap=pair_factor(arb(a-wa),arb(a),arb(c-wb),arb(c))
        u0=np.sqrt(max(0.,1-np.exp(-a)));v0=np.sqrt(max(0.,1-np.exp(-c)))
        test=np.mean([arc(u0,v0+(.5-v0)*(j+.5)/300,a,c) for j in range(300)])
        assert cap+1e-6>=test
        arcgap=min(arcgap,cap-test)
    for ob,name in enumerate(('E3','Wilson')):
        paths=['lower_E3_compact_19.json' if name=='E3' else 'lower_Wilson_19.json','stable_functionals/'+name+'.json']
        for j,path in enumerate(paths):
            f=Functional(DATA/path);co=np.array([float(p) for p in f.coeff])
            deg=len(co)//2-1
            for du in (0,1):
                for _ in range(32):
                    q=rng.uniform(1.04,1.55);t=rng.uniform(-.3,np.log(4/3))
                    v=rng.uniform(np.sqrt(max(0,1-np.exp(-t))),.5)
                    idx=int(np.ceil(np.log(q)*SDEN));it=int(np.floor((t-TMIN)*TDEN))
                    slot,r,w=fixed((q,t,v),du)[0]
                    a,k,_=rel((deg,deg),r,slot,name)
                    direct=((k-a@co)*np.exp(-np.pi*r))@w
                    val=bins[ob,j,du,idx,it]
                    assert direct>=val-1e-11
                    resgap=min(resgap,direct-val)
    vol=np.prod([np.pi**(-v/2)*gamma(v/2)*zeta(v,1) for v in range(2,6)])
    record=dict(grid=grid,counts=list(map(int,counts)),volume=list(map(float,mass)),total_Haar=vol,
                half_plane_volume=float(np.pi/6),least_arc_slack=arcgap,least_spectral_slack=resgap)
    (DATA/'flag_measure_check.json').write_text(json.dumps(record,indent=2)+'\n')
    print(record)


if __name__=='__main__':main()
