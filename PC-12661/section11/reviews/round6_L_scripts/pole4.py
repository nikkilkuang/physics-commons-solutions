# Own test of Lemma B.7 at a pole: solve div(A grad rho)=0 near a pole in s=log r, th (t=r sin th, d=r cos th), rho=0 on Gamma (th=0),
# conormal derivative 0 on sigma (th=pi/2), arbitrary data on r=1; q, N, f are smooth functions of (t^2,d).  Then fit Y=rho/b near r=0.
import numpy as np
def cheb(n,a,b):
    k=np.arange(n+1); x=np.cos(np.pi*k/n); c=np.r_[2,np.ones(n-1),2]*(-1)**k; X=np.tile(x,(n+1,1)).T; dX=X-X.T
    D=np.outer(c,1/c)/(dX+np.eye(n+1)); D-=np.diag(D.sum(1)); return a+(b-a)*(x+1)/2,D*2/(b-a)
def run(case,ns=46,nt=26,S=7.0,rm=0.35):
    s,Ds=cheb(ns,-S,0.); th,Dt=cheb(nt,0.,np.pi/2)
    SS,TT=np.meshgrid(s,th,indexing="ij"); r=np.exp(SS); t=r*np.sin(TT); d=r*np.cos(TT)
    if case=="f=T on sigma":  ft=-(1.0*t*d); fd=-(0.9+0.5*t**2+0.8*d)           # f=1-(0.9 d+0.5 t^2 d+0.4 d^2)
    else:                     h=1-t*t-d*d; ft=-(1.0*t*d)+1.2*t*h*h-2.4*t**3*h; fd=-(0.9+0.5*t**2+0.8*d)-2.4*t*t*d*h      # input: f + 0.6 t^2, not constant on sigma
    N=1+0.3*t**2+0.2*d; Q=(1+0.35*d)**2*(1+0.3*t**2); bt=(1+0.35*d)*(1+0.2*t**2)
    qtt=Q+N**2*ft**2; qtd=N**2*ft*fd; qdd=1+N**2*fd**2
    # pull back to (s,th): dt = t ds + d dth ; dd = d ds - t dth
    gss=qtt*t*t+2*qtd*t*d+qdd*d*d; gsh=qtt*t*d+qtd*(d*d-t*t)-qdd*d*t; ghh=qtt*d*d-2*qtd*t*d+qdd*t*t
    J=np.sqrt(gss*ghh-gsh**2); Ass=ghh/J; Ash=-gsh/J; Ahh=gss/J
    I1=np.eye(ns+1); I2=np.eye(nt+1); DS=np.kron(Ds,I2); DT=np.kron(I1,Dt); dg=lambda a:a.ravel()[:,None]
    F1=dg(Ass)*DS+dg(Ash)*DT; F2=dg(Ash)*DS+dg(Ahh)*DT; L=DS@F1+DT@F2; rhs=np.zeros(L.shape[0]); idx=np.arange(L.shape[0]).reshape(ns+1,nt+1)
    i_out=idx[s==s.max()][0]; i_in=idx[s==s.min()][0]; i_G=idx[:,np.argmin(th)]; i_s=idx[:,np.argmax(th)]
    L[i_s]=F2[i_s]; rhs[i_s]=0
    L[i_in]=DS[i_in]-np.eye(L.shape[0])[i_in]; rhs[i_in]=0        # rho ~ r at the inner end
    L[i_out]=np.eye(L.shape[0])[i_out]; g=np.sin(TT[0])*(1+0.4*np.sin(TT[0])**2*np.cos(TT[0])**2+0.5*np.cos(TT[0])**2); rhs[i_out]=g
    L[i_G]=np.eye(L.shape[0])[i_G]; rhs[i_G]=0
    u=np.linalg.solve(L,rhs).reshape(ns+1,nt+1)
    with np.errstate(all="ignore"): Y=u/(t*bt)
    global LAST; LAST=(s,th,u,Y)
    m=(r<rm)&(r>np.exp(-6))&(TT>0.05); T,DD,Yv,rr=t[m],d[m],Y[m],r[m]
    terms={"1":1+0*T,"d":DD,"t^2":T**2,"d^2":DD**2,"t^2 d":T**2*DD,"d^3":DD**3,"t^4":T**4,"t^2d^2":T**2*DD**2,"d^4":DD**4,"t^4 d":T**4*DD,"t^2 d^3":T**2*DD**3,"d^5":DD**5,"t^6":T**6,"t^4d^2":T**4*DD**2,"t^2d^4":T**2*DD**4,"d^6":DD**6}
    A=np.array(list(terms.values())).T; w=1/np.maximum(rr,1e-3); c,*_=np.linalg.lstsq(A*w[:,None],Yv*w,rcond=None); res=np.abs(A@c-Yv)
    bad={"r":rr,"t":T,"r^2 log r":rr**2*np.log(rr),"r log r":rr*np.log(rr)}
    B=np.column_stack([A]+list(bad.values())); cb,*_=np.linalg.lstsq(B*w[:,None],Yv*w,rcond=None)
    dY=(DS@u.ravel()).reshape(u.shape)
    print("%-28s Y(pole)=%.6f, coefficients d %.5f t^2 %.5f d^2 %.5f; largest misfit of a polynomial in (t^2,d) for r<%.2f: %.1e (at r<0.03: %.1e)"%(case,c[0],c[1],c[2],c[3],rm,res.max(),res[rr<0.03].max()))
    print("      non-smooth terms fitted in addition:",{k:float("%.1e"%v) for k,v in zip(bad,cb[-4:])},"; min Y %.4f"%np.nanmin(Y[TT>0.05]))

def bary(x,xs):   # Chebyshev barycentric interpolation matrix
    n=len(x)-1; w=np.r_[.5,np.ones(n-1),.5]*(-1)**np.arange(n+1); D=xs[:,None]-x[None,:]; D=np.where(D==0,1e-300,D); M=w/D; return M/M.sum(1,keepdims=True)
import io,contextlib
sp=np.linspace(-6,-1.2,30); tp=np.linspace(.1,1.5,15); prev=None
for S,ns,nt in ((7.,40,20),(7.,56,28),(7.,72,36),(9.,72,28)):
    with contextlib.redirect_stdout(io.StringIO()): run("input",ns=ns,nt=nt,S=S,rm=.1)
    s_,t_,u,Y=LAST; v=bary(s_,sp)@u@bary(t_,tp).T/(np.exp(sp)[:,None]*np.sin(tp)[None])
    if prev is not None: print(S,ns,nt,"max change of rho/t on the test grid %.1e, near the pole (s<-4) %.1e"%(abs(v-prev).max(),abs(v-prev)[sp<-4].max()))
    prev=v
