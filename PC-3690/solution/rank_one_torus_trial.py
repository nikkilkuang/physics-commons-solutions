"""Test a positive interpolation bound for the four shear phases."""
import argparse
import json
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy.fft import fftn

from flat_support import DATA,REF
from shear_rank_one import coefficients


def lower_grid(v,c,T,F0,N,K):
    # A positive kernel on the torus reproduces the selected frequencies
    # from the uniform grid after division by its autocorrelations.
    width=N-K-1
    take=np.max(np.abs(v),axis=1)<=K
    v,c=v[take],c[take]
    j=np.arange(1,width+2)
    w=np.sqrt(2/(width+2))*np.sin(np.pi*j/(width+2))
    rho=np.correlate(w,w,'full')[width:]
    assert width>=K and np.all(rho>0)
    coeff=c/rho[np.abs(v)].prod(axis=1)[:,None]
    minima=[]
    for o in (0,1):
        grid=np.zeros((N,)*4)
        np.add.at(grid,tuple((v%N).T),coeff[:,o]/2)
        np.add.at(grid,tuple((-v%N).T),coeff[:,o]/2)
        minima.append(float(fftn(grid,workers=1).real.min()))
    return dict(N=N,K=K,frequencies=len(v),squared_window_width=width,
                lower=(2*T-F0+c.sum(axis=0)+minima).tolist())


def run(file,ns):
    z=json.loads(file.read_text())
    start=perf_counter()
    v,c=coefficients(z['q'],np.array(z['G']),z['cut'])
    f0=np.array(z['at_zero'])
    # This pilot uses the measured truncated zero-mode mass. The proof path
    # requires an independent constant term and directed coefficient floors.
    t=f0-c.sum(axis=0);make=perf_counter()-start
    obs=np.array([q['lowest'] for q in z['objectives']])
    trials=[]
    for n in ns:
        for k in sorted({max(1,min(int(np.abs(v).max()),n//2-1)),min(3,n//2-1)}):
            timer=perf_counter();row=lower_grid(v,c,t,f0,n,k)
            row['seconds']=perf_counter()-timer
            row['shortfall']=(obs-np.array(row['lower'])).tolist()
            trials.append(row)
    return dict(name=z['name'],index=z['index'],scale=z['q'],make=make,observed=obs.tolist(),
                gap=(obs-REF).tolist(),lower_trials=trials)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--grid',type=int,nargs='+',default=[8,12,16,24])
    p.add_argument('--where',type=Path,default=DATA/'rank_one_shears')
    p.add_argument('--out',type=Path,default=DATA/'rank_one_torus_grid.json')
    a=p.parse_args();records=[]
    for f in sorted(a.where.glob('[0-9]*.json')):
        z=run(f,a.grid);records.append(z)
        print(z['name'],[(n,np.round(np.max([v['lower'] for v in z['lower_trials'] if v['N']==n],axis=0)-REF,4).tolist()) for n in a.grid],flush=True)
    a.out.write_text(json.dumps(records,indent=1)+'\n')
