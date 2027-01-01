"""Rings that are not in equilibrium by themselves: at given (kappa,Omega1,Omega2) the disk inside the ring carries a conical defect, B/P2=exp(L) on the axis x=1, i.e. the period of phi around it is 2 pi exp(-L/2) proper angle.
   L<0: angle excess (a strut that pushes the ring outward); L=0: balanced ring.  The defect is put into the reference metric; the solution inherits it (the axis conditions of both metrics must agree for a finite xi).
   Question: are there balanced rings with Omega1<=1?  Path parameters: (log kappa, Omega1, Omega2, L), so Omega1<=1 is allowed here.
usage: ringstrut.py START TAG TMAX leg [leg ...]     START = stored .npz; leg = kappa,Omega1,Omega2,L ;  environment: N, MX, MXO, MPF, HMAX, SPIN=2, KEEP=1
Data: solution/data/TAG.jsonl (S, J1, J2, L, rims: proper radii of outer and inner rim as tanh(rho/...) like ringpath.py)"""
import sys,json,time,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import ringsolve as rs; from ringsolve import *
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); scr=os.path.join(os.path.dirname(root),'scratch')
LL=[0.0]; _reg=rs.regular
def regular_strut(q,g,p,X,Y,par=None):
    """regular(), then the prescribed defect on the axis x=1 of patch II: B -> B exp(L s), s=((x-xc)/(1-xc))^2"""
    q=_reg(q,g,p,X,Y,par)
    if p==1 and LL[0]!=0: q=np.array(q); q[3]=q[3]*np.exp(LL[0]*((np.asarray(X)-g.xc)/(1-g.xc))**2)
    return q
rs.regular=regular_strut
def defect(r):
    """ln(B/P2) on the axis x=1 (mean and spread over the y-nodes)"""
    g=r.g; q=r.full(np.einsum('i,fij->fj',interp(g.x2,1.0)[0],r.u2.reshape(r.nf,g.n2,g.m))) if False else np.einsum('i,fij->fj',interp(g.x2,1.0)[0],r.full(r.u2).reshape(-1,g.n2,g.m)); v=np.log(q[3]/q[4]); return float(v.mean()),float(np.ptp(v))
def goL(r,P1,L0,h0=.05,hmax=.12,hmin=1e-3,tmax=1e9,cb=None,tol=1e-8,maxit=8):
    """straight path in (log kappa, Omega1, Omega2, L); the gauge parameter a follows the measured rims, nu the surface gravity"""
    P0=np.array([np.log(r.kap),r.O1,r.O2,L0]); P1=np.array([np.log(P1[0]),*P1[1:]]); Ln=max(np.abs(P1-P0).max(),1e-12); s=0.; h=min(1,h0/Ln); t0=time.time(); lr=lambda r:float(np.mean([np.log(v/(1-v)) for v in r.rims()])); rim=(lr(r),None); x0=lr(r)-np.log(r.g.a/(1-r.g.a))
    while s<1-1e-12:
        h=min(h,1-s); q=P0+(s+h)*(P1-P0); ok=False; LL[0]=float(q[3])
        try:
            r.lu=None; x=np.log(r.g.a/(1-r.g.a)); y=0. if rim[1] is None else rim[1]*h; a=1/(1+np.exp(-x-y-.3*(lr(r)-x-x0))); nu0=-1/r.g.yh; nu=min(1/(1+np.exp(-(np.log(nu0/(1-nu0))-(q[0]-np.log(r.kap))-y))),0.95*(1-a*a)/(1+a*a))
            w=rs.carried(r,a,nu,float(np.exp(q[0])),float(q[1]),float(q[2]),car=1); ok=w.newton(tol=tol,maxit=maxit) and np.isfinite(w.u1).all()
        except (AssertionError,ValueError,FloatingPointError,np.linalg.LinAlgError): ok=False
        if ok:
            r=w; s+=h; rim=(lr(r),(lr(r)-rim[0])/h); h=min(h*(1.5 if w.its<=5 else 1.2 if w.its==6 else .8),hmax/Ln)
            if rs.DIP and dipole(r)>rs.DIP:                                    # coordinate change as in ringsolve.go
                r.lu=None; v=regauged(r,float(np.tanh((dipole(r)-rs.DIP+1.5)/4)))
                if v.newton(tol=tol,maxit=maxit): r=v
            if cb: cb(r)
            print('  s=%.3f L=%.4f (%.4f %.0e) '%(s,q[3],*defect(r))+report(r)[:175],'t=%.0f'%(time.time()-t0),flush=True)
        else:
            h*=.4
            if h*Ln<hmin: return r,False
        if time.time()-t0>tmax: return r,s>=1-1e-12
    return r,True
if __name__=='__main__':
    start,tag,tmax=sys.argv[1],sys.argv[2],float(sys.argv[3]); legs=[tuple(map(float,z.split(','))) for z in sys.argv[4:]]; t0=time.time(); fn=os.path.join(root,'data',tag+'.jsonl'); N=tuple(map(int,os.environ.get('N','18,26,28').split(',')))
    r=Ring.load(start); z=np.load(start); LL[0]=float(z['L']) if 'L' in z else 0.0; L=LL[0]; r=rs.carried(r,n=N,car=1,fp=0)
    if os.environ.get('SPIN')=='2' and r.spin==1: r.newton(tol=1e-9); r=rs.carried(r,spin=2)
    print(r.newton(tol=1e-9),'L=%.4f (%.4f %.0e)'%(L,*defect(r)),report(r),flush=True)
    def cb(z):
        c=z.charges(); d=dict(kap=z.kap,O1=z.O1,O2=z.O2,L=LL[0],Lsol=defect(z)[0],S=c['S'],J1=c['J1'],J2=c['J2'],kerr=c['kaperr'],xi2=float(z.xi2()),axes=[float(v) for v in axes(z)][:1],a=z.g.a,nu=-1/z.g.yh,n=[z.g.n1,z.g.n2,z.g.m],rims=z.rims(),spin=z.spin); open(fn,'a').write(json.dumps(d)+'\n'); g=z.g
        np.savez_compressed(os.path.join(scr,'keep','%s_k%.4f_%.4f_%.3f_L%.3f.npz'%(tag,z.kap,z.O1,z.O2,LL[0])),L=LL[0],logv=rg.LOGV,mx=g.mx,mxo=g.mxo,mp=g.mp,beta=z.beta,th=z.th,a=g.a,yh=g.yh,n1=g.n1,n2=g.n2,m=g.m,c=g.c,kap=z.kap,O1=z.O1,O2=z.O2,spin=z.spin,u1=z.u1,u2=z.u2)
    for l in legs:
        r,ok=goL(r,l,L,cb=cb,tmax=tmax-(time.time()-t0),hmax=float(os.environ.get('HMAX','.12'))); L=LL[0]; print('leg',l,ok,'%.0f s'%(time.time()-t0),flush=True)
        if not ok: break
