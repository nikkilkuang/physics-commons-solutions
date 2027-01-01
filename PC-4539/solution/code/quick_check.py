"""Quick check of the central numbers of solution.md on a laptop (about 1-2 minutes with 4 processes; needs libepm.so, see README).
Scalar model, L=8, small populations.
 1. e=T (psi=0): the event chain must return s=0.
 2. e=0+: transition s*(T) = ln T + ln rho~ and activity k(s*-) > 0 on its active side, for T=0.3, 0.5, 1 and T=inf.
 3. localised trajectories at zero stress: ln Lambda(alpha), minimum over alpha = ln rho_loc; it lies below ln rho~(0+) at every T.
usage: quick_check.py [nproc]"""
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, scan_guided as sg, local_exponent as le
from multiprocessing import Pool
L=8; REF={(.5,.5):0.0,(.3,0):.1216,(.5,0):.3669,(1.,0):.8658,(None,0):.6925}
def job(a):
    if a[0]=='loc': le.SZ={L:(300,24)}; r=le.job((L,a[1],7)); return a,r['lnL'],r['err'],r['v']
    T,e,u0,al=a[1:]; r=sg.job([L,T,e,u0,400,100,al,12,11,'OBc']); return a,(np.log(T) if T else 0)+r['lnrho'],r['err'],r['kT']/(T or 1)
if __name__=='__main__':
    t0=time.time(); epm.G2(L,64,'OBc'); J=[('ec',.5,.5,None,.05),('ec',.3,0.,1.5,.1),('ec',.5,0.,.8,.22),('ec',1.,0.,.45,.35),('ec',None,0.,.3,.55)]+[('loc',a) for a in (.42,.46,.50,.54,.58)]
    with Pool(int(sys.argv[1]) if len(sys.argv)>1 else 4) as p: R=p.map(job,J,chunksize=1)
    print('scalar model, L=8, small populations (log rho~ is biased slightly downwards)')
    for a,s,e,k in R:
        if a[0]=='ec': print('  T=%-4s e=%.1f: %s = %.4f(%.0f)   solution.md: %.4f   %s = %.3f'%(a[1] or 'inf',a[2],'s' if a[1] else 'ln rho~',s,max(1,1e4*e),REF[(a[1],a[2])],'k/r0' if a[1] else 'T k/r0',k))
    l=[(s,a[1]) for a,s,e,k in R if a[0]=='loc']; print('  localised: '+', '.join('ln Lambda(%.2f)=%.3f'%(b,s) for s,b in l)+'  -> ln rho_loc = %.3f'%min(l)[0])
    g=[s-(np.log(a[1]) if a[1] else 0) for a,s,e,k in R if a[0]=='ec' and a[2]==0]; print('  gap ln rho~(0+) - ln rho_loc: '+', '.join('%.2f'%(x-min(l)[0]) for x in g)+'  (T=0.3, 0.5, 1, inf; solution.md 5.5)'); print('  %.0f s'%(time.time()-t0))
