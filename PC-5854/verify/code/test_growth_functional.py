"""Lemma 11.1 and the formula (1.7) tested over a whole space of initial data (numerical support only), s = -1, m > 0.
J(w) = int H_R(w,y) <S_{l0}(w), P f> dy and I_0 = J(m/2) are linear functionals of the data (Psi, T Psi) on the slice of evolve.py, with the source
 f = -i w (tt+sin^2) Psi + tX d_X Psi + (t1-2is cos) Psi + (tt+sin^2) T Psi   (coefficients: evolve.py). For x > 1 the contour is turned to x = 1+i xi, which is
the same as the cut-off at null infinity in (11.3) (test_growth_constant.py, (1a) and (1b)). Data: polynomials of degree <= Nd in X times Nl angular harmonics, for Psi and T Psi
independently; they reach H+ and null infinity. Norm of the data: sum_{a<=2} int |d_X^a (l+1)(Psi, T Psi)|^2 dX.
Printed: the norm of the functional I_0, and the norm of (J(w)-I_0)/|d|, d = 2w-m, of both signs. Lemma 11.1 says that the latter is bounded as d -> 0.
Then the same data are evolved in time (evolve.py, independent of the proof). Printed: the norm of the functional
 R(tau) = exp(i m tau/2) tau^(-1/2+i m) <S_*, Psi_-(tau, r+, .)> - I_0 P(log tau),   P from (11.6),
which (1.7) bounds by C tau^(-1/6) up to logarithms. So (1.7) is tested for all these data at once, with the constant I_0 of (11.3).
usage: test_growth_functional.py m [Nd Nl N kmax]        defaults 8 3 200 10 (times 2^k, k <= kmax)"""
import sys
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import Legendre,leggauss
from evolve import *
a_=[int(v) for v in sys.argv[1:]]; s=-1; m=a_[0]; Nd,Nl,Nx,kmax=a_[1:]+[8,3,200,10][len(a_)-1:]; ws=m/2
def level(w,n=Nl):
    L,C=cosmatrix(s,m,n+2); S2=(np.eye(n+2)-C@C)[:n,:n]; e,V=np.linalg.eigh(np.diag((L[:n]+.5)**2)+w*w*S2+2*s*w*C[:n,:n]-2*m*w*np.eye(n)); return e[0],V[:,0]
gl,gw=leggauss(16)
def panels(a,b,n): e=np.linspace(a,b,n+1); h=(e[1:]-e[:-1])/2; return ((e[1:]+e[:-1])/2+np.outer(gl,h)).T.ravel(),np.outer(h,gw).ravel()
def start(kp,kq,sg,w,lam,z0):                                        # u and z d_z u for u = z^b e^{i kp/z}(1+a_1 z+...), from (3.1)
    B=2-2*sg-4j*w; c0=(.5-sg)**2-4j*w*(.5-sg)+2*kp*kq-lam; c1=2*kq*(2*w+1j*sg); c2=kq**2; a=[1+0j]
    for n in range(14): a.append(((n*(n-1)+B*n+c0)*a[n]+(c1*a[n-1] if n>=1 else 0)+(c2*a[n-2] if n>=2 else 0))/(2j*kp*(n+1)))
    psi=sum(a[n]*z0**n for n in range(15)); dpsi=sum(n*a[n]*z0**n for n in range(15)); b=.5-sg-2j*w; P=np.exp(b*np.log(z0)+1j*kp/z0)
    return P*psi,P*(dpsi+(b-1j*kp/z0)*psi)
