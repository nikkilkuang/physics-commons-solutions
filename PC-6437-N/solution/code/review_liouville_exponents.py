#!/usr/bin/env python3
"""Lemma 17, sharp exponents. alpha = (g1 y1^2+g2 y2^2)/2 (alpha0=0).
 Fourier side: F = |eta|^{-s} P(theta), -P''+qP = s^2 P, q=4 g1 g2/D^2.  Smallest s: s0.
 Physical side (independent): T=r^k[a(2rr-1)+b(rt+tr)], p=r^k c, ODE system in phi:
   (k+2)a + b' = k c ; (k+2) b - a' = c' ;
   with A = Dh a, B = Dh b (Dh=g1 cos^2+g2 sin^2), K=k+2:  -A''+(2K+2)B'+K(K+2)A = 0.
 Solve the quadratic eigenvalue problem for k by Fourier collocation and look for k in (-1,1).
 Prediction: k = s-2; the L^2 growth exponent is beta = k+1 = s-1.
"""
import numpy as np, scipy.linalg as la
def fourier_D(n):
    # periodic spectral differentiation matrix on n (even) points of [0,2pi)
    h=2*np.pi/n; D=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            if i!=j: D[i,j]=0.5*(-1)**(i-j)/np.tan((i-j)*h/2)
    return D
def s_list(g1,g2,n=128):
    t=np.arange(n)*2*np.pi/n; D=fourier_D(n)
    q=4*g1*g2/(g1*np.cos(t)**2+g2*np.sin(t)**2)**2
    D2=D@D; 
    # second derivative matrix, exact formula
    h=2*np.pi/n
    D2=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            D2[i,j]= -(n*n/12+1/6.) if i==j else -0.5*(-1)**(i-j)/np.sin((i-j)*h/2)**2
    w=np.linalg.eigvalsh(-(D2+D2.T)/2+np.diag(q))
    return np.sqrt(w[:6])
def k_list(g1,g2,n=128):
    t=np.arange(n)*2*np.pi/n; D=fourier_D(n); h=2*np.pi/n
    I=np.eye(n); Dh=np.diag(g1*np.cos(t)**2+g2*np.sin(t)**2)
    D2=np.zeros((n,n))
    for i in range(n):
        for j in range(n):
            D2[i,j]= -(n*n/12+1/6.) if i==j else -0.5*(-1)**(i-j)/np.sin((i-j)*h/2)**2
    Z=np.zeros((n,n))
    # M0 + k M1 + k^2 M2 on (a,b,c)
    M0=np.block([[2*I, D, Z],[-D, 2*I, -D],[-D2@Dh+8*Dh, 6*D@Dh, Z]])
    M1=np.block([[I, Z, -I],[Z, I, Z],[6*Dh, 2*D@Dh, Z]])
    M2=np.block([[Z,Z,Z],[Z,Z,Z],[Dh,Z,Z]])
    N=3*n
    # linearise:  [0 I; -M0 -M1] z = k [I 0; 0 M2] z
    AA=np.block([[np.zeros((N,N)),np.eye(N)],[-M0,-M1]]); BB=np.block([[np.eye(N),np.zeros((N,N))],[np.zeros((N,N)),M2]])
    w,vec=la.eig(AA,BB)
    good=[]
    for i,k in enumerate(w):
        if np.isfinite(k) and abs(k.imag)<1e-6 and -0.9999<k.real<1.2:
            z=vec[:N,i]; res=np.linalg.norm((M0+k*M1+k*k*M2)@z)/np.linalg.norm(z)
            # smoothness: high Fourier content small
            a=z[:n]; fa=np.abs(np.fft.fft(a)); fb=np.abs(np.fft.fft(z[n:2*n])); fc=np.abs(np.fft.fft(z[2*n:]))
            hi=(fa[n//2-6:n//2+6].sum()+fb[n//2-6:n//2+6].sum()+fc[n//2-6:n//2+6].sum())/(fa.sum()+fb.sum()+fc.sum())
            if hi<1e-6: good.append((k.real,res,hi))
    good.sort()
    out=[]
    for g in good:
        if not out or abs(g[0]-out[-1][0])>1e-6: out.append(g)
    return out
print("g1/g2   s1=sqrt(1+3g1/g2)   s0 (sharp)   s0-2     |  physical-space homogeneous degrees k in (-1,1.2)")
for ratio in [1.0,0.9,0.5,0.25,0.1,0.02]:
    g2=1.0; g1=ratio
    s=s_list(g1,g2); ks=k_list(g1,g2)
    print(f"{ratio:5.2f}   {np.sqrt(1+3*ratio):8.5f}        {s[0]:8.5f}   {s[0]-2:8.5f} | ", [round(k[0],5) for k in ks], "  Fourier s-2:", np.round(s[:4]-2,5))
