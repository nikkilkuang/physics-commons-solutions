#!/usr/bin/env python3
"""Greybody factors Gamma_{s,l}(w) of Schwarzschild for massless fields s=0,1/2,1,2.

Units 2M=1 (r_h=1).  Regge-Wheeler:  psi'' + (w^2-V) psi = 0 in r*, with
  s=0,1,2 : V = f [ l(l+1)/r^2 + (1-s^2)/r^3 ],  f=1-1/r
  s=1/2   : V = W^2 + dW/dr*,  W = (l+1/2) sqrt(f)/r,  l=j=1/2,3/2,...
The solution that is purely ingoing at the horizon is built from a Frobenius series, integrated
outwards, and matched to the 1/r asymptotic series of e^{+-i w r*}.
Gamma = 1/|A_in|^2 ; flux conservation |A_in|^2-|A_out|^2 = 1 is the error monitor.
Output: data/greybody_s*.npz  (w grid in units 1/r_h, Gamma[l,w], max flux error)
"""
import sys, os, numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.integrate import solve_ivp
os.environ.setdefault("OMP_NUM_THREADS","1")
HERE=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(HERE,"..","data")

RFAC=1.0

def V(r,s,l):
    f=1-1/r
    if s==0.5:
        k=l+0.5; W=k*np.sqrt(f)/r
        dWdr=k*(0.5/(r*r*np.sqrt(f))/r-np.sqrt(f)/r**2)
        return W*W+f*dWdr
    return f*(l*(l+1)/r**2+(1-s*s)/r**3)

def gamma(s,l,w):
    """transmission probability; returns (Gamma, flux error)"""
    # start close to the horizon: psi = e^{-i w r*}; integrate in r* so the start is a plain wave.
    # r-1 ~ e^{r*-1}; V ~ e^{r*} (s integer) or e^{r*/2} (s=1/2, V~ (k/2) sqrt(f)) -> first-order WKB correction via tiny V
    x0 = 1e-10 if s!=0.5 else 1e-16
    # Frobenius-type start: psi=e^{-iw r*}(1+a1*g), handled by using x0 tiny.
    # integrate with variable y=ln(r-1): r*=r+y ; dr*/dy = r  (since dr*/dr=r/(r-1))
    y0=np.log(x0)
    # outer matching radius: the 1/r series needs w*r >> l(l+1)/2 ; RFAC lets one test the independence of this choice
    rmax=RFAC*max((30.0+0.7*l*(l+1.0))/w,12.0)
    y1=np.log(rmax-1)
    def rhs(y,u):
        r=1+np.exp(y)
        if s==0.5:
            fr=np.exp(y)/r; k=l+0.5; sf=np.sqrt(fr)
            v=k*k*fr/r**2 + fr*k*(0.5/(r**3*sf)-sf/r**2)
        else:
            fr=np.exp(y)/r; v=fr*(l*(l+1)/r**2+(1-s*s)/r**3)
        return [r*u[1], r*(v-w*w)*u[0]]
    rs0=1+x0+y0
    p0=np.exp(-1j*w*rs0)
    sol=solve_ivp(rhs,(y0,y1),[p0,-1j*w*p0],method="DOP853",rtol=1e-11,atol=1e-13)
    r=1+np.exp(sol.t[-1]); rs=r+sol.t[-1]; psi,dpsi=sol.y[0,-1],sol.y[1,-1]
    # asymptotic series e^{i w r*} sum a_n/r^n (outgoing) and complex conjugate (ingoing)
    if s==0.5: return match_half(l,w,r,rs,psi,dpsi)
    L=l*(l+1); b=1-s*s
    a=[1.0+0j]
    # f(f h')' + 2 i w f h' - f(L/r^2+b/r^3) h =0 with h=sum a_n r^-n ; divide by f: (f h')' +2iw h' -(L/r^2+b/r^3)h=0
    # f h'' + h'/r^2 + 2iw h' - ... : coefficient of r^{-n-1}:
    for n in range(1,26):
        t=(n*(n-1)-L)*a[n-1]
        if n>=2: t+=-((n-2)*(n-1)+(n-2)+b)*a[n-2]
        a.append(t/(2j*w*n))
    # optimal truncation
    terms=np.array([a[n]*r**(-n) for n in range(len(a))]); m=trunc(terms)
    h=terms[:m].sum(); hp=sum(-n*a[n]*r**(-n-1) for n in range(m))
    f=1-1/r
    out=np.exp(1j*w*rs)*h; dout=np.exp(1j*w*rs)*(1j*w*h+f*hp); inn,dinn=np.conj(out),np.conj(dout)
    W=out*dinn-dout*inn
    Ain=(out*dpsi-dout*psi)/W; Aout=(psi*dinn-dpsi*inn)/W
    G=1/abs(Ain)**2
    return G, abs((abs(Ain)**2-abs(Aout)**2)-1)*G

