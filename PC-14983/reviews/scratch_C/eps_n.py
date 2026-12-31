# bisection for the first sparkling connections eps_n (I->S1, winding along gamma) and eps'_n (S2->I', winding along gamma') in an explicit field
import os
os.environ['NUMBA_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, sys
from multiprocessing import Pool
from run2 import *
def fullturns(r,cyc):
    k=0
    while k<len(r) and r[k]==cyc[k%6]: k+=1
    return k
CB=[('I','S1'),("I'",'I'),('S2',"I'"),('I','S2'),('M','I'),('S1','M')]            # W^s(S1) backwards along gamma
CF=[('S2',"I'"),("I'",'I'),('I','S1'),('S1',"I'"),("I'","M'"),("M'",'S2')]        # W^u(S2) forwards along gamma'
def nn(e):
    t=info(e)
    if t is None: return None
    e,na,nb,nc,nd,a,b,r=t
    return fullturns(a[0],CB),fullturns(b[0],CF)
def bis(a):
    which,lo,hi=a     # log10 e : value at lo (larger e) smaller count
    nl=nn(10**lo)[which]
    for _ in range(18):
        m=0.5*(lo+hi); v=nn(10**m)[which]
        if v==nl: lo=m
        else: hi=m
    return which,0.5*(lo+hi)
if __name__=='__main__':
    eta=float(sys.argv[1]); l=tuple(float(t) for t in sys.argv[2:5]); emax=float(sys.argv[5])
    g=np.arange(emax,-13.2,-0.15)
    with Pool(60,initializer=init,initargs=(eta,l)) as pool:
        v=pool.map(nn,[10**x for x in g],chunksize=1)
        vm=pool.map(nn,[-10**x for x in g if x>-9],chunksize=1)
        jobs=[]
        for w in (0,1):
            for k in range(len(g)-1):
                if v[k] and v[k+1] and v[k][w]!=v[k+1][w] and (v[k+1][w]//6)>(v[k][w]//6): jobs.append((w,g[k],g[k+1]))
        R=pool.map(bis,jobs,chunksize=1)
    print('e<0: passages of W^s(S1) backwards along gamma / W^u(S2) forwards along gamma\' (must stay < 6):',sorted(set((a,b) for a,b in vm)))
    lam=l[2]**2/(l[0]*l[1]); lamp=l[0]**2/(l[1]*l[2])
    for w,nm,La in ((0,'eps_n  (B) ',lam),(1,"eps'_n (B')",lamp)):
        E=[x for ww,x in R if ww==w]; L=[-x*np.log(10) for x in E]
        print(nm,'l',l,'eta',eta,[('%.3e'%10**x) for x in E],' ln(1/eps):',np.round(L,2),' ratios of increments:',[round((L[k+2]-L[k+1])/(L[k+1]-L[k]),3) for k in range(len(L)-2)],' expected lambda',round(La,3))
