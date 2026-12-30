"""R2, independent evaluation of J_1 = int <Ein(gt)+3gt, eta_a T_a>_gt dv for the glued metric (5.4).
Method: the 4D metric components g_ab(x) are coded directly from (5.1)-(5.4) with a C^infty cut-off, first and second
derivatives by 8th-order central differences in 80-bit arithmetic, then a GENERIC 4D Christoffel/Ricci/Einstein routine
(no use of conformal flatness), T_a = 2 Hess_{g_in} phi_a by generic 4D Christoffels.  Compared with -16 pi B M_* gamma/A."""
import numpy as np, sys, itertools
ld=np.longdouble; pi=ld(np.pi)
pi=ld('3.14159265358979323846264338327950288')
def conf(name,seed=0):
    g=(1+np.sqrt(ld(5)))/2
    if name.endswith('gon'): n=int(name[:-3]); P=[(np.cos(2*pi*k/n),np.sin(2*pi*k/n),ld(0)) for k in range(n)]
    elif name=='tetra': P=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    elif name=='octa': P=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    elif name=='dodeca': P=list(itertools.product((1,-1),repeat=3))+[p for a in(1/g,-1/g) for b in(g,-g) for p in((0,a,b),(a,b,0),(b,0,a))]
    P=np.array(P,dtype=ld); P/=np.sqrt((P**2).sum(1))[:,None]
    # random rotation (Gram-Schmidt in long double)
    A=np.random.default_rng(seed).normal(size=(3,3)).astype(ld); Q=[]
    for v in A:
        for q in Q: v=v-q*(v@q)
        for q in Q: v=v-q*(v@q)
        Q.append(v/np.sqrt(v@v))
    return P @ np.array(Q)
def chi(t):
    t=np.asarray(t,dtype=ld); o=np.where(t<=1,ld(1),ld(0)); i=(t>1)&(t<2); ti=t[i]
    o[i]=1/(1+np.exp(np.clip(1/(2-ti)-1/(ti-1),-11000,11000))); return o
class Cfg:
    def __init__(S,P,m,s):
        S.P=P; S.m=ld(m); S.s=ld(s); d=np.sqrt(((P[0]-P[1:])**2).sum(1)); S.sig=(1/(2*d)).sum(); S.beta=min(np.sqrt(((P[i]-P[j])**2).sum()) for i in range(len(P)) for j in range(i))/8
        S.D=np.cbrt(S.sig*S.m); S.R=S.s*S.D; S.c=S.sig/S.R; S.r1=np.sqrt(S.m); mu=S.m
        for _ in range(100): mu=S.m*(1-S.R**2/4)*(1-mu*S.c)**3/(1+mu*S.c)
        S.mu=mu; Ph=1+S.R**2/4; S.A=1/((1-mu*S.c)**2*Ph); S.B=(1-S.R**2/4)/Ph*(1-mu*S.c)/(1+mu*S.c); S.Ms=S.A*mu
        assert abs(S.Ms/(S.m*S.B)-1)<1e-17
        S.gam=-S.R/(1-S.R**4/16)+mu*S.sig/S.R**2
    def gin(S,X,a=0):
        z=X-S.R*S.P[a]; h=S.mu/(2*np.sqrt((z**2).sum(-1))); return S.B**2*((1-h)/(1+h))**2,S.A**2*(1+h)**4
    def g4(S,X):
        r2=(X**2).sum(-1); Phi=1+r2/4; N0=(1-r2/4)/Phi; H=ld(0); cs=[]
        for a in range(len(S.P)):
            rho=np.sqrt(((X-S.R*S.P[a])**2).sum(-1)); H=H+1/(2*rho); cs.append(chi(rho/S.r1))
        c0=chi(2*np.sqrt(r2)); psi=1+S.mu/(1-S.mu*S.c)*c0*H; ph=1-S.mu/(1+S.mu*S.c)*c0*H
        V=N0**2*(ph/psi)**2; U=psi**4/Phi**2; w=1-sum(cs); V=w*V; U=w*U
        for a in range(len(S.P)):
            Vi,Ui=S.gin(X,a); V=V+cs[a]*Vi; U=U+cs[a]*Ui
        return S.full(V,U)
    @staticmethod
    def full(V,U):
        g=np.zeros(V.shape+(4,4),dtype=ld); g[...,0,0]=V
        for i in(1,2,3): g[...,i,i]=U
        return g
    def phi(S,X):
        z=X-S.R*S.P[0]; zz=(z**2).sum(-1); return S.A*(z@S.P[0])*(1+S.mu**2/(4*zz))
c1=np.array([ld(1)/280,-ld(4)/105,ld(1)/5,-ld(4)/5,0,ld(4)/5,-ld(1)/5,ld(4)/105,-ld(1)/280],dtype=ld)
c2=np.array([-ld(1)/560,ld(8)/315,-ld(1)/5,ld(8)/5,-ld(205)/72,ld(8)/5,-ld(1)/5,ld(8)/315,-ld(1)/560],dtype=ld)
dirs=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,0,1),(0,1,1)]
def derivs(f,X,h):
    """value, first (3,), second (3,3) derivatives of array-valued f; index of derivative first"""
    f0=f(X); D1=[];D2=[]
    for d in dirs:
        d=np.array(d,dtype=ld); s1=0;s2=c2[4]*f0
        for k in range(-4,5):
            if k==0: continue
            v=f(X+(k*h)[:,None]*d); s1=s1+c1[k+4]*v; s2=s2+c2[k+4]*v
        sh=(slice(None),)+(None,)*(f0.ndim-1); D1.append(s1/h[sh]); D2.append(s2/(h**2)[sh])
    d1=np.zeros((3,)+f0.shape,dtype=ld); d2=np.zeros((3,3)+f0.shape,dtype=ld)
    for i in range(3): d1[i]=D1[i]; d2[i,i]=D2[i]
    for (i,j),k in(((0,1),3),((0,2),4),((1,2),5)): d2[i,j]=d2[j,i]=(D2[k]-D2[i]-D2[j])/2
    return f0,d1,d2
