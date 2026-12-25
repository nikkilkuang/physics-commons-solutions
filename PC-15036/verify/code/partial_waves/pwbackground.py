"""D=4 Schwarzschild + static l=2 tide in Regge-Wheeler gauge to second order; the spherical part of the second-order metric (p,q) as a series in M to order M^3."""
import sympy as sp
r,th,M,T=sp.symbols('r theta M T',positive=True); t,ph=sp.symbols('t phi'); X=[t,r,th,ph]
f=1-2*M/r; c=sp.cos(th); s=sp.sin(th); P=(3*c**2-1)/2; e=sp.sqrt(sp.Rational(2,3))
pa=sp.symbols('p0:4'); qa=sp.symbols('q0:4')
p=r**4*sum(pa[i]*(M/r)**i for i in range(4)); q=r**4*sum(qa[i]*(M/r)**i for i in range(4))
def ser(x): return [sp.simplify(sp.diff(x,T,k).subs(T,0)/sp.factorial(k)) for k in range(3)]
def ricci(g0,g1,g2):
    # perturbative Ricci to order T^2 with matrices of coefficient lists
    G=[g0,g1,g2]; I0=g0.inv(); I1=-(I0*g1*I0); I2=-(I0*g2*I0)+I0*g1*I0*g1*I0; I=[I0,I1,I2]
    def mul(a,b): return [sum((a[i]*b[k-i] for i in range(k+1)),0) for k in range(3)]
    dg=[[[[sp.diff(G[k][a,b],X[m]) for k in range(3)] for m in range(4)] for b in range(4)] for a in range(4)]
    low=[[[ [ (dg[a][b][m][k]+dg[a][m][b][k]-dg[b][m][a][k])/2 for k in range(3)] for m in range(4)] for b in range(4)] for a in range(4)]
    Gam=[[[ [sp.expand(sum(I[i][l,a]*low[a][b][m][k-i] for a in range(4) for i in range(k+1))) for k in range(3)] for m in range(4)] for b in range(4)] for l in range(4)]
    R={}
    for b in range(4):
        for m in range(b,4):
            out=[]
            for k in range(3):
                x=0
                for l in range(4):
                    x+=sp.diff(Gam[l][b][m][k],X[l])-sp.diff(Gam[l][b][l][k],X[m])
                    for a in range(4):
                        x+=sum(Gam[l][l][a][i]*Gam[a][b][m][k-i]-Gam[l][m][a][i]*Gam[a][b][l][k-i] for i in range(k+1))
                out.append(x)
            R[b,m]=out
    return R
def avg(x): x=sp.expand(sp.simplify(x).rewrite(sp.cos)); return sp.simplify(sp.integrate(sp.simplify(x*s),(th,0,sp.pi))/2)
def solve(kind):
    if kind=='E':
        H=r**2*f*e*P; K=(r**2-2*M**2)*e*P
        g0=sp.diag(-f,1/f,r**2,r**2*s**2); g1=sp.diag(-f*H,-H/f,-r**2*K,-r**2*s**2*K); g2=sp.diag(-f*p,q/f,0,0)
    else:
        k=sp.Symbol('k'); w=k*f*c*r                      # g_{t phi} = rho^2 W, W = T k f z
        g0=sp.diag(-f,1/f,r**2,r**2*s**2); g1=sp.zeros(4); g1[0,3]=g1[3,0]=r**2*s**2*w; g2=sp.diag(-f*p,q/f,0,0)
    R=ricci(g0,g1,g2)
    print(kind,'order T^0,T^1 Ricci:',{str(k):[sp.simplify(v[0]),sp.simplify(v[1])] for k,v in R.items() if sp.simplify(v[0])!=0 or sp.simplify(v[1])!=0})
    eq=[avg(R[0,0][2]),avg(R[1,1][2]),avg(R[2,2][2]+R[3,3][2]/s**2)]
    eqs=[]
    for x in eq:
        x=sp.series(sp.together(x),M,0,4).removeO(); x=sp.expand(x)
        eqs+=[co for co in (sp.Poly(sp.expand(x.coeff(M,j)*r**20),r).coeffs() for j in range(4)) for co in co]
    sol=sp.solve(eqs,list(pa)+list(qa),dict=True); print(kind,sol)
    return sol
if __name__=='__main__':
    solve('E'); solve('B')
