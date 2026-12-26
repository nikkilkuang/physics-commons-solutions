"""The main theorem as a whole (Theorem 3, items 2 and 3; Lemma 3; Proposition 2), off shell and without symmetry.
Written by a referee agent as an independent check, from the text of Sections 1-3, 5 and 6.1 of solution.md only, with its own
derivation of the Noether charge Q and of the symplectic potential Theta.  It shares no code with the other programs.

D = 4, the cuts are 2-tori, 16 pi L = R + a1 Riem^2 + a2 Ric^2 + a3 R^2.
Background: random Killing horizon u = 0 of the form (1.1) (functions of uv, x, y), a solution of no field equation.
Perturbation: random in all ten components, no gauge condition; the cut C_eps moves in all directions.
T(C_eps), the marginal section of the ingoing cone of C_eps, and V, the solution of the clock equation, are computed anew for every eps.
  P^{abcd} = dL/dR_abcd,  Theta^e = 2 P^{abed} D_b h_ad - 2 D_c P^{aecd} h_ad,
  N^{ab} = -2 P^{abcd} D_c xi_d + 4 xi_d D_c P^{abcd},  Q = (1/2) N^{ab} eps_ab..
Entropy form: (2.3) with the clock normalised to 1 on the cut, S = (1 - d/dtau) (1/4) int s^v dA on exp_T(tau V k) at tau = 0,
  s^v = 1 + 2 a1 Rcut + 2 c2 R + c1 (th_k th_l - 2 R_kl), a functional of the surface alone.

usage: check_main_theorem.py seed N [a1,a2,a3]      (N odd: Fourier points per direction)
"""
import os, sys, time
os.environ.setdefault('XLA_FLAGS','--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1')
os.environ.setdefault('OMP_NUM_THREADS','1'); os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, jax, jax.numpy as jnp
jax.config.update('jax_enable_x64', True)
t0=time.time()
seed=int(sys.argv[1]) if len(sys.argv)>1 else 1
N=int(sys.argv[2]) if len(sys.argv)>2 else 17
coef=[float(z) for z in sys.argv[3].split(',')] if len(sys.argv)>3 else [0.07,-0.11,0.05]
a1,a2,a3=coef; c1=a2+4*a1; c2=a3-a1
rng=np.random.default_rng(seed)
# ---------- metric ----------
modes=[(0,0),(1,0),(0,1),(1,1),(1,-1)]
def trig(c,x,y):   # c shape (...,5,2)
    s=0.
    for i,(m,n) in enumerate(modes):
        s=s+c[...,i,0]*jnp.cos(m*x+n*y)+c[...,i,1]*jnp.sin(m*x+n*y)
    return s
amp=0.10
cb=jnp.array(amp*rng.normal(size=(6,3,5,2)))      # alpha, beta_x, beta_y, mu_xx, mu_xy, mu_yy ; powers w^0,w^1,w^2
ch=jnp.array(0.12*rng.normal(size=(10,3,3,5,2)))  # h_ab, powers (v-1)^i u^j
idx=[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3)]
def gbar(X):
    v,u,x,y=X; w=u*v
    f=trig(cb,x,y); f=f[:,0]+w*f[:,1]+w*w*f[:,2]
    al=0.3+f[0]; bx,by=f[1],f[2]
    e=1-0.8*w
    mxx,mxy,myy=e*1.1+f[3],f[4],e*0.9+f[5]
    return jnp.array([[-u*u*al,-1.,-u*bx,-u*by],[-1.,0.,0.,0.],[-u*bx,0.,mxx,mxy],[-u*by,0.,mxy,myy]])
def hh(X):
    v,u,x,y=X; f=trig(ch,x,y); s=jnp.zeros((4,4)); V=v-1
    pv=jnp.array([1.,V,V*V]); pu=jnp.array([1.,u,u*u])
    c=jnp.einsum('aij,i,j->a',f,pv,pu)
    for n,(i,j) in enumerate(idx):
        s=s.at[i,j].set(c[n]); s=s.at[j,i].set(c[n])
    return s
