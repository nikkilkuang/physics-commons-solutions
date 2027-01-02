#!/usr/bin/env python3
"""Check of the slab formulas (3.1)-(3.3) of Theorem N+ (Section 3) with exact rational arithmetic.
Metric ds^2 + gamma_s(x), gap function a(x), everything polynomial with random rational coefficients."""
import sympy as sp, random
random.seed(5)
x,y,s=sp.symbols('x y s')
X=[x,y]
def rnd(n=5): return sp.Rational(random.randint(-9,9),random.randint(20,40))
def poly(c0):
    p=c0
    for i in range(3):
        for j in range(3-i):
            for k in range(3):
                if i+j+k>0: p+=rnd()*x**i*y**j*s**k
    return p
ga=sp.Matrix([[poly(1),0],[0,poly(1)]]); off=poly(0); ga[0,1]=off; ga[1,0]=off
a=sp.Rational(1,3)+rnd()*x+rnd()*y+rnd()*x**2+rnd()*x*y+rnd()*y**2
pt={x:0,y:0}; sa=a.subs(pt)
g=sp.zeros(3); g[:2,:2]=ga; g[2,2]=1
gi=g.inv(); dg=sp.sqrt(g.det())
V=[x,y,s]
f=s-a
df=[sp.diff(f,v) for v in V]
gradf=[sum(gi[i,j]*df[j] for j in range(3)) for i in range(3)]
nf=sp.sqrt(sum(df[i]*gradf[i] for i in range(3)))
# H of Sigma^- with respect to nu^- = -grad f/|grad f|
Hm=sum(sp.diff(dg*(-gradf[i])/nf,V[i]) for i in range(3))/dg
Hm=sp.N(Hm.subs(s,a).subs(pt),30)
A=ga.diff(s)/2
gai=ga.inv()
Hs=(gai*A).trace()
gst=ga.subs(s,a); gsti=gst.inv(); rt=sp.sqrt(gst.det())
da=sp.Matrix([sp.diff(a,v) for v in X])
up=gsti*da
W=sp.sqrt(1+(da.T*up)[0])
Ast=A.subs(s,a)
lhs=sum(sp.diff(rt/W*up[i],X[i]) for i in range(2))/rt
rhs_noH=W*Hs.subs(s,a)-(up.T*Ast*up)[0]/W
L=sp.N(lhs.subs(pt),30); R=sp.N(rhs_noH.subs(pt),30)+Hm
print("(3.3) div_*(W^-1 grad_* a) - [H^- + W H_a - A_a(da,da)/W] =",sp.N(L-R,5))
# (3.1): second fundamental form of Sigma^-: W sigma^*A^- = Hess_{gamma_a} a - A_a - 2 sym(da x A_a(grad a))
def chris(G,Gi,co):
    n=len(co); return [[[sum(Gi[k,l]*(sp.diff(G[l,i],co[j])+sp.diff(G[l,j],co[i])-sp.diff(G[i,j],co[l])) for l in range(n))/2 for j in range(n)] for i in range(n)] for k in range(n)]
G3=chris(g,gi,V)
H3=sp.Matrix(3,3,lambda i,j: sp.diff(f,V[i],V[j])-sum(G3[k][i][j]*df[k] for k in range(3)))
T=sp.Matrix([[1,0],[0,1],[da[0],da[1]]])
Am=-(T.T*H3*T)/nf
Am=Am.subs(s,a).subs(pt)
G2=chris(ga,gai,X)
H2=sp.Matrix(2,2,lambda i,j: sp.diff(a,X[i],X[j])-sum(G2[k][i][j]*da[k] for k in range(2)))
Aup=Ast*up
F=H2.subs(s,a)-Ast-da*Aup.T-Aup*da.T
D=(W*Am-F).subs(pt)
print("(3.2) max |W sigma^*A^- - (...)| =",max(abs(sp.N(D[i],20)) for i in range(4)))
# induced metric and trace consistency: H^- = tr_{gamma_a+da^2} A^-
ind=(gst+da*da.T).subs(pt)
print("trace of A^- minus H^- =",sp.N((ind.inv()*Am).trace()-Hm,5))
