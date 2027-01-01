"""ansatz with exact boundary conditions (double precision).  coefficient vector z=(A,A',B,B',C,C'), C'_00:=B'_00=sb, C_00 fixed by the relation at O."""
import numpy as np, sys, time
from numpy.polynomial import legendre as Le
import scipy.linalg as sl
def leg(n,t):
    V=Le.legvander(t,n); D=np.zeros_like(V); D2=np.zeros_like(V); D[:,1:2]=1
    for k in range(1,n): D[:,k+1]=D[:,k-1]+(2*k+1)*V[:,k]; D2[:,k+1]=D2[:,k-1]+(2*k+1)*D[:,k]
    return V,D,D2
def fam(kind,m,t,sc=1.):
    V,D,D2=leg(2*m+4,np.atleast_1d(t)); f=[]
    for j in range(m):
        if kind=='N': c={0:1.} if j==0 else {2*j+2:1.,2*j:-(2*j+2)*(2*j+3)/((2*j)*(2*j+1))}
        elif kind=='T': c={2*j+3:1.,2*j+1:-(2*j+3)*(2*j+4)/((2*j+1)*(2*j+2))}
        else: c={2*j+2:1.,2*j:-1.}
        f.append([sum(v*M[:,k] for k,v in c.items()) for M in (V,D,D2)])
    f=np.array(f); return f[:,0].T,f[:,1].T/sc,f[:,2].T/sc**2
def mul(f,g): return [f[0][:,None]*g[0],f[1][:,None]*g[0]+f[0][:,None]*g[1],f[2][:,None]*g[0]+f[0][:,None]*g[2],f[3][:,None]*g[0]+2*f[1][:,None]*g[1]+f[0][:,None]*g[3],f[4][:,None]*g[0]+2*f[2][:,None]*g[2]+f[0][:,None]*g[4]]
class Ans:      # tables of all basis functions at points (x,Y): each entry a list (f,fx,fY,fxx,fYY)
    def __init__(s,a,m,mq,x,Y):
        s.a,s.m,s.mq,s.x,s.Y=a,m,mq,x,Y; N=len(x); X=fam('N',m,x/a,a); ZT,ZN,ZD=[fam(k,m,Y) for k in 'TND']; pr=lambda P,Q:(P[:,:,None]*Q[:,None,:]).reshape(N,-1); ten=lambda A,B:[pr(A[0],B[0]),pr(A[1],B[0]),pr(A[0],B[1]),pr(A[2],B[0]),pr(A[0],B[2])]
        r=np.hypot(x,Y); ax,ay=1-x*x/a**2,1-Y*Y; e=ax**2*ay**2; ex,eY=-4*x/a**2*ax*ay**2,-4*Y*ay*ax**2; exx=(-4/a**2*ax+8*x*x/a**4)*ay**2; eYY=(-4*ay+8*Y*Y)*ax**2; s.rho=r
        s.rh=[r*e,x/r*e+r*ex,Y/r*e+r*eY,Y*Y/r**3*e+2*x/r*ex+r*exx,x*x/r**3*e+2*Y/r*eY+r*eYY]
        s.ij=ij=[(i,j) for i in range(mq) for j in range(mq) if i+j<mq]; px=[(x/a)[:,None]**(2*np.arange(mq)),None,None]; k=2*np.arange(mq); X1=(x/a)[:,None]; Y1=Y[:,None]
        d1=lambda t,sc:np.where(k>0,k*t**np.maximum(k-1,0),0)/sc; d2=lambda t,sc:np.where(k>1,k*(k-1)*t**np.maximum(k-2,0),0)/sc**2; ax_=[X1**k,d1(X1,a),d2(X1,a)]; ay_=[Y1**k,d1(Y1,1),d2(Y1,1)]; odd=[ay_[0]*Y1,ay_[0]+ay_[1]*Y1,2*ay_[1]+ay_[2]*Y1]
        col=lambda A,B:[np.stack([A[p][:,i]*B[q][:,j] for i,j in ij],1) for p,q in ((0,0),(1,0),(0,1),(2,0),(0,2))]
        cat=lambda U,W:[np.hstack([p,q]) for p,q in zip(U,W)]
        s.fT=cat(ten(X,ZT),mul(s.rh,col(ax_,odd))); s.fN=cat(ten(X,ZN),mul(s.rh,col(ax_,ay_))); s.fD=cat(ten(X,ZD),mul(s.rh,col(ax_,ay_))); s.nn=m*m+len(ij)
        # traces at Y=1 as functions of x (constant in Y): T-part and N-part
        o=np.ones(1); t1,n1=fam('T',m,o)[0],fam('N',m,o)[0]; ext=lambda v:[np.hstack([pr(X[k],np.repeat(v,N,0)),np.zeros((N,len(ij)))]) if k is not None else np.zeros((N,s.nn)) for k in (0,1,None,2,None)]; s.trT,s.trN=ext(t1),ext(n1)
        z=np.zeros(1); X0=fam('N',m,z,a)[0]; Zn0,Zd0=fam('N',m,z)[0],fam('D',m,z)[0]; kr=lambda A,B:np.concatenate([(A[:,:,None]*B[:,None,:]).reshape(-1),np.zeros(len(ij))]); s.O_N,s.O_D,s.O_trT,s.O_trN=kr(X0,Zn0),kr(X0,Zd0),kr(X0,t1),kr(X0,n1)
        # fixed functions
        q=1-(x*x-Y*Y)/(2*a*a); q1=1-(x*x-1)/(2*a*a); s.l0=[-.5*np.log(r*r*q/((x*x+1)*q1))+1,-(x/r**2-x/(2*a*a*q))+(x/(x*x+1)-x/(2*a*a*q1)),-(Y/r**2+Y/(2*a*a*q)),None,None]
        # Laplacian of l0: ln rho harmonic; -1/2 Lap ln q +1/2 (ln((x^2+1)q1))''
        qx,qY=-x/a**2,Y/a**2; Lq=(-1/a**2+1/a**2)/q-(qx**2+qY**2)/q**2; f1=(x*x+1)*q1; f1x=2*x*q1-(x*x+1)*x/a**2; f1xx=2*q1-4*x*x/a**2-(x*x+1)/a**2; s.L_l0=-.5*Lq+.5*(f1xx/f1-(f1x/f1)**2); s.q=q; s.N01=1+1/(2*a*a)
    def split(s,z): n=s.nn; return z[:n],z[n:2*n],z[2*n:]
    def fix(s,z):   # impose C'_00=B'_00=sb and the relation at O through C_00
        z=z.copy(); A,B,C=s.split(z); k=s.m**2; C[k]=B[k]; sb=B[k]; C[0]=0; C[0]=(np.log(-sb/2)-.5*np.log(s.N01)-1-2*(s.O_trN@B)-2*(s.O_trT@A)+3*(s.O_N@B)-s.O_D@C)/s.O_D[0]; return z
    def fields(s,z):
        A,B,C=s.split(z); S=[M@A for M in s.fT]; P=[M@B for M in s.fN]; tT=[M@A for M in s.trT]; tN=[M@B for M in s.trN]; D=[M@C for M in s.fD]; L=[s.l0[i]+2*tN[i]+2*tT[i]+D[i] for i in range(3)]; LL=s.L_l0+2*tN[3]+2*tT[3]+D[3]+D[4]; return S,P,L,LL
