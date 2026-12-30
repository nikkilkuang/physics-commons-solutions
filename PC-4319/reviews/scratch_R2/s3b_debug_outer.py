"""Compare FD-based E and T in the outer region with exact formulas (5.2(c) verified exactly in s1; T by hand expansion)."""
import numpy as np
from s3_pairing import *
def exactE(S,X):
    r2=(X**2).sum(-1); Phi=1+r2/4; N0=(1-r2/4)/Phi; n=len(X); I=np.eye(3,dtype=ld)
    H=ld(0); gH=np.zeros((n,3),dtype=ld); hH=np.zeros((n,3,3),dtype=ld)
    for a in range(len(S.P)):
        z=X-S.R*S.P[a]; r=np.sqrt((z**2).sum(-1)); H=H+1/(2*r); gH-=z/(2*r**3)[:,None]; hH+=(3*z[:,:,None]*z[:,None,:]/(r**5)[:,None,None]-I/(r**3)[:,None,None])/2
    mp=S.mu/(1-S.mu*S.c); mm=S.mu/(1+S.mu*S.c); psi=1+mp*H; ph=1-mm*H
    oo=lambda a,b:a[:,:,None]*b[:,None,:]; d=lambda a,b:(a*b).sum(-1); e=lambda a:a[:,None,None]
    F=2*mp*mm*(e(H-S.c)*hH-3*oo(gH,gH)+e(d(gH,gH))*I)/e(ph*psi)
    gPhi=X/2; a0=-gPhi/(2*Phi)[:,None]; gN0=-gPhi/(1-r2/4)[:,None]-gPhi/Phi[:,None]; b0=gN0+a0; ap=mp*gH/psi[:,None]; bp=-mm*gH/ph[:,None]
    s=lambda a,b:oo(a,b)+oo(b,a)
    K=-(s(ap,a0)+s(bp,b0))+3*(s(ap,b0)+s(a0,bp))+e(2*d(ap,a0)+2*d(bp,b0)-2*d(ap,b0)-2*d(a0,bp))*I
    U=psi**4/Phi**2; V=(N0*ph/psi)**2
    Eij=F+K+3*e((psi**4-1)/Phi**2)*I; Ett=V*(3*(1-psi**-4)-4*psi**-5*Phi*d(mp*gH,gPhi)); return Ett,Eij,V,U
def exactT(S,X):
    # 2 Hess of phi=A z3(1+mu^2/(4 r^2)) for g_in, by explicit differentiation
    z=X-S.R*S.P[0]; p=S.P[0]; r=np.sqrt((z**2).sum(-1)); n=len(X); I=np.eye(3,dtype=ld); zp=z@p; k=S.mu**2/4
    oo=lambda a,b:a[:,:,None]*b[:,None,:]; e=lambda a:a[:,None,None]; P=np.broadcast_to(p,z.shape)
    g=S.A*(P*(1+k/r**2)[:,None]-2*k*(zp/r**4)[:,None]*z)
    h=S.A*(-2*k*(oo(z,P)+oo(P,z))/e(r**4)-2*k*e(zp/r**4)*I+8*k*e(zp/r**6)*oo(z,z))
    hh=S.mu/(2*r); gh=-S.mu*z/(2*r**3)[:,None]; gu=gh/(1+hh)[:,None]  # grad log(1+h)
    H=h-2*(oo(gu,g)+oo(g,gu)-e((gu*g).sum(-1))*I)
    N=S.B*(1-hh)/(1+hh); gN=S.B*(-2*gh)/((1+hh)**2)[:,None]; Ui=S.A**2*(1+hh)**4
    return 2*N*(gN*g).sum(-1)/Ui,2*H
if __name__=="__main__":
  S=Cfg(conf('3gon',5),1e-9,1.0); rng=np.random.default_rng(0)
  for fac in(2.05,3.,4.5):
      v=rng.normal(size=(400,3)).astype(ld); v/=np.sqrt((v**2).sum(1))[:,None]; rho=np.full(400,S.r1*ld(fac)); X=S.R*S.P[0]+v*rho[:,None]
      Ett,Eij,V,U=exactE(S,X); Tt,Tij=exactT(S,X)
      for hf in(.02,.06,.12):
          h=ld(hf)*rho; g,gi,G,Ein=geom(S.g4,X,h); E=Ein+3*g
          err=np.abs(E[:,1:,1:]-Eij).max(), np.abs(E[:,0,0]-Ett).max(); bias=np.abs((E[:,1:,1:]-Eij).mean(0)).max(), np.abs((E[:,0,0]-Ett).mean())
          gin=lambda X:S.full(*S.gin(X)); _,_,Gi=geom(gin,X,h,False); f0,f1,f2=derivs(S.phi,X,h); d2=np.zeros((400,4,4),dtype=ld); d2[:,1:,1:]=np.moveaxis(f2,2,0); d1=np.zeros((400,4),dtype=ld); d1[:,1:]=f1.T
          T=2*(d2-np.einsum('pkij,pk->pij',Gi,d1)); terr=np.abs(T[:,1:,1:]-Tij).max()/np.abs(Tij).max(), np.abs(T[:,0,0]-Tt).max()/np.abs(Tt).max()
          print(f'rho/r1={fac} h/rho={hf}: |E|max={float(np.abs(Eij).max()):.2e} FD err ij={float(err[0]):.1e} tt={float(err[1]):.1e} mean bias={float(bias[0]):.1e},{float(bias[1]):.1e}; T rel err {float(terr[0]):.1e} {float(terr[1]):.1e}')
