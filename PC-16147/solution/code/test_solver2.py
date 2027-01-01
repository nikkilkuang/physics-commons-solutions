"""completeness of the zero lists: wide windows (half=0.75) vs narrow (0.25), each checked with the argument principle"""
import os,sys; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, time, importlib.util
from semiop import SemiOp
import zeros
from cmp_lists import match
d=float(sys.argv[1]); irr=sys.argv[2]; k=float(sys.argv[3]); q=tuple(int(x) for x in sys.argv[4].split(',')); C=float(sys.argv[5]); S=SemiOp(d,*q); L={}
f=zeros.window if S.Np*len(S.W)*zeros.tetra.DIM[irr]<=450 else zeros.window_block
def run(f,h):
    out=[];lev=[];t=time.time()
    for i in range(int(round(1.5/(2*h)))):
        inf={}; out.append(f(S,irr,k+(2*i+1)*h-0.5j*C,h,C,info=inf) if f.__module__=='zeros' else f(S,irr,k+(2*i+1)*h-0.5j*C,h,C)); lev.append(inf.get('level'))
    return np.concatenate(out),time.time()-t,lev
a,ta,la=run(f,0.75); b,tb,lb_=run(f,0.25)
i,j,D=match(a,b,0.02); print(f"d={d:g} {irr} k={k:g} {q}: half .75: {len(a)} ({ta:.1f}s, level {la})  half .25: {len(b)} ({tb:.1f}s, levels {lb_})  matched {len(D)}, |dk| median {np.median(D):.1e} max {D.max():.1e}",flush=True)
ua=[z for n,z in enumerate(a) if n not in set(i)]; ub=[z for n,z in enumerate(b) if n not in set(j)]
if ua or ub: print("   unmatched .75:",np.round(np.array(ua)-k,5)," .25:",np.round(np.array(ub)-k,5))
