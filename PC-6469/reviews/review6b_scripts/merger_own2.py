"""as merger_own.py, but for given r* and p the model is linear in C and D: scan of r* (both branches) and p.  Gives best fits for many choices of points and the profile range: all r* for which some fit has rms < 1.5 x best"""
import sys,itertools; sys.path.insert(0,'reviews/review6b_scripts'); from merger_own import *
GR={}
def grid(o):
    if o not in GR:
        G=[]
        for sg in ((1,-1) if o>1 else (1,)):
            for r in np.linspace(.25,.80,551):
                m=mem(r,o,sg)
                if m is not None and m[0]>0: G.append((r,sg)+m)
        GR[o]=G
    return GR[o]
def scan(o,K,S,F,ps,fD,wf):
    out=[]
    for r,sg,k0,f0,S0,_,_ in grid(o):
        x=K-k0
        if (x<=0).any(): continue
        for p in ps:
            A=np.r_[(x**p/F)*wf,-2*pi*p*x**(p-1)/S][:,None]
            if fD: A=np.c_[A,np.r_[(x*x/F)*wf,-4*pi*x/S]]
            b=-np.r_[((f0-S0*x/(2*pi))/F-1)*wf,S0/S-1]; c,res,_,_=np.linalg.lstsq(A,b,rcond=None); e=A@c-b; out.append((np.sqrt(np.mean(e*e)),k0,2*r/(1+r*r),p,sg,c[0]))
    return out
if __name__=='__main__':
    for o in [float(a) for a in sys.argv[2:]]:
        k,S,f,fd,ke,Je=data(o,4e-3); dd=2*f+k*S/(2*pi)+o*Je; rat=S*dd/(pi*(dd**2-Je**2)); print('\nOmega2=%.2f: %d solutions, coldest kappa %.4f ratio %.4f'%(o,len(k),k[0],rat[0])); best=[]; prof=[]
        for km,drop,n,fD,wf in itertools.product((4e-3,2e-3,1e-3),(0,1,2),(5,7,9,12),(False,True),(1,5)):
            K,SS,F,_,_,_=data(o,km)
            if len(K)<drop+n: continue
            for lab,ps in (('1.5',(1.5,)),('1.75',(1.75,)),('2',(2.,)),('free',np.arange(1.2,2.01,.05))):
                if fD and (lab=='2' or (lab=='free' and n<7)): continue
                q=scan(o,K[drop:drop+n],SS[drop:drop+n],F[drop:drop+n],ps,fD,wf)
                if not q: continue
                b=min(q); best.append((km,drop,n,fD,wf,lab)+b); 
                if lab=='free': prof+=[v[1:3]+(v[0],km,fD,v[3]) for v in q if v[0]<1.5*b[0]+2e-4]
        for lab,sel in (('D=0',lambda v:not v[3]),('D free',lambda v:v[3]),('D=0,p free',lambda v:not v[3] and v[5]=='free'),('D free,p free',lambda v:v[3] and v[5]=='free'),('D=0, kerr<1e-3',lambda v:not v[3] and v[0]==1e-3),('D=0,no drop, kerr<4e-3',lambda v:not v[3] and v[0]==4e-3 and v[1]==0)):
            B=np.array([(v[7],v[8],v[6],v[9]) for v in best if sel(v) and v[6]<1e-2])
            if len(B): print('  %-24s %3d fits: kappa* %.3f..%.3f (median %.3f)  S/S* %.3f..%.3f (median %.3f; 10-90 %%: %.3f..%.3f)  rms %.0e..%.0e  p %.2f..%.2f'%(lab,len(B),B[:,0].min(),B[:,0].max(),np.median(B[:,0]),B[:,1].min(),B[:,1].max(),np.median(B[:,1]),*np.quantile(B[:,1],[.1,.9]),B[:,2].min(),B[:,2].max(),B[:,3].min(),B[:,3].max()))
        if prof: P=np.array([v[:2] for v in prof]); print('  profile (p free, rms<1.5 best+2e-4): kappa* %.3f..%.3f, S/S* %.3f..%.3f'%(P[:,0].min(),P[:,0].max(),P[:,1].min(),P[:,1].max()))
        for v in best:
            if v[0]==4e-3 and v[1]==0 and v[4]==1 and v[2] in (7,12): print('     n=%d D=%d p=%s: kappa* %.3f ratio %.3f p %.2f branch %+d rms %.1e'%(v[2],v[3],v[5],v[7],v[8],v[9],v[10],v[6]))
