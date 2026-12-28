"""Common high-precision helpers (python-flint, ball arithmetic) for extremal Kerr-(A)dS resonances.
E=-D(z)>0 on the black-hole branch z_*<z<3; H_z y = -(p0 y')'+V_z y ; resonance: H_z y = E n(n+1) y."""
from flint import arb, arb_mat, ctx, fmpq
def params(z):
    lam=3*(1-z)/(3+z); d=z*(1-z)/(3+z); E=z-lam; return lam,d,E
def cheb_nodes(M):  # M positive Gauss-Chebyshev nodes of a 2M-point grid: exact parity handling
    pi=arb.pi(); return [((pi*(2*i+1))/(4*M)).cos() for i in range(M)]
def cheb_table(xs,deg): # T_j, T_j', T_j'' values
    T=[];D=[];S=[]
    for x in xs:
        t=[arb(1),x];d=[arb(0),arb(1)];s=[arb(0),arb(0)]
        for j in range(2,deg+1):
            t.append(2*x*t[-1]-t[-2]); d.append(2*t[j-1]+2*x*d[-1]-d[-2]); s.append(4*d[j-1]+2*x*s[-1]-s[-2])
        T.append(t);D.append(d);S.append(s)
    return T,D,S
def mid(a): return arb(a.mid())
def resonance_border(z,n,parity,M,algorithm=None):
    """bordered collocation system for (H_z-E n(n+1))y=0, y=(1-x^2)*sum c_j T_{2j+parity}; returns (s, coeffs)"""
    lam,d,E=params(z); xs=cheb_nodes(M); T,D,S=cheb_table(xs,2*M+2)
    A=arb_mat(M+1,M+1); rhs=arb_mat(M+1,1)
    for i,x in enumerate(xs):
        o=1-x*x; e=1+d*x*x
        for k in range(M):
            j=2*k+parity; t,t1,t2=T[i][j],D[i][j],S[i][j]
            y=o*t; y1=-2*x*t+o*t1; y2=-2*t-4*x*t1+o*t2
            p0=o*e; p1=-2*x*e+2*d*x*o
            V=4-4*d-2*lam+2*d*x*x
            A[i,k]=-(p0*y2+p1*y1)+(V-E*n*(n+1))*y+4*(1+d)**2*x*x/e*t
        A[i,M]=1
    for k in range(M): A[M,k]=1               # normalisation: y/(1-x^2)=1 at x=1
    rhs[M,0]=1
    sol=A.solve(rhs) if algorithm is None else A.solve(rhs,algorithm=algorithm); return sol[M,0],[sol[k,0] for k in range(M)]
def find_resonance(z0,l,n,M,bits,it=9):
    ctx.prec=bits; par=l%2; h=arb(2)**(-20); a=arb(z0); b=a+h
    fa=mid(resonance_border(a,n,par,M)[0]); fb=mid(resonance_border(b,n,par,M)[0])
    for _ in range(it):
        c=mid(b-fb*(b-a)/(fb-fa)); a,fa,b=b,fb,c
        if abs(float((b-a).mid()))==0 or abs(b-a)<arb(2)**(-int(bits*0.9)): break
        fb=mid(resonance_border(b,n,par,M)[0])
    return b
