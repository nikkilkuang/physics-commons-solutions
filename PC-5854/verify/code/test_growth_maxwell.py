"""Theorem B(b), end-to-end test with actual Maxwell data, m > 0 (numerical support only).
Data: the self-dual field whose pull-back to the leaf t~* = v - r + const is d eta, eta = g(x)(1+cos/2) W^(m-1) dW, W = sin(theta) e^{i phi~*},
g = exp(-((X-1/4)/0.05)^2), X = x/(1+x): below 2e-11 outside 0 < x < 1.  Three independent numbers are compared:
 (A) I_0 by its definition (11.3), from the Cauchy data (Psi_-, T Psi_-) of this field;
 (B) I_0 = +-int_{Sigma_0} A_V ^ d eta, the explicit functional of Section 11.4 with the form A_V of (11.8) (the sign depends on the orientation only);
 (C) the ratio a(tau)/(e^{-i m tau/2} tau^{1/2-im} P(log tau)), a = <S_*,Psi_-(tau,r+,.)>, in the time evolution (evolve.py): (1.7) says that it tends to I_0;
     2q(2T)-q(T) removes a 1/tau correction.
usage: test_growth_maxwell.py m N Nl kmax      (resolution limits tau to about N^2/40)"""
import sys, mpmath as mp, maxwell_data as md
from evolve import *
from scipy.special import eval_jacobi
s=-1; m,N,Nl,kmax=[int(v) for v in sys.argv[1:5]]; ws=m/2; i=mp.mpc(0,1); md.slices(); x,c=md.x,md.c; sn=sp.sqrt(1-c*c)
et=-(1+c/2)*c*sn**(m-2); ep=sp.I*(1+c/2)*sn**m                                             # eta = g (et dc + ep dphi~*) e^{i m phi~*}
Xs=x/(1+x); gs=sp.exp(-((Xs-sp.Rational(1,4))*20)**2); cut=[sp.lambdify(x,sp.diff(gs,x,k),'numpy') for k in range(3)]; cutf=lambda v:[q(v) for q in cut]
fields=md.cauchy(et,ep,m,cutf); cg,w=np.polynomial.legendre.leggauss(40); sg=np.sqrt(1-cg*cg)
P=build(s,m,N,Nl); X,Dm,n,ell,C,S2=P['X'],P['D'],P['n'],P['ell'],P['C'],P['S2']
def harmonics(l):
    """spin -1 harmonic (azimuthal number m, positive leading coefficient), norm 1 in L^2(S^2), and its theta-derivative at the Gauss nodes"""
    a,b,k=m-1,m+1,int(l-m); pre=((1-cg)/2)**(a/2)*((1+cg)/2)**(b/2); y=pre*eval_jacobi(k,a,b,cg); dy=y*(-(a/2)/(1-cg)+(b/2)/(1+cg))+(pre*(k+a+b+1)/2*eval_jacobi(k-1,a+1,b+1,cg) if k else 0)
    q=np.sqrt(2*np.pi*(w*y*y).sum()); return y/q,-sg*dy/q
