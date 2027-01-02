# Exact check (rational arithmetic) of the pointwise identity behind (6.1), for a general surface,
# general u, omega, trace-free S and general V. No equation is assumed: the residuals of N.(1.1), N.(1.2)
# are carried along.  Expected:
# div( uS(Z,.) - om Z + phi grad u ) = u<S,V_*> - om tr V_* + N(grad u) + (1/2) phi u |S|^2 + E1(Z) + phi E2
# E1 = div(uS) - d om + A_F(grad u,.),   E2 = Lap u + H om - u K
import sympy as sp, random
random.seed(1)
x,y=sp.symbols('x y'); c=[x,y]
def rp(deg=3,seed=None):
    return sum(sp.Rational(random.randint(-5,5),random.randint(1,4))*x**i*y**j for i in range(deg+1) for j in range(deg+1-i))
F=sp.Matrix([x+rp()/20, y+rp()/20, rp()/3])
V=sp.Matrix([rp(),rp(),rp()])
u=3+rp(); om=rp()
Fx=[F.diff(v) for v in c]
g=sp.Matrix(2,2,lambda i,j: Fx[i].dot(Fx[j])); gi=g.inv(); dg=g.det()
nn=Fx[0].cross(Fx[1]); n=nn/sp.sqrt(dg)
pt={x:sp.Rational(1,7),y:sp.Rational(-2,9)}
# A_F(X,Y)=<D_X n, dF Y>
A=sp.Matrix(2,2,lambda i,j: n.diff(c[i]).dot(Fx[j]))
H=sum(gi[i,j]*A[i,j] for i in range(2) for j in range(2))
# trace free S (lower indices)
s11,s12=rp(),rp(); s22=-(gi[0,0]*s11+2*gi[0,1]*s12)/gi[1,1]
S=sp.Matrix([[s11,s12],[s12,s22]])
def inner(T1,T2): return sum(gi[i,k]*gi[j,l]*T1[i,j]*T2[k,l] for i in range(2) for j in range(2) for k in range(2) for l in range(2))
K=inner(S,S)/2+inner(S,A)
Gam=[[[sum(gi[k,l]*(g[l,i].diff(c[j])+g[l,j].diff(c[i])-g[i,j].diff(c[l])) for l in range(2))/2 for j in range(2)] for i in range(2)] for k in range(2)]
sq=sp.sqrt(dg)
def divv(Zu): return sum((sq*Zu[i]).diff(c[i]) for i in range(2))/sq
du=[u.diff(v) for v in c]; gu=[sum(gi[i,j]*du[j] for j in range(2)) for i in range(2)]
Lap=divv(gu)
def div2(T): # (div T)_j = g^{ik} nabla_k T_{ij}
    out=[]
    for j in range(2):
        e=0
        for i in range(2):
            for k in range(2):
                e+=gi[i,k]*(T[i,j].diff(c[k])-sum(Gam[l][k][i]*T[l,j]+Gam[l][k][j]*T[i,l] for l in range(2)))
        out.append(e)
    return out
phi=V.dot(n)
Zl=[V.dot(Fx[i]) for i in range(2)]; Z=[sum(gi[i,j]*Zl[j] for j in range(2)) for i in range(2)]
Vs=sp.Matrix(2,2,lambda i,j: V.diff(c[i]).dot(Fx[j])); Nf=[V.diff(c[i]).dot(n) for i in range(2)]
SZ=[sum(gi[i,j]*S[j,k]*Z[k] for j in range(2) for k in range(2)) for i in range(2)]
lhs=divv([u*SZ[i]-om*Z[i]+phi*gu[i] for i in range(2)])
E1=[div2(u*S)[j]-om.diff(c[j])+sum(A[i,j]*gu[i] for i in range(2)) for j in range(2)]
E2=Lap+H*om-u*K
trV=sum(gi[i,j]*Vs[i,j] for i in range(2) for j in range(2))
rhs=u*inner(S,Vs)-om*trV+sum(Nf[i]*gu[i] for i in range(2))+phi*u*inner(S,S)/2+sum(E1[j]*Z[j] for j in range(2))+phi*E2
d=sp.N((lhs-rhs).subs(pt),40); print('lhs',sp.N(lhs.subs(pt),20),' rhs',sp.N(rhs.subs(pt),20),' diff',d)
# sign controls: flip one sign each, must fail
for name,alt in [('tr V sign',rhs+2*om*trV),('S V sign',rhs-2*u*inner(S,Vs)),('N sign',rhs-2*sum(Nf[i]*gu[i] for i in range(2)))]:
    print('control',name,sp.N((lhs-alt).subs(pt),10))
# V=F
phiF=F.dot(n); ZF=[sum(gi[i,j]*F.dot(Fx[j]) for j in range(2)) for i in range(2)]
SZF=[sum(gi[i,j]*S[j,k]*ZF[k] for j in range(2) for k in range(2)) for i in range(2)]
lF=divv([u*SZF[i]-om*ZF[i]+phiF*gu[i] for i in range(2)])
rF=-2*om+phiF*u*inner(S,S)/2+sum(E1[j]*ZF[j] for j in range(2))+phiF*E2
print('V=F (N.4.1): diff',sp.N((lF-rF).subs(pt),40))
