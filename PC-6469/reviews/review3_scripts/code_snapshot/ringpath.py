"""Follow AdS5 ring solutions along straight legs in (log kappa, log(Omega1-1), Omega2) and append one JSON line per solution.
usage: ringpath.py START TAG TMAX leg [leg ...]     START = stored .npz or 'a,nu[,spin]' (flat-ring seed); environment N=n1,n2,m;  leg = kappa,Omega1[,Omega2]
Data: solution/data/TAG.jsonl, last solution: scratch/TAG.npz
"""
import sys,json,time,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ringsolve import *
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); data=os.path.join(root,'data'); scr=os.path.join(os.path.dirname(root),'scratch')
def record(fn,r):
    c=r.charges(); X=r.rims(); d=dict(kap=r.kap,O1=r.O1,O2=r.O2,S=c['S'],J1=c['J1'],J2=c['J2'],kerr=c['kaperr'],xi2=float(r.xi2()),a=r.g.a,nu=-1/r.g.yh,n=[r.g.n1,r.g.n2,r.g.m],rims=X,spin=r.spin)
    with open(fn,'a') as f: f.write(json.dumps(d)+'\n')
if __name__=='__main__':
    os.makedirs(data,exist_ok=True); start,tag,tmax=sys.argv[1],sys.argv[2],float(sys.argv[3]); legs=[tuple(map(float,z.split(','))) for z in sys.argv[4:]]; t0=time.time(); fn=os.path.join(data,tag+'.jsonl')
    N=tuple(map(int,os.environ.get('N','10,16,20').split(',')))
    if start.endswith('.npz'):
        if os.environ.get('MODE')=='car': r=carried(Ring.load(start),n=N)      # the stored metric is its own reference
        else:
            r=reload(start); z=r
            if (z.g.n1,z.g.n2,z.g.m)!=N or abs(z.g.mp-np.sqrt(2/(1-z.g.yh)))>1e-12: r=analytic(r,r.g.a,-1/r.g.yh,r.kap,r.O1,n=N)
    else: p=start.split(','); r=er_start(float(p[0]),float(p[1]),N,spin=int(p[2]) if len(p)>2 else 1)
    if os.environ.get('SPIN')=='2' and r.spin==1: r.newton(tol=1e-9); r=to_spin2(r)
    print(r.newton(tol=1e-9),report(r),'pole %.2f'%pole(r),flush=True)
    if start.endswith('.npz') and os.environ.get('SPIN')=='2': record(fn,r)
    def cb(z): z.save(os.path.join(scr,tag+'.npz')); record(fn,z)
    if start.endswith('.npz')==False: record(fn,r)
    car=os.environ.get('MODE')=='car'          # MODE=car: the previous solution is the reference metric of the next step
    if car: r=carried(r); print('own reference',r.newton(tol=1e-9),report(r),flush=True); cb(r)
    for l in legs:
        r,ok=go(r,*l,pull=False,h0=.05,hmax=float(os.environ.get('HMAX','.15')),cb=cb,tmax=tmax-(time.time()-t0)) if car else follow(r,*l,cb=cb,tmax=tmax-(time.time()-t0)); print('leg',l,ok,'%.0f s'%(time.time()-t0),flush=True)
        if not ok: break
