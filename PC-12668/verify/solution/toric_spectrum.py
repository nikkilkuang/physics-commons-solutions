"""Trace-free angular gauge for a mode proportional to exp(i m psi) on (4).
Coordinates in G are x=sin(theta)^2, psi, phi; phi reflection is retained.
"""
import argparse
from functools import lru_cache

import numpy as np
import scipy.linalg as la
from numpy.polynomial.legendre import leggauss, legvander
from scipy.special import eval_jacobi
import sympy as sp


@lru_cache(maxsize=1)
def symbolic_geometry():
    x, k = sp.symbols('x k', positive=True)
    p = k*(1-x)+x/k
    B = p**2/4
    G = [p**2/(4*x*(1-x)), k**3*x/p, (1-x)/(k**3*p)]
    inv = [1/g for g in G]
    conn = np.zeros((3,3,3),dtype=object)
    for i,j,h in np.ndindex(3,3,3):
        terms = ((sp.diff(G[i],x) if j == 0 and i == h else 0)
                 +(sp.diff(G[i],x) if h == 0 and i == j else 0)
                 -(sp.diff(G[j],x) if i == 0 and j == h else 0))
        conn[i,j,h] = sp.factor(inv[i]*terms/2)
    # Basis before taking trace-free part: dz^2, dz (z dx), (z dx)^2,
    # z=sqrt(x) exp(i psi). The common exp(i m psi) is stripped.
    raw = np.zeros((3,3,3),dtype=object)
    raw[0,0,0] = 1/(4*x)
    raw[0,1,1] = -x
    raw[0,0,1] = raw[0,1,0] = sp.I/2
    raw[1,0,0] = sp.Rational(1,2)
    raw[1,0,1] = raw[1,1,0] = sp.I*x/2
    raw[2,0,0] = x
    for a in range(3):
        tr = sum(inv[j]*raw[a,j,j] for j in range(3))
        for j in range(3):
            raw[a,j,j] = sp.factor(raw[a,j,j] - G[j]*tr/3)
    lists = ([B],[*inv],conn.flatten(),raw.flatten())
    degrees = (2,2,1,2)
    exprs = []
    for seq, d in zip(lists,degrees):
        exprs.extend(sp.factor(sp.diff(v,x,j)) for j in range(d+1) for v in seq)
    return sp.lambdify((x,k),exprs,'numpy',cse=True)


def geometry(x,k):
    vals = symbolic_geometry()(x,k)
    v = np.asarray([np.broadcast_to(vv,x.shape) for vv in vals],complex)
    n = len(x)
    return (v[:3],v[3:12].reshape(3,3,n),v[12:66].reshape(2,3,3,3,n),
            v[66:].reshape(3,3,3,3,n))


def functions(x,n,mode=2):
    # Remove the common z^(m-2) in smooth Cartesian tensor polynomials.
    if mode != 2:
        q = (mode-2)/2
        result = np.zeros((3, len(x), n))
        for j in range(n):
            v = eval_jacobi(j, 0, mode-2, 2*x-1)
            dv = (j+mode-1)*eval_jacobi(j-1, 1, mode-1, 2*x-1) if j else 0.
            ddv = ((j+mode-1)*(j+mode)*eval_jacobi(j-2, 2, mode, 2*x-1)
                   if j >= 2 else 0.)
            result[0,:,j] = x**q*v
            result[1,:,j] = x**q*dv+q*x**(q-1)*v
            result[2,:,j] = x**q*ddv+2*q*x**(q-1)*dv+q*(q-1)*x**(q-2)*v
        return result
    # Derivatives of shifted Legendre polynomials.
    m = 2*x-1
    vv = np.zeros((3,len(x),n))
    vv[0] = legvander(m,n-1)
    for j in range(1,n):
        vv[1,:,j] = (j+1)*eval_jacobi(j-1,1,1,m)
    for j in range(2,n):
        vv[2,:,j] = (j+1)*(j+2)*eval_jacobi(j-2,2,2,m)
    return vv


