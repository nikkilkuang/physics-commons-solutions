"""Integral identities of Section 6, evaluated on the rotating solution of axisym_system.py (C=6, J=5, Q=0 and C=9, J=3, Q=3):
 (a) identity (6.3) with zeta=1;  (b) flux identity: int_{r=R} S/W dA = int_Sigma S/W dA - int_{B_R} (right side of (3.6)) dV;
 (c) capacity of the slit: 8*rho_slit <= int |grad(f/T)|^2 dx = T^-2 int Y f_1^2/C_S dV  (Lemma 6.4 with t_*=0 and without the second function).
usage: python3 check_section6.py [1|2]   (first or second data set; both if omitted)      Runtime: about 25 s for each data set."""
import sys, os, io; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from axisym_system import *
def test(C,J,Q,Ts,delta=.02,gam=8.,kap=1e-4,R=40.):
    for T in Ts:
        s,f,U,T1=run(C,J,Q,.02,delta,gam,kap,R,80,10,[T],out=io.StringIO()); pi=np.pi
        c,ph,b,r,sn=s.c,s.phi,s.b,s.r_,s.sn; fx,ft=s.Dx @ f,f @ s.De.T; Ux,Ut=s.Dx @ U,U @ s.De.T; Y=np.exp(U); y=(Y/s.de)**s.g; N=s.de*(1+y)**(1/s.g); w=y/(1+y)
        S=N*np.sqrt((fx**2+ft**2)/ph); Cs=np.sqrt(1+S*S); W=np.sqrt(1+S*S/c); k=c/(c+S*S); wt=lambda F:4*pi*(s.wx @ ((F*ph*b/sn) @ s.wt)); cir=lambda F,i:4*pi*((F*b[i]*np.sqrt(ph[i])/sn[0]) @ s.wt)
        SU1=N*(fx*Ux+ft*Ut)/ph; Sn1=w*SU1; KK=s.psi**-10*C*r**-5*(2*fx*fx-ft*ft); oK=N*N/(c+S*S)*KK        # S*U_1, S*n_1, (1-k)K_11
        lhs=wt(Y*S*S/W); rhs=cir(T*Y[0]*N[0]*S[0]/W[0],0)-wt(f*Y*N/W*(SU1+(1-k)*Sn1))-wt(f*Y*N*Cs/W*(s.ka*f-oK))
        fl=cir(S[-1]/W[-1],-1); fr=cir(S[0]/W[0],0)-wt(Cs/W*(s.ka*f-oK)-k*Sn1/W)
        tip=((Y[0]*b[0]/sn[0]) @ s.Ei.T) @ np.cos(np.arange(s.nt)*pi); cap=wt(Y*(fx**2+ft**2)/ph/Cs)/T**2
        print(f'C={C} J={J} Q={Q} T={T}: (6.3) lhs={lhs:.8f} rhs={rhs:.8f} | flux lhs={fl:.8f} rhs={fr:.8f} | 8*slit={8*tip:.5f} <= {cap:.5f}: {8*tip<=cap}',flush=True)
which=sys.argv[1:] or ['1','2']
if '1' in which: test(6.,5.,0.,[8.,32.,100.])
if '2' in which: test(9.,3.,3.,[8.,32.,100.])
