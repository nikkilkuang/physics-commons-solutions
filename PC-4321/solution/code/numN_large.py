#!/usr/bin/env python3
"""Part N (NUMERICAL, no proof): zero-dipole near-horizon geometries with a large S^2: averaged equations of N.3, then Newton's method for the full equations (B1)-(B4).

  numN_large.py avg                      averaged solutions: V0=ln F~(0), a, y, F~(1), and F~/(x^2/2) at x=1/2
  numN_large.py LAM V0 n [N [JSON]]      n waves on the meridian, both phases (modulation maximal or minimal at the poles); N Gauss-Legendre nodes (default 400); JSON: write start values for numN_flow.py (names LAM_V0_n_+ and ..._-)
Conventions of part B: C^2=1, k=d_1, Gamma(0)=1, Q=(1-x^2)q, Gamma=e^U, F=e^V, Phi=P0+(1-x^2)psi; even functions of x."""
import os
for _k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'2')
import sys, json, warnings, numpy as np
from scipy.interpolate import CubicSpline
warnings.filterwarnings('ignore'); leg=np.polynomial.legendre; cheb=np.polynomial.chebyshev
# ---------------------------------------------------------------- averaged equations: Q^=c^2 q, c=cos th, x=sin th
def cgrid(n): k=np.arange(n); x=np.cos(np.pi*k/(n-1)); c=np.ones(n); c[0]=c[-1]=2; c*=(-1)**k; X=np.tile(x,(n,1)).T; D=np.outer(c,1/c)/(X-X.T+np.eye(n)); D-=np.diag(D.sum(1)); return x,D
class Avg:
    """Chebyshev collocation in vt, tan th=kap tan vt (resolves the equator, where q varies fast for V0 -> -infinity)"""
    def __init__(o,n,kap):
        z,D=cgrid(n); o.n=n; o.kap=kap; o.vt=(z[::-1]+1)*np.pi/4; cv,sv=np.cos(o.vt),np.sin(o.vt); cv[-1]=0.0; den=cv**2+kap**2*sv**2; o.D=D[::-1,::-1]*4/np.pi/(kap/den)[:,None]; o.s=kap*sv/np.sqrt(den); o.c=cv/np.sqrt(den)
    def res(o,Y,V0): n,D,c,s=o.n,o.D,o.c,o.s; q,V,a,y=Y[:n],Y[n:2*n],Y[2*n],Y[2*n+1]; sq=np.sqrt(q); K=c*c*q*np.exp(-V); E1=D@(-2*s*q+c*(D@q))-c*(8*y+3*K)-8*a/sq; E2=D@(c*q*(D@V))-c*(4*y+2*K)-4*a/sq; return np.concatenate([[q[0]-1,(D@q)[0]],E1[1:],[V[0]-V0,(D@V)[0]],E2[1:]])
    def newton(o,Y,V0):
        n=o.n; m=len(Y)
        for it in range(80):
            J=np.empty((m,m)); C=Y.astype(complex)
            for i in range(m): C[i]+=1e-30j; J[:,i]=o.res(C,V0).imag/1e-30; C[i]=Y[i]
            sc=np.ones(m); sc[:n]=Y[:n]; sc[2*n]=abs(Y[2*n]); sc[2*n+1]=abs(Y[2*n+1]); J=J*sc; rs=1/np.abs(J).max(1); d=np.linalg.solve(J*rs[:,None],-o.res(Y,V0)*rs); mm=np.abs(d).max()
            if not np.isfinite(mm): break
            Y=Y+min(1,0.4/mm)*d*sc
            if mm<1e-9: return Y,True
        return Y,False
def bary(v,f,t): n=len(v); w=(-1.0)**np.arange(n); w[0]/=2; w[-1]/=2; d=t[:,None]-v[None,:]; d[np.abs(d)<1e-14]=1e-14; k=w/d; return (k@f)/k.sum(1)
def average(V0,n=64,show=False):
    """continuation in V0 from V0=-2"""
    A=Avg(n,1.0); v=-2.0; Y,ok=A.newton(np.concatenate([1+1.4*A.s**2,v+0.95*A.s**2,[0.65,-3.0]]),v); assert ok
    def line():
        if show: x=0.5; vt=np.arctan(np.tan(np.arcsin(x))/A.kap); print('V0=%.1f: a=%.4f y=%.4f F~(1)=%.5f F~/(x^2/2) at x=1/2: %.4f'%(v,Y[2*n],Y[2*n+1],np.exp(Y[2*n-1]),np.exp(bary(A.vt,Y[n:2*n],np.array([vt]))[0])/(x*x/2)))
    line(); st=0.25 if V0<-2 else -0.25
    while abs(v-V0)>1e-12:
        B=Avg(n,min(1.0,max(0.05,Y[n-1]**-0.25))); vt=np.arctan2(np.tan(np.minimum(np.arctan2(B.kap*np.sin(B.vt),np.cos(B.vt)),np.pi/2-1e-15)),A.kap); vt[-1]=np.pi/2; Y=np.concatenate([bary(A.vt,Y[:n],vt),bary(A.vt,Y[n:2*n],vt),Y[2*n:]]); A=B; v=v-st if abs(v-V0)>abs(st) else V0; Y,ok=A.newton(Y,v); assert ok
        if abs(v-round(v))<1e-9: line()
    return A,Y
