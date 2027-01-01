"""Purely electric data with a U(1) with zeros, Einstein frame g = V^2 da^2 + e^{2u}|dw|^2 on the disc |w|<=1, V=(1-r^2)v (axis = circle r=1).
Unknowns v, phi, u on the grid r_i (Chebyshev-Gauss-Radau on (0,1], r=1 included) x psi_j (midpoints of (0,pi/n), even functions), angle ph=ph(psi) mapped.
E1: rho Lap v - 4 r v_r - 4 v + rho v P e^{2u} = 0,  E2: rho[Lap p + Dv.Dp/v - e^{2u}Q] - 2 r p_r = 0,  E3: Lap u + e^{2u}P/2 + (3/4)|Dp|^2 = 0 (r<1),  2v=e^u (r=1);  rho=1-r^2.
P=(b z^3-3 z^b)/(2(b-3)), Q=P'/3=b(z^b-z^3)/(2(b-3)), z=e^{-p}; b=4 is the theory."""
import os; nt=os.environ.get('NT','4'); os.environ['OMP_NUM_THREADS']=nt; os.environ['OPENBLAS_NUM_THREADS']=nt
import numpy as np, scipy.linalg as sl, sys, time
def bary_D(x):
    n=len(x); X=x[:,None]-x[None,:]; np.fill_diagonal(X,1); lw=-np.log(np.abs(X)).sum(1); sg=np.prod(np.sign(X),axis=1); w=sg*np.exp(lw-lw.max()); D=(w[None,:]/w[:,None])/X; np.fill_diagonal(D,0); np.fill_diagonal(D,-D.sum(1)); return D,w
