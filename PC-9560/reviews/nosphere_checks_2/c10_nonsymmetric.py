"""c10: second variation without symmetry, both types on one surface. Flat space, S = parallel round cylinders of radius rho around the lines (0,0,*) and (0,b,*) (example E3 of c3, period l in the third direction).
Sigma = flat strip from A (angle t1 on the first circle, type +, price lambda, f=1 clockwise of A) to B (angle t2 on the second circle, type -, price mu, f=-1 clockwise of B).
Deformations with normal speed phi(s,eta) depending on both variables. Prediction (4.7): Q(phi) = int |grad phi|^2 + (1/rho)[ int_+ phi^2/sin(gamma) + int_- phi^2/sin(gamma_-) ]   (K=R=A=0, k_g=0)."""
import numpy as np, sys
from scipy.optimize import fsolve
rng=np.random.default_rng(3); ok=True
xs,ws=np.polynomial.legendre.leggauss(24); xs=(xs+1)/2; ws=ws/2; M=48
for trial in range(8):
    b=rng.uniform(3,6); rho=1.0; l=rng.uniform(2,6); lam,mu=rng.uniform(.1,.9,2)
    pt=lambda t:rho*np.array([np.cos(t),np.sin(t)])
    # strip direction d; stationarity: cos(gamma)=-lam inside f=1, i.e. d.cw(A) = -lam ; at B: d.(ccw direction at B) = -mu ... solved from P(t1,t2)=|A-B|+lam rho t1+mu rho t2
    P2=lambda t1,t2: np.hypot(*(pt(t1)-pt(t2)-np.array([0,b])))+lam*rho*t1+mu*rho*t2
    e=1e-6; g=lambda t:[(P2(t[0]+e,t[1])-P2(t[0]-e,t[1]))/(2*e),(P2(t[0],t[1]+e)-P2(t[0],t[1]-e))/(2*e)]
    t1,t2=fsolve(g,[np.pi/2-lam,-np.pi/2-mu],xtol=1e-12)
    if max(abs(np.array(g([t1,t2]))))>1e-7: continue
    A=pt(t1); B=pt(t2)+np.array([0,b]); L=np.hypot(*(B-A)); d=(B-A)/L; N=np.array([d[1],-d[0]])      # N = direction of increasing x for d ~ e_y : from f_hat=0 (left) to f_hat=1 (right)
    eta=np.arange(M)*l/M; k=2*np.pi/l
    c=rng.normal(size=6)*.6
    psi=lambda s:(c[0]+c[1]*np.cos(k*eta)[None]+c[2]*np.sin(2*k*eta)[None])+s[:,None]*(c[3]+c[4]*np.sin(k*eta)[None])+(s*(1-s))[:,None]*c[5]*np.cos(k*eta)[None]
    s_all=np.concatenate([[0],xs,[1]]); ph=psi(s_all)
    tA=np.array([-np.sin(t1),np.cos(t1)]); tB=np.array([-np.sin(t2),np.cos(t2)])
    a1=ph[0]/(rho*(tA@N)); a2=ph[-1]/(rho*(tB@N))              # angular speeds giving normal speed phi at the ends
    def Pt(tau):
        T1=t1+tau*a1; T2=t2+tau*a2; PA=np.stack([rho*np.cos(T1),rho*np.sin(T1)]); PB=np.stack([rho*np.cos(T2),rho*np.sin(T2)+b])
        A0=A[:,None]; B0=B[:,None]
        X=A0[:,None]*(1-s_all)[None,:,None]+B0[:,None]*s_all[None,:,None]+tau*N[:,None,None]*ph[None]
        eA=PA-X[:,0]; eB=PB-X[:,-1]; X=X+eA[:,None]*((1-s_all)**2)[None,:,None]+eB[:,None]*(s_all**2)[None,:,None]
        n=len(s_all); xx=s_all; w=np.array([np.prod(xx[i]-np.delete(xx,i)) for i in range(n)]); D=(w[:,None]/w[None])/(xx[:,None]-xx[None]+np.eye(n)); np.fill_diagonal(D,0); np.fill_diagonal(D,-D.sum(1))
        Xs=np.einsum('ij,ajk->aik',D,X); F=np.fft.fft(X,axis=2); q=np.fft.fftfreq(M,1/M)*k*1j; Xe=np.real(np.fft.ifft(F*q,axis=2))
        # tangent vectors (Xs,0), (Xe,1)
        cr=Xs[0]*Xe[1]-Xs[1]*Xe[0]; dens=np.sqrt(Xs[0]**2+Xs[1]**2+cr**2)
        return np.sum(ws[:,None]*dens[1:-1])*l/M+lam*rho*np.sum(T1)*l/M+mu*rho*np.sum(T2)*l/M, rho*np.sum(T1)*l/M, rho*np.sum(T2)*l/M
    h=2e-3; v={i:Pt(i*h) for i in (-2,-1,0,1,2)}
    d1=(8*(v[1][0]-v[-1][0])-(v[2][0]-v[-2][0]))/(12*h); d2=(-v[2][0]+16*v[1][0]-30*v[0][0]+16*v[-1][0]-v[-2][0])/(12*h*h)
    sp=(v[1][1]-v[-1][1])/(2*h); sm=(v[1][2]-v[-1][2])/(2*h); sg,sm_=np.sqrt(1-lam**2),np.sqrt(1-mu**2)
    n=len(s_all); w=np.array([np.prod(s_all[i]-np.delete(s_all,i)) for i in range(n)]); D=(w[:,None]/w[None])/(s_all[:,None]-s_all[None]+np.eye(n)); np.fill_diagonal(D,0); np.fill_diagonal(D,-D.sum(1))
    ps=D@ph/L; pe=np.real(np.fft.ifft(np.fft.fft(ph,axis=1)*np.fft.fftfreq(M,1/M)*k*1j,axis=1))
    Q=np.sum(ws[:,None]*(ps**2+pe**2)[1:-1])*L*l/M+(np.sum(ph[0]**2)/sg+np.sum(ph[-1]**2)/sm_)*l/M/rho
    e_sp=-np.sum(ph[0])*l/M/sg; e_sm=np.sum(ph[-1])*l/M/sm_          # signs of the text: N points to the larger values of f_hat
    good=abs(d1)<1e-6 and abs(d2-Q)<1e-5*max(1,abs(Q)) and abs(sp-e_sp)<1e-6 and abs(sm-e_sm)<1e-6; ok&=good
    print(f"lam={lam:.3f} mu={mu:.3f}: P'={d1:+.1e} P''={d2:.6f} Q={Q:.6f}  ds+={sp:+.6f} ({e_sp:+.6f}) ds-={sm:+.6f} ({e_sm:+.6f}) {'ok' if good else 'FAIL'}")
print('ALL OK' if ok else 'FAILURES'); sys.exit(0 if ok else 1)
