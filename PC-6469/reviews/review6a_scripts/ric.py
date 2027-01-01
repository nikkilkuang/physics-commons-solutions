# independent check of (6.1): R_ab=-4 g_ab, rational arithmetic at random points with symbolic derivatives
import sympy as sp, random
t,z,p,x,Y=sp.symbols('t z p x Y'); w,O=sp.Rational(3,7),sp.Rational(6,5); X=[t,z,p,x,Y]; W=x+Y
g=sp.zeros(5); g[0,0]=-(1+2*x*Y+Y**2-2*w*Y**2)+(1-x**2)*O**2; g[0,1]=g[1,0]=Y**2; g[0,2]=g[2,0]=(1-x**2)*O; g[2,2]=1-x**2; g[3,3]=1/(1-x**2); g[4,4]=1/Y**2; g=g/W**2
d1=[[[sp.diff(g[a,b],c) for c in X] for b in range(5)] for a in range(5)]; d2=[[[[sp.diff(d1[a][b][c],X[e]) for e in range(5)] for c in range(5)] for b in range(5)] for a in range(5)]
for k in range(3):
    s={x:sp.Rational(random.randint(-20,90),100),Y:sp.Rational(random.randint(110,300),100)}
    G=g.subs(s); I=G.inv(); D=[[[d1[a][b][c].subs(s) for c in range(5)] for b in range(5)] for a in range(5)]; H=[[[[d2[a][b][c][e].subs(s) for e in range(5)] for c in range(5)] for b in range(5)] for a in range(5)]
    L=[[[ (D[a][b][c]+D[a][c][b]-D[b][c][a])/2 for c in range(5)] for b in range(5)] for a in range(5)]          # Gamma_abc, first index lowered
    U=[[[sum(I[a,e]*L[e][b][c] for e in range(5)) for c in range(5)] for b in range(5)] for a in range(5)]
    def R4(a,b,c,d): return (H[a][d][b][c]+H[b][c][a][d]-H[a][c][b][d]-H[b][d][a][c])/2+sum(L[e][b][c]*U[e][a][d]-L[e][b][d]*U[e][a][c] for e in range(5))
    m=max(abs(sum(I[a,c]*R4(a,b,c,d) for a in range(5) for c in range(5))+4*G[b,d]) for b in range(5) for d in range(b,5)); print('point',s,'max |R_bd+4g_bd| =',m)
