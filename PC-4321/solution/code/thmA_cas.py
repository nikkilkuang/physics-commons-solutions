#!/usr/bin/env python3
"""CAS checks for Theorem A (lambda=0): static SO(3)xU(1) dyonic ansatz
 ds^2=-f dt^2+dr^2/f+e^{2B}dz^2+e^{2D}(dth^2+sin^2 th dph^2),  F=Qe e^{-B-2D} dt^dr + p sin th dth^dph
 R_mn = L g_mn + 2(F_ma F_n^a - g_mn F^2/6), d*F=0."""
import sympy as sp
t,r,z,th,ph=sp.symbols('t r z theta phi'); L,Qe,p=sp.symbols('Lambda Q_e p',real=True)
f,B,D=[sp.Function(n)(r) for n in 'fBD']; X=[t,r,z,th,ph]
g=sp.diag(-f,1/f,sp.exp(2*B),sp.exp(2*D),sp.exp(2*D)*sp.sin(th)**2); gi=g.inv()
F=sp.zeros(5); F[0,1]=Qe*sp.exp(-B-2*D); F[1,0]=-F[0,1]; F[3,4]=p*sp.sin(th); F[4,3]=-F[3,4]
Gam=[[[sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in range(5))/2 for c in range(5)] for b in range(5)] for a in range(5)]
def Ric(b,c):
    return sp.simplify(sum(sp.diff(Gam[a][b][c],X[a])-sp.diff(Gam[a][b][a],X[c])+sum(Gam[a][a][d]*Gam[d][b][c]-Gam[a][c][d]*Gam[d][b][a] for d in range(5)) for a in range(5)))
