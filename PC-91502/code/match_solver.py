# Exact matching equations at finite eps for N_d axisymmetric domains with one common exterior field (d=2 or 3).
# Unknowns per order n: b_n complex (exterior multipoles), c_{j,n} complex (interior), a_{j,n} real (radius r_j(theta)=sum a_{j,n} P_n).
# Residuals of u=v_j and d_nu u=lam d_nu v_j are split into the two REAL fields E0=Re(beta .), E1=Im(beta .)/(eps Re beta).
import numpy as np
from scipy.special import jv, jvp, yv, yvp, spherical_jn, spherical_yn, eval_legendre
def radj(d,n,z,k=0): return (jvp(n,z,k) if k else jv(n,z)) if d==2 else spherical_jn(n,z,derivative=bool(k))
def rady(d,n,z,k=0): return (yvp(n,z,k) if k else yv(n,z)) if d==2 else spherical_yn(n,z,derivative=bool(k))
def ang(d,n,th):
    if d==2: return np.cos(n*th),-n*np.sin(n*th)
    x=np.cos(th); P=eval_legendre(n,x); Pm=np.where(n>0,eval_legendre(np.maximum(n-1,0),x),0.0)
    return P, np.where(n>0,n*(x*P-Pm)/np.sin(th),0.0)*1.0            # d/dtheta P_n(cos th) = n (x P_n - P_{n-1})/sin th
