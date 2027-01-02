"""Traverse both polynomial bases, sharing their physical samples on identical rectangles."""
from argparse import ArgumentParser
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from pathlib import Path
from time import perf_counter

import numpy as np
from numba import njit

from critical_three_cover import read
from critical_three_models import radial_index
from hermitian_interpolation import interpolant, sample
from hermitian_local_cover import OUT, charts, name
from hermitian_model_cover import run


@njit(cache=True)
def accumulate(table,weights,values,unc):
    out=np.zeros((len(values),4));err=np.zeros_like(out)
    for t in range(len(values)):
        gross=np.zeros(4);loss=np.zeros(4)
        for i in range(len(weights)):
            q=values[t,i,0]
            low=np.nextafter(q-unc[t,0],-np.inf)
            idx,origin=radial_index(q);idx0,_=radial_index(low)
            assert low>0 and idx0>=0 and idx<len(table)
            row=table[idx];poly=row[5];dx=q-origin
            for k in range(4,-1,-1):poly=poly*dx+row[k]
            r=(row[6]+table[idx0,7]*unc[t,0])*(1+2.**-42)+2.**-800
            for j in range(4):
                derivative=values[t,i,j+1];dr=unc[t,j+1]
                a=weights[i]*poly*derivative
                out[t,j]+=a;gross[j]+=abs(a)
                loss[j]+=weights[i]*(abs(poly)*dr+r*(abs(derivative)+dr))
        eta=(len(weights)+32)*2.**-48
        for j in range(4):err[t,j]=(loss[j]+eta*gross[j])*(1+eta)+2.**-800
    return out,err


def batched_sample(table,labels,weights,factors,unc):
    a=np.ascontiguousarray(labels,dtype=float)
    assert a.ndim==2 and a.shape[1]<128 and abs(a).max()<2**51
    out=np.empty((len(factors),4));err=np.empty_like(out)
    for j in range(0,len(factors),96):
        f=factors[j:j+96];k=len(f)
        b=np.ascontiguousarray(f.transpose(1,0,2).reshape(len(a.T),5*k))
        values=np.ascontiguousarray((a@b).reshape(len(a),k,5).transpose(1,0,2))
        assert np.isfinite(values).all()
        out[j:j+k],err[j:j+k]=accumulate(table,weights,values,unc[j:j+k])
    return out,err


def pair(job):
    i,j,head,lo,hi,n,cap,verify=job
    cache={};stats=[0,0];sample_time=[0.,0.]
    def evaluate(tab,label,w,f,delta):
        t=perf_counter();v,e=sample(tab,label,w,f,delta);sample_time[1]+=perf_counter()-t
        if verify:
            t=perf_counter();v2,e2=batched_sample(tab,label,w,f,delta);sample_time[0]+=perf_counter()-t
            assert np.all(abs(v-v2)<=e+e2)
        return v,e
    def make(c,l,h,ns,outer,inner,cheb):
        key=(tuple(l),tuple(h),ns,outer,inner)
        if key in cache:
            stats[1]+=1
            pair_=cache[key]
        else:
            stats[0]+=1
            pair_=interpolant(c,l,h,ns,outer,inner,both=True,sample_fn=evaluate)
            if len(cache)<12:cache[key]=pair_
        B,E,doc=pair_[int(cheb)]
        return B.copy(),E.copy(),doc
    results=[]
    for mode,folder in [('chebyshev','models'),('bernstein','bernstein')]:
        target=OUT/folder
        r=run((i,j,head,lo,hi,n,target,False,cap,'sparse',mode),make)
        results.append(r[3:])
    return i,j,head,results,stats,[round(t,3) for t in sample_time]


def main():
    arg=ArgumentParser();arg.add_argument('families',nargs='+',type=int)
    arg.add_argument('--jobs',type=int,default=1);arg.add_argument('--workers-file',type=Path)
    arg.add_argument('--n',type=int,default=8);arg.add_argument('--cap',type=int,default=2600)
    arg.add_argument('--limit',type=int);arg.add_argument('--verify-samples',action='store_true')
    args=arg.parse_args();jobs=[]
    for i,j in charts(args.families):
        tag=name(i,j)
        for key,kind,*bounds in read(OUT/(tag+'.json.gz'))['rows']:
            if kind!='patch':continue
            if all((OUT/m/tag/((key or 'root')+'.json.gz')).is_file() for m in ('models','bernstein')):continue
            jobs.append((i,j,key,*bounds,args.n,args.cap,args.verify_samples))
    if args.limit and len(jobs)>args.limit:
        jobs=[jobs[j] for j in np.linspace(0,len(jobs)-1,args.limit,dtype=int)]
    queue=iter(jobs);done=0;start=perf_counter()
    with ProcessPoolExecutor(16 if args.workers_file else args.jobs) as pool:
        live=set()
        while True:
            workers=int(args.workers_file.read_text()) if args.workers_file else args.jobs
            assert 1<=workers<=16
            while len(live)<workers:
                task=next(queue,None)
                if task is None:break
                live.add(pool.submit(pair,task))
            if not live:break
            finished=wait(live,return_when=FIRST_COMPLETED).done
            for f in finished:
                live.remove(f);done+=1
                print(done,len(jobs),round(perf_counter()-start,1),f.result(),flush=True)


if __name__=='__main__':main()
