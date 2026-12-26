"""Rotating, charged test of the coupled system (f, rhobar) and of the mass identity / inequality (3.7) in two dimensions.
Data (maximal, electrovacuum, conformally flat): g=psi^4 delta, K=psi^-2 A, A_ij=(C/r^3)(3n_i n_j-delta_ij)+(Bowen-York spin J), E=psi^-6 Q n/r^2, B=0,
   Lap psi = -(1/8)|A|^2 psi^-7 - (Q^2/4 r^4) psi^-3,   |A|^2 = 6C^2/r^6 + 18 J^2 sin^2(th)/r^6,   r>=r0=1,
   inner boundary condition theta_+ = -eps0*psi^-2,  so theta_+<0 while H = theta_+ + 2C psi^-6 > 0.
Potentials: v=-J(3X-X^3), chi=-Q X, psi_em=0, X=cos th.
Unknowns f and U=log(rhobar/b) on r0<=r<=R (Chebyshev in x=log r, even cosine series in th on (0,pi/2), equatorial symmetry); outside r>R rhobar is an explicit series.
Coupling N^gam = delta^gam + Y^gam, Y=rhobar/b, c=1+1/gam, equation (3.4)/(3.6) with K^eps=K and kappa>0.
usage: python3 axisym_system.py C J Q eps0 delta gamma kappa R nx nth T1,T2,...      Runtime: about one minute for the default."""
import sys, numpy as np
from numpy.polynomial.legendre import leggauss
np.seterr(all='ignore')
def cheb(n,a,b):
    k=np.arange(n+1); t=np.cos(np.pi*k/n); w=np.ones(n+1); w[0]=w[-1]=.5; w*=(-1.)**k
    X=t[:,None]-t[None,:]+np.eye(n+1); D=(w[None,:]/w[:,None])/X; D-=np.diag(D.sum(1)); D-=np.diag(D.sum(1))
    # Clenshaw-Curtis weights
    th=np.pi*k/n; W=np.zeros(n+1); v=np.ones(n-1)
    for j in range(1,n//2+(0 if n%2==0 else 1)): v-=2*np.cos(2*j*th[1:-1])/(4*j*j-1)
    if n%2==0: v-=np.cos(n*th[1:-1])/(n*n-1); W[0]=W[-1]=1/(n*n-1)
    else: W[0]=W[-1]=1/(n*n)
    W[1:-1]=2*v/n
    return a+(b-a)*(1-t)/2, -D*2/(b-a), W*(b-a)/2           # increasing nodes from a to b
class Data:
    def __init__(s,C,J,Q,eps0,ns=40,nt=14):
        s.C,s.J,s.Q,s.eps0=C,J,Q,eps0
        S,D,_=cheb(ns,0.,1.); X,wX=leggauss(2*nt); X,wX=X[nt:],wX[nt:]      # X=cos th in (0,1)
        P=np.array([np.polynomial.legendre.legval(X,np.eye(2*nt)[2*l]) for l in range(nt)]).T   # P_{2l}(X)
        Pi=np.linalg.inv(P); L=P @ np.diag([-2.*l*(2*l+1) for l in range(nt)]) @ Pi
        n1=ns+1; I=np.eye(nt); D2=D @ D; ps=np.ones((n1,nt)); s2=1-X**2
        a7=-(6*C*C+18*J*J*s2)/8; q3=-Q*Q/4
        for it in range(60):
            res=D2 @ ps+np.where(S[:,None]>0,(ps @ L.T)/np.maximum(S[:,None],1e-300)**2,0)-(a7*S[:,None]**2*ps**-7.+q3*ps**-3.)
            Jm=np.kron(D2,I)
            for i in range(n1):
                sl=slice(i*nt,(i+1)*nt)
                if S[i]>0: Jm[sl,sl]+=L/S[i]**2
                Jm[sl,sl]-=np.diag(-7*a7*S[i]**2*ps[i]**-8.-3*q3*ps[i]**-4.)
            res[0]=ps[0]-1; Jm[:nt]=0; Jm[:nt,:nt]=I                                              # s=0 (infinity)
            res[-1]=2*ps[-1]-4*(D[-1] @ ps)-2*C*ps[-1]**-3.+eps0*ps[-1]                                 # theta_+ = -eps0 psi^-2
            Jm[-nt:]=np.kron(-4*D[-1:],I); Jm[-nt:,-nt:]+=np.diag(2+6*C*ps[-1]**-4.+eps0)
            d=np.linalg.solve(Jm,-res.ravel()).reshape(n1,nt); ps+=d
            if np.abs(d).max()<1e-13: break
        s.res=np.abs(res[1:-1]).max(); s.S,s.nt=S,nt; s.c=ps @ Pi.T; s.w=np.ones(n1); s.w[0]=s.w[-1]=.5; s.w*=(-1.)**np.arange(n1); s.D=D
        s.m=2*(D[0] @ s.c)[0]; s.tail=max(np.abs(s.c[:,-1]).max(),np.abs(np.polynomial.chebyshev.chebfit(2*S-1,s.c[:,0],ns)[-1]))
    def _ip(s,c,sv):                                            # barycentric interpolation in s
        X=sv[:,None]-s.S[None,:]; hit=np.abs(X)<1e-15; X[hit]=1; M=s.w/X; M/=M.sum(1)[:,None]
        for i,j in zip(*np.where(hit)): M[i]=0; M[i,j]=1
        return M @ c
    def __call__(s,r,th):                                        # log psi and derivatives w.r.t. x=log r and th, on the grid r x th
        sv=1/r; X=np.cos(th); st=np.sin(th); n=s.nt; Le=np.polynomial.legendre
        P=np.array([Le.legval(X,np.eye(2*n)[2*l]) for l in range(n)]); dP=np.array([Le.legval(X,Le.legder(np.eye(2*n)[2*l])) if l else 0*X for l in range(n)])
        d2=np.array([Le.legval(X,Le.legder(np.eye(2*n)[2*l],2)) if l else 0*X for l in range(n)])
        c0,c1,c2=s._ip(s.c,sv),s._ip(s.D @ s.c,sv),s._ip(s.D @ s.D @ s.c,sv); sv=sv[:,None]
        p,ps_,pss=c0 @ P,c1 @ P,c2 @ P; pt=-(c0 @ dP)*st; ptt=c0 @ (d2*st**2-dP*X); pst=-(c1 @ dP)*st
        px=-sv*ps_; pxx=sv**2*pss+sv*ps_; pxt=-sv*pst
        return np.log(p),px/p,pt/p,pxx/p-(px/p)**2,pxt/p-px*pt/p**2,ptt/p-(pt/p)**2
class Coupled:
    def __init__(s,dat,delta,gam,kap,R,nx,nt):
        s.d,s.de,s.g,s.ka,s.R,s.nx,s.nt=dat,delta,gam,kap,R,nx,nt; s.c=1+1/gam
        s.x,Dx,s.wx=cheb(nx,0.,np.log(R)); s.th=(np.arange(nt)+.5)*np.pi/(2*nt); s.r=np.exp(s.x); k=np.arange(nt); t=s.th[:,None]
        E=np.cos(2*k*t); s.Ei=np.linalg.inv(E); O=np.cos((2*k+1)*t); s.Sn=np.sin((2*k+1)*t); s.Sni=np.linalg.inv(s.Sn)
        De=(-2*k*np.sin(2*k*t)) @ s.Ei; Do=(-(2*k+1)*s.Sn) @ np.linalg.inv(O)
        s.wt=(1/(1-4.*k*k)) @ s.Ei                                 # int_0^{pi/2} sin(th)*even(th) dth = wt . even
        I=np.eye(nt); Ix=np.eye(nx+1); s.DX=np.kron(Dx,I); s.DE=np.kron(Ix,De); s.DO=np.kron(Ix,Do); s.Dx,s.De,s.Do=Dx,De,Do
        lp,s.lx,s.lt,s.lxx,s.lxt,s.ltt=dat(s.r,s.th); s.psi=np.exp(lp); r=s.r[:,None]; s.phi=s.psi**4*r*r; s.sn=np.sin(s.th)[None,:]; s.b=r*s.sn*s.psi**2
        s.bx=1+2*s.lx; s.bt=1/np.tan(s.th)[None,:]+2*s.lt; s.r_=r
    def point(s,f,fx,ft,U,Ux,Ut):                                 # pointwise quantities (analytic, so complex-step differentiable)
        Y=np.exp(U); y=(Y/s.de)**s.g; N=s.de*(1+y)**(1/s.g); w=y/(1+y); c=s.c; ph=s.phi
        S2=N*N*(fx*fx+ft*ft)/ph; C=np.sqrt(1+S2); W=np.sqrt(1+S2/c); k=c/(c+S2)
        KK=s.psi**-10*s.d.C*s.r_**-5*(2*fx*fx-ft*ft)
        rhs=(C/W)*(s.ka*f-N*N/(c+S2)*KK)-k*N*w/W*(Ux*fx+Ut*ft)/ph
        rho=Y*s.b; q=N*N/(C*ph); Rx,Rt=rho*(Ux+s.bx),rho*(Ut+s.bt)
        return [s.b*N*fx/W, s.b*N*ft/W, s.b*ph*rhs, (C-q*fx*fx)*Rx-q*fx*ft*Rt, -q*fx*ft*Rx+(C-q*ft*ft)*Rt]
    def fields(s,f,U): return [f,s.Dx @ f,f @ s.De.T,U,s.Dx @ U,U @ s.De.T]
    def residual(s,f,U,T):
        a=s.fields(f,U); F=s.point(*a); rho=np.exp(U)*s.b
        r1=(s.Dx @ F[0]+F[1] @ s.Do.T-F[2])/s.b; r2=(s.Dx @ F[3]+F[4] @ s.Do.T)/rho
        r1[0]=f[0]-T; r1[-1]=f[-1]; r2[0]=a[4][0]+s.bx[0]
        S2=(np.exp(U[-1])**s.g+s.de**s.g)**(2/s.g)*(a[1][-1]**2+a[2][-1]**2)/s.phi[-1]
        ck=s.Sni @ (rho[-1]-s.R*s.sn[0]); out=s.R*s.sn[0]-s.Sn @ ((2*np.arange(s.nt)+1)*ck)
        r2[-1]=(rho[-1]*(a[4][-1]+s.bx[-1])/np.sqrt(1+S2)-out)/s.R
        return r1,r2
    def jac(s,f,U):
        a=s.fields(f,U); n=f.size; e=1e-30; dF=[]
        for j in range(6): z=[v.astype(complex) for v in a]; z[j]=z[j]+1j*e; dF.append([v.imag.ravel()/e for v in s.point(*z)])
        F=[v.ravel() for v in s.point(*a)]; I=np.eye(n); b=s.b.ravel(); rho=(np.exp(U)*s.b).ravel()
        J=np.zeros((2*n,2*n))
        for v in (0,3):                                           # derivative w.r.t. f (v=0) and U (v=3)
            M=[np.diag(dF[v][q])+dF[v+1][q][:,None]*s.DX+dF[v+2][q][:,None]*s.DE for q in range(5)]; cs=slice(0,n) if v==0 else slice(n,2*n)
            J[:n,cs]=(s.DX @ M[0]+s.DO @ M[1]-M[2])/b[:,None]; J[n:,cs]=(s.DX @ M[3]+s.DO @ M[4])/rho[:,None]
        J[n:,n:]-=np.diag(((s.DX @ F[3]+s.DO @ F[4])/rho))
        nt=s.nt; top=np.arange(nt); bot=np.arange(n-nt,n); J[top]=0; J[top,top]=1; J[bot]=0; J[bot,bot]=1
        J[n+top]=0; J[n+top,n:]=s.DX[top]
        # transmission row
        Y=np.exp(U[-1]); y=(Y/s.de)**s.g; N=s.de*(1+y)**(1/s.g); w=y/(1+y); fx,ft=a[1][-1],a[2][-1]; S2=N*N*(fx**2+ft**2)/s.phi[-1]; C=np.sqrt(1+S2)
        r_=rho[bot]; g=a[4][-1]+s.bx[-1]; row=np.zeros((nt,2*n)); q=-r_*g*C**-3
        row[:,:n]+=(q*N*N/s.phi[-1]*fx)[:,None]*s.DX[bot]+(q*N*N/s.phi[-1]*ft)[:,None]*s.DE[bot]
        row[:,n:]+=(r_/C)[:,None]*s.DX[bot]; row[np.arange(nt),n+bot]+=r_*g/C+q*S2*w
        row[:,n+bot]+=(s.Sn @ np.diag(2*np.arange(nt)+1.) @ s.Sni)*r_[None,:]; J[n+bot]=row/s.R
        return J
    def solve(s,f,U,T,tol=1e-9,verbose=False):
        nrm=lambda r:np.sqrt(np.mean(r[0]**2)+np.mean(r[1]**2)); r=s.residual(f,U,T); best=nrm(r)
        for it in range(40):
            d=np.linalg.solve(s.jac(f,U),-np.concatenate([r[0].ravel(),r[1].ravel()])); df,dU=d[:f.size].reshape(f.shape),d[f.size:].reshape(f.shape); l=min(1.,2./max(np.abs(dU).max(),1e-9))
            while l>1e-4:
                rn=s.residual(f+l*df,U+l*dU,T); q=nrm(rn)
                if np.isfinite(q) and q<(1-1e-4*l)*best or (l==1. and np.isfinite(q) and np.abs(d).max()<1e-6): break
                l*=.5
            else: return f,U,False
            f,U,r,best=f+l*df,U+l*dU,rn,q
            if verbose: print('   it',it,'l',l,'res',best,'step',np.abs(d).max())
            if np.abs(d).max()<tol*(1+T): return f,U,True
        return f,U,False
    def report(s,f,U,T):
        """all terms of 16 pi m = ... : (2.8) with e^U*Rbar*dV replaced through (2.4),(3.4) by e^Xi V B dV + boundary terms (proof of Prop. 3.1), nothing dropped"""
        c,ph,b,r,sn=s.c,s.phi,s.b,s.r_,s.sn; Q,J_,C0=s.d.Q,s.d.J,s.d.C; pi=np.pi
        fx,ft=s.Dx @ f,f @ s.De.T; so=np.sin(2*np.arange(s.nt)*s.th[:,None]); 
        fxx,fxt=s.Dx @ fx,s.Dx @ ft; k=np.arange(s.nt); ftt=f @ ((-(4*k*k)*np.cos(2*k*s.th[:,None])) @ s.Ei).T
        Ux,Ut=s.Dx @ U,U @ s.De.T; Y=np.exp(U); y=(Y/s.de)**s.g; N=s.de*(1+y)**(1/s.g); w=y/(1+y); nx_,nt_=w*Ux,w*Ut
        lx,lt=1+2*s.lx,2*s.lt                                       # derivatives of log sqrt(phi)
        g=np.sqrt(fx**2+ft**2); c1,s1=fx/g,ft/g; rt=np.sqrt(ph); d1=lambda a,b_: (c1*a+s1*b_)/rt; d2=lambda a,b_: (-s1*a+c1*b_)/rt
        Hxx=fxx-(2*lx*fx-(lx*fx+lt*ft)); Htt=ftt-(2*lt*ft-(lx*fx+lt*ft)); Hxt=fxt-(lx*ft+lt*fx)
        f1=g/rt; S=N*f1; C=np.sqrt(1+S*S); tau=S/C; V=N*C; kk=c/(c+S*S)
        F11=(c1*c1*Hxx+2*c1*s1*Hxt+s1*s1*Htt)/ph; F22=(s1*s1*Hxx-2*c1*s1*Hxt+c1*c1*Htt)/ph; F12=(-c1*s1*Hxx+(c1*c1-s1*s1)*Hxt+c1*s1*Htt)/ph
        F33=(s.bx*fx+s.bt*ft)/ph; n1,n2=d1(nx_,nt_),d2(nx_,nt_); h11,h22,h33,h12=N/C*(F11+2*n1*f1),N/C*F22,N/C*F33,N/C*(F12+n2*f1)
        a=s.psi**-6*C0/r**3; K11,K22,K33,K12=a*(2*c1*c1-s1*s1),a*(2*s1*s1-c1*c1),-a,-3*a*c1*s1; Kp=s.psi**-6*3*J_*sn/r**3; K13,K23=c1*Kp,-s1*Kp
        A11,A22,A33,A12,A13,A23=h11-K11,h22-K22,h33-K33,h12-K12,-K13,-K23
        gauge=np.abs(kk*A11+A22+A33-s.ka*f)[1:-1].max(); tr=A11+A22+A33; QQ=A11**2+A22**2+A33**2+2*(A12**2+A13**2+A23**2)-tr**2
        X1,X2=d1(Ux-nx_,Ut-nt_),d2(Ux-nx_,Ut-nt_); Ek=s.ka*f; E2=(s.psi**-4*Q/r**2)**2
        B=2*E2+QQ+2*tau*(-X1*(A22+A33)+X2*A12)+2*Ek*((1-kk)*A11+Ek)+2*s.ka*S*S/V+2*tau*Ek*X1
        wt=lambda F:2*2*pi*(s.wx @ ((F/sn) @ s.wt)); vol=ph*b                # integral over B_R (both hemispheres), dV=2 pi*phi*b dx dth
        bulk=wt(Y*C*B*vol); q=N*N/(C*ph); rho=Y*b
        dens=lambda zx,zt:rho*((C-q*fx*fx)*zx**2-2*q*fx*ft*zx*zt+(C-q*ft*ft)*zt**2)
        E_in=wt(dens(Ux,Ut)); X_in=wt(2*np.maximum(3*c*S*S/(4*(2*c+3*S*S)),S*S/(4*(1+S*S)))*dens(Ux-nx_,Ut-nt_)); st=s.sn
        F_in=wt(2*dens(0,3*J_*st**3)/b**4+2*dens(0,Q*st)/b**2)
        # exterior region r>R (S=0), variable sg=R/r
        gx,gw=leggauss(40); sg=(gx+1)/2; gw=gw/2; ro=s.R/sg; lp,lx_,lt_,_,_,_=s.d(ro,s.th); ps=np.exp(lp); bo=ro[:,None]*sn*ps**2; n=2*k+1; ck=s.Sni @ (rho[-1]-s.R*sn[0])
        An=ck*sg[:,None]**n; R0=ro[:,None]*sn+An @ s.Sn.T; Rx=ro[:,None]*sn-(An*n) @ s.Sn.T; Rt=ro[:,None]*np.cos(s.th)+(An*n) @ np.cos(n*s.th[:,None]).T
        ux,ut=Rx/R0-1-2*lx_,Rt/R0-1/np.tan(s.th)-2*lt_; wo=lambda F:2*2*pi*((gw/sg) @ ((F/sn) @ s.wt))
        Eo=wo(R0*(ux**2+ut**2)); Fo=wo(R0*(2*(3*J_*st**3)**2/bo**4+2*(Q*st)**2/bo**2)); Ko=wo(R0*ps**-12*6*C0**2/ro[:,None]**6*ps**4*ro[:,None]**2)
        # boundary terms (c),(d), slit tip
        cir=lambda F:2*2*pi*((F/sn[0]) @ s.wt); H=(2+4*s.lx[0])/rt[0]; trS=-2*C0*s.psi[0]**-6/r[0]**3; dA=b[0]*rt[0]; xi=N[0]*S[0]
        bc=-2*cir(Y[0]/N[0]*((V[0]-xi)*H+xi*(H+trS+s.ka*T))*dA); bH=-2*cir(Y[0]*np.maximum(H,0)*dA)
        HR=(2+4*s.lx[-1])/rt[-1]; bd=2*cir(Y[-1]*(HR*(C[-1]-1)-S[-1]*2*C0*s.psi[-1]**-6/r[-1]**3)*b[-1]*rt[-1])
        tip=((rho[0]/sn[0]) @ s.Ei.T) @ np.cos(k*pi); E=E_in+Eo; tot=bulk+2*E+Fo+Ko+bc+bd+4*pi**2*tip
        Fld=F_in+Fo; U0=lambda:0
        return dict(T=T,tip=tip,Smax=S.max(),E=E,sum=tot,lhs=16*pi*s.d.m,LB=(2*E-X_in+Fld+bH)/(16*pi),I=(2*E+Fld)/(16*pi),loss=X_in/(16*pi),bc=bc,gauge=gauge,cR=bd)
def run(C,J,Q,eps0,delta,gam,kap,R,nx,nt,Ts,out=sys.stdout,ns=40,nl=14):
    d=Data(C,J,Q,eps0,ns,nl); m0=np.sqrt((Q*Q+np.sqrt(Q**4+4*J*J))/2); s=Coupled(d,delta,gam,kap,R,nx,nt); H=s.psi[0]**-2*(2+4*s.lx[0])
    print(f'C={C} J={J} Q={Q}: m={d.m:.8f} m0={m0:.8f} m0/m={m0/d.m:.5f}; on Sigma: H in [{H.min():.4f},{H.max():.4f}] >0, theta_+ <= {(-eps0*s.psi[0]**-2).max():.4f} <0; delta={delta} gamma={gam} kappa={kap} R={R} grid {nx+1}x{nt}',file=out,flush=True)
    f=np.zeros_like(s.b); U=-2*np.log(s.psi); f,U,ok=s.solve(f,U,0.); T0=0.; prev=None; T=0.; dT=.5; f0,U0=f,U
    for Tg in Ts:
        while T<Tg-1e-12:
            Tn=min(T+dT,Tg); 
            if prev is None: fg,Ug=Tn*(1-s.x[:,None]/s.x[-1])*np.ones_like(f),U
            else: a=(Tn-T)/(T-prev[2]); fg,Ug=f+a*(f-prev[0]),U+a*(U-prev[1])
            fn,Un,ok=s.solve(fg,Ug,Tn)
            if not ok:
                dT/=2
                if dT<1e-3: print('  continuation stopped at T=',T,file=out); return s,f,U,T
                continue
            prev=(f,U,T); f,U,T=fn,Un,Tn; dT*=1.6
        q=s.report(f,U,T)
        print('T={T:7.2f} slit={tip:.3e} Smax={Smax:6.2f} | 16pi m={lhs:.7f} sum of terms={sum:.7f} (diff {df:+.1e}) | I(Psi)={I:.5f} loss={loss:.5f} | bound (3.7)={LB:.5f} <= m: {ok}'.format(df=q['sum']-q['lhs'],ok=q['LB']<=d.m,**q),file=out,flush=True)
    return s,f,U,T
if __name__=='__main__':
    a=sys.argv[1:]
    if a: run(*[float(v) for v in a[:8]],int(a[8]),int(a[9]),[float(v) for v in a[10].split(',')])
    else: run(6.,5.,0.,.02,.05,6.,.002,40.,48,8,[1,4,16,32,64])
