"""STEP X2 (rigorous: double precision with a priori rounding error bounds).  The panel polynomials q,H,p,g,k of manifold.py are exact objects; x=int_0^eta q.
Sup bounds over a panel (S or S0, t or complex |A|<=A1, 0<=eta<=b) of the polynomials
   dp=x p_eta+2qp-H_eta,  dg=g_eta-x p^2 q g,  dk=2x k_eta+4qk-x p^2 q g,
   rq=Lq+mu B(k-[k1])q,  rH=LH-mu B k x p,  rz=L(H_eta)+mu H_eta-mu[B k H_eta+B q p(x p^2 g/2-3k)],   L=nu A d_A+d_S+mu(eta-1)d_eta  or  d_t+mu(eta-1)d_eta
are obtained from their values on an oversampled grid: a trigonometric polynomial of degree n satisfies |f(th)|>=|f|_sup cos(n(th-th*)) for |th-th*|<=pi/n
(M. Riesz), hence sup<=max_grid/cos(n h/2) for spacing h; Chebyshev variables: th=arccos, h=pi/m; complex A on |A|=A1: degree/2, h=2pi/N.
From dp,dg,dk follow bounds of p-p[q,H], g-g[q,H], k-k[q,H] (exact functionals) and of the residuals  LY-mu N(Y)  of (q,H) and of the equation for H_eta.
usage: manifold_residual.py A mA.npz out.json nproc | manifold_residual.py N mN.npz mA.npz out.json nproc"""
import sys,time,json,os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np; from multiprocessing import Pool; from numpy.polynomial import chebyshev as C
U=2.0**-53; INF=1+1e-9; B0=1.05
class V:
    """array of computed values + uniform absolute error bound"""
    __slots__=('v','e')
    def __init__(s,v,e): s.v=v; s.e=e
    def m(s): return float(np.abs(s.v).max())
    def __add__(s,o):
        if not isinstance(o,V): return V(s.v+o,s.e+2*U*(s.m()+abs(o)))
        r=s.v+o.v; return V(r,(s.e+o.e+2*U*(s.m()+o.m()))*INF)
    __radd__=__add__
    def __neg__(s): return V(-s.v,s.e)
    def __sub__(s,o): return s+(-o)
    def __mul__(s,o):
        if not isinstance(o,V): return V(s.v*o,(abs(o)*s.e+4*U*abs(o)*s.m())*INF)
        a,b=s.m(),o.m(); return V(s.v*o.v,(a*o.e+b*s.e+s.e*o.e+6*U*a*b)*INF)
    __rmul__=__mul__
def lob(m,n):                                                     # T_k at cos(pi(1-i/m)), i=0..m ; reduced arguments, error <4U
    i=np.arange(m,-1,-1)[:,None]*np.arange(n+1)[None,:]%(2*m); return np.cos(np.pi*np.minimum(i,2*m-i)/m)
def der(c,ax,L):                                                  # derivative coefficients (interval length L); long double, then rounded
    r=C.chebder(c.astype(np.longdouble),axis=ax)*(2/np.longdouble(L)); return r.astype(float),1.2*U*float(abs(r).sum())+1e-18*float((abs(np.moveaxis(c,ax,-1))*np.arange(c.shape[ax])**3.).sum())*2/L
