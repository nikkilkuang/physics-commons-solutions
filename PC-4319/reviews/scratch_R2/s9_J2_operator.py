"""R2: (a) threshold in m for {rho_a<=2 r_1} to lie inside {eta_a=1};  (b) pointwise size of (D_gt - D_in)T_a and of L(eta_a T_a)
on the true glued metric, compared with the bounds used for J_2;  (c) Lemma 3.3 on the glued metric in the form needed for J_2:
   int <L u, v> - <u, L v> - <Z u, v> dv = 0 for compactly supported test tensors around the gluing annulus.
L k is evaluated as DEin(k)+3k-1/2 L_{div k}g from generic covariant second derivatives (no conformal structure)."""
import numpy as np, itertools
from s3_pairing import *
g_=(1+5**.5)/2
C={f'{n}gon':n for n in(3,4,5,6,8,12)}
print('(a) largest m with 2 r_1 <= beta D/2, i.e. m <= (beta/4)^6 sigma^2:')
for k in [*C,'tetra','octa','dodeca']:
    P=conf(k); d=np.sqrt(((P[:,None]-P[None])**2).sum(-1)); b=min(d[d>1e-9])/8; s=(1/(2*d[0][d[0]>1e-9])).sum(); print(f'   {k:7s} beta={float(b):.4f} sigma={float(s):.4f}  m_max={float((b/4)**6*s**2):.1e}')
def L_from(g,gi,G,dg,ddg,k,dk,ddk,E):
    dgi=-np.einsum('pia,mpab,pbj->mpij',gi,dg,gi)
    a=np.einsum('kplj->pljk',dg)+np.einsum('jplk->pljk',dg)-np.einsum('lpjk->pljk',dg); Gl=a/2
    dGl=(np.einsum('mkplj->mpljk',ddg)+np.einsum('mjplk->mpljk',ddg)-np.einsum('mlpjk->mpljk',ddg))/2
    dG=np.einsum('mpil,pljk->mpijk',dgi,Gl)+np.einsum('pil,mpljk->mpijk',gi,dGl)
    N=np.einsum('apbc->pabc',dk)-np.einsum('peab,pec->pabc',G,k)-np.einsum('peac,pbe->pabc',G,k)
    dN=np.einsum('dapbc->dpabc',ddk)-np.einsum('dpeab,pec->dpabc',dG,k)-np.einsum('peab,dpec->dpabc',G,dk)-np.einsum('dpeac,pbe->dpabc',dG,k)-np.einsum('peac,dpbe->dpabc',G,dk)
    NN=np.einsum('dpabc->pdabc',dN)-np.einsum('peda,pebc->pdabc',G,N)-np.einsum('pedb,paec->pdabc',G,N)-np.einsum('pedc,pabe->pdabc',G,N)
    A=np.einsum('pdl,pdijl->pij',gi,NN); lap=np.einsum('pda,pdabc->pbc',gi,NN); tr=np.einsum('pbc,pdabc->pda',gi,NN); divd=np.einsum('plm,pimlj->pij',gi,NN)
    Ric=E-3*g; R=-np.einsum('pij,pij->p',gi,Ric); Ric=Ric+R[:,None,None]*g/2          # Ric from Ein: tr Ein=-R in dim 4
    up=lambda T:np.einsum('pia,pjb,pab->pij',gi,gi,T)
    dric=(A+np.swapaxes(A,1,2)-lap-tr)/2; DR=-np.einsum('pij,pij->p',gi,tr)+np.einsum('pij,pij->p',gi,divd)-np.einsum('pij,pij->p',up(Ric),k)
    return dric-R[:,None,None]*k/2-DR[:,None,None]*g/2+3*k-(divd+np.swapaxes(divd,1,2))/2, up
def geo_full(f,X,h):
    g,d1,d2=derivs(f,X,h); n=len(X); gi=inv4(g); dg=np.zeros((4,n,4,4),dtype=ld); dg[1:]=d1; ddg=np.zeros((4,4,n,4,4),dtype=ld); ddg[1:,1:]=d2
    a=np.einsum('kplj->pljk',dg)+np.einsum('jplk->pljk',dg)-np.einsum('lpjk->pljk',dg); G=np.einsum('pil,pljk->pijk',gi,a/2); return g,gi,G,dg,ddg
def lift(k0,k1,k2):
    n=k0.shape[0]; dk=np.zeros((4,n,4,4),dtype=ld); dk[1:]=k1; dd=np.zeros((4,4,n,4,4),dtype=ld); dd[1:,1:]=k2; return k0,dk,dd
