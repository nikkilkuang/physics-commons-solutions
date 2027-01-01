"""Close-packed non-interacting dimers (xi=0, W=1): compare with the exact free-fermion spectrum
|Lambda| = exp(sum_k s_k h(k)), h=asinh(cos k), k in (2pi/L)(Z+1/2) (n even) or (2pi/L) Z (n odd), n = number of particles = L/2-Q."""
import os
import numpy as np, sys, itertools
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tmlib import *
def modes(L,n):
    ks=[(2*np.pi/L)*(i+(0.5 if n%2==0 else 0.0)) for i in range(-L,L)]; ks=[k for k in ks if -np.pi/2+1e-12<k<=np.pi/2+1e-12]
    return np.arcsinh(np.maximum(np.cos(ks),0))
def exact_levels(L,Q):
    n=L//2-Q; h=np.sort(modes(L,n))[::-1]; assert len(h) in (L//2,)   # L/2 momenta available in the half zone
    base=[]
    # each of the L/2 momenta carries two levels +h,-h (from Lambda, Lambda'): choose n fermions among the L levels
    lev=np.concatenate([h,-h]); lev.sort(); lev=lev[::-1]
    top=lev[:n].sum(); return top,lev
if __name__=='__main__':
    print('  L     lnL0 code          lnL0 exact         diff      | X1=(L/2pi)ln(L0/L_{Q=1}): code, exact, diff')
    for L in (4,6,8,10,12,14,16,18):
        t=TM(L,0,1,4); r=lanczos(t,0.0,1.0,6,2,mmax=120); e0=np.log(r['pos'][0]); x0,_=exact_levels(L,0); x1,_=exact_levels(L,1)
        tp=TM(L,1,1,4); rp=lanczos(tp,0.0,1.0,6,2,mmax=120)
        allv=np.concatenate([r['pos'],-r['neg'],rp['pos'],-rp['neg']]); allv=np.log(allv[allv>0]); i=np.argmin(abs(allv-x1))
        print(f"{L:3d} {e0:.15f} {x0:.15f} {e0-x0:+.1e} | {L/(2*np.pi)*(e0-allv[i]):.12f} {L/(2*np.pi)*(x0-x1):.12f} {allv[i]-x1:+.1e}")
        if L==18: print('bulk check: (lnL0/L) =',e0/L,' 2G/pi/2... =',0.915965594177219/np.pi,' c from L=16,18:')
        t.close(); tp.close()
