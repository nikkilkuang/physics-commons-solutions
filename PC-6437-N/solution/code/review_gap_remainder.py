#!/usr/bin/env python3
"""Proposition 11, formula (4.14): numerical test of the claimed remainder with exact synthetic geometry.
First sheet: graph of t f1.  Flat reference: second sheet = F1 + a0 n, a0 = h(1+l.x)+t f2  (so sigma_0 = id).
Actual configuration: a = a0 + e b, sigma = psi = id + e h w, S on the first sheet = e S1, sigma^*S of the second sheet = e S2.
The slab metric gamma_s is only needed at s=a: gamma_a = psi^* g0 - da^2, and A_a is determined by (3.3) (linear system).
Then  LHS = Hess_gamma(e b) - S - sigma^*S  is compared with the terms in the claimed bound
   |B_a - S|  (this is  o(1)|S| + C Q),  |da| * |D_h(gamma_s-gamma^f_s)|_{s=a}|  (this is <= 2|da| int |D_h B_s|),
   t(|Dpsi-1|+|psi-id|),  o(1)(|S|+|S^-|+|b|+|db|) with o(1)=|da|+|da0|+h+t.
The ratio must stay bounded when h,t,e -> 0 in any order."""
import sympy as sp, random, itertools, sys
import mpmath as mp
mp.mp.dps=60
x1,x2=sp.symbols('x1 x2',real=True); X=(x1,x2)
h,t,e=sp.symbols('h t e',positive=True)
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def rp(deg,c0=True):
    return sum(sp.Rational(random.randint(-9,9),9)*x1**i*x2**j for i in range(deg+1) for j in range(deg+1-i) if c0 or i+j>0)
f1=rp(3); f2=rp(3); l=[sp.Rational(random.randint(-9,9),20) for _ in range(2)]
b=rp(3); w=[rp(3),rp(3)]
s1=rp(2); s2=rp(2); S1=sp.Matrix([[s1,s2],[s2,-s1]]); q1=rp(2); q2=rp(2); S2=sp.Matrix([[q1,q2],[q2,-q1]])
F1=sp.Matrix([x1,x2,t*f1])
N=sp.Matrix([-t*sp.diff(f1,x1),-t*sp.diff(f1,x2),1]); nn=sp.sqrt(N.dot(N)); n=N/nn
a0=h*(1+l[0]*x1+l[1]*x2)+t*f2
F2=F1+a0*n
d=lambda M,i: M.diff(X[i])
gam=sp.Matrix(2,2,lambda i,j: d(F1,i).dot(d(F1,j)))
AF=sp.Matrix(2,2,lambda i,j: d(n,i).dot(d(F1,j)))
def val(M,sub): return sp.Matrix(M).subs(sub)
# all needed derivatives are evaluated numerically through lambdify at 60 digits; derivatives by sympy
g0=sp.Matrix(2,2,lambda i,j: d(F2,i).dot(d(F2,j)))
cr=d(F2,0).cross(d(F2,1)); nu=-cr            # pointing back to the first sheet
calA_num=sp.Matrix(2,2,lambda i,j: -nu.dot(F2.diff(X[i],X[j])))   # <d_i n2, d_j F2> = -<n2, d_ij F2>, n2=nu/|nu|
nunorm2=nu.dot(nu)
args=(x1,x2,h,t,e)
L=lambda M: sp.lambdify(args,M,'mpmath')
g0_f=L(g0); calA_f=L(calA_num); nun_f=L(nunorm2)
psi=[x1+e*h*w[0],x2+e*h*w[1]]
psi_f=L(sp.Matrix(psi)); Dpsi=sp.Matrix(2,2,lambda i,j: sp.diff(psi[i],X[j])); Dpsi_f=L(Dpsi)
a=a0+e*b
first=L(sp.Matrix([a,a0,e*b])); dfirst=L(sp.Matrix([[sp.diff(f,X[i]) for i in range(2)] for f in (a,a0,e*b)]))
hess=L(sp.Matrix([[sp.diff(f,X[i],X[j]) for i in range(2) for j in range(2)] for f in (a,a0,e*b)]))
gam_f=L(gam); AF_f=L(AF); S_f=L(e*S1); Sm_f=L(e*S2)
# flat family gamma^f_s = gamma((1+sA).,(1+sA).) : |F1+s n|^2 metric
s=sp.symbols('s')
Fs=F1+s*n; gs=sp.Matrix(2,2,lambda i,j: d(Fs,i).dot(d(Fs,j)))
Lsx=lambda M: sp.lambdify(args+(s,),M,'mpmath')
gs_f=Lsx(gs); dgs_f=[Lsx(gs.diff(X[k])) for k in range(2)]; As_f=Lsx(gs.diff(s)/2); dgam_f=[L(gam.diff(X[k])) for k in range(2)]
def M2(z): return mp.matrix([[z[0,0],z[0,1]],[z[1,0],z[1,1]]])
def nrm(M): return mp.sqrt(sum(abs(v)**2 for v in M))
def gstar(p,par):   # psi^*g0 - da^2 at p
    q=psi_f(*p,*par); J=Dpsi_f(*p,*par); G=g0_f(q[0],q[1],*par); da=dfirst(*p,*par)
    R=J.T*G*J
    return mp.matrix(2,2,) if False else mp.matrix([[R[i,j]-da[0,i]*da[0,j] for j in range(2)] for i in range(2)])
