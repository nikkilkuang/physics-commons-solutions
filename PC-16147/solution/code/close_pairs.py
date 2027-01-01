"""Doubly listed zeros. The winding number of a window cannot see a zero that is listed twice if another zero is missing in the same window. A double entry would be a very close pair (the positions of one zero from
two expansion points or two windows differ by about 1e-4, deep in a wide strip by up to 1e-3). This program counts the close pairs of every list and tests all pairs closer than rmax. For every pair the reduced problem
(dominant invariant subspace of L_k with the memory and degree of the production runs) is set up anew with the middle of the pair as its centre, so that the expansion in k plays no role. The winding number
of its determinant on a small square around the pair is 2 for two zeros and 1 for one zero listed twice; Newton iteration from both listed positions gives the true distance of the two zeros.
usage: close_pairs.py d rmax [name]     (lists d{d}_*_full/log/ext/far_*.npz in ../data, for d=6 also in ../data/wide; name: test only the pairs of lists whose file name contains this)"""
import os,sys; os.environ.setdefault('OPENBLAS_NUM_THREADS','1'); os.environ.setdefault('NUMBA_NUM_THREADS','1')
import numpy as np, scipy.linalg as sla, time, glob, zeros
from scipy.spatial import cKDTree
from semiop import SemiOp
def params(d,k,irr):                                                                          # as in the production runs
    if d<7: return (3,1,6) if k<=300 else (3,1,4) if k<=1.2e4 else (4,1,4) if k<=1.2e5 else (5,1,4) if k<=1.2e6 or irr in ('T1','T2') else (6,1,4)
    return (3,1,6) if k<=300 else (3,1,4) if k<=1.2e5 else (4,1,4) if k<=1.2e6 else (5,1,4) if k<=1.2e7 else (6,1,4)
def zero(A,lb,x,it=12):
    """Newton iteration for det(exp(i x lb) F(x) - 1) = 0 with the full reduced matrix"""
    I=np.eye(len(A[0]))
    for _ in range(it):
        e=np.exp(1j*x*lb); F=zeros._poly(A,x); st=1/np.trace(np.linalg.solve(e*F-I,e*(zeros._poly(A,x,1)+1j*lb*F))); x-=st
        if abs(st)<1e-11: break
    return x
def test(S,irr,za,zb):
    c=(za+zb)/2; s=abs(za-zb); mu,A=zeros.reduced_block(S,irr,c,0.7); w,_=zeros.winding(A,S.lmean,-s,s,-s,s); xa,xb=[zero(A,S.lmean,z-c) for z in (za,zb)]; return w,abs(xa-xb),max(abs(xa-za+c),abs(xb-zb+c)),len(mu)
if __name__=='__main__':
    d=float(sys.argv[1]); rmax=float(sys.argv[2]); D='../data/'; OPS={}; tot=bad=N=0; worst=0.; t=time.time(); lim=(1e-4,2e-4,3e-4,5e-4,1e-3); H=np.zeros(len(lim),int); mind=9.; todo=[]
    F=[f for t_ in ('full','log','ext','far') for f in sorted(glob.glob(f'{D}d{d:g}_*_{t_}_*.npz')+(glob.glob(f'{D}wide/d6_*_{t_}_*.npz') if d==6 else []))]
    print(f"d/R={d:g}: pairs of listed zeros closer than {', '.join(f'{x:g}' for x in lim)}")
    for f in F:
        q=np.load(f); z=q['z']; P=np.c_[z.real,z.imag]; s,j=cKDTree(P).query(P,k=2); s=s[:,1]; j=j[:,1]; i=np.arange(len(z)); i=i[(j[j]!=i)|(i<j)]; h=np.array([(s[i]<r).sum() for r in lim]); H+=h; N+=len(z); mind=min(mind,s.min())
        print(f"{f[len(D):]}: {len(z)} zeros, pairs {h.tolist()}, closest {s.min():.2e}"); o=i[np.argsort(s[i])]; todo+=[(f[len(D):],str(q['irr']),z[a],z[j[a]],s[a]) for a in o if s[a]<rmax]
    print(f"all lists: {N} zeros, pairs {H.tolist()}, closest {mind:.2e}; {len(todo)} pairs closer than {rmax:g}",flush=True)
    for f,irr,za,zb,s in sorted(todo,key=lambda x:(params(d,x[2].real,x[1]),x[4])):
        if len(sys.argv)>3 and sys.argv[3] not in f: continue
        p=params(d,za.real,irr)
        if p not in OPS: OPS.clear(); OPS[p]=SemiOp(d,*p)
        w,dist,mv,r=test(OPS[p],irr,za,zb); good=w==2 and dist>1e-6; tot+=1; bad+=not good; worst=max(worst,mv)
        print(f"   {f}: k={za.real:.6f}{za.imag:+.6f}i, listed distance {s:.2e}, winding number {w}, computed distance {dist:.2e}, positions differ by at most {mv:.1e}; {p}, {r} eigenvalues, {time.time()-t:.0f} s",flush=True)
    print(f"{tot} pairs tested: {bad} with less than two zeros; largest difference between listed and computed position {worst:.1e}")
