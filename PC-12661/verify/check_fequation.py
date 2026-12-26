"""Check of (3.5)<->(3.6): for generic metric g, functions f,N and trace-free K, with E:=k K'_11+K'_22+K'_33, K'=h-K,
   div(N grad f/W) = (C/W)(E-(1-k)K_11) - k (S/W) n_1 .   Evaluated at random rational points with 40 digits."""
import sympy as sp, random
random.seed(5)
X=sp.symbols('x y z'); c=sp.Rational(27,20)
def poly(s,c0): return c0+s*sum(sp.Rational(random.randint(-9,9),10)*m for m in (X[0],X[1],X[2],X[0]*X[1],X[1]*X[2],X[0]**2,X[2]**2,X[0]*X[2],X[1]**2))
g=sp.zeros(3); K=sp.zeros(3)
for i in range(3):
    for j in range(i,3):
        g[i,j]=g[j,i]=poly(sp.Rational(1,5),1 if i==j else 0); K[i,j]=K[j,i]=poly(1,sp.Rational(random.randint(-5,5),7))
f=poly(2,1); N=poly(sp.Rational(1,2),2); gi=g.inv(); dg=g.det()
K=K-g*sum(gi[i,j]*K[i,j] for i in range(3) for j in range(3))/3                      # trace-free
fd=[sp.diff(f,x) for x in X]; fu=[sum(gi[i,j]*fd[j] for j in range(3)) for i in range(3)]; f2=sum(fd[i]*fu[i] for i in range(3))
S2=N**2*f2; W=sp.sqrt(1+S2/c)
lhs=sum(sp.diff(sp.sqrt(dg)*N*fu[i]/W,X[i]) for i in range(3))/sp.sqrt(dg)
Gam=[[[sum(gi[a,e]*(sp.diff(g[e,b],X[k])+sp.diff(g[e,k],X[b])-sp.diff(g[b,k],X[e])) for e in range(3))/2 for k in range(3)] for b in range(3)] for a in range(3)]
for t in range(3):
    pt={x:sp.Rational(random.randint(-5,5),20) for x in X}; ev=lambda e: sp.N(sp.sympify(e).subs(pt),40)
    GI=gi.subs(pt).evalf(40); FD=[ev(e) for e in fd]; FU=[ev(e) for e in fu]; NN=ev(N); n=[ev(sp.diff(N,x))/NN for x in X]
    Hs=[[ev(sp.diff(f,X[i],X[j]))-sum(ev(Gam[a][i][j])*FD[a] for a in range(3)) for j in range(3)] for i in range(3)]
    s2=ev(S2); S=sp.sqrt(s2); C=sp.sqrt(1+s2); k=c/(c+s2); Wn=sp.sqrt(1+s2/c); ab=sp.sqrt(ev(f2)); e1=[u/ab for u in FU]
    h=[[NN/C*(Hs[i][j]+n[i]*FD[j]+n[j]*FD[i]) for j in range(3)] for i in range(3)]; KN=[[ev(K[i,j]) for j in range(3)] for i in range(3)]
    Kp=[[h[i][j]-KN[i][j] for j in range(3)] for i in range(3)]
    tr=lambda A: sum(GI[i,j]*A[i][j] for i in range(3) for j in range(3)); q11=lambda A: sum(e1[i]*e1[j]*A[i][j] for i in range(3) for j in range(3))
    E=tr(Kp)-(1-k)*q11(Kp); n1=sum(e1[i]*n[i] for i in range(3))
    rhs=C/Wn*(E-(1-k)*q11(KN))-k*S/Wn*n1
    print('lhs=%s rhs=%s diff=%.1e'%(sp.N(ev(lhs),12),sp.N(rhs,12),abs(ev(lhs)-rhs)))