def g(X,e): return gbar(X)+e*hh(X)
def Gam(X,e):
    G=jnp.linalg.inv(g(X,e)); d=jax.jacfwd(g)(X,e)   # d[a,b,c]=d_c g_ab
    low=0.5*(jnp.einsum('abc->abc',d)+jnp.einsum('acb->abc',d)-jnp.einsum('bca->abc',d))  # Gamma_{a,bc}
    return jnp.einsum('ad,dbc->abc',G,low)
def riem(X,e):   # R_abcd all lower
    G=Gam(X,e); dG=jax.jacfwd(Gam)(X,e)             # dG[a,b,c,d]=d_d Gamma^a_bc
    R=jnp.einsum('abdc->abcd',dG)-jnp.einsum('abcd->abcd',dG)+jnp.einsum('ace,ebd->abcd',G,G)-jnp.einsum('ade,ebc->abcd',G,G)
    return jnp.einsum('ae,ebcd->abcd',g(X,e),R)
def Pup(X,e):
    G=jnp.linalg.inv(g(X,e)); R=riem(X,e)
    Rup=jnp.einsum('ae,bf,cg,dh,efgh->abcd',G,G,G,G,R)
    Ric=jnp.einsum('ac,abcd->bd',G,R); Rs=jnp.einsum('bd,bd',G,Ric); Ru=G@Ric@G
    gg=0.5*(jnp.einsum('ac,bd->abcd',G,G)-jnp.einsum('ad,bc->abcd',G,G))
    gR=0.5*(jnp.einsum('ac,bd->abcd',G,Ru)-jnp.einsum('bc,ad->abcd',G,Ru)-jnp.einsum('ad,bc->abcd',G,Ru)+jnp.einsum('bd,ac->abcd',G,Ru))
    return (gg*(1+2*a3*Rs)+2*a1*Rup+a2*gR)/(16*jnp.pi)
def divP(X,e):   # D_c P^{abcd}
    P=Pup(X,e); dP=jax.jacfwd(Pup)(X,e); G=Gam(X,e)
    r=jnp.einsum('abcdc->abd',dP)
    r=r+jnp.einsum('ace,ebcd->abd',G,P)+jnp.einsum('bce,aecd->abd',G,P)+jnp.einsum('cce,abed->abd',G,P)+jnp.einsum('dce,abce->abd',G,P)
    return r
def Nup(X,e,xi):  # xi: function X-> vector
    P=Pup(X,e); D=divP(X,e); G=Gam(X,e); gg=g(X,e)
    dxi=jax.jacfwd(xi)(X); nab=dxi+jnp.einsum('dce,e->dc',G,xi(X))    # D_c xi^d -> nab[d,c]
    nl=jnp.einsum('de,ec->cd',gg,nab)                                 # D_c xi_d
    return -2*jnp.einsum('abcd,cd->ab',P,nl)+4*jnp.einsum('abd,d->ab',D,gg@xi(X))
def Theta(X,e,hf):
    P=Pup(X,e); D=divP(X,e); G=Gam(X,e); h=hf(X); dh=jax.jacfwd(hf)(X)
    nh=dh-jnp.einsum('eac,ed->adc',G,h)-jnp.einsum('edc,ae->adc',G,h)   # D_c h_ad
    return 2*jnp.einsum('abed,adb->e',P,nh)-2*jnp.einsum('aed,ad->e',D,h)
xi=lambda X: jnp.array([X[0],-X[1],0.,0.])
vm=lambda f: jax.jit(jax.vmap(f,in_axes=(0,None)))
g_v,Gam_v,riem_v=vm(g),vm(Gam),vm(riem)
Nxi_v=jax.jit(jax.vmap(lambda X,e: Nup(X,e,xi),in_axes=(0,None)))
Th_v=jax.jit(jax.vmap(lambda X,e: Theta(X,e,hh),in_axes=(0,None)))
# ---------- spectral surface geometry ----------
assert N%2==1
xg=2*np.pi*np.arange(N)/N; XX,YY=np.meshgrid(xg,xg,indexing='ij'); xf,yf=XX.ravel(),YY.ravel()
D1=np.zeros((N,N))
for i in range(N):
    for j in range(N):
        if i!=j: D1[i,j]=0.5*(-1)**(i-j)/np.sin((xg[i]-xg[j])/2)