def match_half(l,w,r,rs,psi,dpsi):
    # numerically stable matching through local WKB phase-amplitude to 4th order in V/w^2 (V~k^2/r^2 at large r)
    # use series in 1/r obtained by plugging h=sum a_n r^{-n/1}; sqrt(f) expanded in 1/r
    k=l+0.5; Nn=26
    # expand v(r)=V/f = k^2/r^2 + k*(0.5/(r^3 sqrt f) - sqrt f/r^2) in powers of 1/r
    from math import comb
    sq=[1.0]; isq=[1.0]
    c=1.0; d=1.0
    for n in range(1,Nn+2):
        c*= (0.5-(n-1))/n*(-1); sq.append(c)
        d*= (-0.5-(n-1))/n*(-1); isq.append(d)
    v=np.zeros(Nn+6); v[2]+=k*k
    for n in range(Nn+2):
        if n+3<len(v): v[n+3]+=0.5*k*isq[n]
        if n+2<len(v): v[n+2]-=k*sq[n]
    a=[1.0+0j]
    for n in range(1,Nn):
        t=n*(n-1)*a[n-1]
        if n>=2: t+=-((n-2)*(n-1)+(n-2))*a[n-2]
        t-=sum(v[j]*a[n+1-j] for j in range(2,n+2))
        a.append(t/(2j*w*n))
    terms=np.array([a[n]*r**(-n) for n in range(len(a))]); m=trunc(terms)
    h=terms[:m].sum(); hp=sum(-n*a[n]*r**(-n-1) for n in range(m)); f=1-1/r
    out=np.exp(1j*w*rs)*h; dout=np.exp(1j*w*rs)*(1j*w*h+f*hp); inn,dinn=np.conj(out),np.conj(dout)
    W=out*dinn-dout*inn
    Ain=(out*dpsi-dout*psi)/W; Aout=(psi*dinn-dpsi*inn)/W
    G=1/abs(Ain)**2
    return G, abs((abs(Ain)**2-abs(Aout)**2)-1)*G

def trunc(terms):
    """index where the asymptotic series starts to grow (exact zeros of the coefficients are skipped)"""
    A=np.abs(terms); best=len(A)
    nz=[n for n in range(1,len(A)) if A[n]>0]
    for i in range(1,len(nz)):
        if A[nz[i]]>A[nz[i-1]] and nz[i]>4: best=nz[i]; break
    return best

def job(a): return gamma(*a)

if __name__=="__main__":
    s=float(sys.argv[1]); nw=int(sys.argv[2]) if len(sys.argv)>2 else 120
    workers=int(sys.argv[3]) if len(sys.argv)>3 else 2
    wmax=float(sys.argv[4]) if len(sys.argv)>4 else 3.2
    lmax_n=int(sys.argv[5]) if len(sys.argv)>5 else 8
    tag=sys.argv[6] if len(sys.argv)>6 else ""
    x,wt=np.polynomial.legendre.leggauss(nw); w=0.5*wmax*(x+1); wt=0.5*wmax*wt
    ls=[s+i for i in range(lmax_n)] if s>0 else list(range(lmax_n))
    tasks=[(s if s==0.5 else int(s),l if s==0.5 else int(l),wi) for l in ls for wi in w]
    with ProcessPoolExecutor(workers) as ex: res=list(ex.map(job,tasks,chunksize=8))
    G=np.array([r[0] for r in res]).reshape(len(ls),nw); E=np.array([r[1] for r in res]).reshape(len(ls),nw)
    np.savez(os.path.join(DATA,f"greybody_s{s:g}{tag}.npz"),s=s,ls=np.array(ls,float),w=w,wt=wt,G=G,E=E)
    print(f"s={s:g} l={ls[0]}..{ls[-1]} nw={nw} max flux-normalised error {E.max():.1e}")
