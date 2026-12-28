"""Symbolic checks for the auxiliary family (beta = 24/M):  Ric^ = beta dphi^2 + V g^,  Lap^ phi = V'/(2 beta), V = 2(3e^{-4phi}-2e^{-6phi}).
(a) In the frame g = e^{-4phi} g^, w = e^{2phi}:  Ric_g = Hess w/w + (beta-8)/4 dw^2/w^2 + [(6-M)+(M-4)/w] g and Lap_g w = -M (w-1).
    For M=4 this is the physical equation u(Ric-lambda g)=2 Hess u with u^2=w, lambda=2, mu=2.
(b) M=3: g round of radius 1, w = 1+eps*y, y a first spherical harmonic, is an exact solution for all |eps|<1."""
import sympy as sp, sys
t,th,ps=sp.symbols('t theta psi'); M,eps=sp.symbols('M epsilon',positive=True); X=[t,th,ps]
def geom(g):
    gi=g.inv(); n=3
    G=[[[sp.expand(sum(gi[i,s]*(sp.diff(g[s,j],X[k])+sp.diff(g[s,k],X[j])-sp.diff(g[j,k],X[s])) for s in range(n))/2) for k in range(n)] for j in range(n)] for i in range(n)]
    R=sp.zeros(n)
    for j in range(n):
        for k in range(n):
            R[j,k]=sum(sp.diff(G[i][j][k],X[i])-sp.diff(G[i][j][i],X[k])+sum(G[i][i][s]*G[s][j][k]-G[i][k][s]*G[s][j][i] for s in range(n)) for i in range(n))
    H=lambda f: sp.Matrix(3,3,lambda j,k: sp.diff(f,X[j],X[k])-sum(G[i][j][k]*sp.diff(f,X[i]) for i in range(n)))
    return gi,R,H
# (a) test the frame change on a generic diagonal metric with arbitrary functions of (t,theta): identities hold off shell in the form
#   Ric^ - beta dphi^2 - V g^ = Ric_g - [Hess w/w + ... ] - (scalar equation) g
A,B,C,p=[sp.Function(n)(t,th) for n in 'ABCp']; beta=24/M
g=sp.diag(sp.exp(2*A),sp.exp(2*B),sp.exp(2*C)); gh=sp.exp(4*p)*g
gi,R,H=geom(g); ghi,Rh,Hh=geom(gh)
V=2*(3*sp.exp(-4*p)-2*sp.exp(-6*p)); dV=24*(sp.exp(-6*p)-sp.exp(-4*p)); w=sp.exp(2*p)
dp=sp.Matrix([sp.diff(p,x) for x in X]); dw=sp.Matrix([sp.diff(w,x) for x in X])
Eh=Rh-beta*dp*dp.T-V*gh; laph=sum(ghi[i,i]*Hh(p)[i,i] for i in range(3)); Sh=laph-dV/(2*beta)
Eg=R-H(w)/w-(beta-8)/4*dw*dw.T/w**2-((6-M)+(M-4)/w)*g; lapw=sum(gi[i,i]*H(w)[i,i] for i in range(3)); Sg=lapw+M*(w-1)
s0=sp.simplify(sp.expand(Sh*2*w*sp.exp(4*p)-Sg)); print('scalar eq:',s0)
D=(Eh-Eg+2*Sh*gh).applyfunc(lambda e: sp.simplify(sp.expand(e))); print('tensor eq (Ric^-..)-(Ric_g-..)+2(scalar) g^ :',D)
# (b)
g=sp.diag(1,sp.sin(t)**2,sp.sin(t)**2*sp.sin(th)**2); gi,R,H=geom(g); w=1+eps*sp.cos(t); dw=sp.Matrix([sp.diff(w,x) for x in X]); m3=3; be=sp.Integer(8)
E=(R-H(w)/w-(be-8)/4*dw*dw.T/w**2-((6-m3)+(m3-4)/w)*g).applyfunc(sp.simplify); s1=sp.simplify(sum(gi[i,i]*H(w)[i,i] for i in range(3))+m3*(w-1)); print('M=3 exact family:',E,s1)
ok=s0==0 and s1==0 and D==sp.zeros(3) and E==sp.zeros(3); print('ALL ZERO' if ok else 'NONZERO'); sys.exit(not ok)
