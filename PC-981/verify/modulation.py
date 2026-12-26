"""STEP X11 (rigorous).  The periodic function of the mass law is not constant.  For S0=2 pi k/256 let r_N be the area radius of the first marginally trapped sphere on the ray N={eta=1}
of the solution through Y(-A1,S0), in the units in which the scale of the DSS solution in the infinite past is sigma_*, sigma_*(0)=1.  With t=ln A1-nu S0:
   varpi(t)=ln(r_N/2)-gamma t   (function G_- of section 7).    ln r_N is enclosed as follows (section 9.6):
 (1) ln sigma~(t=0)=-int_0^{S0} mu(1+b_0)dS-int_{-inf}^0 mu[b(-A1 e^{nu t},S0+t)-b_0(S0+t)]dt, b=(B kappa_1)(y^A), gauge (8.2): polynomials, Gauss-Legendre on the S-panels,
     error 8 M rho^{-2n}/(1-1/rho) per interval of half length 1 (M: bound on the Bernstein ellipse rho=4), tail t<-6 pi bounded with |b(A)-b_0|<=2 N_q N_k |A|/A1.  Errors of b: the
     stored polynomial for kappa against the functional kappa of the polynomial state, and the exact orders 0,1 (eD; for b(A)-b_0 this is <=2 eD|A|/A1 by Schwarz' lemma in A); the distance of the
     exact solution from the polynomial state: radii Dx,Dl,W0 of fate.py (x and ln g on [0,b], q at 0) and 2 x_1^2 kappa_1=x_1 g_1-int_0^{x_1} g dx (function db);
 (2) stage N: sigma~(t)=sigma~(0) e^{-mu t};   (3) on the last cone of fate.py, y=1-2m/r:  r(v1)e^{-tz}<=r_N<=r(1)(1-y(1))  (Lemma 8.2 on a ray v1<=1; r_v>0 before; dy/dtau'>=-1+y).
usage: modulation.py mA.npz resA.json correction.json fate_neg.pkl mNneg.npz mNneg_res.json out.json nproc"""
import sys,os,json,pickle; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np,fate,ends; from fate import *
G4={}
def init(a):
    mA=np.load(a[1]); R=json.load(open(a[2])); co=json.load(open(a[3])); P=int(mA['P']); s=dict(P=P,A1=float(mA['A1']),mu=float(mA['mu']),nu=float(mA['nu']),LS=2*np.pi/P,q=[mA['q%d'%i] for i in range(P)],k=[mA['k%d'%i] for i in range(P)]); s['lam']=np.exp(2*np.pi*s['nu'])
    s['Nq']=max(abs(c).sum() for c in s['q'])*(1+1e-9); s['Nk']=max(abs(c).sum() for c in s['k'])*(1+1e-9); s['eD']=2*s['Nq']*(max(R[str(i)]['e_k'] for i in range(P))+co['delta']['k'])*1.001+2*(max(rnd(c) for c in s['q'])*s['Nk']+max(rnd(c) for c in s['k'])*s['Nq']); s['gam']=0.37396071601257407; s['sg']=-1.
    lq,lk=s['q'][0].shape[1]-1,s['k'][0].shape[1]-1; mm=s['q'][0].shape[0]+s['k'][0].shape[0]-2; s['deg']=lq+lk; h2=s['LS']/2; M=2*s['mu']*2*s['Nq']*s['Nk']*4.475**(lq+lk)*np.exp(mm*s['nu']*h2*1.125); s['eQ']=8*M*4.**-96/(1-.25)*h2; s['tail']=s['mu']*2*s['Nq']*s['Nk']/s['nu']/s['lam']**3*1.001; G4.update(s)
    z=[R[str(i)]['cells'] for i in range(P)]; one=lambda c,k:np.array(c[k])[(np.array(c['eta'])[:-1]<=1+1e-9)&(np.array(c['eta'])[1:]>=1-1e-9)]; u=1+1e-9; g4=dict(x0=min(one(c,'a0lo').min() for c in z)/u,x1=max(one(c,'a0hi').max() for c in z)*u,g1=max(one(c,'g').max()*(1+one(c,'e_g').max()) for c in z)*u,k1=max(one(c,'k').max()+one(c,'e_k').max() for c in z)*u,B=max(R[str(i)]['sup_B'] for i in range(P))*u); G4.update(g4)      # bounds at eta=1 for |A|<=A1 (maximum principle; x has no zeros: StageA.qmin>0)
    assert StageA(a[1],a[2],16,400).qmin>0; G4['past']=float(db(np.load(os.path.join(os.path.dirname(a[4]),'fate_past_16_400.npz'))['tb']).max())
    G4['N']=StageN(a[5],a[6],400); G4['F']=pickle.load(open(a[4],'rb'))['res']
def db(r):
    """bound of |b(exact state)-b(polynomial state)|, b=2 q(0) kappa(1); r: rows of radii (x,phi_x,ln g,kappa,q,H_eta at b; q at 0)"""
    r=np.asarray(r); Dx,Dl,W0=r[...,0],r[...,2],r[...,6]; x0,x1,g1,k1,B=[G4[c] for c in('x0','x1','g1','k1','B')]; e=np.exp(Dl); dk=(2*x1*g1*(e-1)+2*g1*e*Dx)/(2*(x0-Dx)**2)+k1*Dx*(2*x1+Dx)/(x0-Dx)**2; return (2*W0*(k1+dk)+B*dk)*(1+1e-9)