I=np.eye(N); Dx=np.kron(D1,I); Dy=np.kron(I,D1); DD=[Dx,Dy]; dA0=(2*np.pi/N)**2
base=np.stack([0*xf,0*xf,xf,yf],1)
def d_emb(Phi):
    per=Phi-base; tx=Dx@per; ty=Dy@per; tx[:,2]+=1; ty[:,3]+=1
    return np.stack([tx,ty],1)          # t[p,A,a]
def dot(G,a,b): return np.einsum('pab,pa,pb->p',G,a,b)
def surf(Phi,e,ell=None,kay=None,curv=True):
    G=np.asarray(g_v(jnp.array(Phi),e)); Ga=np.asarray(Gam_v(jnp.array(Phi),e)); t=d_emb(Phi)
    q=np.einsum('pab,pAa,pBb->pAB',G,t,t); qi=np.linalg.inv(q); sq=np.sqrt(np.linalg.det(q))
    ev=np.zeros_like(Phi); ev[:,0]=1; eu=np.zeros_like(Phi); eu[:,1]=1
    def proj(z): return z-np.einsum('pAB,pA,pBa->pa',qi,np.einsum('pab,pAa,pb->pA',G,t,z),t)
    n1,n2=proj(ev),proj(eu); g11,g12,g22=dot(G,n1,n1),dot(G,n1,n2),dot(G,n2,n2)
    rt=np.sqrt(g12**2-g11*g22); b=-g11/(g12-rt); c=-g22/(g12-rt)
    k=n1+b[:,None]*n2; l=n2+c[:,None]*n1
    if ell is not None: s=dot(G,ell,l)*0+ (ell[:,1]/l[:,1]); l=l*s[:,None]; k=k/(-dot(G,k,l))[:,None]
    elif kay is not None: s=kay[:,0]/k[:,0]; k=k*s[:,None]; l=l/(-dot(G,k,l))[:,None]
    else: l=l/(-dot(G,k,l))[:,None]
    dt=np.stack([np.stack([D@t[:,A,:] for D in DD],1) for A in range(2)],1)   # dt[p,A,B,a]=d_B t_A (periodic up to const)
    acc=dt+np.einsum('pabc,pAb,pBc->pABa',Ga,t,t)
    K=-np.einsum('pab,pa,pABb->pAB',G,k,acc); Kb=-np.einsum('pab,pa,pABb->pAB',G,l,acc)
    dk=np.stack([D@k for D in DD],1)+np.einsum('pabc,pb,pAc->pAa',Ga,k,t)
    om=-np.einsum('pab,pa,pAb->pA',G,l,dk)
    th,thb=np.einsum('pAB,pAB->p',qi,K),np.einsum('pAB,pAB->p',qi,Kb)
    out=dict(G=G,Ga=Ga,t=t,q=q,qi=qi,sq=sq,k=k,l=l,K=K,Kb=Kb,om=om,th=th,thb=thb)
    if curv:
        # intrinsic curvature of q (2d)
        dq=np.stack([np.einsum('ij,jAB->iAB',D,q) for D in DD],3)  # dq[p,A,B,C]
        lo=0.5*(np.einsum('pABC->pABC',dq)+np.einsum('pACB->pABC',dq)-np.einsum('pBCA->pABC',dq))
        g2=np.einsum('pAD,pDBC->pABC',qi,lo)
        dg2=np.stack([np.einsum('ij,jABC->iABC',D,g2) for D in DD],4)
        R1=dg2[:,0,1,1,0]-dg2[:,0,1,0,1]+np.einsum('pE,pE->p',g2[:,0,0,:],g2[:,:,1,1])-np.einsum('pE,pE->p',g2[:,0,1,:],g2[:,:,1,0])
        R2=dg2[:,1,1,1,0]-dg2[:,1,1,0,1]+np.einsum('pE,pE->p',g2[:,1,0,:],g2[:,:,1,1])-np.einsum('pE,pE->p',g2[:,1,1,:],g2[:,:,1,0])
        R0101=q[:,0,0]*R1+q[:,0,1]*R2
        Rc=2*R0101/np.linalg.det(q)
        Rm=np.asarray(riem_v(jnp.array(Phi),e)); Gi=np.linalg.inv(G)
        Ric=np.einsum('pac,pabcd->pbd',Gi,Rm); Rs=np.einsum('pab,pab->p',Gi,Ric); Rkl=dot(Ric,k,l)
        out.update(Rc=Rc,Rs=Rs,Rkl=Rkl,Gkl=Rkl+0.5*Rs)
    return out