# ---------------------------------------------------------------- map x=X(xi): waves of equal length
def umap(A,Y,deg=61):
    g=np.linspace(0,np.pi/2,40001); f=1/np.sqrt(bary(A.vt,Y[:A.n],np.arctan2(np.sin(g),np.cos(g)*A.kap))); T1=np.concatenate([[0],np.cumsum((f[1:]+f[:-1])/2)])*(g[1]-g[0]); T2=np.concatenate([[0],np.cumsum((f[2::2]+f[:-2:2])/2)])*2*(g[1]-g[0]); I=T1[::2]+(T1[::2]-T2)/3
    n=deg+1; xp=np.sort(np.abs(np.cos(np.pi*(np.arange(2*n)+0.5)/(2*n)))); x=np.sin(CubicSpline(I/I[-1]*np.pi/2,g[::2])(np.arcsin(xp))); c=np.zeros(n); cc=np.linalg.lstsq(np.cos(np.outer(np.arccos(xp),np.arange(1,n,2))),x,rcond=None)[0]; cc[0]=1-cc[1:].sum(); c[1::2]=cc; return c
class Hor:
    def __init__(o,N,lam,c):
        o.N=N; o.h=h=N//2; X,W=leg.leggauss(N); lw=np.array([-np.sum(np.log(np.abs(X[i]-np.delete(X,i)))) for i in range(N)]); b=np.array([(-1.0)**(N-1-i) for i in range(N)])*np.exp(lw-lw.max()); D=(b[None,:]/b[:,None])/(X[:,None]-X[None,:]+np.eye(N)); np.fill_diagonal(D,0); np.fill_diagonal(D,-D.sum(1)); xi=o.xi=X[h:]; o.x=cheb.chebval(xi,c); dX=cheb.chebval(xi,cheb.chebder(c)); o.c=c
        o.de=(D[h:,h:]+D[h:,:h][:,::-1])/dX[:,None]; o.do=(D[h:,h:]-D[h:,:h][:,::-1])/dX[:,None]; th=np.arccos(xi); d=2*np.sum([c[j]*np.sin(j*th/2)**2 for j in range(len(c))],axis=0); o.w=d*(2-d); o.lam=lam; o.mu=2*lam/np.sqrt(3); P=leg.legvander(X,N-1); o.Ve=(((2*np.arange(N)+1)/2)[:,None]*(P*W[:,None]).T)@np.vstack([np.eye(h)[::-1],np.eye(h)]); at=lambda z: leg.legvander(np.array([z]),N-1)[0]@o.Ve; o.e0=at(0.0); o.e1=at(1.0)
    def res(o,Z,V00):
        h,w,x,mu,de,do=o.h,o.w,o.x,o.mu,o.de,o.do; q,U,V,ps,P0,l=Z[:h],Z[h:2*h],Z[2*h:3*h],Z[3*h:4*h],Z[4*h],Z[4*h+1]; G=np.exp(U); F=np.exp(V); P=P0+w*ps; A1=P+P0; A2=P+2*P0; Px=w*(de@ps)-2*x*ps; qx=de@q; Q=w*q; Qx=w*qx-2*x*q; Qxx=w*(do@qx)-4*x*qx-2*q; Pxx=w*(do@(de@ps))-4*x*(de@ps)-2*ps; cq=mu*ps*A1/q; bq=(4*mu/3)*ps*ps*A2/(q*q); Ux=de@U; Vx=de@V
        Nn=(P*P/G)*4/3-(G*F*Px*Px)*4/3+(cq*cq*F*Q)*8/3+bq*bq*G*F*F*Q*Q; Rr=-2+2*l*G+Q/(G*G*F)+(P*P/G)*8/3+(G*F*Px*Px)*4/3+(cq*cq*F*Q)*4/3
        return np.concatenate([Qxx+2-6*l*G,Qx*Vx+Q*(do@Vx)-(2*l*G-Nn),Qx*Ux+Q*(do@Ux)-Rr,G*F*(Pxx+(Ux+Vx)*Px)+P/G+2*mu*P*cq*F+cq*bq*Q*G*F*F,[o.e0@U,o.e0@V-V00]])
    def newton(o,Z):
        """unknown |Lambda|, fixed F(0)"""
        V00=o.e0@Z[2*o.h:3*o.h]; n=len(Z)
        for it in range(25):
            J=np.empty((n,n)); C=Z.astype(complex)
            for i in range(n): C[i]+=1e-30j; J[:,i]=o.res(C,V00).imag/1e-30; C[i]=Z[i]
            D=np.ones(n); D[:o.h]=Z[:o.h]; J=J*D; sc=1/np.abs(J).max(1); d=D*np.linalg.solve(J*sc[:,None],-o.res(Z,V00)*sc); m=max(np.abs(d[:o.h]/Z[:o.h]).max(),np.abs(d[o.h:]).max())
            if not np.isfinite(m) or m>1e8: return Z,False
            Z=Z+min(1,0.5/m)*d
            if Z[:o.h].min()<=0: return Z,False
            if m<1e-9: return Z,True
        return Z,False
    def start(o,A,Ya,n,sg):
        """averaged solution plus n waves of the mode Gamma=1+u1, -(Q u1')'=(2/3)u1"""
        m=A.n; vt=np.arctan2(o.x,np.sqrt(o.w)*A.kap); qh=bary(A.vt,Ya[:m],vt); Vh=bary(A.vt,Ya[m:2*m],vt); a,y=Ya[2*m],Ya[2*m+1]; w,x=o.w,o.x; Qh=w*qh; beta=1-3/(4*o.lam**2); ev,R=np.linalg.eig(-(np.diag(-2*x*qh+w*(o.de@qh))@o.de+np.diag(Qh)@o.do@o.de)); ix=np.argsort(ev.real); ph=R[:,ix[n]].real; ph=ph/(o.e1@ph); q0=2/(3*ev[ix[n]].real); g=np.gradient(np.arcsin(o.xi)); ins=o.xi<0.95; amp=np.sqrt(2*a*q0/(np.sum((ph**2*np.sqrt(Qh)*g)[ins])/np.sum(g[ins]))); u1=sg*amp*ph
        ut=(q0*(8*y+3*Qh*np.exp(-Vh)+8*a/np.sqrt(Qh))-2*a*q0/np.sqrt(Qh))/2+u1; u0=o.e0@ut; T=np.linalg.lstsq(np.vstack([o.de,o.e1]),np.concatenate([-3*q0*Qh*(o.de@u1),[0]]),rcond=None)[0]; q=(q0*Qh+T)/w; q=np.where(q>0.2*q0*qh,q,0.2*q0*qh); l=(1+u0)/3; G=np.exp(ut-u0); F=beta*np.exp(Vh-2*u1)/G**2; P02=0.5*(1+2*q0*y)/(3*l); P0=np.sqrt(P02); P=np.sqrt(np.maximum(P02-w*q/(2*o.mu**2*G*F),1e-6)); return np.concatenate([q,np.log(G),np.log(F),(P-P0)/w,[P0,l]]),amp
    def info(o,Z):
        h=o.h; t=(np.arange(600)+0.5)/600*np.pi/2; E=leg.legvander(np.sin(t),o.N-1)@o.Ve; d=2*np.sum([o.c[j]*np.sin(j*(np.pi/2-t)/2)**2 for j in range(len(o.c))],axis=0); l=Z[-1]; G=l*np.exp(E@Z[h:2*h]); L=2*np.sum(np.sqrt(G)/np.sqrt((E@Z[:h])*d*(2-d))*cheb.chebval(np.sin(t),cheb.chebder(o.c))*np.cos(t))*np.pi/1200; return L,G.min(),G.max()
    def store(o,Z):
        h=o.h; out=dict(lam=o.lam,l=round(float(Z[-1]),12),P0=float(Z[4*h]),c=[float(z) for z in o.c])
        for j,k in enumerate(('q','U','V','ps')): a=(o.Ve@Z[j*h:(j+1)*h])[::2]; out[k]=[float('%.16g'%z) for z in a[:np.nonzero(np.abs(a)>1e-15*np.abs(a).max())[0][-1]+1]]
        return out
