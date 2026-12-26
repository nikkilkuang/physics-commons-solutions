"""High-precision approximate DSS solution (q,H,mu) of the Einstein-scalar system in null gauge.  NOT rigorous: it only
produces the numbers that are certified afterwards.
   q_S + mu(eta-1)q_eta = (beta-mu-beta*kap)q,   H_S + mu(eta-1)H_eta = beta*kap*Psi,   beta = 2 mu q(S,0),
   x=int_0^eta q, Hb=(1/x)int Hq, Psi=H-Hb, g=exp int Psi^2 q/x, gb=(1/x)int gq, kap=(g-gb)/(2x);  q 2pi-periodic, H antiperiodic.
Two-grid Newton-GMRES on M equispaced S-nodes x N Gauss-Chebyshev nodes on [0,b]: dense float64 LU on the coarse grid and the
inverse transport operator (upper triangular in the Chebyshev basis) on the other modes precondition GMRES; the Jacobian is applied
matrix-free; residuals are evaluated in ARB arithmetic.
usage: background.py M N Mc Nc b_num b_den start.npz out.txt [prec]"""
import sys,time,numpy as np,flint
from numpy.polynomial import chebyshev as C
from flint import arb,arb_mat
import scipy.linalg.lapack as lap
from background_newton import np_ops,tder,amat,HP
def blocks(q,H,mu,o):
    """spatial Jacobian blocks (M,4,N,N) and mu-derivatives (M,2,N) at time slices q,H (M,N)"""
    D,P,c0,e=o['D'],o['P'],o['c0'],o['e']; M,N=q.shape; I=np.eye(N); B=np.zeros((M,4,N,N)); bm=np.zeros((M,2,N)); d=lambda v:v[:,None]
    for k in range(M):
        Q,h=q[k],H[k]; x=P@Q; Hb=(P@(h*Q))/x; Ps=h-Hb; g=np.exp(P@(Ps**2*Q/x)); gb=(P@(g*Q))/x; ka=(g-gb)/(2*x); be=2*mu*(c0@Q)
        dPq=-((P*h)-d(Hb)*P)/d(x); dPh=I-(P*Q)/d(x)
        w=2*Ps*Q/x; dGh=(P*w)@dPh; dGq=(P*w)@dPq+P*(Ps**2/x)-(P*(Ps**2*Q/x**2))@P
        dgb_h=((P*(Q*g))@dGh)/d(x); dgb_q=((P*(Q*g))@dGq+P*g-d(gb)*P)/d(x)
        dkh=(d(g)*dGh-dgb_h)/d(2*x); dkq=(d(g)*dGq-dgb_q)/d(2*x)-d(ka/x)*P; tr=mu*d(e-1)*D
        B[k,0]=tr-np.diag(be-mu-be*ka)-2*mu*np.outer((1-ka)*Q,c0)+be*d(Q)*dkq; B[k,1]=be*d(Q)*dkh
        B[k,2]=-2*mu*np.outer(ka*Ps,c0)-be*(d(Ps)*dkq+d(ka)*dPq); B[k,3]=tr-be*(d(Ps)*dkh+d(ka)*dPh)
        bm[k,0]=(e-1)*(D@Q)-(be/mu*(1-ka)-1)*Q; bm[k,1]=(e-1)*(D@h)-be/mu*ka*Ps
    return B,bm
def coarse_lu(q,H,mu,o):
    M,N=q.shape; n=M*N; Dp,Da=tder(M); B,bm=blocks(q,H,mu,o); J=np.zeros((2*n+1,2*n+1),order='F'); ii=np.arange(N)
    for k in range(M):
        for l in range(M): J[k*N+ii,l*N+ii]+=Dp[k,l]; J[n+k*N+ii,n+l*N+ii]+=Da[k,l]
        a=slice(k*N,(k+1)*N); c=slice(n+k*N,n+(k+1)*N); J[a,a]+=B[k,0]; J[a,c]+=B[k,1]; J[c,a]+=B[k,2]; J[c,c]+=B[k,3]; J[a,2*n]=bm[k,0]; J[c,2*n]=bm[k,1]
    S=2*np.pi*np.arange(M)/M; J[2*n,n:2*n]=np.kron(np.sin(S/2),o['c0'])/M; lu,piv,info=lap.dgetrf(J,overwrite_a=1); assert info==0; return lu,piv
