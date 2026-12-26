"""Section 11.5, evaluated on the rotating solution of axisym_system.py (C=6, J=5, Q=0 and C=9, J=3, Q=3):
 (a) flux identity (11.10) with smooth functions F(f)=(f/T)^4 and theta=rho^2/(rho^2+a^2) instead of F_1, theta_j;
 (b) inequality (11.12): int_sigma rho H^+ dl <= delta'' int_sigma H^+ dl + (D A)^(1/2) with the piecewise linear F_1 and Theta=(rho-delta'')^+;
 (c) A = int_{f>T-1} |grad rho|^2 dA and int rho H^+ dl tend to 0 as T grows, X_0 stays bounded (and D <= C(1/delta+M) X_0).
usage: python3 check_boundary_term.py [1|2]     Runtime: about 30 s for each data set."""
import sys, os, io; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from axisym_system import *
def test(C,J,Q,Ts,delta=.02,gam=8.,kap=1e-4,R=40.):
    for T in Ts:
        s,f,U,T1=run(C,J,Q,.02,delta,gam,kap,R,80,10,[T],out=io.StringIO())
        c,ph,b,sn=s.c,s.phi,s.b,s.sn; fx,ft=s.Dx @ f,f @ s.De.T; Ux,Ut=s.Dx @ U,U @ s.De.T; Y=np.exp(U); y=(Y/s.de)**s.g; N=s.de*(1+y)**(1/s.g); w=y/(1+y)
        S=N*np.sqrt((fx**2+ft**2)/ph); Cs=np.sqrt(1+S*S); W=np.sqrt(1+S*S/c); k=c/(c+S*S); rho=Y*b; rx,rt=rho*(Ux+s.bx),rho*(Ut+s.bt)
        area=lambda F:2*(s.wx @ ((F*ph/sn) @ s.wt)); line=lambda F:2*((F*np.sqrt(ph[0])/sn[0]) @ s.wt)      # int dA_q over the orbit surface, int dl over sigma
        e1=lambda gx,gt:N*(fx*gx+ft*gt)/ph                                                             # S*e_1(g)
        KK=s.psi**-10*C*s.r_**-5*(2*fx*fx-ft*ft); oK=N*N/(c+S*S)*KK                                    # (1-k)K_11
        # (a) smooth test functions
        for a in (.3,1.):
            F=(f/T)**4; Fp=4*f**3/T**4; th=rho**2/(rho**2+a*a); thp=2*rho*a*a/(rho**2+a*a)**2
            lhs=area(S*S/(N*W)*Fp*th); hf=Cs/W*(s.ka*f-oK)-k*w*e1(Ux,Ut)/W
            rhs=line((th*S/W)[0])-area(F*thp*e1(rx,rt)/W)+area(F*th*(e1(rx,rt)/rho-e1(Ux,Ut))/W)-area(F*th*hf)
            print(f'C={C} J={J} Q={Q} T={T} a={a}: flux lhs={lhs:.8f} rhs={rhs:.8f}',end=' | ' if a<1 else '\n')
        # (b) interpolate to a fine grid
        kk=np.arange(s.nt); n=900; tf=(np.arange(240)+.5)*np.pi/480; ce=np.cos(2*kk*tf[:,None]) @ s.Ei
        xf=np.log(R)*((np.arange(n)+.5)/n)**2; wxf=np.log(R)*2*((np.arange(n)+.5)/n)/n; wd=(-1.)**np.arange(s.nx+1); wd[0]*=.5; wd[-1]*=.5
        M=wd/(xf[:,None]-s.x[None,:]); M/=M.sum(1)[:,None]; ip=lambda F:M @ F @ ce.T
        ff,Uf,Nf,phf,Cf=map(ip,(f,U,N,ph,Cs)); fxf,ftf=ip(fx),(np.gradient(ff,tf,axis=1,edge_order=2)); lb=ip(np.log(b/sn)); rf=np.exp(Uf+lb)*np.sin(tf)
        rxf=rf*ip(Ux+s.bx); rtf=np.gradient(rf,tf,axis=1,edge_order=2); q=Nf**2/(Cf*phf)
        dens=lambda zx,zt:(Cf-q*fxf**2)*zx**2-2*q*fxf*ftf*zx*zt+(Cf-q*ftf**2)*zt**2; integ=lambda F:2*(wxf @ F).sum()*(tf[1]-tf[0])
        H=((2+4*s.lx[0])/np.sqrt(ph[0])) @ ce.T; sq=np.sqrt(ph[0]) @ ce.T; Hp=np.maximum(H,0)*sq; dt=tf[1]-tf[0]; Ws=-(np.cumsum(Hp[::-1])[::-1]-Hp/2)*dt   # W_sigma minus its value at the equator
        r0=np.exp(Uf[0]+lb[0])*np.sin(tf); g=M @ np.exp(U+np.log(b/sn)) @ ce.T; r_sig=((Y[0]*b[0]/sn[0]) @ ce.T)*np.sin(tf); lhs=2*(r_sig*Hp).sum()*dt; tip=r_sig.max()
        cut=np.clip(2-np.exp(xf),0,1)[:,None]; F1=np.clip(ff-T+1,0,1); G=F1*cut*Ws; dF=((ff>T-1)&(ff<T))*1.
        Gx=dF*fxf*cut*Ws+F1*np.where((np.exp(xf)<2)[:,None],-np.exp(xf)[:,None],0)*Ws; Gt=dF*ftf*cut*Ws+F1*cut*Hp
        A=integ((ff>T-1)*dens(rxf,rtf)); eta=.1; d2=eta*tip; D=integ((rf>d2)*dens(Gx,Gt)); X0=integ((rf>d2)*dF*phf*ip(S*S/(N*W)))
        rh=d2*2*Hp.sum()*dt+np.sqrt(A*D)
        print(f'     max rho on sigma={tip:.5f}; int rho H+ dl={lhs:.6f} <= {rh:.6f}: {lhs<=rh}; A={A:.3e} D={D:.4f} X_0={X0:.4f}',flush=True)
which=sys.argv[1:] or ['1','2']
if '1' in which: test(6.,5.,0.,[8.,32.,100.])
if '2' in which: test(9.,3.,3.,[8.,32.,100.])
