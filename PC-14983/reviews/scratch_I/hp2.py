import numpy as np, sys, time
from hp import *
def getJ(p,q0,h=1e-5):
    return np.array([(gaps(Field(p,q0,h*np.eye(9)[k]))-gaps(Field(p,q0,-h*np.eye(9)[k])))/(2*h) for k in range(9)]).T
def resid(F,x1,x2,y1,z1):
    o=lambda v,s,d,n: F.orbit(v,s,d,n)
    S2=o('S2','u',-1,4); Mu=o('M','u',1,3); S1r=o('S1','u',1,3)
    st=lambda a: first(o(*SEP[a][1],1),a)
    un=lambda a: first(o(*SEP[a][0],1),a)
    R=[first(S2,'S2J')-st('S2J')+x1, None,None, un('S1M')-st('S1M'), first(Mu,'MI')-st('MI')+y1, None, first(S1r,'S1J')-st('S1J')-z1, None, un('NS2')-st('NS2')]
    # if a passage fails (wrong corner) fall back to gap + model
    v=first(S2,'JI'); R[1]=(v-st('JI')-x2) if v is not None else None
    v=first(S2,'IS1'); R[2]=(v-st('IS1')) if v is not None else None
    v=first(Mu,'IS2'); R[5]=(v-st('IS2')) if v is not None else None
    v=first(S1r,'JN'); R[7]=(v-st('JN')) if v is not None else None
    return R
order=['S2J','JI','IS1','S1M','MI','IS2','S1J','JN','NS2']
def solve(l,x1,x2,y1,z1,mu0=None,J=None,verbose=True,D=None,itmax=40):
    p,q0=base(l)
    if J is None: J=getJ(p,q0)
    Ji=np.linalg.inv(J)
    lamI=l[1]/l[2]; lamJ=l[0]/l[1]
    if mu0 is None:
        c=1.0
        b=np.array([-x1, c*x1**lamJ+x2, -c*x2**lamI, 0, -y1, c*y1**lamI, z1, -c*z1**lamJ, 0])
        mu=np.zeros(9)
        for it in range(25):
            r=gaps(Field(p,q0,mu))-b
            if verbose: print('  gap it',it,np.nanmax(abs(r)))
            if np.nanmax(abs(r))<1e-3: break
            mu=mu-Ji @ np.nan_to_num(r)
    else: mu=mu0.copy()
    for it in range(itmax):
        F=Field(p,q0,mu); R=resid(F,x1,x2,y1,z1)
        if any(r is None for r in R):
            if verbose: print('  missing passage',[order[i] for i,r in enumerate(R) if r is None])
            return None,None,J
        R=np.array(R); m=abs(R).max()
        if verbose: print('  it',it,'max resid %.2e'%m)
        if m<3e-13: break
        mu=mu-Ji@R
    return mu,F,J
if __name__=='__main__':
    l=tuple(map(float,sys.argv[1].split(','))); eta=float(sys.argv[2])
    x1,x2,y1,z1=[np.exp(-eta/l[0]),np.exp(-eta/l[1]),np.exp(-eta/2/l[1]),np.exp(-eta/2/l[0])]
    print('l',l,'eta',eta,'x1,x2,y1,z1',x1,x2,y1,z1)
    t0=time.time()
    mu,F,J=solve(l,x1,x2,y1,z1)
    print('mu',mu,time.time()-t0)
