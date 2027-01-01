"""high accuracy approximate solutions: Gauss-Newton with Jacobian in double and residual in np.longdouble; ansatz of ans.py."""
from ans import *
import ans
LD=np.longdouble
def leg_ld(n,t):
    t=np.asarray(t,dtype=LD); V=np.zeros((len(t),n+1),dtype=LD); D=np.zeros_like(V); D2=np.zeros_like(V); V[:,0]=1; V[:,1]=t; D[:,1]=1
    for k in range(1,n): V[:,k+1]=((2*k+1)*t*V[:,k]-k*V[:,k-1])/(k+1); D[:,k+1]=D[:,k-1]+(2*k+1)*V[:,k]; D2[:,k+1]=D2[:,k-1]+(2*k+1)*D[:,k]
    return V,D,D2
class AnsLD(Ans):
    def __init__(s,*k):
        sv=ans.leg; ans.leg=leg_ld
        try: super().__init__(*k)
        finally: ans.leg=sv
def gl(n):       # Gauss-Legendre nodes on [0,1] in long double (Newton from double)
    t,w=Le.leggauss(n); t=t.astype(LD)
    for _ in range(3):
        V,D,_2=leg_ld(n,t); t=t-V[:,n]/D[:,n]
    V,D,_2=leg_ld(n,t); w=2/((1-t*t)*D[:,n]**2); return (t+1)/2,w/2
def nodes_ld(a,n,m):
    t,w=gl(n); u,v=gl(m); X,S=np.meshgrid(t,u,indexing='ij'); W=np.outer(w,v); xi,s,W=X.ravel(),S.ravel(),W.ravel(); x=np.concatenate([a*xi,a*xi*s]); Y=np.concatenate([xi*s,xi]); w=np.concatenate([W*a*xi,W*a*xi]); return x,Y,w*(1-Y*Y)
def Jval(s,z,w):
    S,P,L,LL=s.fields(z); Y=s.Y; y=1-Y; srx,srY=S[1],-1/(1+Y)+LD(.5)+S[2]; E=np.exp(-np.log(1+Y)+Y/2+S[0]); den=1+(y*E)**2; t2=4*E*E/den**2*(y*y*srx**2+(-1+y*srY)**2); dA=w/(1-Y*Y)
    return -LD(np.pi)/2-LD(1.2246467991473531772e-16)/2-(dA*(LD(1.5)*(P[1]**2+P[2]**2)-LD(1.5)*t2+2*np.exp(L[0]-3*P[0]))).sum()
def refine(a,m,mq,z=None,n1=None,n2=None,it=12,verb=True,rc=1e-15):
    n1,n2=n1 or 3*m+12,n2 or 2*m+14; x,Y,w=nodes(float(a),n1,n2); sd=Ans(float(a),m,mq,x,Y)
    if z is None: z,_=solve(sd,start(sd),w,it=12)
    W=np.sqrt(w); F,J=resid(sd,sd.fix(z),True,W); Jr,keep=Jac_reduce(sd,sd.fix(z),J); cs=1/np.linalg.norm(Jr,axis=0); U,sv,Vt=sl.svd(Jr*cs,full_matrices=False); r=(sv>rc*sv[0]).sum(); pin=lambda f:cs*(Vt[:r].T@((U[:,:r].T@f)/sv[:r]))
    x,Y,wl=nodes_ld(LD(a),n1,n2); s=AnsLD(LD(a),m,mq,x,Y); Wl=np.sqrt(wl); zl=z.astype(LD); hist=[]
    for i in range(it):
        zl=s.fix(zl); F=resid(s,zl); f=np.concatenate([Wl*v for v in F]); nf=float(np.sqrt((f*f).sum())); hist.append(nf)
        if i>2 and nf>.9*hist[-2]: break
        dz=np.zeros(len(zl),dtype=LD); dz[keep]=pin((-f).astype(float)); zl=zl+dz
    zl=s.fix(zl); F=resid(s,zl); nf=float(np.sqrt(sum((wl*v*v).sum() for v in F))); return zl,nf,float(Jval(s,zl,wl)),s,hist
if __name__=='__main__':
    a0='1.0400254877'; t0=time.time()
    for arg in sys.argv[1:]:
        m,mq=[int(v) for v in arg.split(',')]; zl,nf,J,s,h=refine(LD(a0),m,mq); print('m=%d mq=%d |G|=%.3e J=%.4e max coef %.2g  hist %s [%.0fs]'%(m,mq,nf,J,abs(zl).max(),' '.join('%.1e'%v for v in h),time.time()-t0)); sys.stdout.flush()
