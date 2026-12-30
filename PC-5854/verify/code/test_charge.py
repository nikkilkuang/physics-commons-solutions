"""Theorem B(c), m = 0, s = -1, in the independent time evolution (evolve.py): conservation of
 Q = int_{S^2} (4 d_x phi + (6+2i cos) phi - (4-sin^2) T phi) sin(theta) dsigma on H+, phi = Psi_-/r, d_x at fixed t~*,
and the limit of int (kappa^2/Sigma) (nabla_3 (r alphabar))(e1 - i e2) sin(theta) dsigma  ->  -(sqrt2/4) Q.
In evolve.py the time is tau_e = t~* + const + delta(x) near H+, delta'(0) = -5, so d_x|_{t~*} = d_x|_{tau_e} - 5 T at x = 0.
usage: test_charge.py N Nl data kmax"""
import sys
from evolve import *
from scipy.special import eval_jacobi
N,Nl=int(sys.argv[1]),int(sys.argv[2]); kind=sys.argv[3]; kmax=int(sys.argv[4]); s,m=-1,0
P=build(s,m,N,Nl); X,D,n,ell=P['X'],P['D'],P['n'],P['ell']; c,w=np.polynomial.legendre.leggauss(Nl+6); sn=np.sqrt(1-c*c)
Y=np.array([ (lambda y: y/np.sqrt(2*np.pi*(w*y*y).sum()))(np.sqrt((1-c)/2)**1*np.sqrt((1+c)/2)**1*eval_jacobi(int(l-1),1,1,c)) for l in ell])
U0=data(P,kind); U0=U0.reshape(2,n,Nl); U0[0,:,1]=0.7*U0[0,:,0]; U0[0,:,2]=-0.4j*U0[0,:,0]; U0=U0.reshape(-1)          # several angular levels
I2=lambda f: 2*np.pi*(w*f).sum(); E=powers(P['L'],1.0,0)[0]; q0=None
def report(tau,U):
    global q0
    psi,pt=U.reshape(2,n,Nl); f,ft,fx=[a@Y for a in (psi[0],pt[0],(D@psi)[0])]            # at x = 0: dX/dx = 1, r = 1
    phi=f; Tphi=ft; dphi=fx-f-5*ft                                                      # d_x(Psi/r) at fixed t~*
    Q=I2((4*dphi+(6+2j*c)*phi-(4-sn**2)*Tphi)*sn); q0=Q if q0 is None else q0
    # nabla_3 of the one-form component Z = sqrt2 (Sigma/kappa^2) r phi, e3 = T - d_x (fixed t~*), connection +i w 2cos/Sigma, w = -1
    g=lambda x: np.sqrt(2)*((1+x)+1j*c)/((1+x)-1j*c)*(1+x); h=1e-5; gp=(g(h)-g(-h))/(2*h)
    n3=g(0)*Tphi-(gp*phi+g(0)*dphi)-1j*2*c/(1+c*c)*g(0)*phi; lim=I2((1-1j*c)**2/(1+c*c)*n3*sn)
    print('%7.1f   Q=%+.10f%+.10fi  |Q/Q0-1|=%.1e   |phi|_H=%.3e   integral of nabla_3: %+.6f%+.6fi   -(sqrt2/4)Q: %+.6f%+.6fi'%(tau,Q.real,Q.imag,abs(Q/q0-1),np.sqrt(I2(abs(phi)**2)),lim.real,lim.imag,(-np.sqrt(2)/4*Q).real,(-np.sqrt(2)/4*Q).imag),flush=True)
report(0,U0); U=E@U0; report(1,U)
for k in range(1,kmax+1): E=E@E; report(2.0**k,E@U0)
