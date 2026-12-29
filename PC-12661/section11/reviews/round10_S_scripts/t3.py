# Independent check (reviewer S) of the reduction used for item 5 of B3:  gbar = e^{2s}(dx^2+dy^2) + b^2 dphi^2, b = rho e^{-U}, rho harmonic.
import sympy as sp
x,y,ph=sp.symbols('x y phi',real=True)
s=sp.Function('s')(x,y); U=sp.Function('U')(x,y)
rho=x**3-3*x*y**2+2*x+sp.Rational(7,2)      # Re(w^3+2w)+7/2, harmonic
b=rho*sp.exp(-U)
g=sp.diag(sp.exp(2*s),sp.exp(2*s),b**2); gi=g.inv(); X=[x,y,ph]
G=[[[sum(gi[i,l]*(sp.diff(g[l,j],X[k])+sp.diff(g[l,k],X[j])-sp.diff(g[j,k],X[l])) for l in range(3))/2 for k in range(3)] for j in range(3)] for i in range(3)]
def Ric(j,k): return sum(sp.diff(G[i][j][k],X[i])-sp.diff(G[i][j][i],X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in range(3)) for i in range(3))
R=sp.simplify(sum(gi[j,j]*Ric(j,j) for j in range(3)))
lap=lambda f: sp.diff(f,x,2)+sp.diff(f,y,2)
lhs=(rho/b)*R*b*sp.exp(2*s)*2*sp.pi
rhs=-4*sp.pi*rho*(lap(s-U)+sp.diff(U,x)**2+sp.diff(U,y)**2)+8*sp.pi*(sp.diff(rho,x)*sp.diff(U,x)+sp.diff(rho,y)*sp.diff(U,y))
print("Y R dV formula: difference =",sp.simplify(lhs-rhs))
# interface term: mean curvature of the curve {x=0} (normal +x) in gbar: H = e^{-s} d_x (s + log b)
n=sp.exp(-s); sqrtg=sp.exp(2*s)*b
H=sp.simplify(sp.diff(sqrtg*n,x)/sqrtg)     # div of the unit normal field of the family x = const
print("H - e^{-s} d_x(s+log b) =",sp.simplify(H-sp.exp(-s)*sp.diff(s+sp.log(b),x)))
print("Y H dA - 2 pi rho d_n(s - U) - 2 pi d_n rho =",sp.simplify((rho/b)*H*2*sp.pi*b*sp.exp(s)-2*sp.pi*rho*sp.diff(s-U,x)-2*sp.pi*sp.diff(rho,x)))
