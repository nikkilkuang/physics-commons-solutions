#!/usr/bin/env python3
"""
Double precision solver for the axis data of asymptotically flat, stationary, biaxisymmetric 5D vacuum solutions with ONE horizon and an
arbitrary rod structure (Lucietti-Tomlinson form of the general axis solution, arXiv:2008.12761, Theorem "main"; see supplement.md, section 2).

Basis (d_t, m_1, m_2).  Nodes z_1<...<z_n; rods j=0..n; rod 0: v=(0,0,1), rod n: v=(0,1,0); horizon: v=xi=(1,Om1,Om2).
Every finite rod j carries a covector eta_j with eta_j(v_j)=2*l_j and  R_j(k)=1+eta_j v_j^T/(2(k-z_{j+1})).
   F_0(k) = - X_0(z_1)^{-1} R_1 ... R_{n-1} X_n(z_n) C ,   C=diag(-1,1,-1),      must be symmetric.
Horizon rod: eta=(2 l_h+Om.chi, -chi_1, -chi_2), chi_i = 4 J_i/pi.  l_h=0 gives the degenerate horizon (R_h -> K).
Unknowns: Om1, Om2 and two components of eta_j for each finite axis rod.  Data: rod vectors, lengths, chi.

Rod structures are generated from integers:  left of the horizon  u_1=(1,b_1), u_{i+1}=b_{i+1}u_i-u_{i-1}  (u_0=(0,1));
right of it (towards the horizon)  w_m=(a_m,1), w_j=a_j w_{j+1}-w_{j+2}  (w_{m+1}=(1,0)).  All adjacent determinants are +-1 for ANY real b,a, so
scaling the integers from 0 to 1 is an admissible path that starts at a diagonal static Weyl solution (exactly known: eta trivial).
"""
import numpy as np
from numba import njit

@njit(cache=True)
def build(x,l,chi,V,hor):
    nf=l.shape[0]; eta=np.zeros((nf,3)); vec=np.zeros((nf,3)); m=2
    for j in range(nf):
        if j==hor:
            vec[j,0]=1.0; vec[j,1]=x[0]; vec[j,2]=x[1]
            eta[j,0]=2*l[j]+x[0]*chi[0]+x[1]*chi[1]; eta[j,1]=-chi[0]; eta[j,2]=-chi[1]
        else:
            p=V[j,0]; q=V[j,1]; nn=p*p+q*q; vec[j,1]=p; vec[j,2]=q
            eta[j,0]=x[m]; eta[j,1]=(2*l[j]*p-x[m+1]*q)/nn; eta[j,2]=(2*l[j]*q+x[m+1]*p)/nn; m+=2
    return eta,vec

@njit(cache=True)
def product(k,eta,vec,z):
    """X_0(z_1)^{-1} R_1...R_{n-1} X_n(z_n) multiplied by C from the left (so that symmetry of F_0 = symmetry of the result)."""
    nf=eta.shape[0]; n=nf+1; S=np.zeros((3,3))
    for j in range(nf):
        for a in range(3):
            for b in range(3): S[a,b]+=0.5*eta[j,a]*vec[j,b]
    bR0=-2*S[0,1]; bR1=-2*S[2,1]; bL0=2*S[0,2]; bL1=2*S[1,2]; xL=2*(k-z[0]); xR=2*(k-z[n-1])
    M=np.zeros((3,3),dtype=np.complex128)
    M[0,0]=1.0; M[0,2]=-bL0/xL; M[1,1]=-1.0; M[1,2]=bL1/xL; M[2,2]=-1.0/xL
    for j in range(nf):
        c=1.0/(2*(k-z[j+1]))
        for a in range(3):
            w=(M[a,0]*eta[j,0]+M[a,1]*eta[j,1]+M[a,2]*eta[j,2])*c
            for b in range(3): M[a,b]+=w*vec[j,b]
    R=np.zeros((3,3),dtype=np.complex128)
    for a in range(3):
        R[a,0]=-M[a,0]; R[a,1]=M[a,0]*bR0+M[a,1]*xR+M[a,2]*bR1; R[a,2]=-M[a,2]
    return R

@njit(cache=True)
def residual(x,l,chi,V,hor):
    nf=l.shape[0]; n=nf+1; z=np.zeros(n)
    for j in range(nf): z[j+1]=z[j]+l[j]
    L=z[n-1]; eta,vec=build(x,l,chi,V,hor); ns=n+1; out=np.zeros(6*ns)
    for s in range(ns):
        th=np.pi*(s+0.5)/ns; k=complex(0.5*L+0.9*L*np.cos(th),0.9*L*np.sin(th)); Q=product(k,eta,vec,z)
        a=Q[0,1]-Q[1,0]; b=Q[0,2]-Q[2,0]; c=Q[1,2]-Q[2,1]
        out[6*s]=a.real; out[6*s+1]=a.imag; out[6*s+2]=b.real; out[6*s+3]=b.imag; out[6*s+4]=c.real; out[6*s+5]=c.imag
    return out

