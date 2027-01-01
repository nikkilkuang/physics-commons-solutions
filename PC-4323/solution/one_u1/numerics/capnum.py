"""Prototype (double precision) for the Newton-Kantorovich proof.  Unknown X=(g,t,s,a): Gam=e^g, Gam V=L e^t, orbit metric e^s gB, A(K)=a.
Basis phi_{jl}=d_{jl}(x) cos(j th), d_{jl} Wigner function (sup norm <=1, l1 norm 1);  k=j(p+q)+2l.  e=C=xi=1, k0=-4pq.
 F1 = Dh g + <dg,dt> - (-2E1+2E2+4a^2E3) - |da|^2 E5
 F2 = Dh t + |dt|^2 + <dlam,dt> + Dh lam - (-2E1+3/2 E2+6 a^2E3+kk^2/2 E4)
 F3 = Dh s - <dlam,ds> - R + 3/2|dg|^2 - 2<dg,dt+dlam> + |da|^2E5/2 + (3/2 kk^2E4+5/2E2+14a^2E3-2E1)
 F4 = Dh a + <d(2g-t-2lam),da> - (2 a kk E3 - 4 a E2)
 with v=lam+t-g, E1=e^{s-g},E2=e^{s-2g},E3=e^{s-2g-2v}=e^{s-2t}/L^2,E4=e^{s-2g-4v}=e^{s+2g-4t}/L^4,E5=e^{-2v}=e^{2g-2t}/L^2, kk=k0-3a^2, lam=ln L"""
