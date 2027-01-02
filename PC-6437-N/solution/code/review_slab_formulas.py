#!/usr/bin/env python3
"""Independent pointwise check of (3.1)-(3.4) of theoremNN.md.
Method (different from the authors' script, which uses the Hessian of f=s-a):
 - g = ds^2 + gamma_s(x); gamma_s, a(x), u(x,s) random analytic functions (trigonometric/exponential);
 - {s=a(x)} is parametrised by x -> (x,a(x)); A(X_i,X_j) = g(D_i N, X_j), N the unit normal pointing to smaller s,
   D the Levi-Civita connection of the 3-metric (Christoffel symbols by central differences, 50 digits);
 - Riemann tensor from Christoffel symbols of the 3-metric."""
from mpmath import mp, mpf, matrix, sin, cos, exp, sqrt, inverse, det
import random
mp.dps=50
random.seed(20270101)
h=mpf(10)**(-10)          # 4th order differences: error h^4 ~1e-40, roundoff 1e-40
def R(): return mpf(random.randint(-100,100))/100
def mk(c0,amp):
    c=[R() for _ in range(14)]
    return lambda x,y,s: c0+amp*(c[0]*sin(c[1]*x+c[2]*y+c[3]*s+c[4])+c[5]*exp(c[6]*x+c[7]*y+c[8]*s)+c[9]*x*y+c[10]*s**2+c[11]*x*s+c[12]*y*s**2+c[13]*x**2)
g11=mk(mpf(1),mpf('0.2')); g22=mk(mpf('1.2'),mpf('0.2')); g12=mk(mpf('0.1'),mpf('0.2')); u=mk(mpf(2),mpf('0.5'))
ac=mk(mpf('0.4'),mpf('0.6')); a=lambda x,y: ac(x,y,mpf(0))
def d(f,i,p):           # 4th order central difference in coordinate i at point p
    def sh(k):
        q=list(p); q[i]=q[i]+k*h; return f(*q)
    return (8*(sh(1)-sh(-1))-(sh(2)-sh(-2)))/(12*h)
def g(x,y,s): 
    return matrix([[g11(x,y,s),g12(x,y,s),0],[g12(x,y,s),g22(x,y,s),0],[0,0,1]])
def Gam(x,y,s):
    p=(x,y,s); G=g(*p); Gi=inverse(G)
    dG=[d(g,i,p) for i in range(3)]
    return [[[sum(Gi[k,l]*(dG[j][l,i]+dG[i][l,j]-dG[l][i,j]) for l in range(3))/2 for j in range(3)] for i in range(3)] for k in range(3)]
p0=(mpf('0.13'),mpf('-0.07'))
# ---------- (3.1)
p3=(p0[0],p0[1],mpf('0.3'))
def As(x,y,s):
    M=d(g,2,(x,y,s))/2
    return matrix([[M[0,0],M[0,1]],[M[1,0],M[1,1]]])
def gam(x,y,s): return matrix([[g11(x,y,s),g12(x,y,s)],[g12(x,y,s),g22(x,y,s)]])
def Hs(x,y,s):
    M=inverse(gam(x,y,s))*As(x,y,s); return M[0,0]+M[1,1]
h1=mpf(10)**(-7)
def d1(f,i,p):
    def sh(k):
        q=list(p); q[i]=q[i]+k*h1; return f(*q)
    return (8*(sh(1)-sh(-1))-(sh(2)-sh(-2)))/(12*h1)
G0=Gam(*p3)
dGam=[[[[None]*3 for _ in range(3)] for _ in range(3)] for _ in range(3)]
def GamFlat(x,y,s):
    G=Gam(x,y,s); return matrix([G[k][i][j] for k in range(3) for i in range(3) for j in range(3)])
DG=[d1(GamFlat,m,p3) for m in range(3)]
def dGa(k,i,j,m): return DG[m][9*k+3*i+j]
def Rm(k,l,i,j): return dGa(k,j,l,i)-dGa(k,i,l,j)+sum(G0[k][i][m]*G0[m][j][l]-G0[k][j][m]*G0[m][i][l] for m in range(3))
gg=g(*p3)
Rs=matrix(2,2)
for i in range(2):
    for j in range(2): Rs[i,j]=sum(Rm(k,2,i,2)*gg[k,j] for k in range(3))