def resid(hp,q,H,mu):
    N,M=hp.N,hp.M; f=lambda fun:arb_mat([[fun(i,k) for k in range(M)] for i in range(N)])
    x=hp.P*q; Y=hp.P*f(lambda i,k:H[i,k]*q[i,k]); Ps=f(lambda i,k:H[i,k]-Y[i,k]/x[i,k]); G=hp.P*f(lambda i,k:Ps[i,k]**2*q[i,k]/x[i,k]); g=f(lambda i,k:G[i,k].exp())
    Z=hp.P*f(lambda i,k:g[i,k]*q[i,k]); ka=f(lambda i,k:(g[i,k]-Z[i,k]/x[i,k])/(2*x[i,k])); c0=arb_mat([[(-1)**n for n in range(N)]])*hp.Vi; q0=c0*q; be=[2*mu*q0[0,k] for k in range(M)]
    qe,He=hp.D*q,hp.D*H; qS=(hp.Dp*q.transpose()).transpose(); HS=(hp.Da*H.transpose()).transpose()
    R1=np.array([[float((qS[i,k]+mu*hp.e1[i]*qe[i,k]-(be[k]*(1-ka[i,k])-mu)*q[i,k]).mid()) for i in range(N)] for k in range(M)])
    R2=np.array([[float((HS[i,k]+mu*hp.e1[i]*He[i,k]-be[k]*ka[i,k]*Ps[i,k]).mid()) for i in range(N)] for k in range(M)])
    H0=c0*H; ph=sum(((hp.S[k]/2).sin()*H0[0,k] for k in range(M)),arb(0))/M; return R1,R2,float(ph.mid())
