"""One-U(1) static horizons, conformal gauge with the weighted (Sasakian) background on S^3/K, K=p d1+q d2:
 gB = dx^2/(4xy)+(xy/L^2)dth^2, L=p y+q x, th=q phi1-p phi2.   gamma = V^2 eta^2 + s gB, V=L e^w, s=e^sig, Gam=e^g, A(K)=alpha.
Unknown X=(g,w,sig ; alpha): g,w,sig even in j, alpha odd in j (symmetry th->th+pi, alpha->-alpha).
Dh f = 4(x y f_x)_x + L^2/(xy) f_thth  (diagonal: -(k(k+2)) + j^2 (p-q)^2 on the mode (j,l), k=j(p+q)+2l);  D_B = Dh - 4xy(L'/L) d_x ; R = 16pq/L^2-4(p+q)/L."""
import numpy as np, sys, time
from scipy.special import roots_legendre
from u1solver import jac
class CfL:
    def __init__(S,p,q,K,Nx=None,Nt=None,k=None,parity=True):
        S.p,S.q,S.K=p,q,K; S.k=-4.0*p*q if k is None else k; J=K//(p+q); S.J=J
        S.Nx=Nx or int(1.5*K)+8; S.Nt=Nt or int(1.5*J)*2+4; t,w=roots_legendre(S.Nx); xx=(1+t)/2
        # even functions have period pi in th; nodes on (0,pi/2) midpoints would suffice for even*even; use (0,pi)
        th=np.pi*(np.arange(S.Nt)+.5)/S.Nt
        S.xx=xx; S.x=np.repeat(xx,S.Nt); S.th=np.tile(th,S.Nx); S.w=np.repeat(w/2,S.Nt)/S.Nt; S.N=len(S.x); x=S.x; y=1-x
        md=lambda par:[(j,l) for j in range(J+1) if (par is None or j%2==par) for l in range((K-j*(p+q))//2+1)]
        S.modes=[md(0),md(0),md(0),md(1)] if parity else [md(None)]*4
        S.B=[None]*4; S.B[0]=S.basis(x,S.th,S.modes[0]); S.B[1]=S.B[2]=S.B[0]; S.B[3]=S.basis(x,S.th,S.modes[3]) if parity else S.B[0]
        S.sl=[]; a=0
        for m in S.modes: S.sl.append(slice(a,a+len(m))); a+=len(m)
        S.n=a; S.kk=np.concatenate([[j*(p+q)+2*l for j,l in m] for m in S.modes])
        S.L=p*y+q*x; S.Lp=float(q-p); L=S.L; S.R=16*p*q/L**2-4*(p+q)/L; S.DlL=-4*(p-q)*(p*y*y-q*x*x)/L**2
        S.c1=4*x*y; S.c2=L**2/(x*y); S.lx=S.Lp/L
    def basis(S,x,th,modes):
        p,q=S.p,S.q; y=1-x; B=np.empty((4,len(x),len(modes))); t=2*x-1; L2=(p*y+q*x)**2; cache={}
        for i,(j,l) in enumerate(modes):
            M,n=j*q,j*p; pre=y**(M/2)*x**(n/2)*np.sqrt(2.0**(M+n+1))*(np.sqrt(2) if j else 1)
            P0,P1=jac(l,M,n,t,0),2*jac(l,M,n,t,1); r=-M/(2*y)+n/(2*x); f=pre*P0; f1=pre*(P1+r*P0); c,s=np.cos(j*th),np.sin(j*th); k=j*(p+q)+2*l
            B[0,:,i]=f*c; B[1,:,i]=f1*c; B[2,:,i]=-j*f*s; B[3,:,i]=(-k*(k+2)+j*j*(p-q)**2)*f*c
        return B
    def jets(S,u): return np.stack([np.stack([S.B[a][r]@u[S.sl[a]] for r in range(4)]) for a in range(4)])
    def F(S,j,xi):
        (g,gx,gt,Dg),(w,wx,wt,Dw),(s,sx,st,Ds),(a,ax,at,Da)=j; c1,c2,lx,k=S.c1,S.c2,S.lx,S.k; dot=lambda a1,a2,b1,b2: c1*a1*b1+c2*a2*b2
        vx=wx+lx; kk=k-3*xi*a*a; e1=np.exp(-g); es=np.exp(s); e2=e1*e1; u2=np.exp(-2*w)/S.L**2; da2=dot(ax,at,ax,at)*u2; aa=xi*xi*a*a*e2*u2; K2=kk*kk*e2*u2*u2; cl=c1*lx
        F1=Dg+dot(gx,gt,gx+wx,gt+wt)-es*(-2*e1+2*e2+4*aa)-da2
        F2=Dw+S.DlL+dot(wx,wt,gx+wx,gt+wt)+cl*(gx+wx)-es*(K2/2-e2/2+2*aa)+da2
        F3=Ds-cl*sx-S.R-.5*dot(gx,gt,gx,gt)-2*dot(gx,gt,vx,wt)+.5*da2+es*(1.5*K2+2.5*e2+14*aa-2*e1)
        F4=Da+dot(gx-wx,gt-wt,ax,at)-2*cl*ax-es*(2*xi*a*kk*e2*u2-4*xi*xi*a*e2)
        return np.stack([F1,F2,F3,F4])
    def proj(S,f): return np.concatenate([S.B[a][0].T@(S.w*f[a]) for a in range(4)])
    def res(S,u,xi=1.0): return S.proj(S.F(S.jets(u),xi))
    def jacobian(S,u,xi=1.0):
        j=S.jets(u).astype(complex); h=1e-30; J=np.zeros((S.n,S.n)); T=[(S.B[a][0]*S.w[:,None]).T for a in range(4)]
        for a in range(4):
            D=[]
            for r in range(4):
                j[a,r]+=1j*h; D.append(S.F(j,xi).imag/h); j[a,r]=j[a,r].real
            for b in range(4):
                C=D[0][b][:,None]*S.B[a][0]+D[1][b][:,None]*S.B[a][1]+D[2][b][:,None]*S.B[a][2]
                if a==b: C+=S.B[a][3]
                J[S.sl[b],S.sl[a]]=T[b]@C
        return J
    def gauge1(S,j):
        """dilation: Y=(2xy/L) d_x, div Y = 2(y-x)/L - 4xy L'/L^2; delta(g,alpha)=Y(.), delta w = Y(w)+Y(ln L), delta sig = Y(sig)+div Y"""
        x=S.x; y=1-x; Y=2*x*y/S.L; z=np.stack([Y*j[0,1],Y*(j[1,1]+S.lx),Y*j[2,1]+2*(y-x)/S.L-4*x*y*S.Lp/S.L**2,Y*j[3,1]]); return S.proj(z)
    def info(S,u,xi=1.0):
        j=S.jets(u); R=S.F(j,xi); G=np.exp(j[0,0]); V=S.L*np.exp(j[1,0]); s=np.exp(j[2,0]); al=j[3,0]; kk=S.k-3*xi*al*al
        m=s/(2*S.L)*S.w*2*np.pi; P=abs((kk/(G*V**3)*m).sum())*S.p*S.q; vol=P*(V*m).sum()/(2*np.pi**2); tail=max(abs(u[S.kk>=S.K-1]))
        return dict(res2=np.sqrt((S.w*(R**2)).sum()),maxres=abs(R).max(),tail=tail,Gmin=G.min(),Gmax=G.max(),P2pi=P/(2*np.pi),vol=vol,Gav=P*(G*V*m).sum()/(2*np.pi**2)/vol,alphamax=abs(al).max())
    def spectrum(S,u): return np.array([[abs(u[S.sl[a]][S.kk[S.sl[a]]==k]).max() if (S.kk[S.sl[a]]==k).any() else 0 for k in range(S.K+1)] for a in range(4)])
def newton(S,u,xi=1.0,it=10,tol=1e-12,verbose=False,maxstep=1.0):
    """bordered Newton: gauge condition z.du=0 with z the dilation direction, one unfolding parameter mu along the cokernel direction (approximated by z)"""
    last=np.inf; M=None
    for i in range(it):
        r=S.res(u,xi); nr=np.linalg.norm(r)
        if M is None or nd>1e-3:
            z=S.gauge1(S.jets(u)); z/=np.linalg.norm(z); J=S.jacobian(u,xi); A=np.block([[J,z[:,None]],[z[None],np.zeros((1,1))]]); M=np.linalg.inv(A)
        d=M@np.r_[-r,0.0]; nd=np.linalg.norm(d[:-1]); u=u+d[:-1]*min(1,maxstep/nd)
        if verbose: print('   it',i,'|r| %.2e step %.2e mu %.2e'%(nr,nd,d[-1]))
        if nd<tol: break
    S.M=M; S.mu=d[-1]; S.step=nd; return u
def embed(S0,u0,S1):
    u=np.zeros(S1.n)
    for a in range(4):
        d={m:i for i,m in enumerate(S0.modes[a])}; 
        for i,m in enumerate(S1.modes[a]):
            if m in d: u[S1.sl[a].start+i]=u0[S0.sl[a].start+d[m]]
    return u
def optimise(S,u,xi=1.0,rounds=30,s=None,rho=None,tol=1e-5,maxg=.3,verbose=False):
    W=S.kk.astype(float)**(2*(s or 2)) if rho is None else rho**(2.0*S.kk)*(S.kk>0)
    for r in range(rounds):
        Z=S.gauge1(S.jets(u)); t=-(W*Z)@u/((W*Z)@Z); f=min(1,maxg/abs(t)); u=u+f*t*Z; u=newton(S,u,xi,it=6)
        if verbose: print('   round',r,'t %.3e'%t,'step %.1e'%S.step,'J %.6e'%(W@u**2)); sys.stdout.flush()
        if abs(t)<tol: break
    return u
