#!/usr/bin/env python3
"""Mean growth velocity v(L) per sweep from the recorded mean heights; error from blocks in time and replicas. Krug-Meakin: v(L)=v_inf + a L^(2 alpha - 2).
usage: vel.py D m1,m2 L..."""
import sys,glob,numpy as np
sys.path.insert(0,'./src'); from rd import read
def vel(D,m,L,nb=16):
    V=[];W=[]
    for fn in sorted(glob.glob(f'./data/d{D}/d{D}m{m}_L{L}_*.bin')):
        d,c,a=read(fn); n=a.shape[0]
        if n<nb+1: nbb=max(1,(n-1)//2)
        else: nbb=nb
        k=(n-1)//nbb
        for b in range(nbb):
            i,j=b*k,(b+1)*k
            for r in range(a.shape[1]): V.append((a[j,r,1]-a[i,r,1])/(a[j,r,0]-a[i,r,0])); W.append(a[j,r,0]-a[i,r,0])
    if not V: return None
    V=np.array(V);W=np.array(W); m_=(V*W).sum()/W.sum(); n=len(V); return m_,np.sqrt(((W*(V-m_))**2).sum()*n/(n-1))/W.sum()
if __name__=='__main__':
    D=int(sys.argv[1])
    for m in sys.argv[2].split(','):
        R={}
        for L in map(int,sys.argv[3:]):
            r=vel(D,m,L)
            if r: R[L]=r
        print(f'm={m} '+' '.join(f'v({L})={R[L][0]:.8f}({R[L][1]:.1e})' for L in R))
        for a in R:
            if 2*a in R and 4*a in R:
                x=R[a][0]-R[2*a][0]; y=R[2*a][0]-R[4*a][0]; ex=np.hypot(R[a][1],R[2*a][1]); ey=np.hypot(R[2*a][1],R[4*a][1]); q=np.log(x/y)/np.log(2); eq=np.hypot(ex/x,ey/y)/np.log(2)
                print(f'   L={a},{2*a},{4*a}: dv={x:.3e}({ex:.0e}), {y:.3e}({ey:.0e}) -> 2-2alpha={q:.4f}({eq:.4f}) alpha={1-q/2:.4f}({eq/2:.4f})')