class U2:
    def __init__(B,n,Nr,Na,lam=1.,mul=False,pk=None,kap=None):
        """pk: list of (ph_i,c_i,q_i): node density 1-sum(c_i)+sum c_i Poisson_q(ph-ph_i) (mirror image included for ph_i not in {0,pi}); replaces lam (n=1)"""
        B.n,B.Nr,B.Na,B.lam,B.mul=n,Nr,Na,lam,mul; t=np.cos(2*np.pi*np.arange(Nr)/(2*Nr-1)); s=(1+t)/2; B.kap=kap; B.s=s; Ds,B.wr=bary_D(s)
        if kap is None: B.r=r=s; B.Dr=Ds; B.Drr=B.Dr@B.Dr
        elif kap<0: k_=-kap; B.r=r=s*k_/(1+k_-s); r1=k_*(1+k_)/(1+k_-s)**2; r2=2*k_*(1+k_)/(1+k_-s)**3; B.Dr=Ds/r1[:,None]; B.Drr=(Ds@Ds)/r1[:,None]**2-(r2/r1**3)[:,None]*Ds      # concentration at r=0
        else: X=1-s; B.r=r=1-X*kap/(1+kap-X); r1=kap*(1+kap)/(1+kap-X)**2; r2=-2*kap*(1+kap)/(1+kap-X)**3; B.Dr=Ds/r1[:,None]; B.Drr=(Ds@Ds)/r1[:,None]**2-(r2/r1**3)[:,None]*Ds
        M=Na; psi=(np.arange(M)+.5)*np.pi/n/M; k=n*np.arange(M); C=np.cos(np.outer(psi,k)); Ci=np.linalg.inv(C); D1=-(np.sin(np.outer(psi,k))*k)@Ci; D2=-(C*k**2)@Ci; B.psi,B.k,B.Ci=psi,k,Ci
        ch=n*psi/2; q=lam**2*np.cos(ch)**2+np.sin(ch)**2; B.ph=2/n*np.arctan2(np.sin(ch),lam*np.cos(ch)); p1=lam/q; p2=-(n/2)*lam*2*np.sin(ch)*np.cos(ch)*(1-lam**2)/q**2; 
        B.pk=pk
        if pk is not None:
            f=psi.copy()
            for it in range(200):
                g,r0,_=B.psimap(f); df=(psi-g)/r0; f=np.clip(f+np.clip(df,-.2,.2),0,np.pi); 
                if np.abs(df).max()<1e-15: break
            g,r0,r1=B.psimap(f); assert np.abs(g-psi).max()<1e-13; B.ph=f; p1=1/r0; p2=-r1/r0**3
        B.Dp=D1/p1[:,None]; B.Dpp=D2/p1[:,None]**2-D1*(p2/p1**3)[:,None]; B.p1=p1
        B.N=Nr*M; I=np.eye(M); Ir=np.eye(Nr); B.DR=np.kron(B.Dr,I); B.DP=np.kron(Ir,B.Dp); B.LAP=np.kron(B.Drr+B.Dr/r[:,None],I)+np.kron(np.diag(1/r**2),B.Dpp); B.R=np.repeat(r,M); B.A=np.tile(B.ph,Nr); B.rho=1-B.R**2; B.bd=np.arange(M)      # r=1 is index 0
        # quadrature: radial weights for r dr on [0,1] by interpolation, angular midpoints * p1
        xg,wg=np.polynomial.legendre.leggauss(2*Nr); xg=(1+xg)/2; wg=wg/2; B.qr=(wg*xg)@B.interp_r(xg); B.W=np.outer(B.qr,p1*np.pi/n/M*2*n).ravel()
        B.unk=3*B.N+(1 if mul else 0)
    def psimap(B,f):
        """psi(ph), d psi/d ph, d^2 psi/d ph^2 for the density with peaks (n=1), 0<=ph<=pi"""
        c0=1-sum(c for _,c,_ in B.pk); P=c0*f; R=0*f+c0; R1=0*f
        for a,c,q in B.pk:
            L=[(a,c)] if abs(np.sin(a))<1e-9 else [(a,c/2),(-a,c/2)]
            for a_,c_ in L:
                t=f-a_; k=np.round(t/(2*np.pi)); t=t-2*np.pi*k; P=P+c_*(2*np.arctan2((1+q)*np.sin(t/2),(1-q)*np.cos(t/2))+2*np.pi*k); de=1-2*q*np.cos(t)+q*q; R=R+c_*(1-q*q)/de; R1=R1-c_*(1-q*q)*2*q*np.sin(t)/de**2
        P0=sum((0 if abs(np.sin(a))<1e-9 and abs(a)<1 else (c*(-np.pi) if abs(np.sin(a))<1e-9 else 0.)) for a,c,q in B.pk); return P-P0,R,R1
    def interp_r(B,x):
        if B.kap is not None: x=1-(1-x)*(1+B.kap)/(B.kap+1-x) if B.kap>0 else x*(1-B.kap)/(x-B.kap)
        d=x[:,None]-B.s[None,:]; ex=np.abs(d)<1e-14; d[ex]=1; K=B.wr/d; K/=K.sum(1)[:,None]; r=ex.any(1); K[r]=ex[r].astype(float); return K
    def interp(B,f,r,ph):
        """values of f (grid function) at points (r,ph)"""
        r=np.atleast_1d(np.asarray(r,float)); ph=np.atleast_1d(np.asarray(ph,float)); th=B.n*ph/2; psi=2/B.n*np.arctan2(B.lam*np.sin(th),np.cos(th)) if B.pk is None else B.psimap(np.arccos(np.cos(ph)))[0]; return np.einsum('pi,ij,pj->p',B.interp_r(r),f.reshape(B.Nr,B.Na)@B.Ci.T,np.cos(np.outer(psi,B.k)))
    def pots(B,p,b): z3=np.exp(-3*p); zb=np.exp(-b*p); c=1/(2*(b-3)); return c*(b*z3-3*zb),c*b*(zb-z3),c*b*(-b*zb+3*z3)
    def round(B): r=B.R; return np.concatenate([2/(1+r*r),0*r,np.log(4/(1+r*r))]+([[0.]] if B.mul else []))
    def split(B,U): N=B.N; return U[:N],U[N:2*N],U[2*N:3*N]
    def res(B,U,b):
        v,p,u=B.split(U); r,rho=B.R,B.rho; P,Q,_=B.pots(p,b); e=np.exp(2*u); vr,vp,pr,pp,ur=B.DR@v,B.DP@v,B.DR@p,B.DP@p,None
        E1=rho*(B.LAP@v)-4*r*vr-4*v+rho*v*P*e; E2=rho*(B.LAP@p+(vr*pr+vp*pp/r**2)/v-e*Q)-2*r*pr; E3=B.LAP@u+e*P/2+.75*(pr**2+pp**2/r**2)
        if B.mul: E3=E3+U[-1]*B.src()
        E3[B.bd]=(u-np.log(2*v))[B.bd]; o=[E1,E2,E3]
        if B.mul: o.append([B.gauge@np.concatenate([v,p,u])-B.gval])
        return np.concatenate(o)
    def src(B): return B.R*np.cos(B.A)
    def setgauge(B,gval=0.):
        """n=1: first cosine mode of u on the axis r=1 is gval (fixes the Moebius translation)"""
        B.gauge=np.zeros(3*B.N); B.gauge[2*B.N+B.bd]=np.cos(B.ph)*B.p1*2/B.Na; B.gval=gval
    def jac(B,U,b):
        N=B.N; v,p,u=B.split(U); r,rho=B.R,B.rho; P,Q,Qp=B.pots(p,b); e=np.exp(2*u); vr,vp,pr,pp=B.DR@v,B.DP@v,B.DR@p,B.DP@p; J=np.zeros((B.unk,B.unk)); d=np.arange(N); r2=r**2
        J[:N,:N]=rho[:,None]*B.LAP-(4*r)[:,None]*B.DR; J[d,d]+=-4+rho*P*e; J[d,N+d]=rho*v*3*Q*e; J[d,2*N+d]=2*rho*v*P*e
        J[N:2*N,:N]=(rho/v*pr)[:,None]*B.DR+(rho/v*pp/r2)[:,None]*B.DP; J[N+d,d]-=rho*(vr*pr+vp*pp/r2)/v**2; J[N:2*N,N:2*N]=rho[:,None]*B.LAP+(rho*vr/v-2*r)[:,None]*B.DR+(rho*vp/r2/v)[:,None]*B.DP; J[N+d,N+d]-=rho*e*Qp; J[N+d,2*N+d]=-2*rho*e*Q
        J[2*N:3*N,N:2*N]=(1.5*pr)[:,None]*B.DR+(1.5*pp/r2)[:,None]*B.DP; J[2*N+d,N+d]+=1.5*e*Q; J[2*N:3*N,2*N:3*N]=B.LAP; J[2*N+d,2*N+d]+=e*P
        if B.mul: J[2*N:3*N,-1]=B.src()
        k=2*N+B.bd; J[k]=0; J[k,2*N+B.bd]=1; J[k,B.bd]=-1/v[B.bd]
        if B.mul: J[-1,:3*N]=B.gauge
        return J
    def db(B,U,b): h=1e-5; return (B.res(U,b+h)-B.res(U,b-h))/(2*h)
    def phi_hol(B,U):
        """trace-free part: Phi w^2 = V_ww w^2 - 2 u_w V_w w^2 + (3/2) V p_w^2 w^2 ; with r d_r=:S, d_ph: w d_w = (S - i d_ph)/2"""
        v,p,u=B.split(U); r=B.R; V=B.rho*v; S=lambda f: r*(B.DR@f); T=lambda f: B.DP@f
        Vs=-2*r*r*v+B.rho*S(v); Vt=B.rho*T(v); Vss=-4*r*r*v-4*r*r*S(v)+B.rho*(r*r*(B.DR@(B.DR@v))+S(v)); g=v.reshape(B.Nr,B.Na)@B.Dpp.T; Vtt=B.rho*g.ravel(); Vst=-2*r*r*T(v)+B.rho*S(T(v))
        # w^2 d_w^2 = (w d_w)^2 - w d_w
        a=(Vss-Vtt)/4-Vs/2; c=-Vst/2+Vt/2; ps,pt,us,ut=S(p),T(p),S(u),T(u); re=a-.5*(us*Vs-ut*Vt)+.375*V*(ps**2-pt**2); im=c+.5*(us*Vt+ut*Vs)-.75*V*ps*pt; return np.hypot(re,im)
    def axis(B,U,m=721):
        """local extrema of Gamma on the axis r=1: list of (angle in degrees, Gamma), and of the centre line"""
        q=np.linspace(0,np.pi/B.n,m); g=np.exp(B.interp(B.split(U)[1],np.ones(m),q)); L=[(0.,g[0])]+[(np.degrees(q[i]),g[i]) for i in range(1,m-1) if (g[i]-g[i-1])*(g[i+1]-g[i])<=0]+[(180./B.n,g[-1])]; return L
    def info(B,U):
        v,p,u=B.split(U); G=np.exp(p); dv=B.W*B.rho*v*np.exp(2*u-3*p); g=G.reshape(B.Nr,B.Na); c=g@B.Ci.T; e0=c[0]@np.cos(B.k*0.); e1=c[0]@np.cos(B.k*np.pi/B.n); cv=lambda f: np.abs(f.reshape(B.Nr,B.Na)@B.Ci.T); q=cv(p); ang=q[:,-3:].max()/q.max()
        return dict(V=dv.sum()/np.pi,mG=(G*dv).sum()/dv.sum(),Gmin=min(G.min(),e0,e1),Gmax=max(G.max(),e0,e1),ax0=e0,ax1=e1,cen=g[-1].mean(),hol=B.phi_hol(U).max(),ang=ang)
