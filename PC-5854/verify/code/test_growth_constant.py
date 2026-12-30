"""Absolute constant in Theorem B(b), m > 0, s = -1 (test_growth.py only tests that the ratio field/formula is constant in time).
 (1) I_0 from the initial data by its definition (11.3), w_* = m/2, H_R = (-2i)^(-kap) t^(-1/2) W_{kap, i nu}(-2it), t = w_* x, kap = i m - s
     (PC-980, Lemma B2(a)). The source of the data (Psi,d_tau Psi)=(Psi_0,0), projected on S_*, is P f with
     f = -i w (tt+sin^2) Psi_0 + tX d_X Psi_0 + (t1-2is cos) Psi_0,  P = r^-1 x^(1/2-s) exp(-im/x-iwh)  (coefficients tt,tX,t1 and h(x): evolve.py).
     (1a) I_0 = int H_R P f dy with the contour turned to x = 1+i xi for |x| > 1, where the integrand decays like exp(-2 w_* xi);
     (1b) I_0 = int H_R g dy, g = (1-chi_I) P f-[d_y^2,chi_I] u_I on the real axis, as printed in (11.3); u_I = P_I psi_I, psi_I(z=0)=0.
 (2) (11.2), (11.5) at w = m/2+d/2, d = +-1e-1..+-1e-5: H_L, H_R by integrating the radial ODE from their expansions at the two ends;
     printed: Wr/W_0 (must tend to 1), |int H_R P f dy - I_0|/|d| (Lemma 11.1: bounded) and psi_*(w)/G(d) (must tend to I_0 of (1)), for both signs of d.
     Three simplifications: psi_* contains the level l_0 only (the other levels are O(|d|) relative to it); int H_R P f dy is computed instead of int H_R g_1 dy
     (they are equal: the boundary term at x -> 0 is O(x)); the integral starts at x = e^-9, so for |d| <= 1e-4 the part x < |d|, of size |d|^(3/2), is not sampled.
 (3) if a log file of test_growth.py is given: 2 q(2T)-q(T) for the last ratios q (removes a 1/tau correction), to compare with I_0.
 usage: test_growth_constant.py m data [log file of test_growth.py for the same m, data]     data: gauss, horizon (reaches H+), both (reaches H+ and scri+)"""
import sys, re, mpmath as mp
from scipy.integrate import solve_ivp
from evolve import *
s=-1; m=int(sys.argv[1]); kind=sys.argv[2]; Nl=3; ws=m/2; i=mp.mpc(0,1)
def level(w,n=Nl):
    L,C=cosmatrix(s,m,n+2); S2=(np.eye(n+2)-C@C)[:n,:n]; A=np.diag((L[:n]+.5)**2)+w*w*S2+2*s*w*C[:n,:n]-2*m*w*np.eye(n)
    e,V=np.linalg.eigh(A); return e[0],V[:,0]
lam0,S0=level(ws); nu=mp.sqrt(m*m-mp.mpf(float(lam0)))
def AB(e,sg): ka=i*m-e*s; return mp.power(-2*i,mp.mpf(1)/2+sg*i*nu-ka)*mp.gamma(-2*sg*i*nu)/mp.gamma(mp.mpf(1)/2-sg*i*nu-ka)
AL,AR,BL,BR=AB(-1,1),AB(1,1),AB(-1,-1),AB(1,-1)
def W0(ld): LL=mp.log(mp.mpf(m)/2)+ld; return 2*i*nu*(AL*AR*mp.exp(i*nu*LL)-BL*BR*mp.exp(-i*nu*LL))
fs,_=coefficients(s,m); L,C=cosmatrix(s,m,Nl); _,C2=cosmatrix(s,m,Nl+1); S2=np.eye(Nl)-(C2@C2)[:Nl,:Nl]
prof={'gauss':(lambda X:np.exp(-((X-.5)/.12)**2),lambda X:-2*(X-.5)/.12**2*np.exp(-((X-.5)/.12)**2)),
      'horizon':(lambda X:np.exp(-(X/.25)**2),lambda X:-2*X/.0625*np.exp(-(X/.25)**2)),'both':(lambda X:1-X/2,lambda X:-.5+0*X)}[kind]
