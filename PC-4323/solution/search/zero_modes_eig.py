"""[N] Second computation of the zero modes at the members of the family D, independent of zero_modes_plus.py: k^2 as eigenvalue of the linearised operator, Chebyshev collocation in t = ln(x/y).
Written by a referee of the run, a subagent of the same model (formulas typed from Lemma 10.1 and Section 4 of solution.md, derivatives symbolic); put into one file with the controls and the table of the scan afterwards.
All exponents k > 0.15 of a member are found at once, with multiplicity; there is no grid in k.  K = p d1 + s q d2, charges (k q, k p), s = -1: k0 > 0; s = 1: k0 < 0.
Coordinate changes: k = 1/p and k = 1/q.  At AdS2xS3 (p = q, a^2 = rho = 1) k = 1 is a fourfold eigenvalue for both signs s (zero modes with the charges (1,-s) from the SO(4) symmetry; the scan prints them for s = -1).
Scan with s = 1: 230 members have another zero mode with k > 1, zero_modes_plus.py counts 225; the other 5 have 1 < k < 1.003, which that program does not separate from the coordinate value k = 1.
usage: python3 zero_modes_eig.py             comparison with zeros found by zero_modes_plus.py, ~30 s; last line ALL OK
       python3 zero_modes_eig.py scan N [s]  the 3575 members of zero_modes_plus.py with N processes (s = -1 if omitted)"""
import os,sys,time
os.environ['OMP_NUM_THREADS']='1'; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, sympy as sp, scipy.linalg as sl
ph,v,al,S,pz,vz,az,Sz,k0=sp.symbols('ph v al S pz vz az Sz k0',real=True)
G=sp.exp(ph); V=sp.exp(v); E=sp.exp(2*S)
# e^{2S} F_i without the second-derivative terms; theta-derivatives of the background vanish
N1=pz*(pz+vz)+E*(2/G-2/G**2-4*al**2/(G**2*V**2))-az**2/V**2
N2=vz*(pz+vz)+E*(-(k0-3*al**2)**2/(2*G**2*V**4)+1/(2*G**2)-2*al**2/(G**2*V**2))+az**2/V**2
N3=(pz-vz)*az+E*(-2*al*(k0-3*al**2)/(G**2*V**2)+4*al/G**2)
N4=-pz**2/2-2*pz*vz+az**2/(2*V**2)+E*(3*(k0-3*al**2)**2/(2*G**2*V**4)+5/(2*G**2)+14*al**2/(G**2*V**2)-2/G)
NN=sp.Matrix([N1,N2,N3,N4/2]); f=[ph,v,al,S]; fz=[pz,vz,az,Sz]
args=(*f,*fz,k0)
C_=sp.lambdify(args,list(NN.jacobian(f)),'numpy'); B_=sp.lambdify(args,list(NN.jacobian(fz)),'numpy'); N_=sp.lambdify(args,list(NN),'numpy')
def bg(t,Gp,Gm,K1,K2):
    """metric and A of Section 4, E=1, K=K1 d1+K2 d2 (signed); analytic in t (complex step)"""
    x=1/(1+np.exp(-t)); y=1/(1+np.exp(t))
    Ga=Gp*x**2+Gm*y**2+(4*Gp*Gm-2)*x*y
    P1=Gp**3*x**3+3*Gp**2*x**2*y+3*Gp*(3*Gp*Gm-2)*x*y**2+y**3
    P2=Gm**3*y**3+3*Gm**2*x*y**2+3*Gm*(3*Gp*Gm-2)*x**2*y+x**3
    V2=(4/Ga**2)*(y*P1*K1**2+x*P2*K2**2+6*x*y*(Gp*Gm-1)*(Gp*x**2+Gm*y**2-x*y)*K1*K2)
    A=2*np.sqrt(max(Gp*Gm-1,0))/Ga*(y*(2*Gp*x-y)*K1+x*(2*Gm*y-x)*K2)
    # orbit metric: Ga dx^2/(xy) + det(lam)/V^2 dth^2, det lam = 16xy/Ga
    E2=16*x*y/(Ga*V2); w=np.sqrt(Ga*V2)*np.sqrt(Ga)/4   # dZ/dt = sqrt(Ga xy)/sqrt(E2)
    return np.array([np.log(Ga),np.log(V2)/2,A,np.log(E2)/2]),w
def cheb(N):
    th=np.pi*np.arange(N+1)/N; x=np.cos(th); c=np.r_[2,np.ones(N-1),2]*(-1)**np.arange(N+1); X=np.tile(x,(N+1,1)).T; dX=X-X.T
    D=np.outer(c,1/c)/(dX+np.eye(N+1)); D-=np.diag(D.sum(1)); return D,x
