#!/usr/bin/env python3
"""Check of the formulas used for the ends of the totally geodesic surface T in Part H, H.1 (iii).
Surface z = f(x,y) in Euclidean space, with |A| = O(r^{-1-tau}):
(a) Hess_T r (t,t)/|grad_T r| is the geodesic curvature of C_s = T n {|x| = s};
(b) L'(s) = int_{C_s} kappa/|grad_T r|;
(c) |d<x,n>/dr| = |A(x^T,x^T)| r/|x^T|^2 along the orthogonal curves;
(d) the geodesic curvature of s^{-1}C_s in the unit sphere is small, the total geodesic curvature tends to 2 pi."""
import numpy as np
tau=0.6
# height function with f ~ r^{1-tau} cos(2 phi): |A| ~ r^{-1-tau}
def f(x,y):
    q=1+x*x+y*y; return 0.7*(x*x-y*y)/q*q**((1-tau)/2)
h=1e-4
def d1(x,y,k=1.0):
    e=h*k
    fx=(f(x+e,y)-f(x-e,y))/(2*e); fy=(f(x,y+e)-f(x,y-e))/(2*e); return fx,fy
def d2(x,y,k=1.0):
    e=3e-3*k
    fxx=(f(x+e,y)-2*f(x,y)+f(x-e,y))/e**2; fyy=(f(x,y+e)-2*f(x,y)+f(x,y-e))/e**2
    fxy=(f(x+e,y+e)-f(x+e,y-e)-f(x-e,y+e)+f(x-e,y-e))/(4*e*e); return fxx,fxy,fyy
def curve(s,n=4096):
    """C_s as a curve: for every angle solve rho^2 + f^2 = s^2"""
    ph=2*np.pi*np.arange(n)/n; c,si=np.cos(ph),np.sin(ph); rho=np.full(n,float(s))
    for _ in range(60):
        g=rho**2+f(rho*c,rho*si)**2-s*s
        e=1e-5*s; gp=((rho+e)**2+f((rho+e)*c,(rho+e)*si)**2-(rho-e)**2-f((rho-e)*c,(rho-e)*si)**2)/(2*e)
        rho=rho-g/gp
    return np.array([rho*c,rho*si,f(rho*c,rho*si)]).T
def dspec(X):
    n=len(X); k=np.fft.fftfreq(n,1/n); k[n//2]=0
    return np.real(np.fft.ifft(1j*k[:,None]*np.fft.fft(X,axis=0),axis=0))
def data(s):
    X=curve(s); n=len(X); D=dspec(X); sp=np.linalg.norm(D,axis=1); t=D/sp[:,None]; dt=dspec(t)/sp[:,None]
    fx,fy=d1(X[:,0],X[:,1],s); W=np.sqrt(1+fx**2+fy**2); N=np.array([-fx,-fy,np.ones(n)]).T/W[:,None]
    fxx,fxy,fyy=d2(X[:,0],X[:,1],s)
    A=lambda V: (fxx*V[:,0]**2+2*fxy*V[:,0]*V[:,1]+fyy*V[:,1]**2)/W      # <D_V V, N> for curves in T
    xn=(X*N).sum(1); xT=X-xn[:,None]*N; g=np.linalg.norm(xT,axis=1)/s     # |grad_T r|
    eta=xT/np.linalg.norm(xT,axis=1)[:,None]
    kap=-(dt*eta).sum(1)                                                  # geodesic curvature of C_s in T
    kap2=(1+xn*A(t))/s/g                                                  # Hess_T r(t,t)/|grad_T r|
    L=(sp*2*np.pi/n).sum(); dL=(kap/g*sp*2*np.pi/n).sum(); tot=(kap*sp*2*np.pi/n).sum()
    y=X/s; M=np.cross(y,t); kS=s*(dt*M).sum(1)                            # geodesic curvature of s^{-1}C_s in S^2
    return dict(X=X,N=N,xn=xn,xT=xT,A=A,kap=kap,kap2=kap2,L=L,dL=dL,tot=tot,kS=np.abs(kS).max(),sA=np.abs(xn).max())
ok=True
for s in (3.0,10.0,100.0,1000.0):
    d=data(s); e=1e-3*s; dLn=(data(s+e)['L']-data(s-e)['L'])/(2*e)
    a=np.abs(d['kap']-d['kap2']).max()*s; b=abs(dLn-d['dL'])
    # (c): derivative of <x,N> along the curve with velocity x^T r/|x^T|^2
    X=d['X']; v=d['xT']*(s/(d['xT']**2).sum(1))[:,None]; hh=1e-3
    def xnat(P):
        fx,fy=d1(P[:,0],P[:,1],s); W=np.sqrt(1+fx**2+fy**2); return (P[:,2]-fx*P[:,0]-fy*P[:,1])/W
    def lift(P): Q=P.copy(); Q[:,2]=f(Q[:,0],Q[:,1]); return Q
    num=(xnat(lift(X+hh*v))-xnat(lift(X-hh*v)))/(2*hh); ana=-d['A'](d['xT'])*s/(d['xT']**2).sum(1)
    c=np.abs(num-ana).max()
    print(f"s={s:7.1f} (a) {a:.1e} (b) {b:.1e} (c) {c:.1e} | L/s={d['L']/s:.5f} total curv/2pi={d['tot']/2/np.pi:.5f} max|k_S2|={d['kS']:.3f}, times s^tau: {d['kS']*s**tau:.3f}; max|<x,n>|/s^(1-tau)={d['sA']/s**(1-tau):.3f}")
    ok&= a<1e-4 and b<1e-4 and c<1e-4
assert ok; print("all checks passed")
