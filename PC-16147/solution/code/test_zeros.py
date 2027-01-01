"""consistency of the window zero finder: against full Newton polishing, larger memory m, and argument principle"""
import os; os.environ['OPENBLAS_NUM_THREADS']='4'
import sys, numpy as np, time
from semiop import SemiOp
from zeros import window, newton
irr=sys.argv[1]; k0=float(sys.argv[2]); d=6.0; C=0.7
S=SemiOp(d,3,1,6); S4=SemiOp(d,4,1,6)
t=time.time(); z=np.concatenate([window(S,irr,k0+0.5*j-0.35j,0.25,C) for j in range(4)]); t1=time.time()-t
zf=np.array([newton(S,irr,x) for x in z]); z4=np.array([newton(S4,irr,x) for x in z]) if irr in('A1','A2') else zf
print(irr,k0,"n zeros",len(z),"time %.1f"%t1,"max |window-Newton| %.1e"%np.abs(z-zf).max(),"max|m=3 - m=4| %.1e"%np.abs(zf-z4).max())
# argument principle on the rectangle [k0-0.25,k0+1.75] x [-C,0.2]
def ld(k): 
    s,l=np.linalg.slogdet(np.eye(S.Np*len(S.W)*len(__import__('tetra').IRREPS[irr][0]))-S.dense(k,irr)); return s
a,b=k0-0.25,k0+1.75; N=160; path=[complex(x,-C) for x in np.linspace(a,b,N)]+[complex(b,y) for y in np.linspace(-C,0.2,40)][1:]+[complex(x,0.2) for x in np.linspace(b,a,60)][1:]+[complex(a,y) for y in np.linspace(0.2,-C,40)][1:]
s=np.array([ld(k) for k in path]); dph=np.angle(s[1:]/s[:-1]); print("   argument principle count %.4f"%(dph.sum()/2/np.pi),"max phase step %.2f"%np.abs(dph).max())