class Problem:
    def __init__(s,d,radii,lam,eps,N,over=2,pin=((0,0),(0,1)),free_lam=False):
        s.d,s.r0,s.lam,s.eps,s.N,s.nd=d,np.array(radii,float),lam,eps,N,len(radii); s.pin=set(pin)
        M=over*N+3; s.th=np.pi*(np.arange(M)+0.5)/M; s.n=np.arange(N)[None,:]; s.A,s.At=ang(d,s.n,s.th[:,None])
        n=s.n[0]; r=s.r0[0]; p=d-2
        s.inc=(1j**n)*(np.where(n==0,1,2) if d==2 else 2*n+1)
        H=lambda z,k=0: radj(d,n,z,k)+1j*rady(d,n,z,k); s.Hs=H(eps*r)
        J,Jp,Hh,Hp,I,Ip=radj(d,n,eps*r),eps*radj(d,n,eps*r,1),H(eps*r),eps*H(eps*r,1),radj(d,n,r),radj(d,n,r,1)
        t=-(J*lam*Ip-Jp*I)/(Hh*lam*Ip-Hp*I); s.b0=s.inc*t*s.Hs
        U0=s.inc[0]*radj(d,0,eps*r)+s.b0[0]; U0p=eps*(s.inc[0]*radj(d,0,eps*r,1)+s.b0[0]*H(eps*r,1)[0]/s.Hs[0])
        s.beta=1/(r*U0p+p*U0)                                                    # (rho d_rho + p)(beta U_0)=1 on |x|=r
        s.sc=np.array([np.maximum(np.abs(radj(d,n,x)),0.2*np.abs(radj(d,n,x,1))) for x in s.r0])
        s.nb=N; x=[s.b0.real,s.b0.imag]
        for j,R in enumerate(s.r0):
            u=s.inc*radj(d,n,eps*R)+s.b0*H(eps*R)/s.Hs; c=u*s.sc[j]/radj(d,n,R); a=np.zeros(N); a[0]=R; x+=[c.real,c.imag,a]
        s.x0=np.concatenate(x); s.free=np.ones(len(s.x0),bool)
        for j,m in s.pin: s.free[s.ia(j,m)]=False
        s.free_lam=free_lam
    def ia(s,j,m): return 2*s.N+j*3*s.N+2*s.N+m
    def pieces(s,rad,dr,b,c,j,want=False):
        d,eps,n=s.d,s.eps,s.n; R=rad[:,None]; z=eps*R
        J,Jp=radj(d,n,z),eps*radj(d,n,z,1); Y,Yp=rady(d,n,z),eps*rady(d,n,z,1); H,Hp=(J+1j*Y)/s.Hs,(Jp+1j*Yp)/s.Hs
        I,Ip=radj(d,n,R)/s.sc[j],radj(d,n,R,1)/s.sc[j]; q=dr/rad**2; A,At=s.A,s.At; bi=s.inc
        u=((J*A)@bi)+((H*A)@b); ur=((Jp*A)@bi)+((Hp*A)@b); ut=((J*At)@bi)+((H*At)@b)
        v=(I*A)@c; vr=(Ip*A)@c; vt=(I*At)@c
        F1=u-v; F2=(ur-q*ut)-s.lam*(vr-q*vt)
        if not want: return F1,F2
        return F1,F2,H*A,(Hp*A-q[:,None]*(H*At)),I*A,(Ip*A-q[:,None]*(I*At)),vr-q*vt
    def split(s,F):    # complex residual -> two real fields
        G=s.beta*F; return np.concatenate([G.real,G.imag/(s.eps*s.beta.real)],axis=0)
    def FJ(s,x,jac=True):
        N=s.N; b=x[:N]+1j*x[N:2*N]; rows=[]; Js=[]
        for j in range(s.nd):
            k=2*N+j*3*N; c=x[k:k+N]+1j*x[k+N:k+2*N]; a=x[k+2*N:k+3*N]; rad=s.A@a; dr=s.At@a
            F1,F2,B1,B2,C1,C2,vn=s.pieces(rad,dr,b,c,j,True); rows+=[s.split(F1),s.split(F2)]
            if jac:
                h=1e-6; P=s.pieces(rad+h,dr,b,c,j); Q=s.pieces(rad-h,dr,b,c,j); P2=s.pieces(rad,dr+h,b,c,j); Q2=s.pieces(rad,dr-h,b,c,j)
                for i,(BB,CC) in enumerate(((B1,C1),(B2,s.lam*C2))):
                    L=np.zeros((2*len(s.th),len(x)+1)); L[:,:N]=s.split(BB); L[:,N:2*N]=s.split(1j*BB); L[:,k:k+N]=s.split(-CC); L[:,k+N:k+2*N]=s.split(-1j*CC)
                    L[:,k+2*N:k+3*N]=s.split(((P[i]-Q[i])/(2*h))[:,None]*s.A+((P2[i]-Q2[i])/(2*h))[:,None]*s.At)
                    if i==1: L[:,-1]=s.split(-vn)
                    Js.append(L)
        F=np.concatenate(rows); return (F,np.concatenate(Js)) if jac else F
    def solve(s,it=15,tol=1e-13,verbose=False):
        x=s.x0.copy(); hist=[]
        for _ in range(it):
            F,J=s.FJ(x); hist.append(np.abs(F).max()); idx=np.where(s.free)[0]; idx=np.append(idx,len(x)) if s.free_lam else idx
            Jf=J[:,idx]; sc=1/np.maximum(np.linalg.norm(Jf,axis=0),1e-14); dx=np.linalg.lstsq(Jf*sc,-F,rcond=1e-12)[0]*sc
            full=np.zeros(len(x)+1); full[idx]=dx; x=x+full[:-1]; s.lam+=full[-1]
            if np.abs(full[[s.ia(j,m) for j in range(s.nd) for m in range(s.N)]]).max()<tol: break
        F,J=s.FJ(x); hist.append(np.abs(F).max()); s.sv=np.linalg.svd(J[:,idx]*sc,compute_uv=False); s.x=x; s.hist=hist; return x
    def shape(s,j): k=2*s.N+j*3*s.N+2*s.N; return s.x[k:k+s.N]
    def lm(s,it=60,mu=1e-2):
        # damped least squares (Levenberg-Marquardt); accepts only steps that decrease the cost
        idx=np.where(s.free)[0]; idx=np.append(idx,len(s.x0)) if s.free_lam else idx; x=s.x0.copy(); F,J=s.FJ(x); c=F@F; s.costs=[c]
        sc=1/np.maximum(np.linalg.norm(J[:,idx],axis=0),1e-12)
        for _ in range(it):
            A=J[:,idx]*sc; G=A.T@A; g=A.T@F; ok=False
            for _try in range(12):
                try: dy=-np.linalg.solve(G+mu*np.eye(len(g)),g)
                except np.linalg.LinAlgError: mu*=10; continue
                full=np.zeros(len(x)+1); full[idx]=dy*sc; l0=s.lam; s.lam=l0+full[-1]; xn=x+full[:-1]
                with np.errstate(all='ignore'): Fn=s.FJ(xn,False); cn=Fn@Fn
                if np.isfinite(cn) and cn<c: ok=True; break
                s.lam=l0; mu*=6
            if not ok: break
            rel=(c-cn)/c; x=xn; F,J=s.FJ(x); c=F@F; s.costs.append(c); mu=max(mu/6,1e-13)
            if rel<1e-7: break
        s.x=x; s.hist=[np.sqrt(np.abs(t)/len(F)) for t in s.costs]; return x
