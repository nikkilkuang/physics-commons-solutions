"""Theorem B(c), end-to-end test of the explicit data (12.2) in the independent time evolution (evolve.py); numerical support only.
On Sigma_0 the closed 2-form d(chi eta), chi = 1 for x <= x1 and 0 for x >= 1 (any x1 in (0,1) will do; 1/2 in the text; small x1 is easier to resolve), eta = (x^2/sqrt2){(1/2) sin (1+i cos) dtheta + i sin^2/(1-i cos) dphi~*}, fixes the
self-dual field; phi = Psi_-/r and T phi (from dF = 0) are computed on Sigma_0, expanded in spin -1 harmonics and evolved.
Expected: Q = 32 pi/3 at all times, |phi|_H -> 0, and the integral of nabla_3 tends to -(sqrt2/4) Q = -(8 sqrt2/3) pi.
Slices: those of evolve.py with the height function changed by a smooth cut-off, so that they are t~* = v - r + const for x <= 1 (support of the data).
First table: Q on Sigma_0 from the data alone, for increasing resolution (the x-derivative at x = 0 is a spectral one).
usage: test_charge_data.py N Nl kmax x1"""
import sys, maxwell_data as md
from evolve import *
from scipy.special import eval_jacobi
N,Nl,kmax=[int(v) for v in sys.argv[1:4]]; x1=float(sys.argv[4]); s,m=-1,0; md.slices()
x,c,J,rt2=md.x,md.c,md.J,md.rt2; et=-x*x/(2*rt2)*(1+J*c); ep=x*x/rt2*J*(1-c*c)/(1-J*c)             # eta of (12.2) = et dc + ep dphi~*
def cut(xv): g=md.step((xv-x1)/(1-x1)); return g[0],g[1]/(1-x1),g[2]/(1-x1)**2
fields=md.cauchy(et,ep,m,cut)
cg,w=np.polynomial.legendre.leggauss(40); sg=np.sqrt(1-cg*cg); Q0=32*np.pi/3; row=[]
for n_ in (100,200,300,400,600):
    X,Dm=cheb(n_); I=np.where(X<=.5)[0]; a,b=np.meshgrid(X[I]/(1-X[I]),cg,indexing='ij'); F,TF=fields(a.ravel(),b.ravel()); F=F[:,1].reshape(len(I),40); d=Dm[0,I]@F
    row.append('%d: %.7f'%(n_,(2*np.pi*(w*sg*(4*d+(6+2j*cg)*F[0]-(4-sg**2)*TF[:40,1])).sum()/Q0).real))
print('Q/(32 pi/3) on Sigma_0 with N nodes:  '+'   '.join(row),flush=True)
P=build(s,m,N,Nl); X,Dm,n,ell=P['X'],P['D'],P['n'],P['ell']
Y=np.array([(lambda y:y/np.sqrt(2*np.pi*(w*y*y).sum()))(sg/2*eval_jacobi(int(l-1),1,1,cg)) for l in ell])
I=np.where(X<=.5)[0]; xv=X[I]/(1-X[I]); a,b=np.meshgrid(xv,cg,indexing='ij'); f,Tf=fields(a.ravel(),b.ravel()); f=f.reshape(len(I),40,3); Tf=Tf.reshape(len(I),40,3)
print('at x = 0: max |phi|, |T phi|, |T upsilon|, |T A| = %.1e %.1e %.1e %.1e'%(abs(f[0,:,1]).max(),abs(Tf[0,:,1]).max(),abs(Tf[0,:,0]).max(),abs(Tf[0,:,2]).max()))
pr=lambda F:2*np.pi*(F*w)@Y.T; U0=np.zeros((2,n,Nl),complex); U0[0,I]=pr(f[:,:,1])*(1+xv)[:,None]; U0[1,I]=pr(Tf[:,:,1])*(1+xv)[:,None]
rest=np.sqrt(2*np.pi*((abs(pr(f[:,:,1])@Y-f[:,:,1])**2)*w).sum(axis=1).max()); print('angular truncation error of phi (L2, largest over x): %.1e;  angular coefficients of phi at x = 1/4: %s'%(rest,np.array2string(abs(pr(f[np.argmin(abs(xv-.25))][None,:,1])[0]),precision=4,suppress_small=True)))
I2=lambda q:2*np.pi*(w*q).sum(); E=powers(P['L'],1.0,0)[0]
def report(tau,U):
    psi,pt=U.reshape(2,n,Nl); phi,Tphi,fx=[q@Y for q in (psi[0],pt[0],(Dm@psi)[0])]; dphi=fx-phi        # x = 0: r = 1, dX/dx = 1, d_x at fixed t~*
    Q=I2((4*dphi+(6+2j*cg)*phi-(4-sg**2)*Tphi)*sg); g=lambda x:np.sqrt(2)*((1+x)+1j*cg)/((1+x)-1j*cg)*(1+x); h=1e-5; gp=(g(h)-g(-h))/(2*h)
    n3=g(0)*Tphi-(gp*phi+g(0)*dphi)-1j*2*cg/(1+cg*cg)*g(0)*phi; lim=I2((1-1j*cg)**2/(1+cg*cg)*n3*sg)
    print('%7.0f   Q/(32 pi/3) = %.9f%+.1ei   |phi|_H = %.3e   integral of nabla_3 = %+.5f%+.5fi   expected limit %+.5f'%(tau,(Q/Q0).real,(Q/Q0).imag,np.sqrt(I2(abs(phi)**2)),lim.real,lim.imag,-np.sqrt(2)/4*Q0),flush=True)
report(0,U0.reshape(-1)); report(1,E @ U0.reshape(-1))
for k in range(1,kmax+1): E=E@E; report(2.0**k,E @ U0.reshape(-1))
