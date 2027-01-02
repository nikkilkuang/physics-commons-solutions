"""LP: maximise t s.t. omega_B*Lambda - X arg W_* - sum_j c_j X g_j >= t*omega_B*Lambda on sample points of L (including the blow-up of B).
W_* = Z (u - psi(|u|/k) u_B(theta)), u_B from numerics."""
import numpy as np, sys
from rtbp import *
from scan1 import find_B, uB_fourier
from phi1 import tideC
from scipy.optimize import linprog

def pts_general(mu,k,n,RL,ucut):
    c,kap,Gam=params(mu,k)
    g=np.linspace(0,1,n[0]+1)[1:]; ph=np.pi*np.linspace(-1,1,n[1],endpoint=False); ps=2*np.pi*np.arange(n[2])/n[2]
    # R up to the zero velocity curve for each phi
    from scipy.optimize import brentq
    Rl=[]
    for p in ph:
        f=lambda R: Gam/2-1/R-R*R/2-c*tideC(np.array(R*np.exp(1j*p)),kap)[0]
        rs=np.linspace(1e-3,RL,400); v=np.array([f(r) for r in rs]); i=np.argmax(v>0)
        Rl.append(brentq(f,rs[i-1],rs[i]))
    Rl=np.array(Rl)
    G,P,S=np.meshgrid(1-(1-g)**2,np.arange(len(ph)),ps,indexing='ij')
    R=(G*Rl[P]*(1-1e-12)).ravel(); return R,ph[P].ravel(),S.ravel()

def state(R,ph,ps,mu,k):
    c,kap,Gam=params(mu,k)
    xi=R*np.exp(1j*ph); Z=np.sqrt(R)*np.exp(0.5j*ph)
    T,gT=tideC(xi,kap)
    U=R*(Gam/2-1/R-R*R/2-c*T)
    V=np.sqrt(np.maximum(-8*U,0))*np.exp(1j*ps); w=V+2j*R*Z
    return Z,w,U
def near_state(th,u,mu,k):
    """point of L with given theta,u (Im u<k): solve for R by Newton"""
    c,kap,Gam=params(mu,k); kk=k
    R=np.full(np.shape(th),4/k**2)*1.0
    for i in range(60):
        kb=kk+2*R; h=-tideC(R*np.exp(2j*th),kap)[0]
        rhs=4/kk/(kk-u.imag+np.abs(u)**2/(2*kb)+4*c*h/kb)
        R=0.5*R+0.5*rhs if i<5 else rhs
    Z=np.sqrt(R)*np.exp(1j*th); return Z,Z*(u-1j*kk)

def fieldC(Z,w,mu,k):
    c,kap,Gam=params(mu,k)
    R=np.abs(Z)**2; xi=Z*Z; T,gT=tideC(xi,kap); J=(np.conj(Z)*w).imag
    Zp=(w-2j*R*Z)/4
    wp=-Gam*Z+Z*J-0.5j*R*w+c*(2*Z*T+2*R*np.conj(Z)*gT)
    Lam=0.5*((np.conj(w)*Zp).real-(np.conj(Z)*wp).real)
    return Zp,wp,Lam

def smoothstep(t,a,b):
    x=np.clip((t-a)/(b-a),0,1); return 1-(3*x**2-2*x**3), np.where((t>a)&(t<b),-(6*x-6*x**2)/(b-a),0)

def XargWstar(Z,w,Zp,wp,k,a,cut=(0.15,0.45)):
    """a: fourier coefs of u_B as function of s=-theta (period 2pi, fft ordering)"""
    n=len(a); fr=np.fft.fftfreq(n,1/n); keep=np.where(np.abs(a)>1e-15)[0]
    W=w+1j*k*Z; Wp=wp+1j*k*Zp
    aZ=np.abs(Z); u=np.where(aZ>1e-9,W/np.where(aZ>0,Z,1),1e9)
    t=np.abs(u)/k
    th=np.angle(Z); thp=(Zp*np.conj(Z)).imag/np.maximum(aZ**2,1e-300)
    ub=np.zeros_like(Z); ubs=np.zeros_like(Z)
    for j in keep:
        e=a[j]*np.exp(-1j*fr[j]*th); ub+=e; ubs+=-1j*fr[j]*e   # d/dtheta
    psi,dpsi=smoothstep(t,*cut)
    up=np.where(aZ>1e-9,(Wp-u*Zp)/np.where(aZ>0,Z,1),0)
    tp=(up*np.conj(u)).real/np.maximum(np.abs(u),1e-300)/k
    Q=W-psi*ub*Z; Qp=Wp-psi*ub*Zp-psi*ubs*thp*Z-dpsi*tp*ub*Z
    return (Qp*np.conj(Q)).imag/np.abs(Q)**2, t

