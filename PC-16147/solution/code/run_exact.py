"""Exact resonances of one sector for k0 < Re k <= k1, -C < Im k < 0 (parallel, resumes from out.npz.part).
 Re k < KLOW: all zeros of the FULL determinant (subdivision with winding numbers, low_k.py); the window method is not reliable there.
 Re k > KLOW: windows of width 2*half (zeros of the reduced determinant, count checked with the argument principle), then every pole is polished
              on the operator evaluated at the pole itself (Exact.polish); 'raw' keeps the unpolished positions.
usage: run_exact.py d irr k0 k1 out.npz [--np 8 --thr 1 --half 0.25 --C 0.7 --klow 12 --nopolish --xl 0 --xm 0 --r 40 --rp 24 --s 6 --stall 0]
 r, rp: size of the first block of vectors for a window and for polishing, s (even): applications of T between two tests of convergence, stall: see Exact.basis. They change the time; the
 unpolished positions change by about 1e-7, polished ones less. With a block much larger than the number of eigenvalues wanted, rounding keeps the residual above the limit 1e-6 and the block iteration runs through all its 12 sweeps
 although the second one changes nothing.
 If all windows need the same L and M, the tables of Legendre functions are made before the processes start and are shared by them (5 GB at k = 1000, d/R = 6)."""
import os, argparse
ap=argparse.ArgumentParser(); ap.add_argument('d',type=float); ap.add_argument('irr'); ap.add_argument('k0',type=float); ap.add_argument('k1',type=float); ap.add_argument('out')
ap.add_argument('--np',type=int,default=8); ap.add_argument('--thr',type=int,default=1); ap.add_argument('--half',type=float,default=0.25); ap.add_argument('--C',type=float,default=0.7); ap.add_argument('--xl',type=int,default=0); ap.add_argument('--xm',type=int,default=0); ap.add_argument('--r',type=int,default=40); ap.add_argument('--rp',type=int,default=24); ap.add_argument('--s',type=int,default=6); ap.add_argument('--stall',type=float,default=0.0); ap.add_argument('--klow',type=float,default=12.0); ap.add_argument('--nopolish',action='store_true')
a=ap.parse_args()
os.environ['OPENBLAS_NUM_THREADS']=str(a.thr); os.environ['NUMBA_NUM_THREADS']='1'; os.environ['OMP_NUM_THREADS']='1'
import numpy as np, time, multiprocessing as mp, pickle
from exact import Exact
from low_k import Full
LB={6:4.2,8:6.2,10:8.2}[int(a.d)]; EDGE=2e-3
def sizes(k): return int(np.ceil(k+4.5*k**(1/3)+4))+a.xl, int(np.ceil(k/a.d+3.0*k**(1/3)+3))+a.xm
_c={}
def get(k):
    key=sizes(k)
    if key not in _c: _c.clear(); _c[key]=Exact(a.d,a.irr,*key)
    return _c[key]
def job(b):
    lo,hi=b; t=time.time(); inf={}
    try:
        if hi<=a.klow+1e-9:
            F=Full(get(max(hi,3.0))); z=np.array(F.zeros(max(lo,0.01),hi,-a.C,0.03),complex); return b,z,z,time.time()-t,dict(fit=0,res=0,evals=len(F.c))
        X=get(np.ceil(hi/10)*10); h=(hi-lo)/2; raw=X.window((lo+hi)/2-0.5j*a.C,h+EDGE,a.C+EDGE,LB,info=inf,r=a.r,s=a.s,stall=a.stall)      # slightly enlarged: a pole may cross the edge when polished
        z=raw if a.nopolish else np.array([X.polish(x,LB,r=a.rp,s=a.s,stall=a.stall)[0] for x in raw],complex); return b,z,raw,time.time()-t,inf
    except Exception as e: return b,repr(e),None,time.time()-t,inf
if __name__=='__main__':
    t=time.time(); n=int(np.ceil((a.k1-a.k0)/(2*a.half)-1e-9)); B=[(round(a.k0+2*i*a.half,9),round(a.k0+2*(i+1)*a.half,9)) for i in range(n)][::-1]; ck=a.out+'.part'; r=[]; same=lambda u,v:abs(u[0]-v[0])+abs(u[1]-v[1])<1e-9
    if os.path.exists(ck):
        with open(ck,'rb') as h:
            while True:
                try: x=pickle.load(h)
                except (EOFError,pickle.UnpicklingError): break
                if not isinstance(x[1],str) and any(same(x[0],b) for b in B): r.append(x)
        print(f"resuming: {len(r)} of {len(B)} windows already done",flush=True)
    todo=[b for b in B if not any(same(x[0],b) for x in r)]
    if len({sizes(np.ceil(b[1]/10)*10) for b in todo})==1 and todo[0][1]>a.klow+1e-9: get(np.ceil(todo[0][1]/10)*10)
    with mp.Pool(a.np) as p, open(ck,'ab') as h:
        for x in p.imap_unordered(job,todo,chunksize=max(1,min(4,n//(3*a.np)))): r.append(x); pickle.dump(x,h); h.flush()
    os.remove(ck); bad=[(x[0],x[1]) for x in r if isinstance(x[1],str)]; r=[x for x in r if not isinstance(x[1],str)]; z=[]; raw=[]
    for b,x,y,_,_ in r:
        ok=(x.real>b[0])&(x.real<=b[1])&(x.imag>-a.C)&(x.imag<0); z.append(x[ok]); raw.append(y[ok])
    z=np.concatenate(z or [np.array([],complex)]); raw=np.concatenate(raw or [np.array([],complex)]); o=np.argsort(z.real); z,raw=z[o],raw[o]; gap=min([np.sort(np.abs(z-x))[1] for x in z]) if len(z)>1 else 0; mv=np.abs(z-raw)
    np.savez(a.out,z=z,raw=raw,k0=a.k0,k1=a.k0+2*n*a.half,C=a.C,irr=a.irr,d=a.d,bad=np.array([b[0] for b in bad]),maxres=max([x[4]['res'] for x in r] or [0]),maxfit=max([x[4]['fit'] for x in r] or [0]),edge=np.sort(np.abs(z.imag+a.C))[:5])
    print(f"exact d={a.d:g} {a.irr} ({a.k0:g},{a.k1:g}]: {n} windows, {len(z)} poles, {len(bad)} failed, smallest distance of two poles {gap:.1e}, polishing moved poles by at most {mv.max() if len(z) else 0:.1e} (median {np.median(mv) if len(z) else 0:.1e}), closest to the line Im k=-C: {np.sort(np.abs(z.imag+a.C))[:2]}, largest relative residual of a kept eigenvector {max([x[4]['res'] for x in r] or [0]):.1e}, wall {time.time()-t:.0f}s cpu {sum(x[3] for x in r):.0f}s",bad[:2],flush=True)
