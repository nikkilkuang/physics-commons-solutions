# derive div k in modes by CAS (even + odd), for f general function
import sympy as sp
ta,r,th,ph=sp.symbols('tau r theta phi',positive=True)
L=sp.Symbol('L'); f=sp.Function('f')(r)
Yf=sp.Function('Y')(th); s,c=sp.sin(th),sp.cos(th); Yt=sp.diff(Yf,th); Ytt=sp.diff(Yf,th,2)
A,B,I,J,G,P,Q=[sp.Function(n)(r) for n in 'A B I J G P Q'.split()]
X=[ta,r,th,ph]; g=sp.diag(f,1/f,r**2,r**2*s**2); gi=g.inv()
v=[0,s*Yt]; vthph=sp.diff(v[1],th)-2*(c/s)*v[1]
k=sp.zeros(4,4)
k[0,0]=2*A*Yf*f; k[1,1]=B*Yf/f; k[1,2]=k[2,1]=I*Yt; k[1,3]=k[3,1]=P*s*Yt
k[2,2]=r**2*(J*Yf+G*Ytt); k[3,3]=r**2*(J*Yf*s**2+G*s*c*Yt); k[2,3]=k[3,2]=r**2*Q*vthph
Gam=[[[sum(gi[i,l]*(sp.diff(g[l,j],X[m])+sp.diff(g[l,m],X[j])-sp.diff(g[j,m],X[l])) for l in range(4))/2 for m in range(4)] for j in range(4)] for i in range(4)]
def cov(i,j,m): # nabla_m k_ij
    return sp.diff(k[i,j],X[m])-sum(Gam[l][i][m]*k[l,j]+Gam[l][j][m]*k[i,l] for l in range(4))
div=[sum(gi[i,i]*cov(i,j,i) for i in range(4)) for j in range(4)]
d2=-c/s*Yt-L*Yf; d3=sp.diff(d2,th).subs(Ytt,d2)
Y0,Y1=sp.symbols('Y0 Y1')
red=lambda e: sp.simplify(sp.expand(e.doit()).subs(sp.diff(Yf,th,3),d3).subs(Ytt,d2).subs(Yt,Y1).subs(Yf,Y0))
dv=[red(e) for e in div]
print('div_tau',dv[0]); 
a=sp.simplify(dv[1]/Y0); b=sp.simplify(dv[2]/Y1); pp=sp.simplify(dv[3]/(s*Y1)/r**2)
print('a =',sp.expand(a)); print('b =',sp.expand(b)); print('p =',sp.expand(pp))
