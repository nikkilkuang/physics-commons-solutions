"""J_1 again: annulus by generic 4D FD curvature with step-size control, outer region by the exact formulas of s3b (verified
exactly in s1 and against FD).  Also prints my hand prediction for the outer contribution
   out ~ m^2 D/r1 * ( -16 pi/s^2 + (56/3+4/3) pi s ) * (1 - O(r1/D))   (leading term for r1<<rho<<D)."""
import numpy as np, sys
from s3_pairing import *
from s3b_debug_outer import exactE, exactT
def shellgrid(S,a,b,nr,nt,nph):
    e3=S.P[0]; t=np.zeros(3,dtype=ld); t[np.argmin(np.abs(e3))]=1; e1=t-e3*(t@e3); e1/=np.sqrt(e1@e1); e2=np.cross(e3,e1)
    gx,gw=np.polynomial.legendre.leggauss(nr); tx,tw=np.polynomial.legendre.leggauss(nt); ph=2*pi*np.arange(nph)/nph
    rr=a+(b-a)*(gx.astype(ld)+1)/2; wr=(b-a)/2*gw.astype(ld); RR,CC,PP=np.meshgrid(rr,tx.astype(ld),ph,indexing='ij'); st=np.sqrt(1-CC**2)
    W=(wr[:,None,None]*tw.astype(ld)[None,:,None]*(2*pi/nph)*RR**2).ravel()
    return ((RR*st*np.cos(PP))[...,None]*e1+(RR*st*np.sin(PP))[...,None]*e2+(RR*CC)[...,None]*e3).reshape(-1,3)+S.R*S.P[0],RR.ravel(),W
def ann(S,hf,nr=30,nt=8,nph=8):
    tot=ld(0)
    for a,b in((1,1.25),(1.25,1.5),(1.5,1.75),(1.75,2)):
        X,rho,W=shellgrid(S,a*S.r1,b*S.r1,nr//2,nt,nph); h=np.full(len(X),ld(hf)*S.r1)
        g,gi,G,Ein=geom(S.g4,X,h); E=Ein+3*g; Tt,Tij=exactT(S,X)
        T=np.zeros((len(X),4,4),dtype=ld); T[:,0,0]=Tt; T[:,1:,1:]=Tij
        tot+=(np.einsum('pia,pjb,pij,pab->p',gi,gi,E,T)*np.sqrt(g[:,0,0]*g[:,1,1]*g[:,2,2]*g[:,3,3])*W).sum()
    return tot
def outer(S):
    bD=S.beta*S.D; lo=2*S.r1; hi=bD/2; k=max(1,int(np.ceil(np.log2(float(hi/lo))))); ed=[lo*(hi/lo)**(ld(j)/k) for j in range(k+1)]+[bD*ld(.75),bD]; tot=ld(0)
    for a,b in zip(ed[:-1],ed[1:]):
        X,rho,W=shellgrid(S,a,b,24,16,24); Ett,Eij,V,U=exactE(S,X); Tt,Tij=exactT(S,X)
        tot+=((Ett*Tt/V**2+np.einsum('pij,pij->p',Eij,Tij)/U**2)*np.sqrt(V*U**3)*chi(2*rho/bD)*W).sum()
    return tot
if __name__=='__main__':
    name=sys.argv[1]
    for m in [float(a) for a in sys.argv[2:]]:
        for s in(.5,1.,2.):
            S=Cfg(conf(name,5),m,s); q=S.m*S.D; o=outer(S); As=[ann(S,h) for h in(.02,.01,.006)]; pred=-16*pi*S.B*S.Ms*S.gam/S.A
            hand=float(-16*np.pi/s**2+20*np.pi*s)
            print(f'{name} m={m:.0e} s={s}: 2r1<=beta D/2:{bool(2*S.r1<=S.beta*S.D/2)}  ann/(mD) for h=.02,.01,.006: '+' '.join(f'{float(a/q):+.6f}' for a in As)+f'  pred {float(pred/q):+.6f}  (J1-pred)/m^1.5={float((As[-1]+o-pred)/S.m**1.5):+.3f}  out/(m^2D/r1)={float(o/(S.m**2*S.D/S.r1)):+.2f} (hand, r1<<D: {hand:+.1f})',flush=True)