def operators(x,k,n,extras=False,mode=2):
    (B,Bx,Bxx),(I,Ix,Ixx),(G,Gx),(T,Tx,Txx) = geometry(x,k)
    # All background arrays have last dimension x. Add a broadcast basis axis.
    B,Bx,Bxx = (v[:,None] for v in (B,Bx,Bxx))
    I,Ix,Ixx,G,Gx = (v[...,None] for v in (I,Ix,Ixx,G,Gx))
    b,bx,bxx = functions(x,n,mode)
    N, dim = len(x),5*n
    H = np.zeros((3,3,N,dim),complex)
    Hx = np.zeros_like(H)
    Hxx = np.zeros_like(H)
    for a in range(3):
        sl = slice(a*n,(a+1)*n)
        h,hx,hxx = [v[a,...,None] for v in (T,Tx,Txx)]
        H[:,:,:,sl] = h*b
        Hx[:,:,:,sl] = h*bx+hx*b
        Hxx[:,:,:,sl] = h*bxx+2*hx*bx+hxx*b
    PS = np.zeros((3,N,dim),complex)
    QS = np.zeros_like(PS)
    scalar_shape = np.asarray([x[:,None]*b,b+x[:,None]*bx,2*bx+x[:,None]*bxx])
    PS[:,:,3*n:4*n] = scalar_shape
    QS[:,:,4*n:] = scalar_shape
    P,Px,Pxx = PS
    Q,Qx,Qxx = QS
    im = 1j*mode
    def partial(i,f,fx):
        if i == 0: return fx
        if i == 1: return im*f
        return 0.
    def hessian(i,j,S):
        f,fx,fxx = S
        fd = partial(i,partial(j,f,fx),partial(j,fx,fxx))
        return fd-G[0,i,j]*fx-G[1,i,j]*im*f

    DC = np.zeros((3,3,3,N,dim),complex)
    DCx = np.zeros_like(DC)
    for l,i,j in np.ndindex(3,3,3):
        def numerator(F,Fx):
            return (partial(i,F[l,j],Fx[l,j])+partial(j,F[l,i],Fx[l,i])
                    -partial(l,F[i,j],Fx[i,j]))/2
        base = numerator(H,Hx)-sum(H[l,m]*G[m,i,j] for m in range(3))
        deriv = numerator(Hx,Hxx)-sum(Hx[l,m]*G[m,i,j]+H[l,m]*Gx[m,i,j] for m in range(3))
        DC[l,i,j] = I[l]*base
        DCx[l,i,j] = I[l]*deriv+Ix[l]*base
    trG = [sum(G[l,l,m] for l in range(3)) for m in range(3)]
    trGx = [sum(Gx[l,l,m] for l in range(3)) for m in range(3)]
    div = np.zeros((3,N,dim),complex)
    divx = np.zeros_like(div)
    for i in range(3):
        F = [I[j]*H[j,i] for j in range(3)]
        Fx = [Ix[j]*H[j,i]+I[j]*Hx[j,i] for j in range(3)]
        div[i] = (Fx[0]+im*F[1]+sum(trG[j]*F[j] for j in range(3))
                  -sum(G[l,j,i]*I[j]*H[j,l] for j,l in np.ndindex(3,3)))
        divx[i] = (Ixx[0]*H[0,i]+2*Ix[0]*Hx[0,i]+I[0]*Hxx[0,i]
                   +im*Fx[1]+sum(trGx[j]*F[j]+trG[j]*Fx[j] for j in range(3))
                   -sum((Gx[l,j,i]*I[j]+G[l,j,i]*Ix[j])*H[j,l]
                        +G[l,j,i]*I[j]*Hx[j,l] for j,l in np.ndindex(3,3)))
    e2 = 3/16
    C = np.zeros_like(div)
    Cx = np.zeros_like(div)
    for i in range(3):
        C[i] = div[i]-partial(i,P,Px)+4*e2/B*partial(i,Q,Qx)
        Cx[i] = (divx[i]-partial(i,Px,Pxx)+4*e2/B*partial(i,Qx,Qxx)
                 -4*e2*Bx/B**2*partial(i,Q,Qx))
    E = np.zeros_like(H)
    EM = np.zeros_like(H)
    gauge = np.zeros_like(H)
    D = 2*e2/(3*B**2)
    for i,j in np.ndindex(3,3):
        ric = (DCx[0,i,j]+im*DC[1,i,j]+sum(trG[m]*DC[m,i,j] for m in range(3))
               -sum(DC[l,j,m]*G[m,i,l]+G[l,j,m]*DC[m,i,l] for l,m in np.ndindex(3,3)))
        # Full trace-reversed internal equations. Isotropic terms are needed for validation.
        E[i,j] = (ric-hessian(i,j,PS)+DC[0,i,j]*Bx/B
                  -(partial(i,P,Px)*(j==0)+partial(j,P,Px)*(i==0))*Bx/(2*B)
                  -D*H[i,j])
        EM[i,j] = -H[i,j]/(2*B)
        if i == j:
            E[i,j] += 2*D*P/I[i]
            EM[i,j] -= 2*D*Q/I[i]
        gauge[i,j] = ((partial(i,C[j],Cx[j])+partial(j,C[i],Cx[i]))/2
                      -sum(G[l,i,j]*C[l] for l in range(3)))
    def lap(f,fx,fxx):
        return I[0]*fxx+Ix[0]*fx-mode**2*I[1]*f
    dlap = -I[0]*div[0]*Bx
    for i,j in np.ndindex(3,3):
        hessB = (Bxx if i == 0 and j == 0 else 0)-G[0,i,j]*Bx
        dlap -= I[i]*I[j]*H[i,j]*hessB
    fibre = (lap(B*P,Bx*P+B*Px,Bxx*P+2*Bx*Px+B*Pxx)+dlap+8*e2/(3*B)*P,
             P-16*e2/(3*B)*Q)
    maxwell = (B*lap(Q,Qx,Qxx)-P,Q)
    result = (H, P, Q, I, E, EM, gauge, C, fibre, maxwell)
    return result + (Cx,B,Bx,Ix) if extras else result