@njit(cache=True)
def newton(x0,l,chi,V,hor,tol=1e-11,maxit=40):
    x=x0.copy(); m=x.shape[0]; f=residual(x,l,chi,V,hor); nrm=np.sqrt((f*f).sum())
    for it in range(maxit):
        if nrm<tol: return x,nrm,it,True
        J=np.zeros((f.shape[0],m))
        for i in range(m):
            h=1e-6*(1+abs(x[i])); xp=x.copy(); xp[i]+=h; xm=x.copy(); xm[i]-=h
            J[:,i]=(residual(xp,l,chi,V,hor)-residual(xm,l,chi,V,hor))/(2*h)
        dx=np.linalg.lstsq(J,-f,1e-13)[0]; t=1.0; ok=False
        for _ in range(12):
            xn=x+t*dx; fn=residual(xn,l,chi,V,hor); nn=np.sqrt((fn*fn).sum())
            if nn<nrm*(1-1e-4*t) or nn<tol: ok=True; break
            t*=0.5
        if not ok: return x,nrm,it,nrm<1e-8
        x=xn; f=fn; nrm=nn
    return x,nrm,maxit,nrm<1e-8

@njit(cache=True)
def chains(bs,as_,s):
    l=bs.shape[0]; m=as_.shape[0]; V=np.zeros((l+m+1,2)); p0=np.array([0.0,1.0]); p1=np.array([-1.0,0.0])
    for i in range(l):
        b=s*bs[i]; u=b*p0-p1 if i>0 else np.array([1.0,b]); V[i,0]=u[0]; V[i,1]=u[1]; p1=p0; p0=u
    q0=np.array([1.0,0.0]); q1=np.array([0.0,-1.0])
    for j in range(m-1,-1,-1):
        w=s*as_[j]*q0-q1; V[l+1+j,0]=w[0]; V[l+1+j,1]=w[1]; q1=q0; q0=w
    return V

@njit(cache=True)
def follow(V0,V1,l,chi0,chi1,hor,nstep,x0):
    """continuation from (V0,chi0) to (V1,chi1) (linear interpolation of the chain integers is done by the caller through several calls)"""
    x=x0.copy(); s=0.0; ds=1.0/nstep; xprev=x.copy(); sprev=0.0; have=False; it=0
    while s<1.0-1e-14:
        it+=1
        if it>4000: return x,False
        sn=min(1.0,s+ds); guess=x+(x-xprev)*(sn-s)/(s-sprev) if have else x.copy()
        xn,nrm,k,ok=newton(guess,l,chi0+sn*(chi1-chi0),V0+sn*(V1-V0),hor,1e-10,12)
        step=np.sqrt(((xn-guess)**2).sum())/(1+np.sqrt((xn**2).sum()))
        if (not ok) or step>0.15:
            ds*=0.5
            if ds<1e-7: return x,False
            continue
        xprev=x; sprev=s; x=xn; s=sn; have=True
        if step<0.02: ds=min(ds*1.6,0.25)
    return x,True

@njit(cache=True)
def follow_chain(bs,as_,l,hor,nstep,x0):
    x=x0.copy(); s=0.0; ds=1.0/nstep; xprev=x.copy(); sprev=0.0; have=False; it=0; chi=np.zeros(2)
    while s<1.0-1e-14:
        it+=1
        if it>4000: return x,False
        sn=min(1.0,s+ds); guess=x+(x-xprev)*(sn-s)/(s-sprev) if have else x.copy()
        xn,nrm,k,ok=newton(guess,l,chi,chains(bs,as_,sn),hor,1e-10,12)
        step=np.sqrt(((xn-guess)**2).sum())/(1+np.sqrt((xn**2).sum()))
        if (not ok) or step>0.15:
            ds*=0.5
            if ds<1e-7: return x,False
            continue
        xprev=x; sprev=s; x=xn; s=sn; have=True
        if step<0.02: ds=min(ds*1.6,0.25)
    return x,True

@njit(cache=True)
def f_rod(j,k,eta,vec,z,allv):
    """f_j(k)=v_j^T F_j(k) v_j,  j=0..n"""
    nf=eta.shape[0]; n=nf+1; Qi=np.linalg.inv(product(k,eta,vec,z)); S=np.zeros((3,3))
    if j==n: return -Qi[1,1]
    for i in range(nf):
        for a in range(3):
            for b in range(3): S[a,b]+=0.5*eta[i,a]*vec[i,b]
    bR0=-2*S[0,1]; bR1=-2*S[2,1]; xR=2*(k-z[n-1]); row=np.zeros(3,dtype=np.complex128)
    for a in range(3): row[a]=allv[j,a]/(2*(k-z[j]))
    for m in range(j,nf):
        c=(row[0]*eta[m,0]+row[1]*eta[m,1]+row[2]*eta[m,2])/(2*(k-z[m+1]))
        for a in range(3): row[a]+=c*vec[m,a]
    r1=row[0]*bR0+row[1]*xR+row[2]*bR1; row[0]=-row[0]; row[1]=r1; row[2]=-row[2]; val=0j
    for a in range(3):
        for b in range(3): val+=row[a]*Qi[a,b]*row[b]
    return -val