import numpy as np, sys, time
from scipy.special import roots_legendre
from u1solver import jac
class Cap:
    def __init__(S,p,q,K,Nx=None,Nt=None,Jmax=None):
        S.p,S.q,S.K=p,q,K; S.k0=-4.0*p*q; J=K//(p+q); J=J if Jmax is None else min(J,Jmax); S.J=J
        S.Nx=Nx or int(1.25*K)+10; t,w=roots_legendre(S.Nx); S.x=x=(1+t)/2; S.wx=w/2; y=1-x; S.y=y
        S.Nt=Nt or 2*(int(1.5*J)+4); S.th=np.pi*(np.arange(S.Nt)+.5)/S.Nt
        S.lm=[(K-j*(p+q))//2 for j in range(J+1)]; S.D=[];S.D1=[];S.k=[];S.mu=[]
        for j in range(J+1):
            M,n=j*q,j*p; pre=y**(M/2)*x**(n/2)*np.sqrt(2.0**(M+n+1)); r=-M/(2*y)+n/(2*x); A=[];A1=[]
            for l in range(S.lm[j]+1):
                k=j*(p+q)+2*l; c=pre/np.sqrt(k+1); P0,P1=jac(l,M,n,t,0),2*jac(l,M,n,t,1); A.append(c*P0); A1.append(c*(P1+r*P0))
            k=j*(p+q)+2*np.arange(S.lm[j]+1); S.D.append(np.array(A).T); S.D1.append(np.array(A1).T); S.k.append(k); S.mu.append(k*(k+2.0)-j*j*(p-q)**2)
        S.par=[0,0,0,1]; S.sl=[]; a=0
        for c in range(4):
            d={}
            for j in range(S.par[c],J+1,2): d[j]=slice(a,a+S.lm[j]+1); a+=S.lm[j]+1
            S.sl.append(d)
        S.n=a; S.kv=np.zeros(a); S.muv=np.zeros(a); S.jv=np.zeros(a,int); S.cv=np.zeros(a,int)
        for c in range(4):
            for j,s in S.sl[c].items(): S.kv[s]=S.k[j]; S.muv[s]=S.mu[j]; S.jv[s]=j; S.cv[s]=c
        S.C=np.cos(np.outer(np.arange(3*J+3),S.th)); S.Sn=np.sin(np.outer(np.arange(3*J+3),S.th)); X=x[:,None]; Y=1-X; L=p*Y+q*X; S.L=L; Lp=float(q-p)
        S.R=16*p*q/L**2-4*(p+q)/L; S.Dl=-4*(p-q)*(p*Y*Y-q*X*X)/L**2; S.c1=4*X*Y; S.c2=L**2/(X*Y); S.lx=Lp/L
        S.meas=1/(2*L)
    def jets(S,u):
        out=np.zeros((4,4,S.Nx,S.Nt))
        for c in range(4):
            for j,s in S.sl[c].items():
                f,f1,fD=S.D[j]@u[s],S.D1[j]@u[s],S.D[j]@(-S.mu[j]*u[s]); out[c,0]+=np.outer(f,S.C[j]); out[c,1]+=np.outer(f1,S.C[j]); out[c,2]-=np.outer(j*f,S.Sn[j]); out[c,3]+=np.outer(fD,S.C[j])
        return out
    def F(S,J):
        (g,gx,gt,Dg),(t,tx,tt,Dt),(s,sx,st,Ds),(a,ax,at,Da)=J; c1,c2,lx=S.c1,S.c2,S.lx; dot=lambda a1,a2,b1,b2:c1*a1*b1+c2*a2*b2; ex=np.exp; L2=S.L**-2
        E1=ex(s-g);E2=ex(s-2*g);E3=ex(s-2*t)*L2;E4=ex(s+2*g-4*t)*L2*L2;E5=ex(2*g-2*t)*L2; kk=S.k0-3*a*a; K2=kk*kk*E4; da=dot(ax,at,ax,at)*E5; aa=a*a*E3
        F1=Dg+dot(gx,gt,tx,tt)+2*E1-2*E2-4*aa-da
        F2=Dt+dot(tx,tt,tx,tt)+c1*lx*tx+S.Dl+2*E1-1.5*E2-6*aa-.5*K2
        F3=Ds-c1*lx*sx-S.R+1.5*dot(gx,gt,gx,gt)-2*dot(gx,gt,tx+lx,tt)+.5*da+1.5*K2+2.5*E2+14*aa-2*E1
        F4=Da+dot(2*gx-tx-2*lx,2*gt-tt,ax,at)-2*a*kk*E3+4*a*E2
        return np.stack([F1,F2,F3,F4])
    def proj(S,f,c,sine=False):
        """coefficients in the basis phi of slot c"""
        r=np.zeros(S.n)
        for j,s in S.sl[c].items():
            fj=(f@S.C[j])/S.Nt; r[s]=(S.k[j]+1)*(2 if j else 1)*(S.D[j].T@(S.wx*fj))
        return r
    def res(S,u):
        F=S.F(S.jets(u)); return sum(S.proj(F[c],c) for c in range(4))
    def mults(S,u):
        """P,Q,R multipliers (complex step)"""
        J=S.jets(u).astype(complex); h=1e-30; out=np.zeros((3,4,4,S.Nx,S.Nt))
        for a in range(4):
            for r,rr in ((1,0),(2,1),(0,2)):
                J[a,r]+=1j*h; out[rr,:,a]=S.F(J).imag/h; J[a,r]=J[a,r].real
        return out
    def jacobian(S,u,diag=True):
        M=S.mults(u); N3=S.C.shape[0]; Pc=np.einsum('abxt,mt->abxm',M[0],S.C)/S.Nt; Qs=np.einsum('abxt,mt->abxm',M[1],S.Sn)/S.Nt; Rc=np.einsum('abxt,mt->abxm',M[2],S.C)/S.Nt
        A=np.zeros((S.n,S.n)); w=S.wx
        for b in range(4):
            for jp,sp in S.sl[b].items():
                T=(S.D[jp]*w[:,None]).T*((S.k[jp]+1)*(2 if jp else 1))[:,None]
                for a in range(4):
                    for j,s in S.sl[a].items():
                        m1,m2=jp+j,abs(jp-j); sg=np.sign(j-jp)
                        Pm=.5*(Pc[b,a,:,m1]+Pc[b,a,:,m2]); Qm=-j*.5*(Qs[b,a,:,m1]+sg*Qs[b,a,:,m2]); Rm=.5*(Rc[b,a,:,m1]+Rc[b,a,:,m2])
                        A[sp,s]=T@(Pm[:,None]*S.D1[j]+(Qm+Rm)[:,None]*S.D[j])
        if diag: A[np.arange(S.n),np.arange(S.n)]-=S.muv
        return A
    def gauge(S,J):
        X=S.x[:,None]; Y=1-X; y1=2*X*Y/S.L; z=[y1*J[0,1],y1*(J[1,1]+S.lx),y1*J[2,1]+2*(Y-X)/S.L-4*X*Y*(S.L*S.lx)/S.L**2,y1*J[3,1]]
        o=np.ones((1,S.Nt)); return sum(S.proj(z[c]*o,c) for c in range(4))
    def info(S,u):
        J=S.jets(u); R=S.F(J); G=np.exp(J[0,0]); V=S.L*np.exp(J[1,0]-J[0,0]); s=np.exp(J[2,0]); a=J[3,0]; kk=S.k0-3*a*a; m=S.wx[:,None]*2*np.pi/S.Nt*s*S.meas
        P=abs((kk/(G*V**3)*m).sum())*S.p*S.q; vol=P*(V*m).sum()/(2*np.pi**2)
        return dict(res2=float(np.sqrt((S.wx[:,None]*(R**2)).sum()/S.Nt)),maxres=abs(R).max(),Gmin=G.min(),Gmax=G.max(),P2pi=P/2/np.pi,vol=vol,Gav=P*(G*V*m).sum()/(2*np.pi**2)/vol,amax=abs(a).max(),Vmin=V.min(),Vmax=V.max(),smin=s.min(),smax=s.max())
def from_cfL(S0,u0,S):
    """coefficients of cfL.CfL (orthonormal basis, unknowns g,w,sig,alpha) -> Cap coefficients; w=v-lam=t-g"""
    u=np.zeros(S.n); d=[{m:i for i,m in enumerate(S0.modes[a])} for a in range(4)]
    def get(a,j,l):
        i=d[a].get((j,l)); return 0. if i is None else u0[S0.sl[a].start+i]
    for c in range(4):
        for j,s in S.sl[c].items():
            for l in range(S.lm[j]+1):
                fac=np.sqrt(j*(S.p+S.q)+2*l+1)*(np.sqrt(2) if j else 1)
                v={0:get(0,j,l),1:get(0,j,l)+get(1,j,l),2:get(2,j,l),3:get(3,j,l)}[c]; u[s.start+l]=v*fac
    return u
def embed(S0,u0,S):
    u=np.zeros(S.n)
    for c in range(4):
        for j,s in S.sl[c].items():
            if j in S0.sl[c]:
                s0=S0.sl[c][j]; m=min(s0.stop-s0.start,s.stop-s.start); u[s.start:s.start+m]=u0[s0.start:s0.start+m]
    return u
def newton(S,u,it=8,tol=1e-12,verbose=True):
    M=None;nd=1
    for i in range(it):
        r=S.res(u)
        if M is None or nd>1e-2:
            z=S.gauge(S.jets(u)); z/=np.linalg.norm(z); J=S.jacobian(u); A=np.block([[J,z[:,None]],[z[None],np.zeros((1,1))]]); M=np.linalg.inv(A)
        d=M@np.r_[-r,0.]; nd=np.linalg.norm(d[:-1]); u=u+d[:-1]
        if verbose: print('    it',i,'|r|_1 %.2e step %.2e mu %.1e'%(abs(r).sum(),nd,d[-1])); sys.stdout.flush()
        if nd<tol: break
    S.Minv=M; S.mu_=d[-1]; return u
def gaugeopt(S,u,rounds=10,s=2,tol=1e-4,maxg=.1,verbose=False):
    W=S.kv**(2*s)
    for r in range(rounds):
        Z=S.gauge(S.jets(u)); t=-(W*Z)@u/((W*Z)@Z); f=min(1,maxg/abs(t)); u=newton(S,u+f*t*Z,it=6,verbose=False)
        if verbose: print('   gauge',r,'t %.2e'%t,'tail',abs(u[S.kv>=S.K-1]).max(),'mu %.1e'%S.mu_); sys.stdout.flush()
        if abs(t)<tol: break
    return u
if __name__=='__main__':
    from cfL import CfL
    d=np.load(sys.argv[1]); p,q,K0=int(d['p']),int(d['q']),int(d['K']); tag=sys.argv[-1]; S0=CfL(p,q,K0,Nx=4,Nt=4); Sp=None
    for K in map(int,sys.argv[2:-1]):
        t0=time.time(); S=Cap(p,q,K); u=from_cfL(S0,d['u'],S) if Sp is None else embed(Sp,u,S); u=newton(S,u); 
        if K<=110: u=gaugeopt(S,u,verbose=(Sp is None)); 
        Sp=S; print(tag,'K',K,'n',S.n,{a:'%.12g'%v for a,v in S.info(u).items()},'tail %.1e'%abs(u[S.kv>=K-1]).max(),'l1 norms',[round(float(abs(u[S.cv==c]).sum()),3) for c in range(4)],'l1 grad',[round(float((abs(u)*S.kv)[S.cv==c].sum()),2) for c in range(4)],'t %.0f'%(time.time()-t0)); sys.stdout.flush()
        np.savez('cap_%s_K%d.npz'%(tag,K),u=u,p=p,q=q,K=K)