def scale_err(k):
    """effect of the radii of fate.py on ln sigma~(0): last half echo, -6 pi<t<-2 pi, t<-6 pi (radii proportional to A^2)"""
    v=next(u for u in G4['F'] if u['k']==k); ed=np.array(v['ed']); ed=ed[ed[:,2]<0]; assert len(ed)==256 and abs(ed[0,0]+2*np.pi)<1e-9 and abs(ed[-1,1])<1e-9; return G4['mu']*float((db(ed[:,3:])*(ed[:,1]-ed[:,0])).sum()+G4['past']*(4*np.pi+1/(2*G4['nu'])))*(1+1e-9)
def b_(i,w,am):
    """2 q(eta=0) kappa(eta=1) on panel i at the points w (panel variable), am: values of A/A1"""
    q,k=G4['q'][i],G4['k'][i]; f=lambda c,x: C.chebval(x,(np.einsum('mln,jl->jmn',c,C.chebvander(w,c.shape[1]-1))*(am[:,None]**np.arange(c.shape[0]))[:,:,None]).sum(1).T); return 2*f(q,-1.)*f(k,2/B0-1)
def lnsigma(k):
    """enclosure (centre, radius) of ln sigma~(0) for S0=2 pi k/256 (amplitude sg*A1)"""
    P,LS,mu,nu=[G4[c] for c in('P','LS','mu','nu')]; x,w=np.polynomial.legendre.leggauss(48); assert G4['deg']<=95; S0=2*np.pi*k/256; tot=0.; m=256//P
    for i in range(k//m+1):                                                                 # int_0^{S0}
        fr=1. if i<k//m else (k%m)/m
        if fr>0: z=(x+1)/2*fr; tot-=float((w*mu*(1+b_(i,2*z-1,0*z))).sum())*LS*fr/2
    n=0; hi=0.; j=k//m; fr=(k%m)/m                                                          # int_{-6 pi}^0 : intervals between the panel boundaries
    if fr==0: j-=1; fr=1.
    while hi>-6*np.pi+1e-9:
        lo=max(hi-fr*LS,-6*np.pi); f0=fr-(hi-lo)/LS; t=lo+(x+1)/2*(hi-lo); w_=2*(f0+(x+1)/2*(hi-lo)/LS)-1; A=G4['sg']*np.exp(nu*t); tot-=float((w*mu*(b_(j%P,w_,A)-b_(j%P,w_,0*A))).sum())*(hi-lo)/2; hi=lo; j-=1; fr=1.; n+=1
    err=(2*np.pi+2/nu)*mu*G4['eD']+n*G4['eQ']+G4['tail']+scale_err(k)+1e-10; return tot,err
def cell(k):
    v=[u for u in G4['F'] if u['k']==k and u['i']==0]; assert len(v)==1 and v[0]['ok'] and abs(v[0]['lo']-k/256)<1e-15; v=v[0]; N=G4['N']; pn=N.panel(v['boxes'][-1]); assert pn['t1']==v['t_end']; nf=8400; i1=8000; Ef=np.linspace(0,B0,nf+1); wf=np.diff(Ef); assert abs(Ef[i1]-1)<1e-12
    en=N.enclose(pn,v['lo'],v['lo'],1.,1.,Ef); q,H,p,Z=[en[c] for c in F4]; q,p,Z=[Iv(z.m,z.r+finer(t,Ef)) for z,t in((q,v['W'][0]),(p,v['Dp']),(Z,v['W'][2]))]; K=Cells(q,H,p,Z,wf,wf,kern=False); y=K.gb*inv(K.g); b=None
    for good in(.97,.9,.99):
        b_t,_=ends.search(K,wf,good=good)
        if b_t is not None and (b is None or np.log(K.x.lo[b_t['v1']])-b_t['tz']>np.log(K.x.lo[b['v1']])-b['tz']): b=b_t
    assert b is not None and b['v1']<i1; ls,e=lnsigma(k); up=np.log(K.x.hi[i1-1])+np.log(1-max(y.lo[i1-1],0.)); dn=np.log(K.x.lo[b['v1']])-b['tz']; c=ls-G4['mu']*v['t_end']-np.log(2)-G4['gam']*(np.log(G4['A1'])-G4['nu']*2*np.pi*k/256); e+=1e-9; return k,dn+c-e,up+c+e,e
if __name__=='__main__':
    a=sys.argv; init(a); print('scale: quadrature error per interval %.1e, tail %.1e, error of the polynomial for B kappa_1 %.1e, effect of the radii of fate.py on ln sigma %.1e'%(G4['eQ'],G4['tail'],G4['eD'],max(scale_err(k) for k in range(256))))
    with Pool(int(a[8])) as p: o=np.array(p.map(cell,range(256),chunksize=4))
    i,j=o[:,1].argmax(),o[:,2].argmin(); print('enclosures of varpi at 256 phases, widths %.4f..%.4f, error of ln sigma %.1e; largest lower bound %.4f (k=%d), smallest upper bound %.4f (k=%d)'%((o[:,2]-o[:,1]).min(),(o[:,2]-o[:,1]).max(),o[:,3].max(),o[i,1],o[i,0],o[j,2],o[j,0])); d=o[i,1]-o[j,2]; print('max varpi - min varpi >= %.4f  %s'%(d,'OK: varpi is not constant' if d>0 else 'FAILS')); json.dump(dict(ok=bool(d>0),osc=float(d),k=o[:,0].tolist(),lower=o[:,1].tolist(),upper=o[:,2].tolist()),open(a[7],'w'),indent=1)