fs,_=coefficients(s,m); L,C=cosmatrix(s,m,Nl); _,C2=cosmatrix(s,m,Nl+1); S2=np.eye(Nl)-(C2@C2)[:Nl,:Nl]
yr,wr=panels(-9.,0.,60); XI=40./(2*ws); xi,wx=panels(0.,XI,60); xc=1+1j*xi; x=np.concatenate([np.exp(yr)+0j,xc]); wall=np.concatenate([wr+0j,wx*1j/xc])
X=x/(1+x); tt,tX,XX,t1,X1,one=[g(X) for g in fs]; pol=[Legendre(np.eye(Nd+1)[k],domain=[0,1]) for k in range(Nd+1)]; U=[p(X) for p in pol]; dU=[p.deriv()(X) for p in pol]
def functional(w,lam,Sv):
    d=2*w-m; V=lambda x:(w*x+2*w+d/x)**2+2j*s*(w*x-d/x)-lam; XE=max(XI,60*(1+m)/w); kw=dict(method='DOP853',rtol=1e-11,atol=1e-13,dense_output=True)
    uR,DR=start(w,d,-s,w,lam,1/(1+1j*XE)); f=np.exp((-.5-s+2j*w)*np.log(w)); nR=abs(uR)
    T=solve_ivp(lambda q,v:[1j*v[1]/(1+1j*q),-1j*V(1+1j*q)*v[0]/(1+1j*q)],[XE,0.],[f*uR/nR,-f*DR/nR],**kw); R=solve_ivp(lambda y,v:[v[1],-V(np.exp(y))*v[0]],[0.,-9.],nR*T.y[:,-1],**kw)
    H=np.concatenate([R.sol(yr)[0],nR*T.sol(xi)[0]]); P=x**(.5-s)/(1+x)*np.exp(-1j*m/x-1j*w*(2*np.log(x)-2/x-x-4*np.log(1+x))); G=H*P*wall; out=[]
    for c in range(2):
        for l in range(Nl):
            A=tt*Sv[l]+S2[l]@Sv
            for k in range(Nd+1): out.append((G*(((-1j*w)*A*U[k]+tX*dU[k]*Sv[l]+t1*U[k]*Sv[l]-2j*s*U[k]*(C[l]@Sv)) if c==0 else A*U[k])).sum())
    return np.array(out)
q,wq=leggauss(2*Nd+10); q=(q+1)/2; wq=wq/2; n=Nd+1; B=np.zeros((n,n)); N=np.zeros((2*Nl*n,)*2)
for a in range(3): g=np.array([(p.deriv(a) if a else p)(q) for p in pol]); B+=(g*wq)@g.T
for c in range(2):
    for l in range(Nl): j=(c*Nl+l)*n; N[j:j+n,j:j+n]=B*(L[l]+1)**2
Li=np.linalg.inv(np.linalg.cholesky(N)); nrm=lambda v:np.linalg.norm(Li@v); l0,S0=level(ws); F0=functional(ws,l0,S0)
print('m=%d, space of data of dimension %d: norm of I_0 = %.3f'%(m,len(F0),nrm(F0)),flush=True)
for sg in (1,-1):
    for d in (1e-1,1e-2,1e-3,1e-4):
        lam,Sv=level(ws+sg*d/2); print('   d=%+.0e   norm of (J-I_0)/|d| = %.3f'%(sg*d,nrm(functional(ws+sg*d/2,lam,Sv*np.sign(Sv@S0))-F0)/d),flush=True)
import mpmath as mp
i=mp.mpc(0,1); nu=mp.sqrt(m*m-mp.mpf(float(l0)))
def AB(e,sg): ka=i*m-e*s; return mp.power(-2*i,mp.mpf(1)/2+sg*i*nu-ka)*mp.gamma(-2*sg*i*nu)/mp.gamma(mp.mpf(1)/2-sg*i*nu-ka)      # as in test_growth.py
AL,AR,BL,BR=AB(-1,1),AB(1,1),AB(-1,-1),AB(1,-1); r=BL*BR/(AL*AR); al=lambda n: mp.mpf(3)/2-i*m+i*nu*(2*n+1)
cn=[r**n*mp.power(mp.mpf(m)/2,-i*nu*(2*n+1))*mp.power(2,-al(n))*mp.exp(-i*mp.pi*al(n)/2)/mp.gamma(al(n))/(2*i*nu*AL*AR) for n in range(40)]
Pf=lambda t: complex(sum(c*mp.exp(i*nu*(2*n+1)*t) for n,c in enumerate(cn)))
E=build(s,m,Nx,Nl); nx=E['n']; Dat=np.zeros((2,nx,Nl,2*Nl*n)); V=np.array([p(E['X']) for p in pol]).T
for c in range(2):
    for l in range(Nl): Dat[c,:,l,(c*Nl+l)*n:(c*Nl+l+1)*n]=V
Dat=Dat.reshape(2*nx*Nl,-1); pw=powers(E['L'],1.0,kmax); old=None; print('   time evolution, N=%d:   tau    norm of R(tau)   relative to norm of I_0 P    local exponent'%Nx)
for k in range(3,kmax+1):
    tau=2.0**k; A=S0@(pw[k]@Dat).reshape(2,nx,Nl,-1)[0,0]; e=nrm(np.exp(1j*m*tau/2)*tau**(-.5+1j*m)*A-F0*Pf(np.log(tau)))
    print('   %27d    %.3e        %.2e                 %s'%(tau,e,e/(nrm(F0)*abs(Pf(np.log(tau)))),'%+.2f'%np.log2(e/old) if old else ''),flush=True); last=np.log2(e/old) if old else 0; old=e
print('R(tau) decreases faster than tau^(-1/6) in the last octave: '+('PASS' if last<=-1/6 else 'FAIL'))
