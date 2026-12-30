"""R2 spot check (outside my formal scope): dimension, per spherical degree l, of
   { regular static k on Riemannian Schwarzschild (M=1) : L_S k = DEin(k) - 1/2 L_{div k} g_S = 0, |k|=O(r^delta), -1<delta<0 }.
Independent method: L_S evaluated from covariant second derivatives (numerical arrays, no symbolic mode equations), Chebyshev
collocation in x=2/r on (0,1], unknown radial functions = x*(polynomial) (decay), horizon condition 2A(2)=B(2), SVD."""
import numpy as np
from numpy.polynomial import legendre as Lg, chebyshev as Ch
def legendre_jets(l,th):
    c=np.zeros(l+1); c[l]=1; x=np.cos(th); d=[Lg.legval(x,Lg.legder(c,k)) if k<=l else 0. for k in range(5)]; s,cc=np.sin(th),np.cos(th)
    Y0=d[0]; Y1=-s*d[1]; Y2=s*s*d[2]-cc*d[1]; Y3=-s**3*d[3]+3*s*cc*d[2]+s*d[1]; Y4=s**4*d[4]-6*s*s*cc*d[3]+(3*cc*cc-4*s*s)*d[2]+cc*d[1]
    return Y0,Y1,Y2,Y3,Y4
def bg(r,th):
    g=np.zeros((4,4)); dg=np.zeros((4,4,4)); dd=np.zeros((4,4,4,4)); f=1-2/r; s,c=np.sin(th),np.cos(th)
    g[0,0]=f; dg[1,0,0]=2/r**2; dd[1,1,0,0]=-4/r**3
    g[1,1]=1/f; f1,f2=2/r**2,-4/r**3; dg[1,1,1]=-f1/f**2; dd[1,1,1,1]=2*f1**2/f**3-f2/f**2
    g[2,2]=r*r; dg[1,2,2]=2*r; dd[1,1,2,2]=2
    g[3,3]=r*r*s*s; dg[1,3,3]=2*r*s*s; dg[2,3,3]=2*r*r*s*c; dd[1,1,3,3]=2*s*s; dd[2,2,3,3]=2*r*r*(c*c-s*s); dd[1,2,3,3]=dd[2,1,3,3]=4*r*s*c
    return g,dg,dd
def LS(r,th,k,dk,ddk):
    g,dg,dd=bg(r,th); gi=np.diag(1/np.diag(g)); dgi=-np.einsum('ia,mab,bj->mij',gi,dg,gi)
    L=(np.einsum('klj->ljk',dg)+np.einsum('jlk->ljk',dg)-np.einsum('ljk->ljk',dg))/2
    dL=(np.einsum('mklj->mljk',dd)+np.einsum('mjlk->mljk',dd)-np.einsum('mljk->mljk',dd))/2
    G=np.einsum('il,ljk->ijk',gi,L); dG=np.einsum('mil,ljk->mijk',dgi,L)+np.einsum('il,mljk->mijk',gi,dL)
    N=dk-np.einsum('eab,ec->abc',G,k)-np.einsum('eac,be->abc',G,k)           # nabla_a k_bc
    dN=ddk-np.einsum('deab,ec->dabc',dG,k)-np.einsum('eab,dec->dabc',G,dk)-np.einsum('deac,be->dabc',dG,k)-np.einsum('eac,dbe->dabc',G,dk)
    NN=dN-np.einsum('eda,ebc->dabc',G,N)-np.einsum('edb,aec->dabc',G,N)-np.einsum('edc,abe->dabc',G,N)   # nabla_d nabla_a k_bc
    A=np.einsum('dl,dijl->ij',gi,NN)          # nabla^l nabla_i k_jl
    lap=np.einsum('da,dabc->bc',gi,NN); tr=np.einsum('bc,dabc->da',gi,NN); divd=np.einsum('lm,imlj->ij',gi,NN)   # nabla_i (div k)_j
    dric=(A+A.T-lap-tr)/2; DR=-np.einsum('ij,ij',gi,tr)+np.einsum('ij,ij',gi,divd)
    return dric-DR*g/2-(divd+divd.T)/2
def basis(par,l):
    if par=='even': return ['A','B','J'] if l==0 else (['A','B','I','J'] if l==1 else ['A','B','I','J','G'])
    return ['P'] if l==1 else ['P','Q']
