"""R5 script 9: Lemma 3.3 on a torus: static metric N(x,y)^2 dtau^2+h_ij(x,y), static k1,k2, spectral differentiation in x,y.
 Checks: DRic formula against finite differences of Ric; int<Lk1,k2>-<k1,Lk2>-<Zk1,k2>=0; antisymmetry of Z; also NON-static k in one S^1-independent direction."""
import numpy as np
n=48; X=np.arange(n)*2*np.pi/n; x,y=np.meshgrid(X,X,indexing='ij')
kx=np.fft.fftfreq(n,1/n); KX,KY=np.meshgrid(kx,kx,indexing='ij')
def d(F,a):  # derivative of array [...,n,n] in coordinate a in (0:tau,1:x,2:y,3:z)
    if a in (0,3): return np.zeros_like(F)
    K=KX if a==1 else KY
    return np.real(np.fft.ifft2(1j*K*np.fft.fft2(F)))
rng=np.random.default_rng(0)
def trig(a): 
    F=np.zeros((n,n))
    for p in range(-2,3):
        for q in range(-2,3): F+=rng.normal()*np.cos(p*x+q*y+rng.uniform(0,6.28))
    return a*F/6
def sym(static=True,a=0.15,base=None):
    T=np.zeros((4,4,n,n))
    for i in range(4):
        for j in range(i,4):
            if static and i==0 and j>0: continue
            T[i,j]=trig(a); T[j,i]=T[i,j]
    if base is not None:
        for i in range(4): T[i,i]+=base[i]
    return T
inv=lambda g: np.moveaxis(np.linalg.inv(np.moveaxis(g,(0,1),(-2,-1))),(-2,-1),(0,1))
det=lambda g: np.linalg.det(np.moveaxis(g,(0,1),(-2,-1)))
def chris(g):
    gi=inv(g); dg=np.stack([d(g,a) for a in range(4)])   # dg[a,b,c]
    lo=0.5*(np.einsum('abd...->abd...',dg)+np.einsum('bad...->abd...',dg)-np.einsum('dab...->abd...',dg)) # Gamma_{ab,d}
    return np.einsum('cd...,abd...->cab...',gi,lo),gi
def ricci(g):
    G,gi=chris(g); dG=np.stack([d(G,a) for a in range(4)])
    return np.einsum('ccab...->ab...',dG)-np.einsum('acbc...->ab...',np.einsum('acbd...->acbd...',dG)) + np.einsum('ccd...,dab...->ab...',G,G)-np.einsum('cad...,dcb...->ab...',G,G)
def cov(T,G):  # nabla_a T_{...}
    r=T.ndim-2; out=np.stack([d(T,a) for a in range(4)])
    for s in range(r):
        t=np.moveaxis(T,s,0)                       # index s first
        c=np.einsum('dab...,d...->ab...',G,t) if r==1 else np.einsum('dabxy,d...xy->ab...xy',G,t)
        # c[a,b,rest] -> put b at position s+1
        out=out-np.moveaxis(c,1,s+1)
    return out
def ops(g):
    G,gi=chris(g); Ric=ricci(g); R=np.einsum('ab...,ab...->...',gi,Ric); E=Ric-R/2*g+3*g
    def div2(k): return np.einsum('ai...,iaj...->j...',gi,cov(k,G))
    def lie(w): c=cov(w,G); return c+np.swapaxes(c,0,1)
    def tr(k): return np.einsum('ab...,ab...->...',gi,k)
    def DRic(k):
        D1=cov(k,G); D2=cov(D1,G)    # D2[a,b,c,d]=nabla_a nabla_b k_cd
        lap=np.einsum('ab...,abcd...->cd...',gi,D2)
        t=tr(k); h=cov(np.stack([d(t,a) for a in range(4)]),G)
        c1=np.einsum('la...,aijl...->ij...',gi,D2)  # nabla^l nabla_i k_jl
        return 0.5*(-lap-h+c1+np.swapaxes(c1,0,1))
    def DR(k):
        t=tr(k); h=cov(np.stack([d(t,a) for a in range(4)]),G); w=div2(k)
        return -tr(h)+np.einsum('ab...,ab...->...',gi,cov(w,G))-np.einsum('ac...,bd...,ab...,cd...->...',gi,gi,Ric,k)
    def L(k): return DRic(k)-0.5*DR(k)*g-0.5*R*k+3*k-0.5*lie(div2(k))
    ip=lambda a,b: np.einsum('ac...,bd...,ab...,cd...->...',gi,gi,a,b)
    Z=lambda k: -0.5*tr(k)*E+0.5*ip(E,k)*g
    vol=np.sqrt(det(g))
    return dict(L=L,ip=ip,Z=Z,vol=vol,DRic=DRic,E=E,DR=DR,R=R,Ric=Ric)
for static in (True,False):
    g=sym(static,0.05,base=[1.3,1.1,0.9,1.2]); O=ops(g)
    k1,k2=sym(static,0.3),sym(static,0.3)
    I=lambda F: (F*O['vol']).mean()
    a=I(O['ip'](O['L'](k1),k2)); b=I(O['ip'](k1,O['L'](k2))); c=I(O['ip'](O['Z'](k1),k2)); c2=I(O['ip'](k1,O['Z'](k2)))
    e=1e-5; fd=(ricci(g+e*k1)-ricci(g-e*k1))/(2*e)
    print('static' if static else 'non-static','<Lk1,k2>=%.10f <k1,Lk2>=%.10f diff=%.3e  <Zk1,k2>=%.3e  residual %.1e ; antisym %.1e ; DRic formula vs FD %.1e'%(a,b,a-b,c,a-b-c,c+c2,np.abs(fd-O['DRic'](k1)).max()), ' |E|max %.2f'%np.abs(O['E']).max())