def resid(s,z,jac=False,wt=None):
    """rows (G1+C G2, G2, G3), G in the regular form"""
    x,Y,a=s.x,s.Y,s.a; y=1-Y; S,P,L,LL=s.fields(z); C=Y*(3-Y*Y)/2
    # sigma=ln((1-Y)/(1+Y))+Y/2+S ; sigma_r=sigma-ln y=-ln(1+Y)+Y/2+S
    srx=S[1]; srY=-1/(1+Y)+.5+S[2]; Lsr=1/(1+Y)**2+S[3]+S[4]; E=np.exp(-np.log(1+Y)+Y/2+S[0]); q=y*E; den=1+q*q; k=(1-q*q)/den
    sx,sY=srx,-1/y+srY; V2=4*q*q/den**2; g2=srx**2+srY**2
    px,pY=P[1],P[2]; Lp=P[3]+P[4]; e=2*np.exp(L[0]-3*P[0])
    G1=Lsr+px*srx+pY*srY-pY/y-2*k*srY/y-2*E*E/den+k*g2                        # -1/y^2+k/y^2=-2E^2/den ; (2k/y^2)..: 2k grad(ln y).grad sr=-2k srY/y
    t2=4*E*E/den**2*(y*y*srx**2+(-1+y*srY)**2); G2=Lp+px**2+pY**2+k*(sx*px+sY*pY)+e-t2; G3=LL+1.5*(px**2+pY**2)-1.5*t2+e
    F=[G1+C*G2,G2,G3]
    if not jac: return F
    W=wt[:,None]; fT,fN,fD=s.fT,s.fN,s.fD; c=lambda v:v[:,None]; O_=np.zeros_like(fT[0])
    ds=[np.hstack([M,O_,O_]) for M in fT]; dp=[np.hstack([O_,M,O_]) for M in fN]; dl=[np.hstack([2*tT,2*tN,D]) for tT,tN,D in zip(s.trT,s.trN,fD)]
    dG1=ds[3]+ds[4]+c(px)*ds[1]+c(pY)*ds[2]+c(sx)*dp[1]+c(sY)*dp[2]+c(2*k*sx)*ds[1]+c(2*k*sY)*ds[2]-c(t2)*ds[0]
    dt2=2*c(V2*sx)*ds[1]+2*c(V2*sY)*ds[2]+2*c(k*t2)*ds[0]; de=c(e)*(dl[0]-3*dp[0]); a0=V2*(sx*px+sY*pY)
    dG2=dp[3]+dp[4]+2*c(px)*dp[1]+2*c(pY)*dp[2]+c(k*sx)*dp[1]+c(k*sY)*dp[2]+c(k*px)*ds[1]+c(k*pY)*ds[2]-c(a0)*ds[0]+de-dt2
    dG3=dl[3]+dl[4]+3*c(px)*dp[1]+3*c(pY)*dp[2]-1.5*dt2+de
    return F,np.vstack([W*(dG1+c(C)*dG2),W*dG2,W*dG3])
