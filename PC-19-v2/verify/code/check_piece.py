"""R12/R13: the residuals of gen_piece2.py are the components of the equations of (4.1) in the frame g (exact check with sympy): Ricci tensor of g = e^{2A}(dx^2+dal^2)+sin^2(al)e^{2B} dth^2 computed from the Christoffel symbols"""
import sympy as sp, sys
from gen_piece2 import R,D,s as ss,c as cc,M,Lam
x,a,th=sp.symbols('x a th',real=True); Bf,Lf,Ef=[sp.Function(n)(x,a) for n in 'BLE']; X=(x,a,th); Af=Bf+sp.sin(a)**2*Ef; g=sp.diag(sp.exp(2*Af),sp.exp(2*Af),sp.sin(a)**2*sp.exp(2*Bf)); gi=g.inv(); r3=range(3)
G=[[[sum(gi[i,l]*(sp.diff(g[l,j],X[k])+sp.diff(g[l,k],X[j])-sp.diff(g[j,k],X[l])) for l in r3)/2 for k in r3] for j in r3] for i in r3]
def ric(j,k): return sum(sp.diff(G[i][j][k],X[i])-sp.diff(G[i][j][i],X[k])+sum(G[i][i][l]*G[l][j][k]-G[i][k][l]*G[l][j][i] for l in r3) for i in r3)
def hess(i,j): return sp.diff(Lf,X[i],X[j])-sum(G[k][i][j]*sp.diff(Lf,X[k]) for k in r3)
dl=[sp.diff(Lf,z) for z in X]; T=[[ric(i,j)-2*hess(i,j)-(24/M-4)*dl[i]*dl[j]-((M-4)*sp.exp(-2*Lf)+(6-M)*Lam)*g[i,j] for j in r3] for i in r3]
S=sum(gi[i,i]*hess(i,i) for i in r3)+2*sum(gi[i,i]*dl[i]**2 for i in r3)-M/2*(sp.exp(-2*Lf)-Lam)
sub={}
for n,f in zip('BLE',(Bf,Lf,Ef)):
    for d,v in (('',f),('x',f.diff(x)),('a',f.diff(a)),('xx',f.diff(x,2)),('xa',f.diff(x,a)),('aa',f.diff(a,2))): sub[D[n+d]]=v
P=[r.subs({ss:sp.sin(a),cc:sp.cos(a)}).subs(sub) for r in R]; e2=sp.exp(2*Af)
# T_xx - T_aa ~ R3, T_xa ~ R4, T_thth ~ R2, S ~ R1, trace_h - T_thth part with S ~ R5
t2=-T[2][2]*e2/g[2,2]; tr=T[0][0]+T[1][1]
C=[('L equation',S*e2-P[0]),('N equation',t2-P[1]),('trace-free 1',(T[0][0]-T[1][1])+P[2]),('trace-free 2',T[0][1]+P[3]),('Gauss',tr+t2+2*S*e2+2*P[4])]
bad=0
for n,e in C:
    z=sp.simplify(sp.expand(sp.simplify(sp.expand_trig(sp.expand(e))))); print(n,z); bad+=z!=0
print('ALL ZERO' if bad==0 else 'NONZERO'); sys.exit(bad>0)
