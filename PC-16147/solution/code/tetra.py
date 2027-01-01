"""Geometry and symmetry data of the four-sphere billiard (R=1, centres on a regular tetrahedron of edge d)."""
import numpy as np, itertools

C0 = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]], float)/(2*np.sqrt(2))   # edge length 1

def centers(d):
    return C0*d

PERMS = [tuple(p) for p in itertools.permutations(range(4))]
PIDX = {p:i for i,p in enumerate(PERMS)}
def sgn(p):
    s=1
    for i in range(4):
        for j in range(i+1,4):
            if p[i]>p[j]: s=-s
    return s
# orthogonal matrices with O c_i = c_{p(i)}
OMAT = np.array([ (C0[list(p)].T @ C0)*2.0 for p in PERMS ])
def mul(p,q):   # (p*q)(i) = p(q(i))
    return tuple(p[q[i]] for i in range(4))
def inv(p):
    r=[0]*4
    for i,x in enumerate(p): r[x]=i
    return tuple(r)

_B = np.array([[-1,-1,2],[1,-1,0]],float); _B/=np.linalg.norm(_B,axis=1)[:,None]
IRREPS = {}
IRREPS['A1'] = np.array([[[1.0]] for p in PERMS])
IRREPS['A2'] = np.array([[[float(sgn(p))]] for p in PERMS])
IRREPS['E']  = np.array([ _B @ np.abs(np.round(O)) @ _B.T for O in OMAT ])
IRREPS['T2'] = OMAT.copy()
IRREPS['T1'] = np.array([ sgn(p)*O for p,O in zip(PERMS,OMAT) ])
DIM = {'A1':1,'A2':1,'E':2,'T1':3,'T2':3}

def selftest():
    for i,p in enumerate(PERMS):
        assert np.allclose(OMAT[i]@OMAT[i].T, np.eye(3)); assert np.allclose(C0@OMAT[i].T, C0[list(p)])
        for j,q in enumerate(PERMS):
            k=PIDX[mul(p,q)]
            for a in IRREPS.values(): assert np.allclose(a[i]@a[j], a[k])
    # characters: classes  e, (01)=sigma_d, (01)(23)=C2, (012)=C3, (0123)=S4
    cl={'e':(0,1,2,3),'sigma_d':(1,0,2,3),'C2':(1,0,3,2),'C3':(1,2,0,3),'S4':(1,2,3,0)}
    tab={a:{c:float(np.round(np.trace(IRREPS[a][PIDX[p]]),12)) for c,p in cl.items()} for a in IRREPS}
    for a in IRREPS:
        assert abs(sum(np.trace(D)**2 for D in IRREPS[a])-24)<1e-9
    return tab

# --- symbolic code of the fundamental domain: state (a,b,c,e) = (previous, current, third, fourth)
# 0: back to a ; 1: to c (same plane) ; 2: to e (out of plane)
def next_state(st, s):
    a,b,c,e = st
    if s==0: return (b,a,c,e)
    if s==1: return (b,c,a,e)
    return (b,e,a,c)

if __name__=='__main__':
    for a,row in selftest().items(): print(a,row)
