"""Symbolic checks for Theorem 2, part 0 and part 1 (all from 3x3 tensors in coordinates).  Every residual is asserted to be exactly 0; exit code 1 otherwise.
(1) General circle-invariant metric g=h+N^2(dtheta+A1 dx+A2 dy)^2, h=e^{2a}(dx^2+dy^2), u=u(x,y), E=u(Ric-lam g)-m Hess u (real m):
    E(d/dtheta, X)= -+ (1/(2 N u^{m-1})) d_{Jx}(w u^m) for the horizontal lifts X of d/dx, d/dy, with w=*(xi^dxi)=N^3 e^{-2a}(A2_x-A1_y).
(2) Cotton tensor of g=N^2(dtheta^2+hhat), all 27 components: C_{a theta theta}=-kappa_a/2, C_{abc}=(kappa_a hhat_bc-kappa_b hhat_ac)/2, the others follow by symmetry or vanish.
(3) kappa = R|xi|^2/2 - 2Ric(xi,xi) - |D xi|^2/2 with xi=d/dtheta, so kappa extends smoothly to the axis, where it is -|D xi|^2/2 = -1.
(4) Cone dt^2+t^2 h, u=t v, over a surface, equation u Ric = 2 Hess u: tangential part is v(Ric_h-3h)=2 Hess_h v, the other parts vanish."""
import sympy as sp, itertools, sys
x,y,th=sp.symbols('x y theta'); X=(x,y,th); lam,m=sp.symbols('lambda m',positive=True); d=sp.diff; BAD=[]
def zero(name,xs):
    xs=[sp.simplify(z) for z in xs]; print(name,'max residual:',0 if all(z==0 for z in xs) else [z for z in xs if z!=0],flush=True); BAD.extend([name] if any(z!=0 for z in xs) else [])
def geometry(g,X=X):
    gi=g.inv(); R3=range(len(X))
    G=[[[sp.simplify(sum(gi[i,s]*(d(g[s,j],X[k])+d(g[s,k],X[j])-d(g[j,k],X[s])) for s in R3)/2) for k in R3] for j in R3] for i in R3]
    Ric=sp.zeros(len(X))
    for j in R3:
        for k in range(j,len(X)): Ric[j,k]=Ric[k,j]=sum(d(G[i][j][k],X[i])-d(G[i][j][i],X[k])+sum(G[i][i][s]*G[s][j][k]-G[i][k][s]*G[s][j][i] for s in R3) for i in R3)
    return gi,G,Ric
def hessian(u,G,X=X): return sp.Matrix(len(X),len(X),lambda i,j: d(u,X[i],X[j])-sum(G[k][i][j]*d(u,X[k]) for k in range(len(X))))
a,N,u,A1,A2=[sp.Function(n)(x,y) for n in ('a','N','u','A1','A2')]
al=sp.Matrix([A1,A2,1]); g=sp.diag(sp.exp(2*a),sp.exp(2*a),0)+N**2*al*al.T; gi,G,Ric=geometry(g); E=u*(Ric-lam*g)-m*hessian(u,G)
w=N**3*sp.exp(-2*a)*(d(A2,x)-d(A1,y)); P=w*u**m; c=1/(2*N*u**(m-1))
zero('(1) E(xi,X_x)-c d_y(w u^m), E(xi,X_y)+c d_x(w u^m), c=u^(1-m)/(2N):',[E[2,0]-A1*E[2,2]-c*d(P,y),E[2,1]-A2*E[2,2]+c*d(P,x)])
W=sp.Function('W')(x,y); g=N**2*sp.diag(sp.exp(2*W),sp.exp(2*W),1); gi,G,Ric=geometry(g); R=sp.simplify(sum(gi[i,i]*Ric[i,i] for i in range(3))); S=(Ric-R/4*g).applyfunc(sp.simplify)
cov=lambda i,j,k: d(S[j,k],X[i])-sum(G[s][i][j]*S[s,k]+G[s][i][k]*S[j,s] for s in range(3))
kap=-sp.exp(-2*W)*(d(W,x,2)+d(W,y,2)); hh=lambda i,j: sp.exp(2*W) if i==j else 0; res=[]
for i,j,k in itertools.product(range(3),repeat=3):
    t=0
    if i<2 and j==2 and k==2: t=-d(kap,X[i])/2
    elif i==2 and j<2 and k==2: t=d(kap,X[j])/2
    elif max(i,j,k)<2: t=(d(kap,X[i])*hh(j,k)-d(kap,X[j])*hh(i,k))/2
    res.append(sp.expand(cov(i,j,k)-cov(j,i,k)-t))
zero('(2) Cotton tensor, 27 components minus formula:',res)
xi=sp.Matrix([0,0,1]); xil=g*xi; D=sp.Matrix(3,3,lambda i,j: d(xil[j],X[i])-sum(G[s][i][j]*xil[s] for s in range(3)))    # nabla_i xi_j
zero('(3) nabla xi antisymmetric, kappa-[R|xi|^2/2-2Ric(xi,xi)-|D xi|^2/2]:',list(D+D.T)+[kap-(R*g[2,2]/2-2*Ric[2,2]-sum(gi[i,i]*gi[j,j]*D[i,j]**2 for i in range(3) for j in range(3))/2)])
t=sp.symbols('t',positive=True); Y=(t,x,y); v=sp.Function('v')(x,y); g=sp.diag(1,t**2*sp.exp(2*W),t**2*sp.exp(2*W)); gi,G,Ric=geometry(g,Y); E=t*v*Ric-2*hessian(t*v,G,Y)
g2=sp.diag(sp.exp(2*W),sp.exp(2*W)); _,G2,Ric2=geometry(g2,(x,y)); T=v*(Ric2-3*g2)-2*hessian(v,G2,(x,y))
zero('(4) cone: tt, t-tangential, tangential minus t[v(Ric_h-3h)-2Hess_h v]:',[E[0,0],E[0,1],E[0,2]]+[E[1+i,1+j]-t*T[i,j] for i in (0,1) for j in (0,1)])
print('ALL ZERO' if not BAD else 'NONZERO: %s'%BAD); sys.exit(bool(BAD))