def ops(s):
    """L and L^dagger of (5.1),(5.2) as matrices"""
    sq,qi,om=s['sq'],s['qi'],s['om']; n=len(sq)
    lap=sum(np.diag(1/sq)@DD[A]@np.diag(sq*qi[:,A,B])@DD[B] for A in range(2) for B in range(2))
    omu=np.einsum('pAB,pB->pA',qi,om); dv=sum(DD[A]@(sq*omu[:,A]) for A in range(2))/sq
    o2=np.einsum('pA,pA->p',omu,om); pot=-0.5*s['Rc']+s['Gkl']-s['th']*s['thb']; gr=sum(np.diag(omu[:,A])@DD[A] for A in range(2))
    return lap-2*gr+np.diag(o2-dv+pot), lap+2*gr+np.diag(o2+dv+pot)
def Sfun(Phi,e):
    s=surf(Phi,e); sv=1+2*a1*s['Rc']+2*c2*s['Rs']+c1*(s['th']*s['thb']-2*s['Rkl'])
    return 0.25*np.sum(s['sq']*sv)*dA0
def geod(Phi,Ga,vec,lam):      # move by lam*vec along affine geodesics (second order)
    return Phi+lam[:,None]*vec-0.5*(lam**2)[:,None]*np.einsum('pabc,pb,pc->pa',Ga,vec,vec), vec-lam[:,None]*np.einsum('pabc,pb,pc->pa',Ga,vec,vec)
def Fent(Phi,e,Vk):
    Ga=np.asarray(Gam_v(jnp.array(Phi),e)); et=0.02; one=np.ones(len(Phi))
    f={j:Sfun(geod(Phi,Ga,Vk,j*et*one)[0],e) for j in (-3,-2,-1,1,2,3)}
    d=(0.75*(f[1]-f[-1])-0.15*(f[2]-f[-2])+(f[3]-f[-3])/60)/et
    return Sfun(Phi,e)-d
def marginal(PhiC,e):
    s=surf(PhiC,e); l=s['l']; Ga=s['Ga']; U=np.zeros(len(PhiC))
    for it in range(12):
        Ph,lt=geod(PhiC,Ga,l,U); st=surf(Ph,e,ell=lt); r=np.abs(st['th']).max()
        if r<1e-13: break
        U=U-np.linalg.solve(ops(st)[0],st['th'])
    return Ph,st,U,r