if __name__=='__main__':
    a=sys.argv[1:]
    if not a: sys.exit(__doc__)
    if a[0]=='avg': average(-1.0,show=True); average(-9.0,show=True); sys.exit()
    lam,V0,n=float(a[0]),float(a[1]),int(a[2])
    if 4*lam*lam<=3: sys.exit('|lambda|<=sqrt(3)/2: beta=1-3/(4 lambda^2)<=0, the averaged equations have no solution with F>0')
    N=int(a[3]) if len(a)>3 else 400; A,Ya=average(V0); c=umap(A,Ya); S={}
    for sg in (1,-1):
        o=Hor(N,lam,c); Z,amp=o.start(A,Ya,n,sg); Z,ok=o.newton(Z)
        if not ok: print('lambda=%g V0=%g n=%d %+d: Newton failed'%(lam,V0,n,sg)); continue
        L,g0,g1=o.info(Z); cf=np.abs(o.Ve@Z[o.h:2*o.h]); print('lambda=%g V0=%g n=%d %+d: |Lambda|Gamma(0)=%.8f Phi*=%.8f | sqrt|Lambda|*meridian %.2f | |Lambda|Gamma between %.4f and %.4f | modulation at the poles (start value) %.4f | highest coefficients %.0e'%(lam,V0,n,sg,Z[-1],Z[4*o.h],L,g0,g1,amp,cf[-8:].max()/cf[2:].max()),flush=True); S['%g_%g_%d_%s'%(lam,V0,n,'+' if sg>0 else '-')]=o.store(Z)
    if len(a)>4: json.dump(S,open(a[4],'w'),separators=(',',':'))
