# Brute-force check of the two formulas for Ein+3g in Lemma 5.2(c)/Appendix B for ds^2=N^2 dt^2+u^4|dx|^2,
# with arbitrary functions u(x,y,z), P(x,y,z), N=P/u.
import sympy as sp
t,x,y,z=sp.symbols('t x y z')
X=[t,x,y,z]
u=sp.Function('u')(x,y,z); P=sp.Function('P')(x,y,z)
N=P/u
g=sp.diag(N**2,u**4,u**4,u**4); gi=sp.diag(1/N**2,u**-4,u**-4,u**-4)
n=4
G=[[[sp.simplify(gi[a,a]*(sp.diff(g[a,b],X[c])+sp.diff(g[a,c],X[b])-sp.diff(g[b,c],X[a]))/2) for c in range(n)] for b in range(n)] for a in range(n)]
def ric(b,c):
    return sum(sp.diff(G[a][b][c],X[a])-sp.diff(G[a][b][a],X[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in range(n)) for a in range(n))
R=sp.Matrix(n,n,lambda b,c: sp.expand(ric(b,c)))
S=sum(gi[a,a]*R[a,a] for a in range(n))
E=(R-S*g/2+3*g)
a=[sp.diff(u,q)/u for q in X[1:]]; b=[sp.diff(P,q)/P for q in X[1:]]
lap=lambda F: sum(sp.diff(F,q,2) for q in X[1:])
ok=[]
for i in range(3):
    for j in range(3):
        d=1 if i==j else 0
        F=-(sp.diff(u,X[1+i],X[1+j])/u+sp.diff(P,X[1+i],X[1+j])/P)+3*(a[i]*b[j]+a[j]*b[i])+d*(lap(u)/u+lap(P)/P-2*sum(a[k]*b[k] for k in range(3))+3*u**4)
        ok.append(sp.simplify(E[1+i,1+j]-F)==0)
F=N**2*(3+4*u**-5*lap(u))
ok.append(sp.simplify(E[0,0]-F)==0)
ok.append(all(sp.simplify(E[0,i])==0 for i in (1,2,3)))
print('ij-components (9), tau-tau, mixed:',ok)
