"""Referee's own evaluation of stored solutions (.npz): ansatz of Sec. 6.1, Chebyshev coefficients from the nodal values, own curvature code.
Nothing is imported from the reviewed code; the node positions, the blending function b and the radial/axial maps were read off ringsolve.py / saturnsolve.py (they are not given in the text)."""
import os
os.environ.setdefault('XLA_FLAGS','--xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1')
import jax,jax.numpy as jnp,numpy as np
jax.config.update('jax_enable_x64',True)
pi=np.pi
def nod(n,kind):
    """Gauss(-Radau) nodes on [0,1]: G: none of the ends, R: 1 included, L: 0 included, B: both"""
    if kind=='G': t=-np.cos((2*np.arange(n)+1)*pi/(2*n))
    elif kind=='R': t=-np.cos((2*np.arange(n)+1)*pi/(2*n-1)); t=np.sort(-np.cos(2*pi*np.arange(n)/(2*n-1))*-1)
    elif kind=='L': t=np.sort(-np.cos(2*pi*np.arange(n)/(2*n-1)))
    else: t=-np.cos(pi*np.arange(n)/(n-1))
    return (1+t)/2
def coef(u,t,s):
    """2d Chebyshev coefficients of nodal values u[f,i,j] at t_i,s_j in [0,1]"""
    Vt=np.polynomial.chebyshev.chebvander(2*t-1,len(t)-1); Vs=np.polynomial.chebyshev.chebvander(2*s-1,len(s)-1)
    return np.einsum('ia,fab,jb->fij',np.linalg.inv(Vt),u,np.linalg.inv(Vs))
def cheb(n,x):
    T=[jnp.ones_like(x),x]
    for _ in range(n-2): T.append(2*x*T[-1]-T[-2])
    return jnp.stack(T[:n])
def ev(c,t,s): return jnp.einsum('i,fij,j->f',cheb(c.shape[1],2*t-1),c,cheb(c.shape[2],2*s-1))
# ---------------- ring
class MRing:
    def __init__(s,fn):
        z=np.load(fn); g=lambda k,d=None: z[k] if k in z else d; s.fn=fn; s.a=float(z['a']); s.yh=float(z['yh']); s.n1,s.n2,s.m=int(z['n1']),int(z['n2']),int(z['m']); s.c=float(z['c']); s.kap,s.O1,s.O2=float(z['kap']),float(z['O1']),float(z['O2']); s.spin=int(z['spin']); s.mp=float(g('mp',1.)); s.mx=float(g('mx',1.)); s.mxo=float(g('mxo',1.)); s.logv=int(g('logv',0))
        a2=s.a**2; s.sl=(1+a2)/(1-a2); s.xc=-1/s.sl; nf=7 if s.spin==1 else 9; u1=np.zeros((9,s.n1,s.m)); u2=np.zeros((9,s.n2,s.m)); u1[:nf]=z['u1'].reshape(nf,s.n1,s.m); u2[:nf]=z['u2'].reshape(nf,s.n2,s.m)
        s.c1=jnp.array(coef(u1,nod(s.n1,'R'),nod(s.m,'R'))); s.c2=jnp.array(coef(u2,nod(s.n2,'L'),nod(s.m,'G')))
    def q(s,x,y,patch):
        """the nine functions at (x,y)"""
        if patch==1: X=(x+1)/(s.xc+1); t=X*s.mxo/(1-X*(1-s.mxo)); tau=(y-s.yh)/(s.sl*x-s.yh); c=s.c1      # X=t/(t+mxo(1-t))
        else: U=(1-x)/(1-s.xc); u=U*s.mx/(1-U*(1-s.mx)); t=1-u; tau=(y-s.yh)/(-1-s.yh); c=s.c2             # 1-X=u/(u+mx(1-u))
        r=s.mp*tau/(1-tau*(1-s.mp)); q=ev(c,t,r); return jnp.concatenate([jnp.exp(q[:5]),q[5:]]) if s.logv else q
    def H(s,x,y): a2=s.a**2; W=x*(1+a2)-y*(1-a2); Wh=x*(1+a2)-s.yh*(1-a2); d=s.c*a2; return 1-(W/Wh)*((W/(W+d))*((Wh+d)/Wh))**3
    def metric(s,x,y,patch,trivial=False):
        a2=s.a**2; W=x*(1+a2)-y*(1-a2); V=x*(1-a2)-y*(1+a2); H=s.H(x,y); T,P1,A,B,P2,F,W1,W2,Q=jnp.array([1/H,1.,H,1,1,0,0.,0.,0.]) if trivial else s.q(x,y,patch)
        e0=jnp.array([1.,0,0,0,0]); e1=jnp.array([0,1.,0,0,0])-H*W1*e0; e2=jnp.array([0,0,1.,0,0])-H*W2*e0+(y*y-1)*Q*e1; dx=jnp.array([0,0,0,1.,0]); dy=jnp.array([0,0,0,0,1.]); o=jnp.outer
        return (-V*V*H*T*o(e0,e0)+4*a2*((y*y-1)*P1*o(e1,e1)+(1-x*x)*P2*o(e2,e2)+A/((y*y-1)*H)*o(dy,dy)+B/(1-x*x)*o(dx,dx)+F*(o(dx,dy)+o(dy,dx))))/W**2