def nodes(a,n,m=None):
    t,w=Le.leggauss(n); t=(t+1)/2; w=w/2; u,v=Le.leggauss(m or n); u=(u+1)/2; v=v/2; X,S=np.meshgrid(t,u,indexing='ij'); W=np.outer(w,v); xi,s,W=X.ravel(),S.ravel(),W.ravel()
    x=np.concatenate([a*xi,a*xi*s]); Y=np.concatenate([xi*s,xi]); w=np.concatenate([W*a*xi,W*a*xi]); return x,Y,w*(1-Y*Y)
def Jac_reduce(s,z,J):     # chain rule for the dependent coefficients: C'_00=sb, C_00=...
    n=s.nn; k=s.m**2; J=J.copy(); d=np.zeros(3*n); d[:n]=-2*s.O_trT; d[n:2*n]=-2*s.O_trN+3*s.O_N; d[n+k]+=1/z[n+k]; d[2*n:]=-s.O_D; d[2*n]=0; d/=s.O_D[0]; jc=J[:,2*n].copy(); jq=J[:,2*n+k].copy(); J+=np.outer(jc,d); J[:,n+k]+=jq; keep=[i for i in range(3*n) if i not in (2*n,2*n+k)]; return J[:,keep],keep
def solve(s,z,w,it=30,rc=1e-13,tol=1e-12,verb=False):
    W=np.sqrt(w)
    for i in range(it):
        z=s.fix(z); F,J=resid(s,z,True,W); f=np.concatenate([W*v for v in F]); Jr,keep=Jac_reduce(s,z,J); dz=np.zeros(len(z)); dz[keep]=np.linalg.lstsq(Jr,-f,rcond=rc)[0]; dv=max(abs(s.fN[0]@dz[s.nn:2*s.nn]).max(),abs(s.fT[0]@dz[:s.nn]).max()); st=min(1,.3/dv)
        z=z+st*dz
        if verb: print('   it',i,'|F|=%.3e step %.2e'%(np.linalg.norm(f),dv))
        if dv<tol: break
    z=s.fix(z); F=resid(s,z); return z,np.sqrt(sum((w*v*v).sum() for v in F))
def start(s):
    z=np.zeros(3*s.nn); z[s.nn]=np.log(4.); z[s.nn+s.m**2]=-.5; return z
if __name__=='__main__':
    a=float(sys.argv[1]); t0=time.time(); z=None
    for arg in sys.argv[2:]:
        m,mq=[int(v) for v in arg.split(',')]; x,Y,w=nodes(a,2*m+14,m+18); s=Ans(a,m,mq,x,Y); z,r=solve(s,start(s),w,verb=(m<6)); S,P,L,LL=s.fields(z); A,B,C=s.split(z)
        Gm=np.exp(P[0]); th=2*np.arctan((1-Y)*np.exp(-np.log(1+Y)+Y/2+S[0])); dA=w/(1-Y*Y); y=1-Y; srx,srY=S[1],-1/(1+Y)+.5+S[2]; E=np.exp(-np.log(1+Y)+Y/2+S[0]); den=1+(y*E)**2; t2=4*E*E/den**2*(y*y*srx**2+(-1+y*srY)**2)
        J=-np.pi/2-(dA*(1.5*(P[1]**2+P[2]**2)-1.5*t2+2*np.exp(L[0]-3*P[0]))).sum(); print('m=%d mq=%d nodes %d |G|=%.3e  Gam(O)=%.9f sb=%.9f J=%.10f  max coef %.2g [%.0fs]'%(m,mq,len(x),r,np.exp(s.O_N@B),B[m*m],J,abs(z).max(),time.time()-t0)); sys.stdout.flush()