def tensor(name,l,r,th,u):
    """k, dk, ddk for radial 2-jet u=(u,u',u'') of the coefficient function `name`"""
    Y=legendre_jets(l,th); f=1-2/r; f1=2/r**2; f2=-4/r**3; s,c=np.sin(th),np.cos(th)
    def mul(a,b): return (a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2])
    F=(f,f1,f2); Fi=(1/f,-f1/f**2,2*f1**2/f**3-f2/f**2); R2=(r*r,2*r,2.); k=np.zeros((4,4)); dk=np.zeros((4,4,4)); dd=np.zeros((4,4,4,4))
    def put(i,j,rad,ang):
        for a,b in {(i,j),(j,i)}:
            k[a,b]+=rad[0]*ang[0]; dk[1,a,b]+=rad[1]*ang[0]; dk[2,a,b]+=rad[0]*ang[1]; dd[1,1,a,b]+=rad[2]*ang[0]; dd[2,2,a,b]+=rad[0]*ang[2]; dd[1,2,a,b]+=rad[1]*ang[1]; dd[2,1,a,b]+=rad[1]*ang[1]
    y=(Y[0],Y[1],Y[2]); s2=(s*s,2*s*c,2*(c*c-s*s)); sj=(s,c,-s); cj=(c,-s,-c); y1=(Y[1],Y[2],Y[3]); y2=(Y[2],Y[3],Y[4])
    if name=='A': put(0,0,mul(mul((2,0,0),F),u),y)
    if name=='B': put(1,1,mul(Fi,u),y)
    if name=='I': put(1,2,mul((r,1,0),u),y1)
    if name=='J': put(2,2,mul(R2,u),y); put(3,3,mul(R2,u),mul(s2,y))
    if name=='G': put(2,2,mul(R2,u),y2); put(3,3,mul(R2,u),mul(mul(sj,cj),y1))
    if name=='P': put(1,3,mul((r,1,0),u),mul(sj,y1))
    if name=='Q': 
        a=mul(sj,y2); b=mul(cj,y1); put(2,3,mul(R2,u),tuple(p-q for p,q in zip(a,b)))
    return k,dk,dd
def comps(par,l,r,th,E):
    Y=legendre_jets(l,th); s,c=np.sin(th),np.cos(th); f=1-2/r
    if par=='even':
        o=[E[0,0]/f/Y[0],E[1,1]*f/Y[0]]
        if l==0: return o+[E[2,2]/r**2/Y[0]]
        o.append(E[1,2]/r/Y[1])
        if l==1: return o+[(E[2,2]+E[3,3]/s**2)/(2*r*r*Y[0])]
        a=np.linalg.solve(np.array([[Y[0],Y[2]],[Y[0],c/s*Y[1]]]),np.array([E[2,2],E[3,3]/s**2])/r**2); return o+list(a)
    o=[E[1,3]/r/(s*Y[1])]
    return o if l==1 else o+[E[2,3]/r**2/(s*Y[2]-c*Y[1])]
def nullity(par,l,N=26,th=0.7):
    b=basis(par,l); n=len(b); nodes=(np.cos(np.pi*(np.arange(N)+.5)/N)+1)/2; rows=[]
    P=[np.eye(N)[j] for j in range(N)]; T=lambda c,x,d: Ch.chebval(2*x-1,Ch.chebder(c,d) if d else c)*2**d
    for x in nodes:
        r=2/x; w=(r**2)     # r^2 L_S is scale invariant at infinity
        M=np.zeros((n,3*n))
        for i,nm in enumerate(b):
            for d in range(3):
                u=[0.,0.,0.]; u[d]=1.; M[:,3*i+d]=comps(par,l,r,th,LS(r,th,*tensor(nm,l,r,th,tuple(u))))
        R=np.zeros((n,n*N))
        for j in range(N):
            p0,p1,p2=(T(P[j],x,d) for d in range(3)); q0=x*p0; q1=p0+x*p1; q2=2*p1+x*p2   # U(x)=x*T_j
            ur=(q0,q1*(-x*x/2),q2*(x*x/2)**2+q1*(x**3/2))
            for i in range(n): R[:,i*N+j]=M[:,3*i]*ur[0]+M[:,3*i+1]*ur[1]+M[:,3*i+2]*ur[2]
        rows.append(R*w*(x*(1-x))**0/ x)
    A=np.vstack(rows)
    if par=='even':
        h=np.zeros((1,n*N)); 
        for j in range(N): h[0,j]=2*T(P[j],1.,0); h[0,N+j]=-T(P[j],1.,0)
        A=np.vstack([A,h])
    A/=np.linalg.norm(A,axis=1)[:,None]; sv=np.linalg.svd(A,compute_uv=True); return sv[1],sv[2],b,N
# self-test of LS: gauge invariance: DEin(L_xi g)=0, so LS(T)=0 for T=L_{dphi}g, phi=(r-1)cos theta : A=f'/2, B=2f a'+f' a (a=1,b=r-1)...
r,th=3.3,0.7; f=1-2/r; a=(1.,0.,0.); 
A=(1/r**2,-2/r**3,6/r**4); B=(2/r**2,-4/r**3,12/r**4); I=((1+1-2*(r-1)/r)/r,)  # I=a+b'-2b/r = 2/r ; coefficient functions: k_rtheta=r*Ihat*Y'
Ih=(2/r**2,-4/r**3,12/r**4); J=lambda r:2*(1-2/r)/r-2*(r-1)/r**2; J=(J(r),4/r**3,-12/r**4)
tot=0; mx=0
for nm,u in(('A',A),('B',B),('I',Ih),('J',J)): t=LS(r,th,*tensor(nm,1,r,th,u)); tot=tot+t; mx=max(mx,np.abs(t).max())
print('self-test L_S T^(v) = 0: max residual %.1e (individual terms %.1e)'%(np.abs(tot).max(),mx))
for par,ls in(('even',(0,1,2,3,4)),('odd',(1,2,3,4))):
    for l in ls:
        sv,Vt,b,N=nullity(par,l); sv2,*_=nullity(par,l,34)
        print(f'{par} l={l}: smallest singular values N=26: '+' '.join(f'{v:.1e}' for v in sv[-3:])+' | N=34: '+' '.join(f'{v:.1e}' for v in sv2[-3:])+f'  -> kernel dim {int((sv2<1e-9).sum())}',flush=True)