# ---------------- Saturn
class MSat:
    def __init__(s,fn):
        z=np.load(fn); s.fn=fn; s.a=float(z['a']); s.yh=float(z['yh']); s.uc=float(z['uc']); s.um=float(z['um']); s.c=float(z['c']); s.n=[int(v) for v in z['n']]; s.kap,s.O1,s.O2=float(z['kap']),float(z['O1']),float(z['O2']); s.spin=int(z['spin']); s.mx=float(z['mx']) if 'mx' in z else 1.; s.mxp=float(z['mxp']) if 'mxp' in z else 1.
        a2=s.a**2; s.sl=(1+a2)/(1-a2); s.xc=-1/s.sl; s.xm=(a2-s.um)/(a2+s.um); s.mp=np.sqrt(2/(1-s.yh)); uin=a2*(-s.yh-1)/(-s.yh+1); al,be=s.uc/(s.um-s.uc),(uin-s.um)/(s.um-s.uc); s.mp4=np.sqrt(be*(1+al)/(al*(1+be)))
        n1,n2,n3,m,n4,m4=s.n; nf=7 if s.spin==1 else 9; C=[]
        for k,(n,mm,kx,kt) in enumerate(((n1,m,'R','R'),(n2,m,'B','G'),(n3,m,'L','R'),(n4,m4,'G','R'))): u=np.zeros((9,n,mm)); u[:nf]=z['u%d'%k].reshape(nf,n,mm); C.append(jnp.array(coef(u,nod(n,kx),nod(mm,kt))))
        s.C=C
    def q(s,x,y,patch):
        rad=lambda tau,mp:mp*tau/(1-tau*(1-mp))
        if patch==1: t=(x+1)/(s.xc+1); tau=(y-s.yh)/(s.sl*x-s.yh); r=rad(tau,s.mp)
        elif patch==2: t=(x-s.xc)/(s.xm-s.xc); tau=(y-s.yh)/(-1-s.yh); r=rad(tau,s.mp)
        elif patch==3: U=(1-x)/(1-s.xm); u=U*s.mx/(1-U*(1-s.mx)); t=1-u; tau=(y-s.yh)/(-x/s.xm-s.yh); r=rad(tau,s.mp)
        else: u,w=x,y; U=1-w; v=U*s.mxp/(1-U*(1-s.mxp)); t=1-v; tau=(u-s.uc)/(s.um-s.uc); r=rad(tau,s.mp4)      # patch 4: arguments are (u,w)
        return ev(s.C[patch-1],t,r)
    def Hr(s,x,y): a2=s.a**2; W=x*(1+a2)-y*(1-a2); Wh=x*(1+a2)-s.yh*(1-a2); d=s.c*a2; return 1-(W/Wh)*((W/(W+d))*((Wh+d)/Wh))**3
    def Hc(s,u): return 1-(s.uc/u)*((1-u)/(1-s.uc))**4
    def metric(s,x,y,patch):
        a2=s.a**2; T,P1,A,B,P2,F,W1,W2,Q=s.q(x,y,patch); o=jnp.outer; e0=jnp.array([1.,0,0,0,0]); dx=jnp.array([0,0,0,1.,0]); dy=jnp.array([0,0,0,0,1.])
        if patch<4:
            W=x*(1+a2)-y*(1-a2); V=x*(1-a2)-y*(1+a2); Hr=s.Hr(x,y); H=Hr*s.Hc(-a2*(x+y)/(x-y)); Y2=y*y-1
            e1=jnp.array([0,1.,0,0,0])-H*W1*e0; e2=jnp.array([0,0,1.,0,0])-H*W2*e0+Y2*Q*e1
            return (-V*V*H*T*o(e0,e0)+4*a2*(Y2*P1*o(e1,e1)+(1-x*x)*P2*o(e2,e2)+A/(Y2*Hr)*o(dy,dy)+B/(1-x*x)*o(dx,dx)+F*(o(dx,dy)+o(dy,dx))))/W**2
        u,w=x,y; S=jnp.sqrt((a2+u)**2-4*a2*u*w); xx=(a2-u)/S; yy=-(a2+u)/S; Hc=s.Hc(u); H=s.Hr(xx,yy)*Hc; Y2=yy*yy-1; e1=jnp.array([0,1.,0,0,0])-H*W1*e0; e2=jnp.array([0,0,1.,0,0])-H*W2*e0+Y2*Q*e1
        return (-(1+u)**2*H*T*o(e0,e0)+4*u*w*P1*o(e1,e1)+4*u*(1-w)*P2*o(e2,e2)+A/(u*Hc)*o(dx,dx)+u*B/(w*(1-w))*o(dy,dy)+F*(o(dx,dy)+o(dy,dx)))/(1-u)**2
