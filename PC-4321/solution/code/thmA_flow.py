#!/usr/bin/env python3
"""Theorem A, numerical illustration: integrate the smooth dyonic flow AdS2xS2xS1 -> locally AdS5 (lambda=0), Lambda=-4 (L=1).
 usage: thmA_flow.py a       (a = S^2 radius of the horizon, any a>0)
 Starts from the power series at r=0 (recursion of the Briot-Bouquet system) and integrates with DOP853.
 Prints constraint violation, monotonicity checks and the AdS5 asymptotics."""
import sys, numpy as np
from scipy.integrate import solve_ivp
l=4.0
def series(a,N=14):
    """coefficients of B, D-ln a, f in powers of r with B'+2D'=1 at r=0 (order-by-order linear solve)"""
    p2=a*a/2; q2=a*a/2+1.5*l*a**4
    def expser(c,k):       # exp(k*sum c_n r^n), c_0=0
        e=np.zeros(N+3); e[0]=1
        for n in range(1,N+3): e[n]=sum(j*k*c[j]*e[n-j] for j in range(1,n+1))/n
        return e
    mul=lambda x,y: np.array([sum(x[j]*y[n-j] for j in range(n+1)) for n in range(N+3)])
    der=lambda c: np.array([ (n+1)*c[n+1] for n in range(N+2)]+[0.0])
    B=np.zeros(N+3); D=np.zeros(N+3); f=np.zeros(N+3)
    psi0=3*l+1/a**2; f[2]=psi0
    B[1]=3*a*a*l/(9*a*a*l+2); D[1]=(3*a*a*l+1)/(9*a*a*l+2)
    def sources():
        e2=expser(-2*B-4*D,1.0)*q2/a**4; b2=expser(D,-4.0)*p2/a**4; s=expser(D,-2.0)/a**2
        one=np.zeros(N+3); one[0]=1
        return l*one+4/3*e2+2/3*b2, l*one-2/3*(e2-b2), s+l*one-2/3*e2-4/3*b2
    M=np.array([[4/3*q2/a**4, 8/3*(q2-p2)/a**4],[4/3*q2/a**4, -2/a**2+8/3*q2/a**4+16/3*p2/a**4]])
    def res():
        A_,Bq,Cq=sources(); S=der(B)+2*der(D); fp=der(f)
        ra=0.5*(der(fp)+mul(S,fp))-A_
        rb=mul(f,der(der(B)))+mul(fp,der(B))+mul(mul(f,S),der(B))-Bq
        rc=mul(f,der(der(D)))+mul(fp,der(D))+mul(mul(f,S),der(D))-Cq
        return ra,rb,rc
    for n in range(1,N+1):
        # f_{n+2} from (a) at order r^n ; then B_{n+1},D_{n+1}: coefficient of order r^{n+1} in (b),(c)
        ra,_,_=res(); f[n+2]-=ra[n]/(0.5*(n+2)*(n+1))
        if n>=1:
            m=n+1
            _,rb,rc=res()
            Lin=psi0*(m*(m-1)+2*m)*np.eye(2)-M
            d=np.linalg.solve(Lin,-np.array([rb[m],rc[m]])); B[m]+=d[0]; D[m]+=d[1]
    ra,rb,rc=res()
    return B,D,f,max(abs(ra[:N]).max(),abs(rb[:N]).max(),abs(rc[:N]).max())
def run(a,rmax=1e4):
    p2=a*a/2; q2=a*a/2+1.5*l*a**4; B,D,f,rs=series(a)
    r0=0.02*min(1,a)
    P=lambda c,r: sum(c[n]*r**n for n in range(len(c)-2)); dP=lambda c,r: sum(n*c[n]*r**(n-1) for n in range(1,len(c)-2))
    y0=[P(B,r0),dP(B,r0),np.log(a)+P(D,r0),dP(D,r0),P(f,r0),dP(f,r0)]
    def src(B,D): e2=q2*np.exp(-2*B-4*D); b2=p2*np.exp(-4*D); return e2,b2,np.exp(-2*D)
    def rhs(r,y):
        B,Bp,D,Dp,f,fp=y; e2,b2,s=src(B,D); S=Bp+2*Dp
        return [Bp,(l-2/3*(e2-b2)-fp*Bp)/f-S*Bp,Dp,(s+l-2/3*e2-4/3*b2-fp*Dp)/f-S*Dp,fp,2*(l+4/3*e2+2/3*b2)-S*fp]
    so=solve_ivp(rhs,[r0,rmax],y0,method='DOP853',rtol=1e-12,atol=1e-14,dense_output=True)
    B,Bp,D,Dp,f,fp=so.y; e2,b2,s=src(B,D); S=Bp+2*Dp; r=so.t
    con=fp*S/2+f*(2*Bp*Dp+Dp**2)-s-1.5*l+e2+b2
    scale=np.abs(fp*S/2)+f*(2*Bp*Dp+Dp**2)+s+1.5*l+e2+b2
    print(f'a={a}: series residual {rs:.1e}; steps {len(r)}, reached r={r[-1]:.3g}, success={so.success}')
    print(f'  max |constraint|/scale = {np.max(np.abs(con)/scale):.1e};  min B\'={Bp.min():.3e}, min D\'={Dp.min():.3e}, min f={f.min():.3e}; S within [1/(1+r),3/(3+r)]: {bool(np.all(S>=1/(1+r)-1e-12) and np.all(S<=3/(3+r)+1e-12))}')
    rc=3/S[-1]-r[-1]
    for R in (1e2,1e3,1e4):
        y=so.sol(R); x=R+rc
        print(f'  r={R:8.0f}: f/(r+r0)^2={y[4]/x**2:.10f} (AdS5: 1), (r+r0)B\'={y[1]*x:.8f}, (r+r0)D\'={y[3]*x:.8f}, e^B/(r+r0)={np.exp(y[0])/x:.8f}, e^D/(r+r0)={np.exp(y[2])/x:.8f}')
if __name__=='__main__':
    for a in ([float(z) for z in sys.argv[1:]] or [0.05,0.3,1.0,5.0]): run(a)
