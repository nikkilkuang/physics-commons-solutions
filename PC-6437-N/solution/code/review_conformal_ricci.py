import sympy as sp
def ricci(g,x):
    n=len(x); gi=g.inv()
    G=[[[sum(gi[i,l]*(sp.diff(g[l,j],x[k])+sp.diff(g[l,k],x[j])-sp.diff(g[j,k],x[l])) for l in range(n))/2 for k in range(n)] for j in range(n)] for i in range(n)]
    R=sp.zeros(n)
    for j in range(n):
        for k in range(n):
            R[j,k]=sp.simplify(sum(sp.diff(G[i][j][k],x[i])-sp.diff(G[i][j][i],x[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(n)) for i in range(n)))
    return R,G
def hess(u,G,x):
    n=len(x); return sp.Matrix(n,n,lambda i,j: sp.diff(u,x[i],x[j])-sum(G[l][i][j]*sp.diff(u,x[l]) for l in range(n)))
def test(name,g,u,x):
    R,G=ricci(g,x); H=hess(u,G,x)
    print(name,'static eq residual',sp.simplify(H-u*R),'Ric(ghat)-2dl^2:',end=' ')
    gh=(u**2*g).applyfunc(sp.simplify); Rh,_=ricci(gh,x); l=sp.log(u)
    dl=sp.Matrix([sp.diff(l,a) for a in x]); print(sp.simplify(Rh-2*dl*dl.T))
    return
r,t,p,m,k,z=sp.symbols('r theta phi m kappa z',positive=True)
test('Schwarzschild',sp.diag(1/(1-2*m/r),r**2,r**2*sp.sin(t)**2),sp.sqrt(1-2*m/r),(r,t,p))
test('Levi-Civita/Kasner',sp.diag(r**(2*k*(k-1)),r**(2*k*(k-1)),r**(2*(1-k))),r**k,(r,z,p))
# conformal change of second fundamental form / geodesic curvature: Ahat = u(A + (d_nu log u) g)