HY=[harmonics(l) for l in ell]; Y=np.array([q[0] for q in HY]); Yt=np.array([q[1] for q in HY])
A_=np.diag((ell+.5)**2)+ws*ws*S2+2*s*ws*C-2*m*ws*np.eye(Nl); e_,V_=np.linalg.eigh(A_); lam,Sv=e_[0],V_[:,0]*np.sign(V_[0,0]); nu=mp.sqrt(m*m-mp.mpf(float(lam)))
def AB(e,g_): k_=i*m-e*s; return mp.power(-2*i,mp.mpf(1)/2+g_*i*nu-k_)*mp.gamma(-2*g_*i*nu)/mp.gamma(mp.mpf(1)/2-g_*i*nu-k_)
AL,AR,BL,BR=AB(-1,1),AB(1,1),AB(-1,-1),AB(1,-1); bb=BL*BR/(AL*AR); al=lambda k:mp.mpf(3)/2-i*m+i*nu*(2*k+1)
cn=[bb**k*mp.power(mp.mpf(m)/2,-i*nu*(2*k+1))*mp.power(2,-al(k))*mp.exp(-i*mp.pi*al(k)/2)/mp.gamma(al(k))/(2*i*nu*AL*AR) for k in range(40)]; Pf=lambda t:sum(q*mp.exp(i*nu*(2*k+1)*t) for k,q in enumerate(cn))
kap=mp.mpc(-s,m); HR=lambda v:mp.power(-2j,-kap)*mp.mpf(ws*v)**mp.mpf(-0.5)*mp.whitw(kap,mp.mpc(0,nu),-2j*mp.mpf(ws)*v)
# Cauchy data on the grid
I=np.where((X<=.5)&(X>0))[0]; xv=X[I]/(1-X[I]); a,b=np.meshgrid(xv,cg,indexing='ij'); f,Tf=fields(a.ravel(),b.ravel()); f=f[:,1].reshape(len(I),40); Tf=Tf[:,1].reshape(len(I),40)
pr=lambda F:2*np.pi*(F*w)@Y.T; U0=np.zeros((2,n,Nl),complex); U0[0,I]=pr(f)*(1+xv)[:,None]; U0[1,I]=pr(Tf)*(1+xv)[:,None]
print('m=%d N=%d Nl=%d  nu=%s  angular truncation error (L2, relative) of Psi, T Psi: %.1e %.1e'%(m,N,Nl,mp.nstr(nu,6),np.sqrt((abs(pr(f)@Y-f)**2*w).sum()/(abs(f)**2*w).sum()),np.sqrt((abs(pr(Tf)@Y-Tf)**2*w).sum()/(abs(Tf)**2*w).sum())),flush=True)
# (A)
tt,tX,XX,t1,X1,one=[g(X) for g in md.evolve.coefficients(s,m)[0]]
F=(-1j*ws)*(tt[:,None]*U0[0]+U0[0]@S2)+tt[:,None]*U0[1]+U0[1]@S2+tX[:,None]*(Dm@U0[0])+t1[:,None]*U0[0]-2j*s*(U0[0]@C); y=np.log(xv); h=2*y-2/xv
g_=(clencurt(N)[I]/(X[I]*(1-X[I])))*xv**(.5-s)/(1+xv)*np.exp(-1j*m/xv-1j*ws*h)*(F@Sv)[I]
IA=sum(complex(HR(mp.mpf(v)))*q for v,q in zip(xv,g_) if abs(q)>1e-13); print('(A) I_0 from (11.3)                 : %+.8f %+.8fi'%(IA.real,IA.imag),flush=True)
# (B)
zg,wz=np.polynomial.legendre.leggauss(70); Xg=.25+.25*zg; xg=Xg/(1-Xg); jac=.25*wz/(1-Xg)**2; keep=np.exp(-((Xg-.25)/.05)**2)>1e-13; xg,jac=xg[keep],jac[keep]
H0=np.array([complex(HR(mp.mpf(v))) for v in xg]); H1=np.array([complex(mp.diff(HR,mp.mpf(v))) for v in xg]); xx,cc=np.meshgrid(xg,cg,indexing='ij'); s_=np.sqrt(1-cc*cc)
S0=(Sv@Y)[None,:]; S1=(Sv@Yt)[None,:]; r=1+xx; De=xx*xx; Sg=r*r+cc*cc; ka=r-1j*cc; ph=np.exp(-1j*m*np.log(xx)); H0,H1=H0[:,None],H1[:,None]
wt=np.sqrt(xx)/ka*ph*H0*S0; mb=np.sqrt(xx)/ka*ph*H0*(S1-m/s_*S0+s_*ws*S0+cc/s_*S0-1j*s_/ka*S0)                                                  # w~, (mb + cot) w~
nn=(1j*ws*(r*r+1)-1j*m)*wt-De*ph*S0*(-np.sqrt(xx)/ka**2*H0+(.5/np.sqrt(xx)*H0+np.sqrt(xx)*H1)/ka)                                                    # nn w~
Pc=-2*np.sqrt(2)*1j*ka**2/De*mb; Qc=2j*ka**3/(Sg*De)*nn; Ax=Pc*De/(2*Sg)-Qc*1j*s_/(np.sqrt(2)*ka); Ac=Qc*Sg/(np.sqrt(2)*ka*s_); Ap=-Pc*De*s_**2/(2*Sg)+Qc*1j*(r*r+1)*s_/(np.sqrt(2)*ka)
E=[md.numeric(q)(xx.ravel(),cc.ravel(),cutf(xx.ravel())).reshape(xx.shape) for q in md.two_form(et,ep,m)]; IB=((Ax*E[2]-Ac*E[1]+Ap*E[0])*jac[:,None]*w[None,:]).sum()*2*np.pi
print('(B) I_0 = int_{Sigma_0} A_V ^ d eta  : %+.8f %+.8fi    ratio to (A): %+.8f %+.8fi'%(IB.real,IB.imag,(IB/IA).real,(IB/IA).imag),flush=True)
# (C)
E1=powers(P['L'],1.0,0)[0]; old=None; print('(C)  tau    |a| tau^-1/2     ratio q = a/(formula with I_0 = 1)        2q(tau)-q(tau/2)          relative difference to (A)')
for k in range(1,kmax+1):
    E1=E1@E1; tau=2.0**k; a_=complex(Sv@(E1 @ U0.reshape(-1)).reshape(2,n,Nl)[0,0]); q=complex(mp.mpc(a_)/(mp.exp(-i*m*tau/2)*mp.power(tau,mp.mpf(1)/2-i*m)*Pf(mp.log(tau))))
    if k>=5: e=2*q-old; print('  %6.0f   %.6e   %+.6f %+.6fi          %+.6f %+.6fi        %.1e'%(tau,abs(a_)*tau**-.5,q.real,q.imag,e.real,e.imag,abs(e/IA-1)),flush=True)
    old=q