Fuu=gi*F*gi.T; F2=sum(F[i,j]*Fuu[i,j] for i in range(5) for j in range(5)); FF=F*gi*F.T
E=[[sp.simplify(Ric(b,c)-L*g[b,c]-2*(FF[b,c]-g[b,c]*F2/6)) for c in range(5)] for b in range(5)]
sq=sp.exp(B+2*D)*sp.sin(th)
assert all(sp.simplify(sum(sp.diff(sq*Fuu[m,n],X[m]) for m in range(5)))==0 for n in range(5)); print('Maxwell: OK (d*F=0; dF=0 is trivial: F_tr depends on r only, F_thph on theta only)')
e2=(Qe*sp.exp(-B-2*D))**2; b2=(p*sp.exp(-2*D))**2; U=sp.exp(B+2*D); d=lambda h: sp.diff(h,r)
a_=d(U*d(f))/(2*U)+L-sp.Rational(4,3)*e2-sp.Rational(2,3)*b2
b_=d(U*f*d(B))/U+L+sp.Rational(2,3)*(e2-b2)
c_=d(U*f*d(D))/U-sp.exp(-2*D)+L+sp.Rational(2,3)*e2+sp.Rational(4,3)*b2
d_=d(d(B))+d(B)**2+2*(d(d(D))+d(D)**2)
con=d(f)*(d(B)+2*d(D))/2+f*(2*d(B)*d(D)+d(D)**2)-sp.exp(-2*D)+sp.Rational(3,2)*L+e2+b2
chk=lambda x: sp.simplify(sp.expand(x))==0
print('E_tt = f*(a)          :',chk(E[0][0]-f*a_))
print('E_zz = -e^{2B}*(b)    :',chk(E[2][2]+sp.exp(2*B)*b_))
print('E_thth = -e^{2D}*(c)  :',chk(E[3][3]+sp.exp(2*D)*c_))
print('f E_rr + E_tt/f = -f*(d):',chk(f*E[1][1]+E[0][0]/f+f*d_))
print('off-diagonal zero     :',all(E[i][j]==0 for i in range(5) for j in range(5) if i!=j), ' E_phph=sin^2 E_thth:',chk(E[4][4]-sp.sin(th)**2*E[3][3]))
# the same in the horizon-regular chart (v,r,z,theta,phi) of (A2): no division by f
gn=sp.zeros(5); gn[0,0]=-f; gn[0,1]=gn[1,0]=1; gn[2,2]=sp.exp(2*B); gn[3,3]=sp.exp(2*D); gn[4,4]=sp.exp(2*D)*sp.sin(th)**2
g,gi=gn,gn.inv(); Gam=[[[sum(gi[a,d_i]*(sp.diff(g[d_i,b],X[c])+sp.diff(g[d_i,c],X[b])-sp.diff(g[b,c],X[d_i])) for d_i in range(5))/2 for c in range(5)] for b in range(5)] for a in range(5)]
Fuu=gi*F*gi.T; F2=sum(F[i,j]*Fuu[i,j] for i in range(5) for j in range(5)); FF=F*gi*F.T
En=[[sp.simplify(Ric(b,c)-L*g[b,c]-2*(FF[b,c]-g[b,c]*F2/6)) for c in range(5)] for b in range(5)]
want=sp.zeros(5); want[0,0]=f*a_; want[0,1]=want[1,0]=-a_; want[1,1]=-d_; want[2,2]=-sp.exp(2*B)*b_; want[3,3]=-sp.exp(2*D)*c_; want[4,4]=want[3,3]*sp.sin(th)**2
print('null chart: E_vv=f a_, E_vr=-a_, E_rr=-d_, E_zz=-e^{2B}b_, E_thth=-e^{2D}c_, rest 0:',all(chk(En[i][j]-want[i,j]) for i in range(5) for j in range(5)))
# constraint is a combination and is propagated:  (U^2 f con)' = U^2 f [ ... ] combination of (a),(b),(c)
S=d(B)+2*d(D)
print('2*con + f*(d) - (b) - 2(c) = 0 :',chk(2*con+f*d_-b_-2*c_) )
prop=d(U**2*f*con) - U**2*f*( (d(B)+2*d(D))*a_ + (2*d(D)+d(f)/(2*f))*b_ + (2*d(B)+2*d(D)+d(f)/f)*c_ )
print('(U^2 f con)\' is a combination of (a),(b),(c):',chk(prop))
# horizon data and linearisation
a0=sp.symbols('a',positive=True); l=sp.symbols('ell',positive=True)   # l=|Lambda|, a=S^2 radius
Bv,Dv,x=sp.symbols('Bv Dv x')
eps1=lambda B,D: sp.Rational(4,3)*Qe**2*sp.exp(-2*B-4*D)+sp.Rational(2,3)*p**2*sp.exp(-4*D)
eps2=lambda B,D: -sp.Rational(2,3)*(Qe**2*sp.exp(-2*B-4*D)-p**2*sp.exp(-4*D))
eps3=lambda B,D: sp.exp(-2*D)-sp.Rational(2,3)*Qe**2*sp.exp(-2*B-4*D)-sp.Rational(4,3)*p**2*sp.exp(-4*D)
hor={p:sp.sqrt(a0**2/2),Qe:sp.sqrt(a0**2/2+sp.Rational(3,2)*l*a0**4)}
at0=lambda h: sp.simplify(h.subs({Bv:0,Dv:sp.log(a0)}).subs(hor))
print('horizon: l+eps2=',at0(l+eps2(Bv,Dv)),' l+eps3=',at0(l+eps3(Bv,Dv)),'  psi0=l+eps1=',sp.expand(at0(l+eps1(Bv,Dv))))
M=sp.Matrix([[sp.diff(eps2(Bv,Dv),Bv),sp.diff(eps2(Bv,Dv),Dv)],[sp.diff(eps3(Bv,Dv),Bv),sp.diff(eps3(Bv,Dv),Dv)]]).applyfunc(at0)
psi0=at0(l+eps1(Bv,Dv)); ev=[sp.factor(sp.simplify(e/psi0)) for e in M.eigenvals()]
print('eigenvalues of M/psi0 =',ev); 
v=(M-2*psi0*sp.eye(2)).nullspace()[0]; v=(v/(v[0]+2*v[1])).applyfunc(sp.factor); print("(B'(0),D'(0)) for B'+2D'=1 :",list(v))
