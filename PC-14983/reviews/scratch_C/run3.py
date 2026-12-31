# explicit cubic/quintic polynomial fields: points of Sigma for several l and eta, itineraries of w,w2,w',w2', levels compared with the recursion
import os
os.environ['NUMBA_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, sys
from multiprocessing import Pool
from skel import *; from solve import *; from run1 import analyse
from honest_run2 import pred
def job(a):
    l,eta,c,X,s=a
    try:
        S=Skel(list(c),list(l),s,s); sol=Solver(S); kap=0.5
        x1=X*np.exp(-eta/l[0]);x2=X*np.exp(-eta/l[1]);y1=X*np.exp(-kap*eta/l[1]);z1=X*np.exp(-kap*eta/l[0])
        t=solve(sol,x1,x2,y1,z1,verbose=False,itmax=30)
        if t is None: return a,None
        al,par,V,D,r=t
        R=analyse(S,sol,par,V,maxev=40)
        rt={k:[ARROWS[int(e[0])] for e in R[k][0]] for k in R}
        g=[('I','S1'),('S1','M'),('M','I'),('I','S2'),('S2',"I'"),("I'",'I')]; gp=[('S2',"I'"),("M'",'S2'),("I'","M'"),('S1',"I'"),('I','S1'),("I'",'I')]
        def turns(rr,cyc):
            k=0
            while k<len(rr) and rr[k]==cyc[k%6]: k+=1
            return k/6
        # level of w relative to E on I'->I
        yE=sol.image(par,('S2',"I'"),sol.sepr(par,V,'S2','u',('S2',"I'")),("I'",'I'))
        lev=[-l[1]*np.log(abs(e[1]-yE)/X) for k,e in enumerate(R['w'][0]) if ARROWS[int(e[0])]==("I'",'I')][:3]
        levp=[-l[1]*np.log(abs(e[1]-yE)/X) for k,e in enumerate(R["w'"][0]) if ARROWS[int(e[0])]==("I'",'I')][:3]
        w2c=[('I','S2'),('S2',"I'"),("I'",'I')]; w2pc=[('S1',"I'"),('I','S1'),("I'",'I')]
        ok2=rt['w2'][:3]==w2c and all(x in w2c for x in rt['w2']); ok2p=rt["w2'"][:3]==w2pc and all(x in w2pc for x in rt["w2'"])
        # rank of the differentials of the nine gaps in the 15-dim space at the solution
        sv=np.linalg.svd(sol.jac(al))[1]
        return a,dict(res=r,al=np.abs(al).max(),tw=turns(rt['w'],g),twp=turns(rt["w'"],gp),w2=ok2,w2p=ok2p,lev=lev,levp=levp,sv=(sv[0],sv[-1]))
    except Exception as e:
        return a,str(e)
if __name__=='__main__':
    jobs=[]
    for l in [(2,1,2.2),(3,1,4),(1.5,1,1.7),(4,1,3),(2.2,1,2)]:
        for eta in ([6,8,10,12,14] if l[0]<3 else [8,11,14,17,20]):
            jobs.append((l,eta,(-1,0,1),0.05,0.15))
    jobs+=[((2,1,2.2),10,(-1.3,0.2,1),0.05,0.12),((3,1,4),14,(-0.7,0.1,1.2),0.05,0.12)]
    with Pool(len(jobs)) as p: R=p.map(job,jobs,chunksize=1)
    for a,r in R:
        l,eta,c,X,s=a
        if not isinstance(r,dict): print(l,eta,c,'->',r); continue
        p=pred(l,eta,0.5,3); pp=pred((l[2],l[1],l[0]),eta,0.5,3)
        print('l=%s c=%s eta=%g res %.0e |alpha| %.1e  turns(w on gamma)=%.2f turns(w\' on gamma\')=%.2f w2 trapped %s w2\' trapped %s'%(l,c,eta,r['res'],r['al'],r['tw'],r['twp'],r['w2'],r['w2p']))
        print('     levels w: ',np.round(r['lev'],1),' recursion',np.round(p,1),'| w\':',np.round(r['levp'],1),' recursion',np.round(pp,1),' sing.values of d(gaps)',np.round(r['sv'],3))