@njit(cache=True)
def cones(x,l,chi,V,hor):
    """res[j,0]=residue of f_j at its lower node, res[j,1]=at its upper node; lc[j]=log c_j^2 from c_0=1 and c_{j-1}^2|r+_{j-1}|=c_j^2|r-_j| (nondegenerate)"""
    nf=l.shape[0]; n=nf+1; z=np.zeros(n)
    for j in range(nf): z[j+1]=z[j]+l[j]
    eta,vec=build(x,l,chi,V,hor); allv=np.zeros((n+1,3)); allv[0,2]=1.0; allv[n,1]=1.0
    for j in range(nf): allv[j+1]=vec[j]
    res=np.zeros((n+1,2)); M=32
    for i in range(n):
        d=1e300
        for m in range(n):
            if m!=i: d=min(d,abs(z[m]-z[i]))
        r=0.35*d if n>1 else 1.0
        for side in range(2):
            j=i+side; acc=0j
            for m in range(M):
                ph=2*np.pi*(m+0.5)/M; k=z[i]+r*complex(np.cos(ph),np.sin(ph)); acc+=(k-z[i])*f_rod(j,k,eta,vec,z,allv)
            res[j,1-side]=(acc/M).real
    lc=np.zeros(n+1)
    for i in range(n): lc[i+1]=lc[i]+np.log(abs(res[i,1]))-np.log(abs(res[i+1,0]))
    return res,lc,z

def signs_ok(res,hor):
    """f_j>0 on axis rods, f_h<0 on the horizon rod, near every node"""
    n=res.shape[0]-1
    for j in range(n+1):
        s=-1 if (j-1)==hor else 1
        if j>0 and s*res[j,0]<=0: return False
        if j<n and s*res[j,1]>=0: return False
    return True

def solve(bs,as_,l,chi,V=None):
    """nondegenerate solution for the rod structure (bs,as_), or for explicit REAL rod vectors V (array (n-1,2), horizon row ignored) reached from (bs,as_)."""
    bs=np.array(bs,float); as_=np.array(as_,float); l=np.array(l,float); chi=np.array(chi,float); hor=len(bs); nf=len(l); assert nf==len(bs)+len(as_)+1
    x=np.zeros(2+2*(nf-1)); x,ok=follow_chain(bs,as_,l,hor,8,x)
    if not ok: return None
    V1=chains(bs,as_,1.0); zero=np.zeros(2)
    if V is not None:
        V=np.array(V,float); x,ok=follow(V1,V,l,zero,zero,hor,8,x)
        if not ok: return None
        V1=V
    if np.any(chi!=0):
        x,ok=follow(V1,V1,l,zero,chi,hor,4,x)
        if not ok: return None
    res,lc,z=cones(x,l,chi,V1,hor)
    return dict(x=x,res=res,lc=lc,V=V1,z=z,ok=signs_ok(res,hor),hor=hor,l=l,chi=chi)

def solve_degenerate(bs,as_,l,chi):
    """degenerate horizon: l[len(bs)] is ignored and set to 0, reached by continuation l_h -> 0 at fixed chi"""
    l=np.array(l,float); chi=np.array(chi,float); hor=len(bs); l0=l.copy(); l0[hor]=.5*np.abs(chi).max()**(2/3.)
    r=solve(bs,as_,l0,chi)
    if r is None or not r['ok']: return None
    V=r['V']; x=r['x']; lh=l0[hor]; hist=[(lh,x)]; fac=.7
    while lh>0:
        ln=lh*fac if lh>1e-3*l0[hor] else 0.
        l1=l.copy(); l1[hor]=ln; guess=x if len(hist)<2 else x+(x-hist[-2][1])*(ln-lh)/(lh-hist[-2][0])
        xn,nrm,it,ok=newton(guess,l1,chi,V,hor,1e-11,30)
        if not ok or np.linalg.norm(xn-guess)>.2*(1+np.linalg.norm(x)):
            fac=np.sqrt(fac)
            if fac>.995 or ln==0: return None
            continue
        x=xn; lh=ln; hist.append((lh,x))
    l1=l.copy(); l1[hor]=0
    return dict(x=x,V=V,hor=hor,l=l1,chi=chi,z=np.concatenate([[0],np.cumsum(l1)]))
