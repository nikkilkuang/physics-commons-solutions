"""[N] Zero modes of the electric horizons (Theorem 6, Remark 3 in Section 12.6): values of e^{2|eps|} for which the linearised electric equations (A=0, E=e=C=1)
    Ric = Hess Gam/Gam - dGam^2/(2 Gam^2) + gam/(2 Gam^2) ,   Lap Gam = -2 + 2/Gam
at the member with Gam=(ax+y/a)^2, a=e^eps, have a solution with the charges (m,0) under U(1)^2, m>=2.
Such perturbations are invariant under K=d/dphi2 and phi2 -> -phi2.  The orbit space is a disc with the pole x=1 and the boundary x=0; for m>=2 no conformal vector field of the disc has the charge m, so every perturbation has exactly one representative
    gam = V^2(1+2v)dphi2^2 + (1+2w)(Gam dx^2/(xy)+lam11 dphi1^2) ,  Gam(1+f) ,   v,w,f = y^(m/2) * (smooth function of x) * cos(m phi1) ,   v=w at the axis x=0.
All 5 equations are linearised with sympy without further reduction; v,w,f are polynomials of degree n times y^(m/2); s = smallest singular value of the overdetermined system (collocation) divided by the largest one; the zero modes are the minima of s with s -> 0.
usage: zero_modes_electric.py        output: zero_modes_electric.txt"""
import os
for v_ in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(v_,'1')
import numpy as np, sympy as sp, sys
from scipy.optimize import minimize_scalar
x,p1,p2,a,m,t=sp.symbols('x phi1 phi2 a m t',positive=True); y=1-x; v,w,f=[sp.Function(k)(x) for k in 'vwf']; c=sp.cos(m*p1); X=(x,p1,p2); R=range(3)
def family():       # the family D of Section 4 for Gamma_+=a^2, Gamma_-=1/a^2, E=1 (lam12=0)
    Gp,Gm=a**2,1/a**2; G=Gp*x**2+Gm*y**2+2*x*y; P1=Gp**3*x**3+3*Gp**2*x**2*y+3*Gp*x*y**2+y**3; P2=Gm**3*y**3+3*Gm**2*y**2*x+3*Gm*y*x**2+x**3
    return sp.factor(G),[sp.factor(G/(x*y)),sp.factor(4*y*P1/G**2),sp.factor(4*x*P2/G**2)]
G0,g0=family()
def residual(gg,G):
    gi=[1/q for q in gg]; D=lambda F,i:sp.diff(F,X[i]); Gm=[[[(gi[i]*((D(gg[i],k) if i==j else 0)+(D(gg[i],j) if i==k else 0)-(D(gg[j],i) if j==k else 0))/2) for k in R] for j in R] for i in R]
    Ric=lambda b,k:sum(D(Gm[l][b][k],l) for l in R)-sum(D(Gm[l][b][l],k) for l in R)+sum(Gm[l][l][q]*Gm[q][b][k]-Gm[l][k][q]*Gm[q][b][l] for l in R for q in R)
    H=lambda b,k:D(D(G,b),k)-sum(Gm[l][b][k]*D(G,l) for l in R); E=lambda b,k:Ric(b,k)-H(b,k)/G+D(G,b)*D(G,k)/(2*G**2)-(gg[b]/(2*G**2) if b==k else 0)
    return [E(0,0)*x*y,E(1,1)/y,E(2,2)/x,E(0,1),sum(gi[i]*H(i,i) for i in R)+2-2/G]
pt=residual([g0[0]*(1+2*t*w*c),g0[1]*(1+2*t*w*c),g0[2]*(1+2*t*v*c)],G0*(1+t*f*c)); assert all(sp.simplify(e.subs(t,0))==0 for e in pt)       # the background solves the equations
sy=sp.symbols('v0:3 w0:3 f0:3'); lin=[]
for i,e in enumerate(pt):
    q=sp.diff(e,t).subs(t,0).doit()
    for k,u in enumerate((v,w,f)): q=q.subs(sp.diff(u,x,2),sy[3*k+2]).subs(sp.diff(u,x),sy[3*k+1]).subs(u,sy[3*k])
    q=sp.expand(sp.simplify(q/(sp.sin(m*p1) if i==3 else c))); assert not q.has(p1); lin.append([sp.factor(q.coeff(s)) for s in sy])
L=sp.lambdify((x,a,m),lin,'numpy')
def smin(l,mm,n=16,vec=False):      # l = a^2 = e^{2 eps}
    aa=np.sqrt(l); N=3*n; z=(1-np.cos(np.pi*(np.arange(N)+.5)/N))/2; T=np.polynomial.chebyshev.chebvander(2*z-1,n-1); dT=np.array([np.polynomial.chebyshev.chebval(2*z-1,np.polynomial.chebyshev.chebder(np.eye(n)[k])) if k else 0*z for k in range(n)]).T*2; d2=np.array([np.polynomial.chebyshev.chebval(2*z-1,np.polynomial.chebyshev.chebder(np.eye(n)[k],2)) if k>1 else 0*z for k in range(n)]).T*4
    Y=1-z; h=mm/2; J=[T,dT-h/Y[:,None]*T,d2-2*h/Y[:,None]*dT+(h*(h-1)/Y**2)[:,None]*T]                # value, first, second derivative of y^h T_k, divided by y^h
    C=[[np.broadcast_to(np.asarray(L(z,aa,mm)[e][k],float),z.shape) for k in range(9)] for e in range(5)]; W=(z*Y)[:,None]                                # weight x y removes the poles of the coefficients at the ends
    M=np.concatenate([np.concatenate([sum(C[e][3*q+d][:,None]*J[d] for d in range(3))*W for q in range(3)],1) for e in range(5)]); b=np.polynomial.chebyshev.chebvander(np.array([-1.]),n-1); M=np.concatenate([M,np.concatenate([b,-b,0*b],1)*10])
    s=np.linalg.svd(M,compute_uv=False); return s[-1]/s[0]
if __name__=='__main__':
    print('charge m: minima of s over 0.5 <= e^{2 eps} <= 3 with s -> 0 (n = degree of the polynomials + 1)')
    for mm in range(2,7):
        g=np.exp(np.linspace(np.log(.5),np.log(3),121)); s=np.array([smin(l,mm) for l in g]); out=[]
        for i in range(1,len(g)-1):
            if s[i]<s[i-1] and s[i]<s[i+1]:
                r=[minimize_scalar(lambda l:smin(l,mm,n),bounds=(g[i-1],g[i+1]),method='bounded',options=dict(xatol=1e-12)) for n in (12,16,20)]; out.append((g[i],[(q.x,q.fun) for q in r]))
        for _,q in out: print('  m=%d :'%mm,'   '.join('n=%d: %.7f (s=%.0e)'%(n,l,fv) for n,(l,fv) in zip((12,16,20),q)),flush=True)
        if not out: print('  m=%d : none'%mm)