A0=As(*p3); gi=inverse(gam(*p3)); dA=d1(As,2,p3)
E=dA-(A0*gi*A0-Rs)
print("(3.1a) max|d_s A_s-(A_s^2-R_s)| =",mp.nstr(max(abs(E[i,j]) for i in range(2) for j in range(2)),5))
n2=gi*A0*gi*A0; Ricss=sum(Rm(k,2,k,2) for k in range(3))
print("(3.1b) |d_s H_s+|A_s|^2+Ric(ds,ds)| =",mp.nstr(abs(d1(Hs,2,p3)+n2[0,0]+n2[1,1]+Ricss),5))
# ---------- top surface
def up(x,y):
    da=matrix([d(lambda X,Y:a(X,Y),0,(x,y)),d(lambda X,Y:a(X,Y),1,(x,y))]); gi=inverse(gam(x,y,a(x,y)))
    return da,gi*da
def W(x,y):
    da,U=up(x,y); return sqrt(1+da[0]*U[0]+da[1]*U[1])
def N(x,y):
    da,U=up(x,y); w=W(x,y); return matrix([U[0]/w,U[1]/w,-1/w])
x0,y0=p0; s0=a(x0,y0); gs=g(x0,y0,s0); da,U=up(x0,y0); w=W(x0,y0); N0=N(x0,y0)
Xv=[matrix([1,0,da[0]]),matrix([0,1,da[1]])]
GT=Gam(x0,y0,s0)
AM=matrix(2,2)
for i in range(2):
    dN=d1(N,i,(x0,y0))
    DN=matrix([dN[k]+sum(GT[k][p][q]*Xv[i][p]*N0[q] for p in range(3) for q in range(3)) for k in range(3)])
    for j in range(2): AM[i,j]=sum(DN[k]*gs[k,l]*Xv[j][l] for k in range(3) for l in range(3))
ind=gam(x0,y0,s0)+da*da.T
Hsig=(inverse(ind)*AM)[0,0]+(inverse(ind)*AM)[1,1]
# (3.3)
gst=gam(x0,y0,s0); gsi=inverse(gst); pT=(x0,y0,s0)
dg=[d(gam,i,pT) for i in range(2)]
G2=[[[sum(gsi[k,l]*(dg[j][l,i]+dg[i][l,j]-dg[l][i,j]) for l in range(2))/2 for j in range(2)] for i in range(2)] for k in range(2)]
def da_f(x,y): return up(x,y)[0]
Hd=[d1(da_f,i,(x0,y0)) for i in range(2)]
Hess=matrix(2,2)
for i in range(2):
    for j in range(2): Hess[i,j]=Hd[i][j]-sum(G2[k][i][j]*da[k] for k in range(2))
Aa=As(*pT); Au=Aa*U
RHS=Hess-Aa-da*Au.T-Au*da.T
print("(3.3)  max|W sigma^*A_M - RHS| =",mp.nstr(max(abs(w*AM[i,j]-RHS[i,j]) for i in range(2) for j in range(2)),5),"  size of W sigma^*A_M:",mp.nstr(abs(w*AM[0,0]),5))
# (3.2)
def rt(x,y): return sqrt(det(gam(x,y,a(x,y))))
def flux(x,y):
    da,U=up(x,y); return rt(x,y)/W(x,y)*U
lhs=(d1(flux,0,p0)[0]+d1(flux,1,p0)[1])/rt(*p0)
Ha=(gsi*Aa)[0,0]+(gsi*Aa)[1,1]
rhs=Hsig+w*Ha-(U.T*Aa*U)[0]/w
print("(3.2)  lhs-rhs =",mp.nstr(lhs-rhs,5),"  lhs =",mp.nstr(lhs,8))
# (3.4)
du=[d(u,i,pT) for i in range(3)]
om=sum(N0[k]*du[k] for k in range(3))
us=lambda x,y: u(x,y,a(x,y))
dus=[d(us,0,p0),d(us,1,p0)]
print("(3.4)  d_s u(top)-[-W^-1 om∘sig + W^-2<grad_*a,grad(u∘sig)>_*] =",mp.nstr(du[2]-(-om/w+(U[0]*dus[0]+U[1]*dus[1])/w**2),5))
print("       area element W dmu_*: ",mp.nstr(sqrt(det(ind))-w*rt(*p0),5))
