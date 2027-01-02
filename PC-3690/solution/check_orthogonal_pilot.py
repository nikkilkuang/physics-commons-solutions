"""Diagnose the proposed double-mark Wilson functionals away from their fitting points."""
import argparse
import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy.special import eval_genlaguerre, gamma

from flat_support import DATA
from orthogonal_heat import Orthogonal, gram


def normalized_polys(z, degree, half_rank):
    return np.column_stack([eval_genlaguerre(j, half_rank-1, 2*z)*gamma(j+1)*gamma(half_rank)/gamma(j+half_rank) for j in range(degree+1)])


def ternary_test(q, r, seed=369032):
    rng = np.random.default_rng(seed)
    M = np.eye(3) + rng.uniform(-.18, .18, (3,3))
    M = M.T@M
    M *= (r/(q*np.linalg.det(M)))**(1/3)
    zz = np.array([z for z in product(range(-7,8),repeat=3) if any(z) and next(k for k in z if k)>0])
    sums = []
    for gram0, scale in [(M,(q/r)**(1/3)),(np.linalg.inv(M),(r/q)**(1/3))]:
        z = np.pi*scale*np.einsum('vi,ij,vj->v',zz,gram0,zz)
        sums.append(np.exp(-z)@normalized_polys(z,7,1.5))
    parity = (-1.)**np.arange(8)
    return np.max(abs(sums[0]-sums[1]*parity-(parity-1)/2))


def run(f, samples):
    a = f['args']; q,r = a['q'],a['r']
    M = Orthogonal(a['objective'],[q,r],a['heat'],a['der'],a['angular'],a['projection'],a['ternary'],a['area'])
    coeff = np.array(f['coeff'])[:len(M.rhs)]
    rng = np.random.default_rng(369032)
    results = []
    for s in (0,1):
        u,v = M.q[s],M.q[1-s]
        # Random locations throughout the admissible continuum and on its faces.
        worst = {}; overall = {}
        def take(label,features,coords,slot=0):
            if not len(features): return
            residual = features[:,-1]-features[:,:-1]@coeff
            index = int(np.argmin(residual)); value = residual[index]
            if label not in worst or value<worst[label]['residual']:
                worst[label]=dict(residual=float(value),point=[float(z[index]) for z in coords])
            scale=np.maximum(1.,abs(features[:,-1])+np.abs(features[:,:-1])@abs(coeff))
            overall[label]=min(overall.get(label,1.),float((residual/scale).min()))
        for off in range(0,samples,800):
            n=min(800,samples-off)
            tau=rng.random(n)*.5
            k=rng.integers(-5,6,n)
            tau[::9]=0;tau[1::9]=.5;k[::5]=0
            lower=np.maximum.reduce([u*(1-tau*tau),np.full(n,M.areas[s]**2/u),k*k/v])
            upper=max(M.vtail/np.pi,(M.ptail/(2*np.pi))**2/u)
            B=lower+rng.random(n)**2*(upper-lower)
            B[::4]=lower[::4]
            keep=lower<=upper
            b,t,h=B[keep],tau[keep],k[keep]
            take('fibre',M.fibre_kernel(s,b,t,h),(b,t,h))
            A=M.areas[s]+rng.random(n)**2*(M.ptail/(2*np.pi)-M.areas[s]);A[::7]=M.areas[s]
            bmin=u/(v*A*A);bhi=rng.random(n)*(1-bmin)+bmin
            bhi[::4]=0.;bhi[1::7]=bmin[1::7];bhi[2::7]=1.
            # Orthogonal axes impose ma+mb<=1 for vectors but allow all ma,mb for rank 2.
            # Here the geometric constraints above come from the actual plane annihilator.
            cap=1.-M.areas[1-s]**2/(u*A*A)
            ma=cap*rng.random(n); ma[::5]=0.;ma[1::5]=cap[1::5]
            keep=(cap>=0)&(bhi>=0)&(bhi<=1)
            A,ma,mb=A[keep],ma[keep],bhi[keep]
            take('planes',M.remaining_kernel(s,A,ma,mb),(A,ma,mb))
            for slot in (s,2+s):
                p=1+slot//2; lo=M.vtail if p==1 else M.ptail
                x=np.exp(rng.uniform(np.log(lo),np.log(700),n))
                aa=rng.random(n);bb=rng.random(n);aa[::5]=0.;bb[1::5]=1.
                zeros=np.zeros(n);flags=zeros.copy();flags[::3]=1.
                if p==1:
                    aa=np.minimum(aa,1.-bb)
                    bb[::3]=0.
                    features=M.pieces(slot,x,aa,bb,zeros,flags)
                else:
                    aa[::3]=1.
                    features=M.pieces(slot,x,aa,bb,flags,zeros)
                take('vector_tail' if p==1 else 'plane_tail',features,(x,aa,bb,flags))
        results.append(dict(worst=worst,relative=overall))
    return dict(q=q,r=r,ternary_identity_error=ternary_test(q,r),samples_per_side=samples,sides=results)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('name',nargs='+');p.add_argument('--samples',type=int,default=24000);p.add_argument('--out',type=Path);a=p.parse_args()
    rows={name:run(json.loads((DATA/(name+'.json')).read_text()),a.samples) for name in a.name}
    print(json.dumps(rows,indent=2),flush=True)
    if a.out:a.out.write_text(json.dumps(rows,indent=2)+'\n')