def fstar(w,Sv,x):                                                   # f projected on Sv, at real or complex x
    X=x/(1+x); tt,tX,XX,t1,X1,one=[g(X) for g in fs]; U,dU=prof[0](X),prof[1](X)
    return (-1j*w)*(tt*Sv[0]+S2[0]@Sv)*U+tX*dU*Sv[0]+t1*U*Sv[0]-2j*s*U*(C[0]@Sv)
def P(w,x): y=np.log(x); return x**(.5-s)/(1+x)*np.exp(-1j*m/x-1j*w*(2*y-2/x-x-4*np.log(1+x)))
gl,gw=np.polynomial.legendre.leggauss(16)
def panels(a,b,n): e=np.linspace(a,b,n+1); h=(e[1:]-e[:-1])/2; return ((e[1:]+e[:-1])/2+np.outer(gl,h)).T.ravel(),np.outer(h,gw).ravel()
yr,wr=panels(-9.,0.,60); xr=np.exp(yr); XI=40./(2*ws); xi,wx=panels(0.,XI,60); xc=1+1j*xi      # real part x<1, turned part x=1+i xi
kap=mp.mpc(-s,m); HRw=lambda x: complex(mp.power(-2j,-kap)*mp.power(ws*mp.mpmathify(x),-.5)*mp.whitw(kap,mp.mpc(0,nu),-2j*ws*mp.mpmathify(x)))
I0=sum(HRw(x)*g*w for x,g,w in zip(xr,P(ws,xr)*fstar(ws,S0,xr),wr))+sum(HRw(x)*g*w*1j/x for x,g,w in zip(xc,P(ws,xc)*fstar(ws,S0,xc),wx))
print('m=%d %s: (1a) I_0 = %+.6f %+.6fi from the data (turned contour)'%(m,kind,I0.real,I0.imag),flush=True)
# (1b): psi_I from its expansion at z=0 (kappa'=0 at w_*: only c_0), source f_*/((1+z) P_I-normalization)
def cut():
    B=-4j*ws*1+2-2*(-s); c0=(.5+s)**2-4j*ws*(.5+s)-lam0; zI=.02
    q=lambda z: (P(ws,1/z)/(z**(.5+s-2j*ws)*np.exp(1j*ws/z)))*fstar(ws,S0,1/z)      # P f = P_I * q
    Z=.2*np.exp(2j*np.pi*np.arange(64)/64); co=np.fft.fft(q(Z))/64/.2**np.arange(64); a=[0j]
    for n in range(20): a.append(((n*(n-1)+B*n+c0)*a[n]-co[n])/(2j*ws*(n+1)))     # asymptotic series, z<=2 zI=.04: error about 20! (z/2w)^20
    bump=lambda t: np.where(t>0,np.exp(-1/np.where(t>0,t,1)),0); st=lambda t: bump(t)/(bump(t)+bump(1-t)); e=1e-4
    chi=lambda y: st(np.log(2*zI*np.exp(y))/np.log(2.))              # 1 for z<=zI, 0 for z>=2zI, function of y=log x
    c1=lambda y:(chi(y+e)-chi(y-e))/(2*e); c2=lambda y:(chi(y+e)-2*chi(y)+chi(y-e))/e**2
    yy,ww=panels(0.,np.log(1/zI),100); x=np.exp(yy); z=1/x; PI=z**(.5+s-2j*ws)*np.exp(1j*ws/z); b=.5+s-2j*ws
    J=yy>np.log(1/(2*zI)); psi=np.zeros(len(yy),complex); dpsi=psi.copy(); psi[J]=np.polyval(a[::-1],z[J]); dpsi[J]=np.polyval([n*v for n,v in enumerate(a)][::-1],z[J])
    uI=PI*psi; duI=-PI*(dpsi+(b-1j*ws/z)*psi); g=(1-chi(yy))*P(ws,x)*fstar(ws,S0,x)-c2(yy)*uI-2*c1(yy)*duI
    return sum(HRw(a)*g_*w for a,g_,w in zip(xr,P(ws,xr)*fstar(ws,S0,xr),wr))+sum(HRw(a)*g_*w for a,g_,w in zip(x,g,ww))