# ---------------- curvature
def gamma(g,z):
    """Christoffel symbols G[a,b,c] of a metric g(z), z=(x,y) (coordinates 3,4)"""
    G=g(z); d=jax.jacfwd(g)(z); D=jnp.zeros((5,5,5)).at[:,:,3:].set(d)      # D[a,b,c]=d_c g_ab
    return 0.5*jnp.einsum('ad,dbc->abc',jnp.linalg.inv(G),jnp.transpose(D,(0,1,2))+jnp.transpose(D,(0,2,1))-jnp.transpose(D,(2,0,1)))
def riem(g,z):
    """R^a_{bcd}"""
    G=gamma(g,z); d=jax.jacfwd(lambda z:gamma(g,z))(z); D=jnp.zeros((5,5,5,5)).at[...,3:].set(d)      # D[a,b,c,e]=d_e G^a_bc
    return jnp.transpose(D,(0,1,3,2))-D+jnp.einsum('ace,edb->abcd',G,G)-jnp.einsum('ade,ecb->abcd',G,G)
def frame(G):
    """matrix E[i,a]: orthonormal frame from G (Lorentzian)"""
    w,v=jnp.linalg.eigh(G); return (v/jnp.sqrt(jnp.abs(w))).T,jnp.sign(w)
def local(g,z):
    """|R_ab+4 g_ab| largest orthonormal component, its trace part, largest component of Riemann, for the metric g at z; frame adapted to the t-phi block and (x,y) block (Cholesky), so that the boost of the frame is that of ZAMOs"""
    G=g(z); R=riem(g,z); Ric=jnp.einsum('abac->bc',R); E=zamo(G); Z=E@(Ric+4*G)@E.T; Rl=jnp.einsum('ae,ebcd->abcd',G,R); Rf=jnp.einsum('ia,jb,kc,ld,abcd->ijkl',E,E,E,E,Rl); return jnp.abs(Z).max(),jnp.abs(Rf).max(),jnp.abs(Ric-Ric.T).max()
def zamo(G):
    """e0: normal to t=const; e1..: Cholesky frame of the spatial metric"""
    h=G[1:,1:]; gi=jnp.linalg.inv(G); N=1/jnp.sqrt(-gi[0,0]); n=-N*gi[0]*-1; n=gi[0]*(-N); L=jnp.linalg.cholesky(h); Ei=jnp.linalg.inv(L); E=jnp.zeros((5,5)).at[0].set(n).at[1:,1:].set(Ei); return E
def komar_density(g,z,i,d):
    """sqrt(-g) (dm)^{t,d} for the Killing vector number i (1: psi, 2: phi, 0: t); flux through a surface of constant coordinate d"""
    G=g(z); D=jnp.zeros((5,5,5)).at[:,:,3:].set(jax.jacfwd(g)(z)); dm=D[:,i,:].T-D[:,i,:]      # (dm)_{ab}=d_a g_{bi}-d_b g_{ai}: D[b,i,a]
    gi=jnp.linalg.inv(G); up=gi@dm@gi.T; return jnp.sqrt(-jnp.linalg.det(G))*up[0,d]