def fmt(I): return 'V %.8f Gam [%.5f,%.5f] ratio %.4f axis(0,pi/n) %.4f %.4f centre %.4f | hol %.0e angtail %.0e'%(I['V'],I['Gmin'],I['Gmax'],I['Gmax']/I['Gmin'],I['ax0'],I['ax1'],I['cen'],I['hol'],I['ang'])
def newton(B,U,b,row=None,val=0.,it=20,tol=1e-10,big=1.,maxstep=1.):
    """solves res=0 at fixed b, or (row given) with the additional equation row.(U,b)=val and b unknown.  sup-norm of the step as criterion"""
    last=np.inf
    for k in range(it):
        R=B.res(U,b); J=B.jac(U,b)
        if row is not None: J=np.block([[J,B.db(U,b)[:,None]],[row[None,:]]]); R=np.append(R,row@np.append(U,b)-val)
        sc=np.abs(J).max(1); lu=sl.lu_factor(J/sc[:,None],overwrite_a=True,check_finite=False); d=-sl.lu_solve(lu,R/sc,check_finite=False); nd=np.abs(d).max(); st=min(1,maxstep/nd); U=U+st*d[:B.unk]; b=b+st*d[-1] if row is not None else b
        if not np.isfinite(nd): break
        if nd<tol or (nd<1e-6 and nd>.3*last): break
        last=nd
    return U,b,nd,k,lu,sc
if __name__=='__main__':
    # tests: round solution, volume, jacobian, members of the 2009 family at b=4
    B=U2(3,20,12,.5); U=B.round(); print('round: residual %.1e'%np.abs(B.res(U,5.)).max(),fmt(B.info(U))); rng=np.random.default_rng(0)
    def smooth(): c=rng.standard_normal((4,5)); x,y=B.R*np.cos(B.A),B.R*np.sin(B.A); q=B.R**2; z=np.real((x+1j*y)**B.n); return sum(c[i,j]*q**j*z**i for i in range(4) for j in range(5))*.05
    Z=np.concatenate([smooth() for i in range(3)]); W=np.concatenate([smooth() for i in range(3)]); h=1e-4; U=U+Z; print('jacobian: %.1e of %.1e'%(np.abs(B.jac(U,5.)@W-(B.res(U+h*W,5.)-B.res(U-h*W,5.))/(2*h)).max(),np.abs(B.jac(U,5.)@W).max()))
