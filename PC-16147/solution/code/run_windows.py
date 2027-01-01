"""semiclassical resonances in runs of contiguous windows around given centres (parallel, dynamic scheduling)
usage: run_windows.py d irr out.npz --full k0 k1 | --log K0 K1 per_decade nz   [--C --half --mqn auto --nwmin 2]
       --from k, --to k: only the points of the --log grid with k0 >= from and k0 < to
       run_windows.py d irr out.npz --repair [--mqn ..]      computes the failed windows of an existing list again (same C and half width) and adds their zeros"""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'; os.environ['OMP_NUM_THREADS']='1'
import sys, numpy as np, time, multiprocessing as mp, argparse
from semiop import SemiOp
import zeros, tetra
ap=argparse.ArgumentParser(); ap.add_argument('d',type=float); ap.add_argument('irr'); ap.add_argument('out')
ap.add_argument('--full',type=float,nargs=2); ap.add_argument('--log',type=float,nargs=4); ap.add_argument('--C',type=float,default=0.7); ap.add_argument('--half',type=float,default=0.75)
ap.add_argument('--dens',type=float,default=0.13,help='density estimate dens*k^0.47 per unit k and per dim, to size the runs'); ap.add_argument('--mqn',default='auto'); ap.add_argument('--nwmin',type=int,default=2,help='smallest number of windows per point'); ap.add_argument('--np',type=int,default=16); ap.add_argument('--tmax',type=float,default=1e9); ap.add_argument('--repair',action='store_true'); ap.add_argument('--from',dest='kfrom',type=float,default=0.); ap.add_argument('--to',dest='kto',type=float,default=1e99)
a=ap.parse_args(); dm=tetra.DIM[a.irr]
def params(k):
    if a.mqn!='auto': return tuple(int(x) for x in a.mqn.split(','))
    # scaled for d/R=6; larger d has stronger contraction, so this is conservative
    if k<=300: return (3,1,6)
    if k<=1.2e4: return (3,1,4)
    if k<=1.2e5: return (4,1,4)
    if k<=1.2e6: return (5,1,4)
    return (6,1,4)
if a.repair:
    old={k:v for k,v in np.load(a.out).items()}; runs=old['runs']; a.C=float(old['C']); a.half=float(old['half']); jobs=[(int(np.argmax((runs[:,0]<k)&(runs[:,1]>k))),float(k)) for k in old['bad']]
elif a.full:
    n=int(np.ceil((a.full[1]-a.full[0])/(2*a.half)-1e-9)); jobs=[(0,a.full[0]+(2*i+1)*a.half) for i in range(n)]; runs=np.array([[a.full[0],a.full[0]+2*n*a.half]])
else:
    K0,K1,pd,nz=a.log; N=int(round(np.log10(K1/K0)*pd))+1; cs=K0*(K1/K0)**(np.arange(N)/(N-1)) if N>1 else np.array([K0]); cs=cs[(cs>=a.kfrom)&(cs<a.kto)]; jobs=[];runs=[]
    for i,c in enumerate(cs):
        nw=max(a.nwmin,int(np.ceil(nz/(a.dens*dm*c**0.47)/(2*a.half)))); lo=c-nw*a.half; runs.append([lo,lo+2*nw*a.half]); jobs+= [(i,lo+(2*j+1)*a.half) for j in range(nw)]
    runs=np.array(runs)
OPS={p:SemiOp(a.d,*p) for p in sorted({params(j[1]) for j in jobs})}
def job(x):
    i,kc=x; S=OPS[params(kc)]; t=time.time()
    f=zeros.window if S.Np*len(S.W)*dm<=450 else zeros.window_block
    info={}
    try: z=f(S,a.irr,kc-0.5j*a.C,a.half,a.C,info=info); return i,kc,z,time.time()-t,info.get('edge',np.array([],complex))
    except Exception as e: return i,kc,repr(e),time.time()-t,np.array([],complex)
def ckpt_load(f):
    """finished windows of an interrupted run (pickle written by this program)"""
    import pickle
    if not os.path.exists(f): return {}
    done={}
    with open(f,'rb') as h:
        while True:
            try: r=pickle.load(h)
            except (EOFError,pickle.UnpicklingError): break
            if not isinstance(r[2],str): done[(r[0],round(r[1],6))]=r
    return done
if __name__=='__main__' and a.repair:
    with mp.Pool(min(a.np,len(jobs))) as p: res=p.map(job,jobs,chunksize=1)
    z,run=old['z'],old['run']; ok=[r for r in res if not isinstance(r[2],str)]
    for r in ok:
        for J in (r[1]-a.half,r[1]+a.half): q=np.concatenate([z[run==r[0]],r[2]]); print(f"window {r[1]:.6f}: {len(r[2])} zeros; distance of the zero nearest to the joint {J:.6f}: {abs(q.real-J).min():.1e}")
        z=np.concatenate([z,r[2]]); run=np.concatenate([run,np.full(len(r[2]),r[0])])
    o=np.argsort(z.real); old.update(z=z[o],run=run[o],bad=np.array([r[1] for r in res if isinstance(r[2],str)])); np.savez(a.out+'.new.npz',**old); os.replace(a.out+'.new.npz',a.out)
    print(f"repaired {len(ok)} of {len(res)} windows; {len(z)} zeros, {len(old['bad'])} failed",[r[2] for r in res if isinstance(r[2],str)]); sys.exit()
if __name__=='__main__':
    import pickle
    t=time.time(); jobs.sort(key=lambda x:-x[1]); ck=a.out+'.part'; done=ckpt_load(ck); res=[done[(j[0],round(j[1],6))] for j in jobs if (j[0],round(j[1],6)) in done]
    todo=[j for j in jobs if (j[0],round(j[1],6)) not in done]
    if done: print(f"resuming: {len(res)} of {len(jobs)} windows already done",flush=True)
    with mp.Pool(a.np) as p, open(ck,'ab') as h:
        for r in p.imap_unordered(job,todo,chunksize=1 if len(jobs)<4000 else 8): res.append(r); pickle.dump(r,h); h.flush()
    bad=[(r[1],r[2]) for r in res if isinstance(r[2],str)]
    res=[r for r in res if not isinstance(r[2],str)]
    rem,add,odd=zeros.joints(res,a.half)
    for j,x in rem: r=res[j]; res[j]=(r[0],r[1],r[2][r[2]!=x])+tuple(r[3:])
    z=np.concatenate([r[2] for r in res]+[np.array([x for _,x in add],complex)]); run=np.concatenate([np.full(len(r[2]),r[0]) for r in res]+[np.array([i for i,_ in add],int)]).astype(int)
    print(f"joints: {len(rem)} zeros listed twice (removed once), {len(add)} listed by neither window (added), {len(odd)} seen by one window only",[f"{x:.6f}" for x in [y[1] for y in rem]+[y[1] for y in add]+odd][:6],flush=True)
    o=np.argsort(z.real); np.savez(a.out,z=z[o],run=run[o],runs=runs,C=a.C,half=a.half,d=a.d,irr=a.irr,bad=np.array([b[0] for b in bad])); os.remove(ck)
    print(f"d={a.d:g} {a.irr} {a.out.split('/')[-1]}: {len(runs)} runs, {len(jobs)} windows, {len(z)} zeros, {len(bad)} failed, wall {time.time()-t:.0f}s, cpu {sum(r[3] for r in res):.0f}s", bad[:2],flush=True)
