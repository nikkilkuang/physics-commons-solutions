"""Follow AdS5 black Saturns (common kappa, Omega_i) along straight legs; one JSON line per solution in solution/data/TAG.jsonl.
usage: saturnpath.py START TAG TMAX leg [leg ...]    START = stored Saturn .npz, or ring:FILE.npz (a stored ring; a small hole is added);  leg = kappa,Omega1[,Omega2]
environment: NS=n1,n2,n3,m,n4,m4; MODE=car; SPIN=2; HMAX; KEEP=1 (store every solution); saturnsolve.py: MXS, MXP, FD, REG; LOGV must be 0"""
import sys,json,time,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from saturnsolve import *
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); data=os.path.join(root,'data'); scr=os.path.join(os.path.dirname(root),'scratch'); os.makedirs(scr,exist_ok=True)
def record(fn,r):
    c=r.charges(); d=dict(kap=r.kap,O1=r.O1,O2=r.O2,S=c['S'],J1=c['J1'],J2=c['J2'],Sr=c['Sr'],J1r=c['J1r'],J2r=c['J2r'],Sc=c['Sc'],J1c=c['J1c'],J2c=c['J2c'],kerr=max(c['kr'],c['kc']),xi2=max(r.xi2()),axes=[float(v) for v in axesS(r)],a=r.g.a,nu=-1/r.g.yh,uc=r.g.uc,um=r.g.um,n=list(r.g.n),spin=r.spin)
    with open(fn,'a') as f: f.write(json.dumps({k:(float(v) if isinstance(v,(np.floating,float)) else v) for k,v in d.items()})+'\n')
def loadring(fn):
    z=Ring.load(fn); r=Ring(z.g,z.kap,z.O1,z.O2,z.spin); r.ref_analytic(); r.u1,r.u2=z.u1,z.u2; r.newton(tol=1e-9); return r
if __name__=='__main__':
    start,tag,tmax=sys.argv[1],sys.argv[2],float(sys.argv[3]); legs=[tuple(map(float,z.split(','))) for z in sys.argv[4:]]; t0=time.time(); fn=os.path.join(data,tag+'.jsonl'); N=tuple(map(int,os.environ.get('NS','8,8,10,20,10,14').split(',')))
    if start.startswith('ring:'): q=loadring(start[5:]); r=superpose(q,hole_uc(pi**2/2*.7*q.kap/(q.kap**2+q.O1**2)**2),N)
    else:
        r=Saturn.load(start)
        if tuple(r.g.n)!=N or r.g.mx!=MXS or r.g.mxp!=MXP: r=transfer(r,r.g.a,-1/r.g.yh,r.g.uc,r.kap,r.O1,r.O2,n=N)
    car=os.environ.get('MODE')=='car'      # MODE=car: previous solution as reference metric on a fixed coordinate domain
    if car:
        q=loadS(start); r=carriedS(q,q.kap,q.O1,q.O2,n=N,spin=2 if os.environ.get('SPIN')=='2' else None)
    ok=r.newton(tol=1e-9,maxit=14); print(ok,reportS(r),flush=True)
    keep=os.environ.get('KEEP')=='1'; os.makedirs(os.path.join(scr,'keep'),exist_ok=True)
    def cb(z):
        z.save(os.path.join(scr,tag+'.npz')); record(fn,z)
        if keep: z.save(os.path.join(scr,'keep','%s_k%.4f_%.4f_%.3f.npz'%(tag,z.kap,z.O1,z.O2)))
    if ok:
        cb(r)
        for l in legs:
            r,ok=(goS if car else followS)(r,*l,cb=cb,hmax=float(os.environ.get('HMAX','.2' if car else '.35')),tmax=tmax-(time.time()-t0)); print('leg',l,ok,'%.0f s'%(time.time()-t0),flush=True)
            if not ok: break
