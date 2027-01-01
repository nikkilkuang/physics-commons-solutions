"""match exact and semiclassical lists: cmp_lists.py exact.npz semiclassical(.npy|.npz) [Cmatch] [-v]"""
import sys, numpy as np
from scipy.optimize import linear_sum_assignment
def match(e,s,tol):
    """optimal one-to-one matching; pairs farther than tol are 'unmatched'. The cost is concave in the distance (sqrt, capped at tol), so that one
    missing zero does not produce a chain of pairs shifted to the next neighbour."""
    D=np.abs(e[:,None]-s[None]); i,j=linear_sum_assignment(np.sqrt(np.minimum(D,tol))); ok=D[i,j]<tol; return i[ok],j[ok],D[i[ok],j[ok]]
if __name__=='__main__':
    q=np.load(sys.argv[1]); e=q['z']; f=sys.argv[2]; s=np.load(f) if f.endswith('.npy') else np.load(f)['z']; C=float(sys.argv[3]) if len(sys.argv)>3 and sys.argv[3][0]!='-' else float(q['C']); k0,k1=float(q['k0']),float(q['k1'])
    s=s[(s.real>k0)&(s.real<=k1)]; tol=0.12
    print(f"{q['irr']} d={float(q['d']):g} ({k0:g},{k1:g}]: exact {len(e)}, semiclassical {len(s)} (Im k>-{float(q['C'])})")
    i,j,D=match(e,s,tol); ue=[x for n,x in enumerate(e) if n not in set(i)]; us=[x for n,x in enumerate(s) if n not in set(j)]
    k=e[i].real; edges=np.array([0,15,30,50,100,150,200,300,500,1000,2000,4000])
    for a,b in zip(edges[:-1],edges[1:]):
        m=(k>a)&(k<=b)
        if m.sum(): print(f"   Re k in ({a},{b}]: {m.sum()} pairs, |diff| median {np.median(D[m]):.2e} max {D[m].max():.2e};  k|diff| median {np.median(k[m]*D[m]):.3f} max {(k[m]*D[m]).max():.3f}")
    print("   unmatched exact:",[complex(np.round(x,4)) for x in ue][:20],"\n   unmatched semiclassical:",[complex(np.round(x,4)) for x in us][:20])
    for c in (0.45,0.5,0.55,0.6,0.65): print(f"   C={c}: N_exact={(e.imag>-c).sum()} N_sc={(s.imag>-c).sum()}",end=';')
    print()
    if '-v' in sys.argv: 
        for a,b in zip(e[i],s[j]): print("     %.5f%+.5fi  %.5f%+.5fi"%(a.real,a.imag,b.real,b.imag))