if __name__=='__main__':
    from s3b_debug_outer import exactT
    rng=np.random.default_rng(4); norm=lambda gi,T:np.sqrt(np.abs(np.einsum('pia,pjb,pij,pab->p',gi,gi,T,T)))
    print('(b) sup over directions of |(L-3)(T_a)|/(m D rho^-3) at several rho, and |L(eta T_a)|/(m D^-4) for beta D/2<rho<beta D:')
    for m in(1e-10,1e-12):
        S=Cfg(conf('3gon',5),m,.8); bD=S.beta*S.D
        def Tf(X,cut=False):
            a,b=exactT(S,X); T=np.zeros((len(X),4,4),dtype=ld); T[:,0,0]=a; T[:,1:,1:]=b
            return T*chi(2*np.sqrt(((X-S.R*S.P[0])**2).sum(-1))/bD)[:,None,None] if cut else T
        row=[]
        for rho in(1.3*S.r1,1.7*S.r1,3*S.r1,bD/2*ld(.9)):
            v=rng.normal(size=(60,3)).astype(ld); v/=np.sqrt((v**2).sum(1))[:,None]; X=S.R*S.P[0]+v*rho; h=np.full(60,ld(.006)*min(rho,S.r1*4))
            g,gi,G,dg,ddg=geo_full(S.g4,X,h); E=geom(S.g4,X,h)[3]+3*g; k=lift(*derivs(Tf,X,h)); Lk,up=L_from(g,gi,G,dg,ddg,*k,E); row.append(f'rho/r1={float(rho/S.r1):.1f}: {float((norm(gi,Lk-3*k[0])/(S.m*S.D/rho**3)).max()):.1f}')
        rho=bD*ld(.75); v=rng.normal(size=(60,3)).astype(ld); v/=np.sqrt((v**2).sum(1))[:,None]; X=S.R*S.P[0]+v*rho; h=np.full(60,ld(.01)*rho)
        g,gi,G,dg,ddg=geo_full(S.g4,X,h); E=geom(S.g4,X,h)[3]+3*g; k=lift(*derivs(lambda X:Tf(X,True),X,h)); Lk,up=L_from(g,gi,G,dg,ddg,*k,E)
        print(f'   m={m:.0e}: '+', '.join(row)+f' ; commutator zone: {float((norm(gi,Lk)/(S.m/S.D**4)).max()):.1f} (beta^-4={float(S.beta**-4):.0f})')
    # (c)
    from s3c_pairing import shellgrid
    S=Cfg(conf('3gon',5),1e-4,1.7)   # moderate m so that E is not small; test functions supported in r1/2<rho<4 r1
    A1=rng.normal(size=(2,4,4,4)); 
    def test(i):
        a=A1[i].astype(ld)
        def f(X):
            z=(X-S.R*S.P[0])/S.r1; r=np.sqrt((z**2).sum(-1)); b=chi(r/ld(1.5))*(1-chi(r*ld(1.6))); T=np.zeros((len(X),4,4),dtype=ld)
            pol=np.stack([np.ones(len(X),dtype=ld),z[:,0],z[:,1]*z[:,2],z[:,2]],-1); q=np.einsum('pc,cij->pij',pol,(a+np.swapaxes(a,1,2))/2); T[:,0,0]=q[:,0,0]; T[:,1:,1:]=q[:,1:,1:]; return T*b[:,None,None]
        return f
    f1,f2=test(0),test(1); LHS=RHS1=ZZ=ld(0)
    for a,b in((.6,.8),(.8,1.),(1.,1.25),(1.25,1.5),(1.5,1.75),(1.75,2.),(2.,2.5),(2.5,3.)):
        X,rho,W=shellgrid(S,a*S.r1,b*S.r1,16,12,16); h=np.full(len(X),ld(.01)*S.r1); g,gi,G,dg,ddg=geo_full(S.g4,X,h); E=geom(S.g4,X,h)[3]+3*g
        k1=lift(*derivs(f1,X,h)); k2=lift(*derivs(f2,X,h)); L1,up=L_from(g,gi,G,dg,ddg,*k1,E); L2,_=L_from(g,gi,G,dg,ddg,*k2,E); dv=np.sqrt(g[:,0,0]*g[:,1,1]*g[:,2,2]*g[:,3,3])*W
        ip=lambda A,B:np.einsum('pij,pij->p',up(A),B); t=lambda A:np.einsum('pij,pij->p',gi,A); Z=-t(k1[0])[:,None,None]*E/2+ip(E,k1[0])[:,None,None]*g/2
        LHS+=(ip(L1,k2[0])*dv).sum(); RHS1+=(ip(k1[0],L2)*dv).sum(); ZZ+=(ip(Z,k2[0])*dv).sum()
    print(f'(c) int<Lu,v>={float(LHS):+.8e}  int<u,Lv>={float(RHS1):+.8e}  difference={float(LHS-RHS1):+.4e}  int<Zu,v>={float(ZZ):+.4e}')