def integral(c): r=C.chebint(c.astype(np.longdouble),lbnd=-1,axis=2)*(np.longdouble(21)/40); return r.astype(float),1.2*U*float(abs(r).sum())+1e-18*float(abs(c).sum())
class Panel:
    def __init__(s,cf,kind,mu,nu,LS,Lt,ov=(2.,2.,2.)):
        """cf: dict of coefficient arrays (a,l,n); a: powers of A/A1 (kind 'A') or Chebyshev in t (kind 'N')"""
        s.kind=kind; s.mu=mu; q,H,p,g,k=[cf[c] for c in 'qHpgk']; s.F={}
        def put(nm,c,e=0.): s.F[nm]=(c,e+(sum(c.shape)+24)*U*float(abs(c).sum())*INF)      # (coefficients, uniform error of computed values)
        for nm,c in (('q',q),('H',H),('p',p),('g',g),('k',k)): put(nm,c)
        for nm,c in (('x',integral(q)),('qe',der(q,2,B0)),('He',der(H,2,B0)),('pe',der(p,2,B0)),('ge',der(g,2,B0)),('ke',der(k,2,B0))): put(nm,*c)
        he,ee=der(H,2,B0); hee,e2=der(he,2,B0); put('Hee',hee,e2+ee*2*len(he[0,0])**2/B0)
        def dt(c,e0=0.):
            if kind=='A': m=np.arange(c.shape[0])[:,None,None]; a=nu*m*c; b,eb=der(c,1,LS); n=a.copy(); n[:,:b.shape[1]]+=b; return n,3*U*float(abs(a).sum()+abs(b).sum())+eb+e0*(nu*c.shape[0]+2*c.shape[1]**2/LS)
            r,e=der(c,0,Lt); return r,e+e0*2*c.shape[0]**2/Lt
        put('qt',*dt(q)); put('Ht',*dt(H)); put('zt',*dt(he,ee))
        D=lambda *fs:tuple(sum(cf_[ax]-1 for cf_ in fs) for ax in range(3)); X=(q.shape[0],q.shape[1],q.shape[2]+1); s.deg=np.max([D(X,p.shape,p.shape,q.shape,g.shape),D((q.shape[0],q.shape[1],1),q.shape,p.shape,X,p.shape,p.shape,g.shape)],0); s.deg=np.array(D(X,p.shape,p.shape,q.shape,g.shape))      # degree of dg,dk
        s.degz=np.array(D((q.shape[0],q.shape[1],1),q.shape,p.shape,X,p.shape,p.shape,g.shape)); s.ov=ov
    def run(s,cond=True):
        """grid for the degree of dg,dk (5 factors); rz has 7 factors: its bound uses the factor for its own degree"""
        dA,dS,dn=s.deg; mS,mn=int(np.ceil(s.ov[1]*dS)),int(np.ceil(s.ov[2]*dn)); ES,En=lob(mS,dS),lob(mn,dn)
        if s.kind=='A': N=2*int(np.ceil(s.ov[0]*dA/2)); i=np.arange(N//2+1)[:,None]*np.arange(dA+1)[None,:]%N; Et=np.exp(2j*np.pi*i/N); fac=lambda d:1/(np.cos(np.pi*d[0]/(2*N))*np.cos(np.pi*d[1]/(2*mS))*np.cos(np.pi*d[2]/(2*mn)))
        else: mt=int(np.ceil(s.ov[0]*dA)); Et=lob(mt,dA); fac=lambda d:1/(np.cos(np.pi*d[0]/(2*mt))*np.cos(np.pi*d[1]/(2*mS))*np.cos(np.pi*d[2]/(2*mn)))
        part={nm:np.tensordot(np.tensordot(c,ES[:,:c.shape[1]],(1,1)),En[:,:c.shape[2]],(1,1)) for nm,(c,e) in s.F.items()}      # (a,s,j)
        eta=B0*(1+np.cos(np.pi*np.arange(mn,-1,-1)/mn))/2; mx={}; mn_={}; prof={}
        def pr(nm,v): z=np.abs(v.v).max((0,1))+v.e; prof[nm]=np.maximum(prof.get(nm,0*z),z)
        def rec(nm,v): mx[nm]=max(mx.get(nm,0.),v.m()+v.e)
        ch=max(1,int(1e6/(len(ES)*len(En)))); mu=s.mu
        for i0 in range(0,len(Et),ch):
            f={nm:V(np.tensordot(Et[i0:i0+ch,:c.shape[0]],c,(1,0)),s.F[nm][1]) for nm,c in part.items()}; q,H,p,g,k,x=[f[c] for c in('q','H','p','g','k','x')]; et=V(eta[None,None,:]-1,4*U)
            B=V(2*q.v[...,:1],2*q.e); xp=x*p; qp=q*p; G5=xp*qp*g; rec('dp',x*f['pe']+2.*qp-f['He']); dg=f['ge']-G5; rec('dg',dg); rec('dg_rel',V(dg.v/g.v,(dg.e+dg.m()*(g.e+4*U*g.m()))/(max(np.abs(g.v).min()-g.e,1e-9)))); rec('g0',V(g.v[...,:1]-1.,g.e+4*U)); rec('dk',2.*(x*f['ke'])+4.*(q*k)-G5)
            Bk=B*k; i1=s.k1(f,part,Et[i0:i0+ch],ES) if s.kind=='A' else None
            rec('rq',f['qt']+mu*(et*f['qe'])+mu*((Bk-B*i1 if s.kind=='A' else Bk)*q)); rec('rH',f['Ht']+mu*(et*f['He'])-mu*(Bk*xp)); rec('rz',f['zt']+mu*f['He']+mu*(et*f['Hee'])-mu*(Bk*f['He']+B*qp*(.5*(xp*(p*g))-3.*k)))
            for nm in ('q','H','p','g','k','x','He'): rec('sup_'+nm,f[nm])
            for nm in ('q','p','g','k','He'): pr(nm,f[nm])
            a0v=np.abs(x.v[...,1:]/eta[1:]); lo=np.concatenate([[np.abs(q.v[...,0]).min()],a0v.min((0,1))]); hi=np.concatenate([[np.abs(q.v[...,0]).max()],a0v.max((0,1))]); prof['a0lo']=np.minimum(prof.get('a0lo',lo),lo); prof['a0hi']=np.maximum(prof.get('a0hi',hi),hi); gl=np.abs(g.v).min((0,1))-g.e; prof['glo']=np.minimum(prof.get('glo',gl),gl); gd=np.abs(np.diff(g.v,axis=-1)).max((0,1))+2*g.e; prof['gd']=np.maximum(prof.get('gd',gd),gd)
            rec('sup_xp',xp); rec('sup_B',B); a0=np.abs(x.v[...,1:]/eta[1:]); a00=np.abs(q.v[...,0]); mn_['a0']=min(mn_.get('a0',1e9),a0.min(),a00.min()); mn_['q']=min(mn_.get('q',1e9),(q.v.real.min() if s.kind=='N' else np.abs(q.v).min())); mx['sup_a0']=max(mx.get('sup_a0',0),a0.max(),a00.max()); mx['sup_1/g']=max(mx.get('sup_1/g',0),1/np.abs(g.v).min())
        d1=np.array([np.array(part[c].shape)*0 for c in 'q']); z=lambda *fs:np.array([sum(s.F[c][0].shape[ax]-1 for c in fs) for ax in range(3)])
        dg_={'dp':np.maximum(z('x','pe'),z('q','p')),'dg':s.deg,'dg_rel':None,'g0':z('g'),'dk':s.deg,'rq':np.maximum(z('q','q','k'),z('qe')+[0,0,1]),'rH':z('q','k','x','p'),'rz':s.degz,'sup_xp':z('x','p'),'sup_B':z('q')}; out={}
        for nm,v in mx.items():
            if nm in('sup_a0','sup_1/g','dg_rel'): out[nm]=v*INF; continue
            d=dg_[nm] if nm in dg_ else z(nm[4:]); assert (np.array(d)<[2*N if False else (N if s.kind=='A' else mt),mS,mn]).all(); out[nm]=v*fac(d)*INF
        # lower bounds of a0, |g|: grid value minus (half spacing)*(sup of derivatives from coefficient norms)
        c=s.F['q'][0]; l1=lambda A:float(abs(A).sum())*INF; hA=(np.pi/N if s.kind=='A' else np.pi/(2*mt)); w=lambda A,ax:float((abs(np.moveaxis(A,ax,-1))*np.arange(A.shape[ax])).sum()); lipA=w(c,0)*hA+w(c,1)*np.pi/(2*mS); de,_=der(c,2,B0); lipe=l1(de)*B0/2*np.pi/(2*mn); out['min_a0']=mn_['a0']-lipA-lipe-1e-12; out['min_q']=mn_['q']-lipA-lipe-1e-12
        cg=s.F['g'][0]; out['lip_g']=w(cg,0)*hA+w(cg,1)*np.pi/(2*mS)
        # interval profiles in eta: factor for (t|A,S) by the Riesz lemma; between eta-nodes |f|<=max(ends)+(dth^2/8)|f_thth|, |f_thth|<=deg^2 sup|f| (Bernstein)
        P={}; sup={'q':out['sup_q'],'p':out['sup_p'],'g':out['sup_g'],'k':out['sup_k'],'He':out['sup_He']}
        for nm in sup: dgr=z(nm); P[nm]=(np.maximum(prof[nm][1:],prof[nm][:-1])*fac([dgr[0],dgr[1],0])+(np.pi/mn)**2/8*dgr[2]**2*sup[nm])*INF
        P['a0hi']=np.maximum(prof['a0hi'][1:],prof['a0hi'][:-1])*fac([*z('q')[:2],0])*INF+lipe; P['a0lo']=np.minimum(prof['a0lo'][1:],prof['a0lo'][:-1])-lipA-lipe-1e-12; gm=np.minimum(prof['glo'][1:],prof['glo'][:-1])-out['lip_g']; P['glo']=np.sqrt(np.maximum(gm**2-(prof['gd']/2+out['lip_g'])**2,0))*(1-1e-12)-(np.pi/mn)**2/8*(cg.shape[2]-1)**2*sup['g'];      # chord between two points outside the disc of radius gm
        P['eta']=eta; out['prof']=P; return out
    def k1(s,f,part,Et,ES):
        c=s.F['k'][0]; T1=np.cos(np.arange(c.shape[2])*np.arccos(2/B0-1)); return V(np.tensordot(Et[:,:c.shape[0]],np.tensordot(ES[:,:c.shape[1]],c@T1,(1,1)),(1,1))[...,None],s.F['k'][1]+200*U*float(abs(c).sum()))
def errors(o,kind,mu):
    """eta-profiles and sup of the errors e_p,e_g,e_k of p,g,k with respect to the exact functionals of (q,H), and eps_q,eps_H,eps_z = residuals LY-mu N(Y)"""
    P=o['prof']; et=P['eta']; h=np.diff(et); a,A_=P['a0lo'],np.maximum.accumulate(P['a0hi']); assert a.min()>0; q,p,g,k,He=[P[c] for c in('q','p','g','k','He')]; X=et[1:]*P['a0hi']; w=(et[1:]**2-et[:-1]**2)/2; B=o['sup_B']; Bx=o['sup_xp']
    # (x^2 dp)_eta=x d_p  =>  |dp|<=D_p int|x|/|x|^2,  |x|=eta|a0|
    ep=o['dp']*A_/(2*a*a)*INF; gi=1/(np.full(len(h),.999) if kind=='N' else P['glo']); assert gi.min()>0
    lg=(-np.log(1-o['g0'])+np.cumsum(h*(o['dg']*gi+X*q*ep*(2*p+ep))))*INF; assert lg.max()<.1; eg=g*(np.exp(lg)-1)*INF     # (g^/g)'=(g^/g)[d_g/g^+x(p^^2-p^2)q]; real case: g>=1
    # (2x^2 dk)_eta=x[d_k+xq(p^^2 g^-p^2 g)]: |dk|<=(1/2|x|^2) int|x|F, a mean of |a0|F with weights eta'd eta'
    F=P['a0hi']*(o['dk']+X*q*((2*p*ep+ep**2)*(g+eg)+p*p*eg)); cu=np.cumsum(F*w); m2=cu/et[1:]**2; m1=np.concatenate([[F[0]/2],cu[:-1]/et[1:-1]**2]); ek=np.maximum(m1,m2)/(2*a*a)*INF; i1=np.searchsorted(et,1)-1; k1=max(ek[max(i1-1,0):i1+2]) if kind=='A' else 0.
    n_=len(h); ic=np.unique(np.round(np.linspace(0,1,257)*n_).astype(int)); red=lambda v,f:[float(f(v[i:j])) for i,j in zip(ic,ic[1:])]
    if kind=='A': o['cells']={'eta':[float(et[i]) for i in ic],**{k:red(P[k],np.min if k in('a0lo','glo') else np.max) for k in('q','p','g','k','He','a0hi','a0lo','glo')},'e_p':red(ep,np.max),'e_g':red(eg,np.max),'e_k':red(ek,np.max)}      # used by correction.py (sup, inf on eta-cells)
    xp=np.minimum(X*p,Bx); dq=B*q*(ek+k1); dH=B*(ek*(xp+X*ep)+k*X*ep); W=.5*(X*(((p+ep)**2-p*p)*(g+eg)+p*p*eg))+3*ek; dz=B*(ek*He+q*(ep*(.5*xp*p*g+3*k)+(p+ep)*W))
    o.update(e_p=float(ep.max()),e_g=float((eg/g).max()),e_k=float(ek.max()),eps_q=float((o['rq']+mu*dq.max())*INF),eps_H=float((o['rH']+mu*dH.max())*INF),eps_z=float((o['rz']+mu*dz.max())*INF)); idx=np.linspace(0,len(h),65).astype(int); o['prof']={'eta':[float(et[i]) for i in idx],'e_p':[float(ep[i:j].max()) for i,j in zip(idx,idx[1:])],'e_g':[float(eg[i:j].max()) for i,j in zip(idx,idx[1:])],'e_k':[float(ek[i:j].max()) for i,j in zip(idx,idx[1:])]}; return o
G={}
def ini(*f): G['d']=[np.load(x) for x in f]                       # opened separately in every process
def jobA(i):
    d=G['d'][0]; P=int(d['P']); cf={c:d['%s%d'%(c,i)] for c in 'qHpgk'}; o=errors(Panel(cf,'A',float(d['mu']),float(d['nu']),2*np.pi/P,None,(2.2,2.2,2.2)).run(),'A',float(d['mu'])); e=G['d'][0]; j=(i+1)%P; sg=-1 if i==P-1 else 1; one=lambda c:c.sum(1)-0.; lft=lambda c:(c*(-1.)**np.arange(c.shape[1])[None,:,None]).sum(1); J={}
    for c in 'qH': df=one(cf[c])-(sg if c=='H' else 1)*lft(d['%s%d'%(c,j)]); J[c]=df; o['jump_'+c]=float(abs(df[2:]).sum())+40*U*float(abs(cf[c]).sum())
    dz,_=der(J['H'][:,None,:],2,B0); o['jump_z']=float(abs(dz[2:]).sum())+40*U*float((abs(cf['H'])*np.arange(cf['H'].shape[2])**2).sum())*2/B0; return o
def jobN(i):
    """box i=[a,b]x[t0,t1] of stage N; jumps against the previous box (or the stage A polynomial at A=sign*A1), restricted to [a,b] by exact re-expansion up to rounding"""
    d,dA=G['d']; bx=d['box'][i]; a,b,t0,t1,par=bx[:5]; par=int(par); cf={c:d['%s_%d'%(c,i)] for c in 'qHpgk'}; o=errors(Panel(cf,'N',float(d['mu']),None,2*np.pi*(b-a),t1-t0).run(),'N',float(d['mu'])); J={}
    for c in 'qH':
        new=(cf[c]*(-1.)**np.arange(cf[c].shape[0])[:,None,None]).sum(0)
        if par>=0: cA=d['%s_%d'%(c,par)].sum(0); pa,pb=d['box'][par][:2]
        else: PA=int(dA['P']); iA=int(np.floor(a*PA+1e-9)); cA=np.tensordot(float(d['sign'])**np.arange(len(dA['%s%d'%(c,iA)])),dA['%s%d'%(c,iA)],1); pa,pb=iA/PA,(iA+1)/PA
        assert pa<=a and b<=pb; L=max(cA.shape[0],new.shape[0])-1; w=-np.cos(np.pi*np.arange(L+1)/L); ww=2*((a+(b-a)*(1+w)/2)-pa)/(pb-pa)-1; old=np.linalg.solve(C.chebvander(w,L),C.chebvander(np.clip(ww,-1,1),cA.shape[0]-1)@cA) if (pa,pb,L+1)!=(a,b,cA.shape[0]) else cA
        K,N=max(old.shape[0],new.shape[0]),max(old.shape[1],new.shape[1]); df=np.zeros((K,N)); df[:old.shape[0],:old.shape[1]]+=old; df[:new.shape[0],:new.shape[1]]-=new; J[c]=df; o['jump_'+c]=float(abs(df).sum())+2000*U*float(abs(cf[c]).sum())
    dz,_=der(J['H'][None],2,B0); o['jump_z']=float(abs(dz).sum())+2000*U*float((abs(cf['H'])*np.arange(cf['H'].shape[2])**2).sum())*2/B0; return o
if __name__=='__main__':
    a=sys.argv; t0=time.time(); npr=int(a[-1]); d=np.load(a[2])
    if a[1]=='A': jobs=list(range(int(d['P']))); fn=jobA; ini_=(a[2],); lab=['%d'%i for i in jobs]
    else: jobs=list(range(len(d['box']))); fn=jobN; ini_=(a[2],a[3]); lab=['%d'%i for i in jobs]
    with Pool(npr,ini,ini_) as pool: R=pool.map(fn,jobs,chunksize=1)
    json.dump(dict(zip(lab,R)),open(a[-2],'w')); f=lambda k:max(r[k] for r in R); print('%d panels; max of eps_q %.2e eps_H %.2e eps_z %.2e | e_p %.1e e_g %.1e e_k %.1e | raw rq %.1e rH %.1e rz %.1e dp %.1e dg %.1e dk %.1e | jumps q %.1e H %.1e z %.1e | min a0 %.3f sup g %.3g sup k %.3g sup p %.3g   %.0fs'%(len(R),*[f(k) for k in('eps_q','eps_H','eps_z','e_p','e_g','e_k','rq','rH','rz','dp','dg','dk','jump_q','jump_H','jump_z')],min(r['min_a0'] for r in R),f('sup_g'),f('sup_k'),f('sup_p'),time.time()-t0))
