"""Symbolic checks for Theorem 2, parts 3 and 4 (solution.md 3.5).  g = h + N^2 dtheta^2, h = e^{2A}(dx^2+dy^2), u = u(x,y), m = 2, mu and lambda constants.
E_ij = [K_h h - Hess N/N - 2 Hess u/u - lam h]_ij and E_N = -Lap N/N - 2<dN,du>/(N u) - lam are the components of (Ric - lam g) - (2/u) Hess u.
(1) off shell, for arbitrary A, N, u:  with D f = Lap_h f + 2<d log u, df>, P = |dN|^2 + lam N^2/4,
    D P - <d log N, dP> - 2|Hess N + (lam N/4) h|^2 - 4(<dN,du>/u + lam N/4)^2 = 2 E(dN,dN) - 2<dN, d(N E_N)> + (lam/2) N^2 E_N ;  so the left side is 0 for solutions.
(2) where du = 0:  3q - |dF|^2 + N^2(mu/u^2 - 3 lam/2) = -|dN|_h^2 + N^2(mu/u^2 - 3 lam/2), and with |dN|^2 = 1 - lam N^2/4 this is -1 + N^2(mu/u^2 - 5 lam/4).
(3) on the cone g = dt^2 + t^2 gamma/3 with the rotation field: P = 1 - (2/3) sin^2 phi and kappa = -1.
(4) Lemma 3: for l = 3..12 all homogeneous solutions of x Lap k = 2 dk/dx satisfy (3.8).
(5) the example after Theorem 2: g = dr^2/f + 16 M^2 f dtheta^2 + dz^2, f = 1-2M/r, u = r solves u Ric = 2 Hess u with mu = 1, is smooth at r = 2M, and kappa is not constant.
Exit code 1 if a residual is not 0."""
import sympy as sp, sys
bad=[]
def zero(n,z): z=sp.simplify(z); print('  %s: %s'%(n,z),flush=True); bad.extend([n] if z!=0 else [])
x,y=sp.symbols('x y',real=True); lam,mu=sp.symbols('lambda mu',positive=True); V=(x,y); d=sp.diff
A,N,u=[sp.Function(n)(x,y) for n in 'ANu']
def geo(A,N,u):
    ax,ay=d(A,x),d(A,y); G={(0,0,0):ax,(0,0,1):ay,(0,1,1):-ax,(1,0,0):-ay,(1,0,1):ax,(1,1,1):ay}; e=sp.exp(2*A)
    H=lambda f: sp.Matrix(2,2,lambda i,j: d(f,V[i],V[j])-sum(G[(k,min(i,j),max(i,j))]*d(f,V[k]) for k in (0,1))); lap=lambda f:(d(f,x,2)+d(f,y,2))/e; ip=lambda f,g:(d(f,x)*d(g,x)+d(f,y)*d(g,y))/e
    return e,H,lap,ip,-lap(A)
