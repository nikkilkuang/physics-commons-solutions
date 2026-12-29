# Real initial data: g = phi^4 (dmu^2+deta^2+sin^2 eta dvarphi^2), mu mod 2 mu0, phi = sum_k (cosh(mu+2k mu0)-cos eta)^(-1/2)
#   + c2 sum_k (cosh(mu+2k mu0)+cos eta)^(-1/2):  R(g)=0, K=E=B=0, two asymptotically flat ends (0,0) [the end] and (0,pi).
# Orbit surface: annulus.  zeta=mu+i eta.  Coordinates in the end: Z = 2i/zeta - 2i/zs on the disc |zeta-c|<rho0 (contains x_1=(mu0,eta1)).
# Second end replaced by a point (sigma = tiny half circle; neglected in the numerics).
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, time
from scipy.optimize import brentq
mu0=3.0; c=1.7; rho0=2.9; c2=0.5
zs=c-rho0**2/c
KK=np.arange(-12,13)
def Fder(z,j):   # j-th derivative of sum_k i coth((z+2k mu0)/2), j>=0, scaled by nothing;   uses E=exp
    # coth derivatives through the polynomial recursion in C=coth: d/dz coth(z/2) = (1-C^2)/2
    w=np.zeros(z.shape,complex)
    for k in KK:
        C=1/np.tanh((z+2*k*mu0)/2)
        w+=np.polynomial.polynomial.polyval(C,POL[j])
    return 1j*w
POL=[np.array([0.0,1.0])]
for j in range(1,3):
    p=np.polynomial.polynomial.polyder(POL[-1]); POL.append(np.polynomial.polynomial.polymul(p,[0.5,0,-0.5]))
# critical point of rho0bar = Re F: on mu=mu0
dF=lambda e: (Fder(np.array([mu0+1j*e]),1)[0]*1j).real
eta1=brentq(dF,0.3,2.5); x1=mu0+1j*eta1
Zof=lambda z:2j/z-2j/zs
a=2/abs(zs)*rho0/c
print('x_1 = (mu0, %.5f), |F\'(x_1)| = %.1e;  a = %.5f, |Z(x_1)|/a = %.5f'%(eta1,abs(Fder(np.array([x1]),1)[0]),a,abs(Zof(x1))/a))
def phi4(z):
    m=z.real; e=z.imag; s=0
    for k in KK:
        s=s+(np.cosh(m+2*k*mu0)-np.cos(e))**-0.5+c2*(np.cosh(m+2*k*mu0)+np.cos(e))**-0.5
    return s**4
def lam_of(r,th):   # Z = r (sin th + i cos th)
    Z=r*(np.sin(th)+1j*np.cos(th)); z=2j/(Z+2j/zs)
    return 0.5*np.log(phi4(z)*abs(z)**4/4)
# scalar flatness check of the 3-metric by finite differences:  Delta_h phi = phi/4 on R x S^2
def chk():
    h=1e-3; p=lambda m,e: phi4(np.array([m+1j*e]))[0]**0.25
    for (m,e) in [(0.7,0.9),(2.5,2.0),(-1.3,1.2)]:
        L=(p(m+h,e)-2*p(m,e)+p(m-h,e))/h**2+(p(m,e+h)-2*p(m,e)+p(m,e-h))/h**2+np.cos(e)/np.sin(e)*(p(m,e+h)-p(m,e-h))/(2*h)
        print('   Delta_h phi/(phi/4) = %.6f'%(L/(p(m,e)/4)),end='')
    print()
chk()
# --- DtN map of the inner region on |Z|=r1 in the modes sin n theta, by multipoles at the centre of the disc {|Z|>r1}
def disc(r1):   # {|2i/z-2i/zs|>r1}: |z-zs|/|z| > k,  k=r1|zs|/2
    k=r1*abs(zs)/2; # circle |z-zs|=k|z| , k>1
    cc=-zs/(k*k-1); rr=k*abs(zs)/(k*k-1); return cc,rr
