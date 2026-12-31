"""Nonlinear contour dynamics for two periodic interfaces f1<f2 (theta=th1 below f1, th2 above f2, 0 in the gap), K(x,y)=(x^2+y^2)^(-al).
 v_i(x) = -th1 int K(x-x',f_i(x)-f_1(x'))(f_1'(x')-f_i'(x))dx' + th2 int K(x-x',f_i(x)-f_2(x'))(f_2'(x')-f_i'(x))dx'
Quadrature: trapezoid; for i=k with zeta-correction of the |x-x'|^{-2al} singularity (error O(h^{5-2al})).
Periodisation: K + sum_n [K(x+nL,y)+K(x-nL,y)-2K(nL,0)], tail by Gegenbauer/Hurwitz-zeta expansion. The subtracted constant is a
common Galilean shift. No Fourier formula of strip.py is used here."""
import numpy as np
from scipy.special import zeta, eval_gegenbauer
def zeta_neg(s):   # Riemann zeta for s<1 via mpmath (scalar)
    import mpmath as mp; return float(mp.zeta(s))
class Strip:
    def __init__(s,N,L,al,t1,t2,nim=8):
        s.N,s.L,s.al,s.th=N,L,al,(t1,t2); s.h=L/N; s.x=s.h*np.arange(N)
        s.k=2*np.pi/L*np.fft.fftfreq(N,1/N); s.nim=nim
        d=s.x[:,None]-s.x[None,:]; s.d=(d+L/2)%L-L/2       # in [-L/2,L/2)
        s.z=[zeta(2*al+n,nim+1) for n in (2,4,6,8,10,12)]
        s.zc=zeta_neg(2*al-2)
    def der(s,f,n=1): 
        g=(1j*s.k)**n; 
        if s.N%2==0 and n%2==1: g=g.copy(); g[s.N//2]=0
        return np.fft.ifft(g*np.fft.fft(f)).real
    def Kreg(s,x,y):
        al,L=s.al,s.L; r2=x*x+y*y; out=np.zeros_like(r2)
        for n in range(1,s.nim+1): out+=((x+n*L)**2+y*y)**(-al)+((x-n*L)**2+y*y)**(-al)-2*(n*L)**(-2*al)
        r=np.sqrt(r2); c=np.divide(x,r,out=np.zeros_like(r),where=r>0)
        for z,n in zip(s.z,(2,4,6,8,10,12)): out+=2*z*r**n*eval_gegenbauer(n,al,c)*L**(-2*al-n)
        return out
    def rhs(s,f):
        al,h=s.al,s.h; fp=[s.der(g) for g in f]; v=[]
        for i in (0,1):
            tot=0
            for k,sg in ((0,-1),(1,1)):
                D=f[i][:,None]-f[k][None,:]; dfp=fp[k][None,:]-fp[i][:,None]
                r2=s.d**2+D**2
                if i==k: np.fill_diagonal(r2,1.0)
                Kk=r2**(-al)
                if i==k: np.fill_diagonal(Kk,0.0)
                I=h*((Kk+s.Kreg(s.d,D))*dfp).sum(1)
                if i==k:
                    f2,f3=s.der(f[i],2),s.der(f[i],3); q=1+fp[i]**2
                    I-=s.zc*h**(3-2*al)*(f3*q**(-al)-2*al*fp[i]*f2**2*q**(-al-1))
                tot=tot+sg*s.th[k]*I
            v.append(tot)
        return np.array(v)