def basis_terms(Z,w,Zp,wp,deg):
    """antisymmetric real parts of monomials Z^a Zb^b w^c wb^d; returns names and X-derivatives"""
    names=[];cols=[]
    Zb,wb,Zbp,wbp=map(np.conj,(Z,w,Zp,wp))
    for D in range(2,deg+1,2):
        for a in range(D+1):
            for b in range(D+1-a):
                for c in range(D+1-a-b):
                    d=D-a-b-c
                    # conj symmetry: (a,b,c,d)~(b,a,d,c)
                    if (a,b,c,d)<(b,a,d,c): continue
                    odd=(c+d)%2
                    if (a,b,c,d)==(b,a,d,c) and not odd: continue
                    m=lambda p,q,e: (p**e if e>0 else 1.0)
                    val=0
                    for (x,xp,e,rest) in [(Z,Zp,a,((Zb,b),(w,c),(wb,d))),(Zb,Zbp,b,((Z,a),(w,c),(wb,d))),(w,wp,c,((Z,a),(Zb,b),(wb,d))),(wb,wbp,d,((Z,a),(Zb,b),(w,c)))]:
                        if e==0: continue
                        t=e*(x**(e-1))*xp
                        for y,f in rest: t=t*(y**f)
                        val=val+t
                    cols.append(val.real if odd else val.imag); names.append((a,b,c,d))
    return names,np.array(cols)

def build(mu,k,deg,n=(24,36,36),cut=(0.15,0.45),nb=(48,24)):
    RL,_,_=crit(mu)
    x,TX,Ac,err=find_B(mu,k)
    a,ug,um=uB_fourier(mu,k,x,TX)
    a=np.where(np.abs(a)>1e-13,a,0)
    R,ph,ps=pts_general(mu,k,n,RL,0)
    Z,w,U=state(R,ph,ps,mu,k)
    # points near B: theta grid, directions, radii
    th=2*np.pi*np.arange(nb[0])/nb[0]/2; e=2*np.pi*np.arange(nb[1])/nb[1]
    Zs=[Z];ws=[w]
    n0=len(a); fr=np.fft.fftfreq(n0,1/n0)
    for rad in [1e-4,0.02,0.05,0.1,0.15,0.2,0.3]:
        TH,EE=np.meshgrid(th,e,indexing='ij'); TH=TH.ravel();EE=EE.ravel()
        ub=(a[None,:]*np.exp(-1j*fr[None,:]*TH[:,None])).sum(1)
        Zq,wq=near_state(TH,ub+rad*k*np.exp(1j*EE),mu,k); Zs.append(Zq);ws.append(wq)
    Z=np.concatenate(Zs); w=np.concatenate(ws)
    Zp,wp,Lam=fieldC(Z,w,mu,k)
    pd,t=XargWstar(Z,w,Zp,wp,k,a,cut)
    names,cols=basis_terms(Z,w,Zp,wp,deg)
    return Z,w,Lam,pd,names,cols,2*np.pi/Ac,um/k,t
def solve(mu,k,deg,sel=None,**kw):
    Z,w,Lam,pd,names,cols,om,um,t=build(mu,k,deg,**kw)
    if sel is not None:
        idx=[names.index(s) for s in sel]; cols=cols[idx]; names=[names[i] for i in idx]
    m=len(names)
    # divide by omega*Lam:   1 - pd/(om L) - sum c_j col_j/(om L) >= tt
    ok=Lam>1e-9
    A=(cols[:,ok]/(om*Lam[ok])).T; b=1-pd[ok]/(om*Lam[ok])
    sc=np.abs(A).max(0); A=A/sc
    res=linprog(np.r_[np.zeros(m),-1.0],A_ub=np.c_[A,np.ones(len(b))],b_ub=b,bounds=[(None,None)]*m+[(None,None)],method='highs')
    co=res.x[:-1]/sc
    f=b-A@res.x[:-1]
    i=np.argmin(f)
    return res.x[-1],dict(zip(names,co)),(np.abs(Z[ok][i])**2,2*np.angle(Z[ok][i])/np.pi,(w[ok][i]/Z[ok][i]+1j*k)/k,Lam[ok][i]),um
if __name__=="__main__":
    print("mu k/kc | margin t*  for: {S} only; degree 2; degree 4;  2eps;  coefficient of S times k^2/2")
    for mu in [0,0.01,0.1,0.5,0.9,0.99,0.9999]:
        RL,Gc,kc=crit(mu)
        for fac in [1.00001,1.1,1.5,2.5]:
            k=kc*fac
            r0=solve(mu,k,2,sel=[(1,0,0,1)]); r2=solve(mu,k,2); r4=solve(mu,k,4)
            print(f"mu={mu:<7g} k/kc={fac:<8g} t0={r0[0]:.4f} t2={r2[0]:.4f} t4={r4[0]:.4f} 2eps={16/k**3:.4f}  beta*k^2/2={r0[1][(1,0,0,1)]*-1*k*k/2:.3f} worst0: R={r0[2][0]:.3f} phi/pi={r0[2][1]:.2f} u/k={r0[2][2]:.2f} Lam={r0[2][3]:.3f}",flush=True)