I1=cut(); print('   (1b) I_0 = %+.6f %+.6fi from (11.3) with the cut-off at null infinity; relative difference %.1e'%(I1.real,I1.imag,abs(I1/I0-1)),flush=True)
def start(kp,kq,sg,w,lam,z0):                                        # u and z d_z u for u = z^b e^{i kp/z}(1+a_1 z+...), from (3.1)
    B=2-2*sg-4j*w; c0=(.5-sg)**2-4j*w*(.5-sg)+2*kp*kq-lam; c1=2*kq*(2*w+1j*sg); c2=kq**2; a=[1.0+0j]
    for n in range(14): a.append(((n*(n-1)+B*n+c0)*a[n]+(c1*a[n-1] if n>=1 else 0)+(c2*a[n-2] if n>=2 else 0))/(2j*kp*(n+1)))
    psi=sum(a[n]*z0**n for n in range(15)); dpsi=sum(n*a[n]*z0**n for n in range(15)); b=.5-sg-2j*w; P=np.exp(b*np.log(z0)+1j*kp/z0)
    return P*psi,P*(dpsi+(b-1j*kp/z0)*psi)
for d in (1e-1,1e-2,1e-3,1e-4,1e-5,-1e-1,-1e-2,-1e-3,-1e-4,-1e-5):
    w=ws+d/2; lam,Sv=level(w); Sv=Sv*np.sign(Sv@S0); xL=abs(d)/60/(1+m); ld=np.log(abs(d))+(1j*np.pi if d<0 else 0)
    V=lambda x: (w*x+2*w+d/x)**2+2j*s*(w*x-d/x)-lam
    rhs=lambda y,v: [v[1],-V(np.exp(y))*v[0]]; XE=max(XI,60*(1+m)/w); kw=dict(method='DOP853',rtol=1e-11,atol=1e-13,dense_output=True)
    uL,DL=start(d,w,s,w,lam,xL); xE=1+1j*XE; uR,DR=start(w,d,-s,w,lam,1/xE); fL=np.exp((s-.5+2j*w)*ld); fR=np.exp((-.5-s+2j*w)*np.log(w))
    nR=abs(uR); C_=solve_ivp(lambda q,v:[1j*v[1]/(1+1j*q),-1j*V(1+1j*q)*v[0]/(1+1j*q)],[XE,0.],[fR*uR/nR,-fR*DR/nR],**kw)      # H_R/nR along x=1+i xi, then x<1
    Ri=nR*C_.y[:,-1]; R=solve_ivp(rhs,[0.,min(-9.,np.log(xL))],Ri,**kw)
    Le=solve_ivp(rhs,[np.log(xL),0.0],[fL*uL,fL*DL],method='DOP853',rtol=1e-11,atol=1e-13).y[:,-1]
    Wr=Le[0]*Ri[1]-Le[1]*Ri[0]; In=(R.sol(yr)[0]*P(w,xr)*fstar(w,Sv,xr)*wr).sum()+(nR*C_.sol(xi)[0]*P(w,xc)*fstar(w,Sv,xc)*wx*1j/xc).sum()
    psi=fL*In/Wr*(S0@Sv); W=complex(W0(mp.mpc(ld))); G=complex(mp.exp((i*m-1.5)*mp.mpc(ld)))/W
    print('   (2) d=%+.0e  Wr/W_0 = %+.5f %+.5fi   |int-I_0|/(|d||I_0|) = %.3f   psi_*/G = %+.5f %+.5fi   |psi_*/(G I_0)-1| = %.1e'%(d,(Wr/W).real,(Wr/W).imag,abs(In/I0-1)/abs(d),(psi/G).real,(psi/G).imag,abs(psi/G/I0-1)),flush=True)
if len(sys.argv)>3:
    q={float(a):complex(float(b),float(c)) for a,b,c in re.findall(r'^\s*(\d+)\s+\S+\s+([+-][\d.]+) ([+-][\d.]+)i',open(sys.argv[3]).read(),re.M)}; T=max(q); e=2*q[T]-q[T/2]
    print('   (3) time evolution: ratio at tau=%d: %+.5f %+.5fi ; 2q(%d)-q(%d) = %+.5f %+.5fi ; relative difference to I_0: %.1e'%(T,q[T].real,q[T].imag,T,T/2,e.real,e.imag,abs(e/I0-1)))