def dtn(r1,N1):
    cc,rr=disc(r1); Lc=24*N1; th=(np.arange(Lc)+0.5)*np.pi/Lc
    Z=r1*(np.sin(th)+1j*np.cos(th)); z=2j/(Z+2j/zs)
    assert abs(abs(z-cc)-rr).max()<1e-10
    J=N1+10
    # basis: lattice sums of (rr/(z-cc))^n * i  over the torus (2mu0, 2 pi): n>=2 by direct + Taylor of the regular part through FFT on a circle
    # simpler: use sources = dipoles F'(z - p) placed on a smaller circle inside the disc, symmetric about the real axis
    M=16*N1; al=(np.arange(M)+0.5)*2*np.pi/M; pts=cc+0.93*rr*np.exp(1j*al)
    A=np.zeros((len(th),M//2)); D=np.zeros((len(th),M//2))
    dz=-z*z/(2j)*Z      # dz/dlog r
    for j in range(M//2):
        p=pts[j]; pb=np.conj(p)
        # odd in eta: use F(z-p)+F(z-pb) (real part odd under conj) 
        A[:,j]=(Fder(z-p,0)+Fder(z-pb,0)).real; D[:,j]=((Fder(z-p,1)+Fder(z-pb,1))*dz).real
    S=np.array([np.sin(n*th) for n in range(1,N1+1)]).T
    X,res,rk,sv=np.linalg.lstsq(A,S,rcond=1e-13)
    err=abs(A@X-S).max()
    DS=D@X; Dm=2/np.pi*(np.pi/len(th))*S.T@DS
    return Dm,err
def smooth_profiles(X):
    return np.clip(1-X,0,1),np.where((X>0)&(X<1),-1.0,0.0),np.clip(8*X,0,1),np.where((X>0)&(X<0.125),8.0,0.0)
def setup(m,r1,R0,R,nper,nr):
    b,cR=np.log(R0),np.log(R)
    g=[b]; h=0.2/m
    while g[-1]>np.log(r1)+1.5*h: g.append(g[-1]-h); h=min(h*1.4,0.01)
    g[-1]=np.log(r1)
    t=0.5*(1-np.cos(np.pi*np.linspace(0,1,nr+1))); g2=np.concatenate([b+(cR-b)*t,[np.log(R0+0.125*(R-R0))]])
    g3=[cR]; h=0.2/m
    while g3[-1]<cR+np.log(60.): g3.append(g3[-1]+h); h=min(h*1.3,0.08)
    s=np.unique(np.concatenate([g,g2,g3]))
    x=np.linspace(-1,1,nper//2+1); cl=0.5*(1+np.tanh(2.6*x)/np.tanh(2.6)); half=np.pi/(2*m)
    th=np.concatenate([half*(j+cl[:-1]) for j in range(2*m)]+[np.array([np.pi])])
    return s,th
def assemble(m,R0,R,T,s,th):
    Ns,Np=len(s),len(th); hs=np.diff(s); hp=np.diff(th); gp=np.array([-np.sqrt(.6),0,np.sqrt(.6)]); gw=np.array([5,8,5])/9
    I,J=np.meshgrid(np.arange(Ns-1),np.arange(Np-1),indexing='ij'); Ke=np.zeros((4,4)+I.shape)
    lamc=None
    for a1,w1 in zip(gp,gw):
        S=s[I]+hs[I]*(1+a1)/2; r=np.exp(S); ins=r<R; X=(r-R0)/(R-R0); xi,dxi,et,de=smooth_profiles(X); dxi=dxi/(R-R0); de=de/(R-R0)
        for a2,w2 in zip(gp,gw):
            P=th[J]+hp[J]*(1+a2)/2; cs=np.cos(2*m*P); sn=np.sin(2*m*P); br=1-.5*et*(1-cs)
            fs=np.where(ins,T*r*(dxi*br-.5*xi*de*(1-cs)),0.); fp=np.where(ins,-T*xi*et*m*sn,0.)
            ring=(r>R0)&ins; e=np.zeros_like(r); e[ring]=np.exp(-2*lam_of(r[ring],P[ring]))/r[ring]**2
            CS=np.sqrt(1+e*(fs**2+fp**2)); Ass=(1+e*fp**2)/CS; App=(1+e*fs**2)/CS; Asp=-e*fs*fp/CS
            wt=w1*w2*hs[I]*hp[J]/4
            dN=[(-(1-a2)/2/hs[I],-(1-a1)/2/hp[J]),((1-a2)/2/hs[I],-(1+a1)/2/hp[J]),(-(1+a2)/2/hs[I],(1-a1)/2/hp[J]),((1+a2)/2/hs[I],(1+a1)/2/hp[J])]
            for i in range(4):
                for j in range(i,4):
                    v=wt*(Ass*dN[i][0]*dN[j][0]+App*dN[i][1]*dN[j][1]+Asp*(dN[i][0]*dN[j][1]+dN[i][1]*dN[j][0])); Ke[i,j]+=v
                    if i!=j: Ke[j,i]+=v
    idx=lambda i,j:i*Np+j; nod=[idx(I,J),idx(I+1,J),idx(I,J+1),idx(I+1,J+1)]
    rows=np.concatenate([nod[i].ravel() for i in range(4) for j in range(4)]); cols=np.concatenate([nod[j].ravel() for i in range(4) for j in range(4)])
    return sp.csr_matrix((np.concatenate([Ke[i,j].ravel() for i in range(4) for j in range(4)]),(rows,cols)),shape=(Ns*Np,Ns*Np))
def run(m,w,Rfac,T,nper=12,nr=48,N1=60):
    r1=a*(1+0.4*w); R0=a*(1+w); R=Rfac*R0; t0=time.time()
    s,th=setup(m,r1,R0,R,nper,nr); Ns,Np=len(s),len(th)
    K=assemble(m,R0,R,T,s,th); n=Ns*Np
    Dm,err=dtn(r1,N1)
    lp=np.zeros(Np); hp=np.diff(th); lp[:-1]+=hp/2; lp[1:]+=hp/2
    Sm=np.array([np.sin(k*th) for k in range(1,N1+1)]); B=(2/np.pi)*Sm*lp      # N1 x Np
    N=np.arange(n).reshape(Ns,Np); fr=N[:-1,1:-1].ravel(); far=N[-1]
    rf=np.exp(s[-1]); u=np.zeros(n); u[far]=rf*np.sin(th)
    rhs=-(K[fr][:,far]@u[far])
    lu=sla.splu(K[fr][:,fr].tocsc(),permc_spec='COLAMD' if n<3e5 else 'MMD_AT_PLUS_A',options=dict(SymmetricMode=True),diag_pivot_thresh=0.0)
    y0=lu.solve(rhs)
    nb=Np-2; Bf=B[:,1:-1]                                  # acts on the first nb free nodes (row r1)
    V=np.zeros((len(fr),N1)); V[:nb,:]=(np.pi/2)*Bf.T
    Yv=lu.solve(V)                                        # K^-1 (pi/2) B^T
    G=Bf@Yv[:nb,:]                                        # B K^-1 (pi/2)B^T
    g=np.linalg.solve(np.eye(N1)+G@Dm,Bf@y0[:nb])
    u[fr]=y0-Yv@(Dm@g)
    U=u.reshape(Ns,Np); iR=np.argmin(abs(s-np.log(R)))
    N2=80; cn=np.array([(2/np.pi)*np.sum(lp*(U[iR]-R*np.sin(th))*np.sin(k*th)) for k in range(1,N2+1)])  # rho_bar-rho = sum cn (R/r)^n sin
    # H(X)=X - sum cn R^n X^-n,  X = r e^{i theta};  H'=1+sum n cn R^n X^{-n-1}; with y=R/X: 1+ sum n cn/R y^{n+1}
    co=np.zeros(N2+2); co[0]=1; co[2:]=np.arange(1,N2+1)*cn/R
    use=30; rt=np.roots(co[:use+2][::-1]); X=1/rt      # X/R
    cand=[z for z in X if abs(z)>0.9 and z.imag>1e-6 and abs(z)<30]
    tt=np.linspace(0,2*np.pi,4001); hv=np.polynomial.polynomial.polyval(np.exp(1j*tt),co[:use+2])
    an=np.unwrap(np.angle(hv)); Wn=(an[-1]-an[0])/(2*np.pi)       # zeros of H' in |X|>R (doubled) 
    return dict(cands=cand,W=Wn,minH=abs(hv).min(),n=n,err=err,t=time.time()-t0,rmax=U[iR].max(),R=R,R0=R0,U=U,s=s,th=th,cn=cn)
if __name__=="__main__":
    w=0.03; Rf=4.1
    print('w=%.3f, R0=%.4f, R=%.4f = %.2f R0;  rho_bar_0: critical point at |Z|/R = %.4f'%(w,a*(1+w),Rf*a*(1+w),Rf,abs(Zof(x1))/(Rf*a*(1+w))))
    for m,T in [(20,0.0)]+[(int(q),6.0) for q in sys.argv[1:]]:
        d=run(m,w,Rf,T)
        if T==0:
            r=np.exp(d['s']); ex=lambda i:Fder(2j/(r[i]*(np.sin(d['th'])+1j*np.cos(d['th']))+2j/zs),0).real
            print('  T=0: max error against the exact rho_bar_0 on r=r1, R0, R: %.1e %.1e %.1e'%tuple(abs(d['U'][i]-ex(i)).max() for i in (0,np.argmin(abs(r-d['R0'])),np.argmin(abs(r-d['R'])))))
        print(' m=%4d T=%.2f: unknowns %d, DtN fit %.1e; number of critical points in r>R (winding number/2): %.3f; min|dZbar/dZ| on r=R %.4f; candidates (|Z|/R, theta): %s ; max rho_bar/(pi R) on r=R %.3f (%.0fs)'%(m,T,d['n'],d['err'],d['W']/2,d['minH'],', '.join('(%.4f, %.4f)'%(abs(z),np.angle(z)) for z in d['cands']) or 'none',d['rmax']/(np.pi*d['R']),d['t']),flush=True)
