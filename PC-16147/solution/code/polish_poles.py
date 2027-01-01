"""Polishes the deepest poles of a list made with run_exact.py --nopolish, where the expansion about the centre of the window is least accurate, and writes the list back ('raw' keeps the
unpolished positions). usage: polish_poles.py list.npz y [--np 2 --thr 4 --rp 50 --s 4 --stall 1e-7]     polishes the poles with Im k < -y"""
import os, argparse
ap=argparse.ArgumentParser(); ap.add_argument('file'); ap.add_argument('y',type=float); ap.add_argument('--np',type=int,default=2); ap.add_argument('--thr',type=int,default=4); ap.add_argument('--rp',type=int,default=50); ap.add_argument('--s',type=int,default=4); ap.add_argument('--stall',type=float,default=1e-7); a=ap.parse_args()
os.environ['OPENBLAS_NUM_THREADS']=str(a.thr); os.environ['NUMBA_NUM_THREADS']='1'; os.environ['OMP_NUM_THREADS']='1'
import numpy as np, time, multiprocessing as mp
from exact import Exact
q=dict(np.load(a.file)); d=float(q['d']); LB={6:4.2,8:6.2,10:8.2}[int(d)]; k=np.ceil(float(q['k1'])/10)*10
def job(i): return i,X.polish(q['z'][i],LB,r=a.rp,s=a.s,stall=a.stall)[0]
if __name__=='__main__':
    t=time.time(); X=Exact(d,str(q['irr']),int(np.ceil(k+4.5*k**(1/3)+4)),int(np.ceil(k/d+3.0*k**(1/3)+3))); I=[i for i,z in enumerate(q['z']) if z.imag<-a.y]
    with mp.Pool(a.np) as p:
        for i,z in p.imap_unordered(job,I): print(f"{q['z'][i]:.7f} -> {z:.7f}, moved by {abs(z-q['z'][i]):.1e}",flush=True); q['z'][i]=z
    np.savez(a.file,**q); print(f'{len(I)} of {len(q["z"])} poles polished, {time.time()-t:.0f} s')