_c={}
def eigs(Gp,Gm,K1,K2,T=24.,N=220):
    """all k with Re k > 0.15, and the residual of the background equations"""
    if N not in _c: _c[N]=cheb(N)
    D,x=_c[N]; t=T*x; D=D/T; n=N+1
    f0,w=bg(t,Gp,Gm,K1,K2); h=1e-30; ft=bg(t+1j*h,Gp,Gm,K1,K2)[0].imag/h; fZ=ft/w; k0v=-4*K1*K2
    DZ=D/w[:,None]; D2=DZ@DZ
    ar=(*f0,*fZ,k0v); one=np.ones(n)
    C=[np.broadcast_to(c*one,(n,)) for c in C_(*ar)]; B=[np.broadcast_to(c*one,(n,)) for c in B_(*ar)]
    res=np.array([D2[1:-1]@f0[i]+(N_(*ar)[i]*one)[1:-1] for i in range(4)])
    L=np.zeros((4*n,4*n))
    for i in range(4):
        L[i*n:(i+1)*n,i*n:(i+1)*n]+=D2
        for j in range(4): L[i*n:(i+1)*n,j*n:(j+1)*n]+=B[4*i+j][:,None]*DZ+np.diag(C[4*i+j])
    keep=np.concatenate([i*n+np.arange(1,N) for i in range(4)]); L=L[np.ix_(keep,keep)]
    ev=sl.eigvals(L,check_finite=False)
    k=np.sqrt(ev.astype(complex)); k=k[(k.real>.15)]
    return np.array(sorted(k,key=lambda z:z.real)),np.abs(res).max()
TT=(1.,1.1,1.25,1.5,1.75,2.,2.5,3.,4.,5.,6.,8.,10.); UU=np.linspace(-3,3,25); LR=(0.,.05,.1,.2,.35,.5,.75,1.,1.5,2.,3.)
def work(a):
    """(member, error of the coordinate zero modes, residual, other real k, other non-real k); the resolution is raised until the coordinate zero modes are right to 1e-5"""
    t,a2,rho,s=a; best=None
    for T,N in ((18.,130),(22.,200),(28.,300)):
        k,r=eigs(rho*a2,rho/a2,t,s*1.,T,N); re=[z.real for z in k if abs(z.imag)<3e-4*abs(z)]; rest=list(re); err=0
        for c in ((1/t,1.) if t<6.5 else (1.,)):
            if not rest: err=9; break
            j=int(np.argmin(np.abs(np.array(rest)-c))); err=max(err,abs(rest[j]-c)); rest.pop(j)
        if best is None or err<best[1]: best=(a,err,r,rest,[complex(z) for z in k if abs(z.imag)>=3e-4*abs(z)],N)
        if err<1e-5: break
    return best
def scan(n,s):
    from multiprocessing import get_context
    J=[(t,float(np.exp(u-.5*np.log(t))),float(np.exp(l)),s) for t in TT for u in UU for l in LR]; t0=time.time()
    with get_context('spawn').Pool(n) as P: R=P.map(work,J,chunksize=4)
    print('k0 %s 0: members %d, error of the coordinate zero modes at most %.1e'%('>' if s<0 else '<',len(R),max(r[1] for r in R))); tot=0
    for t in TT:
        Q=[r for r in R if r[0][0]==t]; rd=[r for r in Q if s<0 and t==1. and abs(r[0][1]-1)<1e-9 and r[0][2]==1.]; Q=[r for r in Q if r not in rd]
        m=max(Q,key=lambda r:max(r[3]+[0.])); c=sum(any(1<k<4.13 for k in r[3]) for r in Q); tot+=c
        print('p/q = %5.2f: %d members, %d of them with another real k in 1 < k < 4.13; largest other real k (any size) %.4f at a^2 = %.3f, rho = %.3f'%(t,len(Q),c,max(m[3]+[0.]),m[0][1],m[0][2]))
        for r in rd: print('              AdS2xS3 (p = q, a^2 = rho = 1), besides two coordinate values k = 1: k =',' '.join('%.5f'%k for k in r[3]))
    w=[(abs(z.imag),z,r[0]) for r in R for z in r[4] if z.real>.9]; print('non-real k with Re k > 0.9: %d'%len(w)+('; smallest |Im k| %.3f, k = %.3f%+.3fi at (p/q, a^2, rho) = (%.2f, %.3f, %.3f)'%(min(w,key=lambda q:q[0])[0],min(w,key=lambda q:q[0])[1].real,min(w,key=lambda q:q[0])[1].imag,*min(w,key=lambda q:q[0])[2][:3]) if w else ''))
    print('members with another real k in 1 < k < 4.13: %d  [%.0f s]'%(tot,time.time()-t0))
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='scan': scan(int(sys.argv[2]),int(sys.argv[3]) if len(sys.argv)>3 else -1); sys.exit(0)
    import zero_modes_plus as zp
    ok=True; KG=np.linspace(.2271,2.4971,228)
    for p,q,s,a2,rho in ((2,1,-1,1.3,1.2),(3,2,-1,.7,1.5),(5,3,-1,2.,1.),(2,1,1,1.2,1.),(3,1,1,.6,1.),(2,1,1,1.,1.2)):
        k,r=eigs(rho*a2,rho/a2,p,s*q,26.,240); re=np.array([z.real for z in k if abs(z.imag)<3e-4*abs(z) and .24<z.real<2.49]); z=np.array(zp.zeros(zp.Member(a2,rho,p,q,s),KG)); z=z[(z>.24)&(z<2.49)]
        d=np.abs(re-z).max() if len(re)==len(z) else 9.; good=d<2e-4; ok&=bool(good)
        print('K = %d d1 %+d d2, a^2 = %.3f, rho = %.3f: eigenvalues k = %s; largest difference to zero_modes_plus.py %.0e: %s'%(p,s*q,a2,rho,' '.join('%.5f'%u for u in re),d,'ok' if good else 'DIFFERENT'),flush=True)
    print('ALL OK' if ok else 'FAILED'); sys.exit(0 if ok else 1)