def matrices(k,n,weight=1.,nquad=None,mode=2):
    y,w = leggauss(nquad or max(40,3*n))
    H,P,Q,I,E,EM,gauge,C,fibre,maxwell = operators((1+y)/2,k,n,mode=mode)
    gram = P.conj().T@(w[:,None]*P)+Q.conj().T@(w[:,None]*Q)
    L0 = P.conj().T@(w[:,None]*fibre[0])+Q.conj().T@(w[:,None]*maxwell[0])
    L1 = P.conj().T@(w[:,None]*fibre[1])+Q.conj().T@(w[:,None]*maxwell[1])
    for i,j in np.ndindex(3,3):
        test = (w[:,None]*I[i]*I[j]*H[i,j]).conj().T
        gram += test@H[i,j]
        L0 += test@(E[i,j]-weight*gauge[i,j])
        L1 += test@EM[i,j]
    # On this basis, components with odd psi index are imaginary throughout.
    G = gram.real
    L0,L1 = L0.real,L1.real
    lower = la.cholesky(G,lower=True)
    change = la.solve_triangular(lower.T,np.eye(len(G)))
    rho, vect = la.eig(-(change.T@L0@change),change.T@L1@change)
    return rho,change@vect


def defects(k,n,vals,vect,nquad=None,mode=2):
    y,w = leggauss(nquad or max(47,3*n+7))
    H,P,Q,I,E,EM,gauge,C,fibre,maxwell = operators((1+y)/2,k,n,mode=mode)
    def lin(T):
        return T@vect
    def power(T):
        return np.sum(w[:,None]*abs(T)**2,axis=0)/2
    norm = power(lin(P))+power(lin(Q))
    for i,j in np.ndindex(3,3):
        norm += power(np.sqrt(I[i]*I[j])*lin(H[i,j]))
    mixed = sum(power(np.sqrt(I[i])*lin(C[i])) for i in range(3))
    angular = sum(power(np.sqrt(I[i]*I[j])*(lin(E[i,j])+vals*lin(EM[i,j])))
                  for i,j in np.ndindex(3,3))
    others = sum(power(lin(a)+vals*lin(b)) for a,b in (fibre,maxwell))
    return [np.sqrt(v/norm) for v in (mixed,angular,others)]


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--k',type=float,default=1.)
    ap.add_argument('--n',type=int,default=12)
    ap.add_argument('--gauge',type=float,default=1.)
    ap.add_argument('--hi',type=float,default=4.)
    opts=ap.parse_args()
    vals,vect = matrices(opts.k,opts.n,opts.gauge)
    idx=np.where((vals.real>-25)&(vals.real<opts.hi)&(abs(vals.imag)<1e-4))[0]
    idx=idx[np.argsort(vals.real[idx])]
    res=defects(opts.k,opts.n,vals[idx],vect[:,idx])
    for m,c,i,o in zip(vals[idx],*res):
        print(f'{m.real: .10f}  C={c:.2g}  Eij={i:.2g}  E2/M={o:.2g}')