e,H,lap,ip,K=geo(A,N,u); I=sp.eye(2)
E=K*e*I-H(N)/N-2*H(u)/u-lam*e*I; EN=-lap(N)/N-2*ip(N,u)/(N*u)-lam
P=ip(N,N)+lam*N**2/4; Q=H(N)+lam*N/4*e*I; dN=sp.Matrix([d(N,x),d(N,y)])/e
left=lap(P)+2*ip(u,P)/u-ip(N,P)/N-2*sum(Q[i,j]**2 for i in (0,1) for j in (0,1))/e**2-4*(ip(N,u)/u+lam*N/4)**2
right=2*(dN.T*E*dN)[0]-2*ip(N,N*EN)+lam/2*N**2*EN
zero('(1) identity for P, off shell',sp.expand(sp.simplify(sp.expand(left-right))))
# (2) hhat = h/N^2, F = -log N - 2 log u, L = log u: norms of hhat are N^2 times norms of h
F=-sp.log(N)-2*sp.log(u); L=sp.log(u); kap=3*N**2*ip(L,L)-N**2*ip(F,F)+N**2*(mu/u**2-sp.Rational(3,2)*lam); s={d(u,x):0,d(u,y):0}
zero('(2) kappa where du=0',sp.expand((kap+ip(N,N)-N**2*(mu/u**2-sp.Rational(3,2)*lam)).subs(s))); n2=sp.symbols('n2',positive=True)
zero('    bound',sp.expand(-(1-lam*n2/4)+n2*(mu/u**2-sp.Rational(3,2)*lam)-(-1+n2*(mu/u**2-sp.Rational(5,4)*lam))))
# (3) cone in the coordinates x = sqrt(3) log t, y = phi:  dt^2 + t^2 dphi^2/3 = (t^2/3)(dx^2+dy^2)
t=sp.exp(x/sp.sqrt(3)); Ac=sp.log(t/sp.sqrt(3)); Nc=t*sp.sin(y)/sp.sqrt(3); uc=t/sp.sqrt(3); e,H,lap,ip,K=geo(Ac,Nc,uc)
zero('(3) cone: P - 1 + (2/3) sin^2',ip(Nc,Nc)-1+sp.Rational(2,3)*sp.sin(y)**2); zero('    cone: kappa + 1',Nc**2*K+Nc*lap(Nc)-ip(Nc,Nc)+1)
E=K*e*I-H(Nc)/Nc-2*H(uc)/uc; zero('    cone solves the equation (D part)',sum(sp.simplify(E[i,j])**2 for i in (0,1) for j in (0,1))); zero('    cone solves the equation (circle part)',-lap(Nc)/Nc-2*ip(Nc,uc)/(Nc*uc)); zero('    cone: mu - 1',uc*(lap(uc)+ip(Nc,uc)/Nc)+ip(uc,uc)-1)
# (4)
th=sp.symbols('theta',real=True); tot=0
for l in range(3,13):
    c=sp.symbols('c0:%d'%(l+1)); k=sum(c[i]*x**i*y**(l-i) for i in range(l+1)); so=sp.solve(sp.Poly(sp.expand(x*(d(k,x,2)+d(k,y,2))-2*d(k,x)),x,y).coeffs(),c,dict=True)[0]; T=sp.expand(k.subs(so)).subs({x:sp.cos(th),y:sp.sin(th)},simultaneous=True)
    tot+=abs(sp.simplify((l-3)*(l+1)*sp.integrate(sp.expand(T*sp.cos(th)),(th,-sp.pi/2,sp.pi/2))+3*(T.subs(th,sp.pi/2)+T.subs(th,-sp.pi/2))))
zero('(4) Green identity of Lemma 3, l = 3..12',tot)
# (5) x = r, y = z are not isothermal, so use the 3-dimensional metric directly
r,z,Ms=sp.symbols('r z M',positive=True); X=(r,z,th); f=1-2*Ms/r; g=sp.diag(1/f,1,16*Ms**2*f); gi=g.inv(); r3=range(3); C=[[[sum(gi[i,a]*(d(g[a,j],X[k])+d(g[a,k],X[j])-d(g[j,k],X[a])) for a in r3)/2 for k in r3] for j in r3] for i in r3]
ric=lambda j,k:sum(d(C[i][j][k],X[i])-d(C[i][j][i],X[k])+sum(C[i][i][a]*C[a][j][k]-C[i][k][a]*C[a][j][i] for a in r3) for i in r3); hs=lambda i,j:d(r,X[i],X[j])-C[0][i][j]
zero('(5) Schwarzschild x line: equation',sum(sp.simplify(ric(i,j)-2*hs(i,j)/r)**2 for i in r3 for j in r3)); zero('    mu - 1',r*sum(gi[i,i]*hs(i,i) for i in r3)+gi[0,0]-1); N5=4*Ms*sp.sqrt(f); zero('    |dN|^2 - 1 at r = 2M',(f*d(N5,r)**2).subs(r,2*Ms)-1)
R3=sum(gi[i,i]*ric(i,i) for i in r3); k5=R3*N5**2/2-2*ric(2,2)-f*d(N5,r)**2; w=2*Ms/r; zero('    kappa + 1 - (1-4w^3+3w^4), w = 2M/r',k5+1-(1-4*w**3+3*w**4))
print('ALL ZERO' if not bad else 'NONZERO: %s'%bad); sys.exit(bool(bad))