def inv4(g):
    # static block metric: invert generically by Gauss-Jordan in long double
    n=g.shape[0]; A=np.concatenate([g.copy(),np.broadcast_to(np.eye(4,dtype=ld),g.shape).copy()],-1)
    for i in range(4):
        A[:,i]=A[:,i]/A[:,i,i][:,None]
        for j in range(4):
            if j!=i: A[:,j]=A[:,j]-A[:,j,i][:,None]*A[:,i]
    return A[...,4:]
def geom(f,X,h,second=True):
    g,d1,d2=derivs(f,X,h); n=len(X); gi=inv4(g)
    dg=np.zeros((4,n,4,4),dtype=ld); dg[1:]=d1; ddg=np.zeros((4,4,n,4,4),dtype=ld); ddg[1:,1:]=d2
    Gl=(np.einsum('kpab->pakb',dg)*0)  # placeholder
    # Gl[p,l,j,k]=1/2(d_k g_lj+d_j g_lk-d_l g_jk)
    a=np.einsum('kplj->pljk',dg); b=np.einsum('jplk->pljk',dg); c=np.einsum('lpjk->pljk',dg); Gl=(a+b-c)/2
    G=np.einsum('pil,pljk->pijk',gi,Gl)
    if not second: return g,gi,G
    dgi=-np.einsum('pia,mpab,pbj->mpij',gi,dg,gi)
    dGl=(np.einsum('mkplj->mpljk',ddg)+np.einsum('mjplk->mpljk',ddg)-np.einsum('mlpjk->mpljk',ddg))/2
    dG=np.einsum('mpil,pljk->mpijk',dgi,Gl)+np.einsum('pil,mpljk->mpijk',gi,dGl)
    Ric=np.einsum('ipijk->pjk',dG)-np.einsum('kpiji->pjk',dG)+np.einsum('piil,pljk->pjk',G,G)-np.einsum('pikl,plji->pjk',G,G)
    R=np.einsum('pij,pij->p',gi,Ric); return g,gi,G,Ric-R[:,None,None]*g/2
def J(S,parts=None):
    e3=S.P[0]; t=np.zeros(3,dtype=ld); t[np.argmin(np.abs(e3))]=1; e1=t-e3*(t@e3); e1/=np.sqrt(e1@e1); e2=np.cross(e3,e1)
    bD=S.beta*S.D; ed=[S.r1,1.5*S.r1,2*S.r1]; k=max(1,int(np.ceil(np.log2(float(bD/2/(2*S.r1)))))) ; lo=2*S.r1; hi=bD/2
    ed+=[lo*(hi/lo)**(ld(j)/k) for j in range(1,k+1)]+[bD*ld(.75),bD]
    gx,gw=np.polynomial.legendre.leggauss(26); tx,tw=np.polynomial.legendre.leggauss(12); nph=16; ph=2*pi*np.arange(nph)/nph
    ann=out=ld(0); mx=0
    for a,b in zip(ed[:-1],ed[1:]):
        rr=a+(b-a)*(gx.astype(ld)+1)/2; wr=(b-a)/2*gw.astype(ld)
        RR,CC,PP=np.meshgrid(rr,tx.astype(ld),ph,indexing='ij'); W=(wr[:,None,None]*tw.astype(ld)[None,:,None]*(2*pi/nph)*RR**2).ravel(); st=np.sqrt(1-CC**2)
        X=((RR*st*np.cos(PP))[...,None]*e1+(RR*st*np.sin(PP))[...,None]*e2+(RR*CC)[...,None]*e3).reshape(-1,3)+S.R*S.P[0]
        rho=RR.ravel(); h=ld(.02)*np.minimum(rho,S.r1*50)
        g,gi,G,Ein=geom(S.g4,X,h); E=Ein+3*g
        gin=lambda X:S.full(*S.gin(X)); _,_,Gi=geom(gin,X,h,False)
        f0,f1,f2=derivs(S.phi,X,h); d2=np.zeros((len(X),4,4),dtype=ld); d2[:,1:,1:]=np.moveaxis(f2,2,0); d1=np.zeros((len(X),4),dtype=ld); d1[:,1:]=f1.T
        T=2*(d2-np.einsum('pkij,pk->pij',Gi,d1))
        eta=chi(2*rho/bD); dens=np.einsum('pia,pjb,pij,pab->p',gi,gi,E,T)*np.sqrt(g[:,0,0]*g[:,1,1]*g[:,2,2]*g[:,3,3])*eta*W
        if b<=2*S.r1*(1+ld(1e-12)): ann+=dens.sum()
        else: out+=dens.sum()
    pred=-16*pi*S.B*S.Ms*S.gam/S.A
    return ann,out,pred
if __name__=='__main__':
    for name in sys.argv[1:]:
        for m in(1e-5,1e-7,1e-9,1e-11):
            row=[]
            for s in(.5,1.,1.4,2.):
                S=Cfg(conf(name,5),m,s); a,o,p=J(S); q=S.m*S.D
                row.append(f's={s}: {float((a+o)/q):+10.4f} vs {float(p/q):+10.4f} [err/m^1.5={float((a+o-p)/S.m**1.5):+.3f}, out/(m^2D/r1)={float(o/(S.m**2*S.D/S.r1)):+.2f}]')
            print(f'{name} m={m:.0e} J1/(mD): '+' | '.join(row),flush=True)