def main(M,N,Mc,Nc,b,start,out,prec=230):
    tol=2.0**(20-prec)*1e3
    flint.ctx.prec=prec; t0=time.time(); say=lambda *a:print(*a,'%.0fs'%(time.time()-t0),flush=True)
    d=np.load(start); x0,H0,mu,b0=d['x'],d['H'],float(d['mu']),float(d['b']); N0=x0.shape[1]; bf=b[0]/b[1]; o0=np_ops(N0,b0); q0=x0@o0['D'].T
    def rt(f,anti,M):
        g=np.vstack([f,-f]) if anti else f; m=len(g); G=np.fft.fft(g,axis=0)/m; k=np.fft.fftfreq(m,1/m)*(.5 if anti else 1); return np.real(np.exp(1j*np.outer(2*np.pi*np.arange(M)/M,k))@G)
    def start_on(M,N): o=np_ops(N,bf); W=C.chebvander(2*o['e']/b0-1,N0-1)@o0['Vi']; return o,rt(q0@W.T,False,M),rt(H0@W.T,True,M)
    oc,qc,Hc=start_on(Mc,Nc); lu,piv=coarse_lu(qc,Hc,mu,oc); say('coarse LU',lu.shape)
    o,q,H=start_on(M,N); D,P,e,c0=o['D'],o['P'],o['e'][:,None],o['c0']; nn=M*N; S=2*np.pi*np.arange(M)/M; sn=np.sin(S/2)
    kp=np.fft.fftfreq(M,1/M); kf=kp.copy(); ka=kf+.5; kp[M//2]=0; tw=np.exp(-1j*S/2)[:,None]
    fp=lambda f:np.fft.fft(f,axis=0); ip=lambda F:np.fft.ifft(F,axis=0).real; fa=lambda f:np.fft.fft(f*tw,axis=0); ia=lambda F:(np.fft.ifft(F,axis=0)*np.conj(tw)).real
    Q,h=q.T,H.T; x=P@Q; Hb=(P@(h*Q))/x; Ps=h-Hb; g=np.exp(P@(Ps**2*Q/x)); gb=(P@(g*Q))/x; kap=(g-gb)/(2*x); be=2*mu*(c0@Q); w1=2*Ps*Q/x; w2=Ps**2/x; w3=Ps**2*Q/x**2; bq=(e-1)*(D@Q)-(be/mu*(1-kap)-1)*Q; bh=(e-1)*(D@h)-be/mu*kap*Ps
    def J(v):
        """linearisation at (q,H,mu), arrays (N,M)"""
        a=v[:nn].reshape(M,N).T; c=v[nn:2*nn].reshape(M,N).T; m=v[-1]; xd=P@a; Psd=c-(P@(h*a+c*Q)-Hb*xd)/x; gd=g*(P@(w1*Psd+w2*a-w3*xd)); gbd=(P@(gd*Q+g*a)-gb*xd)/x; kd=(gd-gbd)/(2*x)-kap*xd/x; bd=2*mu*(c0@a)
        r1=ip(1j*kp[:,None]*fp(a.T)).T+mu*(e-1)*(D@a)-(be*(1-kap)-mu)*a-(bd*(1-kap)-be*kd)*Q+m*bq; r2=ia(1j*ka[:,None]*fa(c.T)).T+mu*(e-1)*(D@c)-bd*kap*Ps-be*(kd*Ps+kap*Psd)+m*bh
        return np.concatenate([r1.T.ravel(),r2.T.ravel(),[sn@(c.T@c0)/M]])
    Tr=np.triu(mu*(o['Vi']@((e-1)*D)@o['V'])); dg=np.diag(Tr)
    def Tsolve(kk,R):
        """(i kk+Tr)y=R for all frequencies at once by blocked back substitution (zero frequency: shifted by 1); R of shape (M,N)"""
        R=R.T.copy(); z=np.where(kk!=0,1j*kk,1.)[None,:]; bs=40
        for hi in range(N,0,-bs):
            lo=max(0,hi-bs)
            if hi<N: R[lo:hi]-=Tr[lo:hi,hi:]@R[hi:]
            for n in range(hi-1,lo-1,-1): R[n]=(R[n]-Tr[n,n+1:hi]@R[n+1:hi])/(z[0]+dg[n])
        return R.T
    say('fine operators')
    Vc=C.chebvander(2*oc['e']/bf-1,Nc-1); Vci=np.linalg.inv(Vc); lowp=np.abs(kf)<Mc//2; lowa=(kf>=-(Mc//2))&(kf<Mc//2); Sc=2*np.pi*np.arange(Mc)/Mc; nc=Mc*Nc
    coef=lambda r:[fp(r[:nn].reshape(M,N))@o['Vi'].T,fa(r[nn:2*nn].reshape(M,N))@o['Vi'].T]
    def precond(r):
        R=coef(r); R[0][np.ix_(lowp,np.arange(Nc))]=0; R[1][np.ix_(lowa,np.arange(Nc))]=0
        v=np.concatenate([(ip(Tsolve(kp,R[0]))@o['V'].T).ravel(),(ia(Tsolve(ka,R[1]))@o['V'].T).ravel(),[0.]])
        r2=r-J(v); R=coef(r2); a=np.real(np.exp(1j*np.outer(Sc,kf[lowp]))@R[0][lowp][:,:Nc])/M@Vc.T; c=np.real(np.exp(1j*np.outer(Sc,ka[lowa]))@R[1][lowa][:,:Nc])/M@Vc.T
        z,_=lap.dgetrs(lu,piv,np.concatenate([a.ravel(),c.ravel(),[r2[-1]]])); a=z[:nc].reshape(Mc,Nc)@Vci.T; c=z[nc:2*nc].reshape(Mc,Nc)@Vci.T
        A=np.zeros((M,N),complex); A[lowp,:Nc]=np.exp(-1j*np.outer(kf[lowp],Sc))@a*(M/Mc); A2=np.zeros((M,N),complex); A2[lowa,:Nc]=np.exp(-1j*np.outer(ka[lowa],Sc))@c*(M/Mc)
        return v+np.concatenate([(ip(A)@o['V'].T).ravel(),(ia(A2)@o['V'].T).ravel(),[z[-1]]])
    def gmres(r,tol=1e-8,itmax=30):
        be=np.linalg.norm(r); Q=[r/be]; Z=[]; Hm=np.zeros((itmax+1,itmax))
        for j in range(itmax):
            z=precond(Q[j]); Z.append(z); w=J(z)
            for _ in range(2):
                for i in range(j+1): h=Q[i]@w; Hm[i,j]+=h; w=w-h*Q[i]
            Hm[j+1,j]=np.linalg.norm(w); Q.append(w/Hm[j+1,j]); e1=np.zeros(j+2); e1[0]=be; y,*_=np.linalg.lstsq(Hm[:j+2,:j+1],e1,rcond=None); rr=np.linalg.norm(Hm[:j+2,:j+1]@y-e1)/be
            if rr<tol: break
        return sum(c*z for c,z in zip(y,Z)),j+1,rr
    hp=HP(M,N,b); say('ARB operators'); qa=amat(q.T); Ha=amat(H.T); mua=arb(mu); last=1e9
    for it in range(30):
        R1,R2,ph=resid(hp,qa,Ha,mua); r=np.concatenate([R1.ravel(),R2.ravel(),[ph]]); sc=np.abs(r).max(); z,ni,rr=gmres(-r/sc); z=z*sc; dq=z[:nn].reshape(M,N); dH=z[nn:2*nn].reshape(M,N)
        qa=arb_mat([[(qa[i,k]+arb(dq[k,i])).mid() for k in range(M)] for i in range(N)]); Ha=arb_mat([[(Ha[i,k]+arb(dH[k,i])).mid() for k in range(M)] for i in range(N)]); mua=(mua+arb(z[-1])).mid()
        dz=np.abs(z).max(); say(it,'|R| %.2e |d| %.2e gmres %d (%.0e) mu %s'%(sc,dz,ni,rr,mua.str(45,radius=False)))
        if dz<tol or (dz>last/10 and dz<1e-30): break
        last=dz
    cq,cH=hp.Vi*qa,hp.Vi*Ha; digs=int(prec*.30103)
    with open(out,'w') as f:
        f.write('%d %d %d %d\n%s\n'%(M,N,b[0],b[1],mua.str(digs,radius=False)))
        for c in (cq,cH):
            for n in range(N): f.write(' '.join(c[n,k].mid().str(digs,radius=False) for k in range(M))+'\n')
    say('saved',out)
if __name__=='__main__': a=sys.argv; main(*map(int,a[1:5]),(int(a[5]),int(a[6])),a[7],a[8],*map(int,a[9:]))