# ---------- cut and its variation ----------
psi=1.0+0.15*np.cos(xf)+0.1*np.sin(xf+yf)-0.08*np.cos(yf)
dpsi=0.3*np.sin(yf)+0.2*np.cos(xf-yf); dq=0.25*np.cos(yf)+0.2*np.sin(xf)+0.15; dxx=0.1*np.sin(xf); dyy=0.12*np.cos(xf+yf)
def cut(e): return base+np.stack([psi+e*dpsi,e*dq,e*dxx,e*dyy],1)
if __name__=='__main__':
    print('seed %d, %d points per direction, (a1,a2,a3) = (%g,%g,%g)'%(seed,N,a1,a2,a3))
    C=cut(0.); s=surf(C,0.); L,Ld=ops(s)
    print('equilibrium cut: max|theta_k| %.1e  theta_l in [%.3f,%.3f]  max|k-d_v| %.1e'%(abs(s['th']).max(),s['thb'].min(),s['thb'].max(),abs(s['k']-np.array([1,0,0,0])).max()))
    V=np.linalg.solve(Ld,s['thb']); ev=np.linalg.eigvals(-L).real.min()
    print('Lemma 3: max|V-psi| %.2e ; principal eigenvalue of -L %.4f ; control (L instead of L^dagger): max|V-psi| %.2e'%(abs(V-psi).max(),ev,abs(np.linalg.solve(L,s['thb'])-psi).max()))
    # ---- right side: (2 pi/kappa) int (delta Q - xi.theta) -----
    C=cut(0.); t=d_emb(C); import itertools
    eps=np.zeros((4,4,4,4))
    for p in itertools.permutations(range(4)):
        eps[p]=-np.linalg.det(np.eye(4)[list(p)])      # orientation: eps(v,u,x,y)<0  so that eps_ab = n_ab dA
    def Eab(e):
        G=np.asarray(g_v(jnp.array(C),e)); return np.sqrt(-np.linalg.det(G))[:,None,None]*np.einsum('abcd,pc,pd->pab',eps,t[:,0],t[:,1])
    def Qint(e): return 2*np.pi*np.sum(0.5*np.einsum('pab,pab->p',np.asarray(Nxi_v(jnp.array(C),e)),Eab(e)))*dA0
    h=2e-3
    dQ=(8*(Qint(h)-Qint(-h))-(Qint(2*h)-Qint(-2*h)))/(12*h)
    xiv=np.stack([C[:,0],-C[:,1],0*xf,0*xf],1)
    thI=2*np.pi*np.sum(np.einsum('pa,pb,pab->p',np.asarray(Th_v(jnp.array(C),0.)),xiv,Eab(0.)))*dA0
    rhs=dQ-thI; print('Wald entropy 2pi int Q = %.12f   RHS = delta Q part %.9f - theta part %.9f = %.10f'%(Qint(0.),dQ,thI,rhs), ' [%.0fs]'%(time.time()-t0))
    # ---- left side -----
    def entropies(e):
        PhC=cut(e); PhT,sT,U,r=marginal(PhC,e); VT=np.linalg.solve(ops(sT)[1],sT['thb'])
        sC=surf(PhC,e); VC=np.linalg.solve(ops(sC)[1],sC['thb'])
        wrong=np.linalg.solve(ops(sT)[0],sT['thb'])     # clock from L instead of L^dagger
        psiT=PhT[:,0]
        return np.array([Fent(PhT,e,VT[:,None]*sT['k']), Fent(PhC,e,VC[:,None]*sC['k']), Fent(PhT,e,1.1*VT[:,None]*sT['k']), Fent(PhT,e,wrong[:,None]*sT['k']), Fent(PhT,e,0*sT['k'])]), abs(U).max(), abs(VT-psi).max(), r
    names=['S[g;C]  (T(C), V)','S_on    (C, V_C)','control: clock 1.1 V','control: L in place of L^dagger','control: no clock term (Dong form on T)']
    E0=entropies(0.)[0]; print('equilibrium: max |S - Wald entropy| over the five functionals below %.1e'%abs(E0-Qint(0.)).max())
    dS={}
    for h in (4e-3,2e-3):
        r={j:entropies(j*h) for j in (-2,-1,1,2)}
        dS[h]=(8*(r[1][0]-r[-1][0])-(r[2][0]-r[-2][0]))/(12*h)
        print('h=%g: |U|max/h %.3f  |V_T-psi|max/h %.3f  residual %.0e'%(h,r[1][1]/h,r[1][2]/h,r[1][3]))
    for i,n in enumerate(names): print('  %-42s dS/de = %.10f   minus RHS: h=4e-3 %.2e, h=2e-3 %.2e'%(n,dS[2e-3][i],dS[4e-3][i]-rhs,dS[2e-3][i]-rhs))
    print('time %.0fs'%(time.time()-t0))