def chris(g,Dg):    # Gamma^k_ij from metric and derivative list Dg[k][i,j]
    gi=g**-1
    return [[[sum(gi[k,m]*(Dg[i][j,m]+Dg[j][i,m]-Dg[m][i,j]) for m in range(2))/2 for j in range(2)] for i in range(2)] for k in range(2)]
def test(p,par):
    hh,tt,ee=par
    p=[mp.mpf(z) for z in p]; par=[mp.mpf(z) for z in par]
    A,A0,bb=[first(*p,*par)[i] for i in range(3)]
    D=dfirst(*p,*par); da=[D[0,0],D[0,1]]; da0=[D[1,0],D[1,1]]; db=[D[2,0],D[2,1]]
    H=hess(*p,*par); Ha=mp.matrix([[H[0,0],H[0,1]],[H[0,2],H[0,3]]]); Hb=mp.matrix([[H[2,0],H[2,1]],[H[2,2],H[2,3]]])
    gst=gstar(p,par); eps=mp.mpf(10)**-20
    Dg=[]
    for k in range(2):
        pp=list(p); pm=list(p); pp[k]+=eps; pm[k]-=eps
        Dg.append((gstar(pp,par)-gstar(pm,par))/(2*eps))
    q=psi_f(*p,*par); J=Dpsi_f(*p,*par)
    nunm=mp.sqrt(nun_f(q[0],q[1],*par)); CA=calA_f(q[0],q[1],*par)/nunm; psiA=J.T*CA*J
    S=S_f(*p,*par); Sm=Sm_f(*p,*par)
    gi=gst**-1; ga=[sum(gi[i,j]*da[j] for j in range(2)) for i in range(2)]; W=mp.sqrt(1+sum(ga[i]*da[i] for i in range(2)))
    target=W*(psiA+Sm)
    # unknown A_a=[u,v;v,z]: rhs(Aa)=Hess_{gamma_s}a|_{s=a} - Aa - da(x)Aa(ga,.) - Aa(ga,.)(x)da
    def rhs(Aa):
        DD=[mp.matrix([[Dg[k][i,j]-2*Aa[i,j]*da[k] for j in range(2)] for i in range(2)]) for k in range(2)]
        G=chris(gst,DD); v=[sum(Aa[i,j]*ga[j] for j in range(2)) for i in range(2)]
        return mp.matrix([[Ha[i,j]-sum(G[k][i][j]*da[k] for k in range(2))-Aa[i,j]-da[i]*v[j]-v[i]*da[j] for j in range(2)] for i in range(2)]),DD
    base,_=rhs(mp.matrix(2,2)); basis=[mp.matrix([[1,0],[0,0]]),mp.matrix([[0,1],[1,0]]),mp.matrix([[0,0],[0,1]])]
    cols=[rhs(Bm)[0]-base for Bm in basis]
    idx=[(0,0),(0,1),(1,1)]
    Mx=mp.matrix(3,3); rv=mp.matrix(3,1)
    for r,(i,j) in enumerate(idx):
        rv[r]=target[i,j]-base[i,j]
        for c in range(3): Mx[r,c]=cols[c][i,j]
    sol=mp.lu_solve(Mx,rv); Aa=mp.matrix([[sol[0],sol[1]],[sol[1],sol[2]]])
    _,DD=rhs(Aa)
    Afa=As_f(*p,*par,A); Ba=Aa-Afa
    Dhdiff=mp.sqrt(sum(nrm(DD[k]-dgs_f[k](*p,*par,A))**2 for k in range(2)))
    Gam=chris(gam_f(*p,*par),[dgam_f[k](*p,*par) for k in range(2)])
    Hessb=mp.matrix([[Hb[i,j]-sum(Gam[k][i][j]*db[k] for k in range(2)) for j in range(2)] for i in range(2)])
    LHS=nrm(Hessb-S-Sm)
    nd=lambda v: mp.sqrt(sum(z*z for z in v))
    small=nd(da)+nd(da0)+par[0]+par[1]
    t1=nrm(Ba-S); t2=nd(da)*Dhdiff; I=mp.eye(2); t3=par[1]*(nrm(J-I)+nd([q[0]-p[0],q[1]-p[1]])); t4=small*(nrm(S)+nrm(Sm)+abs(bb)+nd(db))
    return LHS,t1,t2,t3,t4
pts=[(random.uniform(-1,1),random.uniform(-1,1)) for _ in range(3)]
print("   h      t      e    | LHS/(t1+t2+t3+t4)  |  shares t1 (Ba-S), t2 (Christoffel), t3, t4 relative to LHS")
worst=0
for hh,tt,ee in itertools.product([1e-1,1e-2,1e-4],[1e-1,1e-3,1e-6],[1e-1,1e-3,1e-6]):
    if tt>10*hh: continue
    for p in pts:
        LHS,t1,t2,t3,t4=test(p,(hh,tt,ee)); rr=LHS/(t1+t2+t3+t4); worst=max(worst,rr)
    print(f"{hh:7.0e} {tt:7.0e} {ee:7.0e} | {float(rr):9.4f}          | {float(t1/LHS):.3f} {float(t2/LHS):.2e} {float(t3/LHS):.2e} {float(t4/LHS):.2e}")
print("worst ratio:",float(worst))
