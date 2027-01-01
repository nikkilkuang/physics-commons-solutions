"""Follow solutions of the limit problem Omega1 -> 1 along straight legs in (log kappa, Omega2); one JSON line per solution.
usage: nullpath.py START TAG TMAX leg [leg ...]    START = stored .npz or 'kappa,Yh,w' (thin string from the analytic reference); leg = kappa[,Omega2]
environment: N=n1,n2,m; MX, MXO: grading of the x-nodes toward the inner and the outer pole; MODE=car: previous solution as reference metric; SPIN=2; HMAX; YH=p[,p..]: Yh ~ kappa^p (per leg), W=w[,w..]: final value of w per leg, FD, RX: see nullsolve.py (MODE=car)
Data: solution/data/TAG.jsonl (Se=lim S(Omega1-1), f=lim J1(Omega1-1)^2=lim Phi(Omega1-1), J2e=lim J2(Omega1-1)); last solution: scratch/lim/TAG.npz"""
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nullsolve import *
scr=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'scratch','lim'); os.makedirs(scr,exist_ok=True)
if __name__=='__main__':
    start,tag,tmax=sys.argv[1],sys.argv[2],float(sys.argv[3]); legs=[tuple(map(float,z.split(','))) for z in sys.argv[4:]]; t0=time.time(); N=tuple(map(int,os.environ.get('N','12,14,22').split(','))); car=os.environ.get('MODE')=='car'; spin=int(os.environ.get('SPIN','1')); fn=os.path.join(DATA,tag+'.jsonl')
    if os.path.exists(fn): os.remove(fn)
    if start.endswith('.npz'):
        r=NRing.load(start)
        if car or (r.g.n1,r.g.n2,r.g.m)!=N or r.g.mx!=MX or r.g.mxo!=MXO or spin!=r.spin: r=carried_lim(r,n=N,spin=max(spin,r.spin),mx=MX,mxo=MXO)          # own reference on the requested grid
        if not car: z=NRing(r.g,r.kap,r.O2,r.w,r.spin); z.ref_analytic(); z.u1,z.u2=r.u1.copy(),r.u2.copy(); r=z
    else: k,Y,w=map(float,start.split(',')); r=NRing(NGrid(-Y,*N,mx=MX,mxo=MXO),k,0.0,w,spin); r.ref_analytic()
    print(r.newton(maxit=22,tol=1e-9),rep(r),'dip %.2f'%dipole(r),flush=True); record(tag,r)
    keep=os.environ.get('KEEP')=='1'            # KEEP=1: store every solution (restart points)
    def cb(z):
        z.save(os.path.join(scr,tag+'.npz')); record(tag,z)
        if keep: z.save(os.path.join(scr,'%s_k%.3f_O%s.npz'%(tag,z.kap,'%.2f'%z.O2 if abs(z.O2-round(z.O2,2))<1e-9 else '%.4f'%z.O2)))
    ps=[float(v) for v in os.environ.get('YH','1.0').split(',')]; ws=[float(v) for v in os.environ['W'].split(',')] if 'W' in os.environ else []; hm=float(os.environ.get('HMAX','.12'))
    for i,l in enumerate(legs):
        p=ps[min(i,len(ps)-1)]; wt=ws[min(i,len(ws)-1)] if ws else None
        left=tmax-(time.time()-t0); r,ok=go_lim(r,*l,cb=cb,tmax=left,hmax=hm,yh=(lambda Y0,k0:lambda k:Y0*(k/k0)**p)(-r.g.yh,r.kap),w=wt) if car else follow_lim(r,*l,cb=cb,tmax=left,hmax=hm); print('leg',l,ok,'%.0f s'%(time.time()-t0),flush=True)
        if not ok: break
    r.save(os.path.join(scr,tag+'_end.npz'))
