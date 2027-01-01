#!/usr/bin/env python3
"""Algebraic parts of Section 17 (Theorem 10), exact (sympy).
(a) the system (17.1) for g = Gamma^2 gamma is equivalent to (1.4)-(1.6), for every e (e = 0 included) and every F0 = -f0;
(b) scaling of (17.1);
(c) Lemma 17.1: constant warp factor, b != 0 is impossible, for every e >= 0, by a local computation in a frame;
(d) negative controls: wrong coefficients are detected.
Exit status 0 only if every line is OK."""
import sys
import sympy as sp
bad=[]
def report(name,ok):
    print(('OK    ' if ok else 'FAILED')+'  '+name); 
    if not ok: bad.append(name)
R=range(3)
# ---------------------------------------------------------------- (a) jets at the origin
x=sp.symbols('x1:4'); e,f0=sp.symbols('e f0')
q=[[[[sp.Symbol('q%d%d%d%d'%(min(i,j),max(i,j),min(k,l),max(k,l))) for l in R] for k in R] for j in R] for i in R]
# metric g = delta + quadratic terms (every metric has this form in suitable coordinates, up to third order)
g=sp.Matrix(3,3,lambda i,j: sp.KroneckerDelta(i,j)+sp.Rational(1,2)*sum(q[i][j][k][l]*x[k]*x[l] for k in R for l in R))
u0=sp.Symbol('u0',real=True); u1=sp.symbols('u1:4'); u2=[[sp.Symbol('uu%d%d'%(min(i,j),max(i,j))) for j in R] for i in R]
u=u0+sum(u1[i]*x[i] for i in R)+sp.Rational(1,2)*sum(u2[i][j]*x[i]*x[j] for i in R for j in R)
b0=sp.symbols('b1:4'); b1=[[sp.Symbol('db%d%d'%(i,j)) for j in R] for i in R]
b=[b0[i]+sum(b1[i][j]*x[j] for j in R) for i in R]
zero={y:0 for y in x}
def at0(ex): return sp.expand(sp.sympify(ex).subs(zero))
def christoffel_jet(G):
    """values and first derivatives at 0 of the Christoffel symbols of G"""
    G0=G.subs(zero); I0=G0.inv(); dG=[[[sp.diff(G[i,j],x[k]) for k in R] for j in R] for i in R]
    low=lambda i,j,k: sp.Rational(1,2)*(dG[k][i][j]+dG[k][j][i]-dG[i][j][k])          # Gamma_{k,ij}
    L=[[[low(i,j,k) for k in R] for j in R] for i in R]
    L0=[[[at0(L[i][j][k]) for k in R] for j in R] for i in R]
    dL=[[[[at0(sp.diff(L[i][j][k],x[m])) for m in R] for k in R] for j in R] for i in R]
    dG0=[[[at0(dG[i][j][k]) for k in R] for j in R] for i in R]
    dI=[ -I0*sp.Matrix(3,3,lambda i,j: dG0[i][j][m])*I0 for m in R]
    C=[[[sp.expand(sum(I0[k,l]*L0[i][j][l] for l in R)) for k in R] for j in R] for i in R]
    dC=[[[[sp.expand(sum(I0[k,l]*dL[i][j][l][m]+dI[m][k,l]*L0[i][j][l] for l in R)) for m in R] for k in R] for j in R] for i in R]
    return I0,C,dC            # C[i][j][k] = Gamma^k_ij
def ricci(C,dC):
    return sp.Matrix(3,3,lambda i,j: sp.expand(sum(dC[i][j][k][k]-dC[i][k][k][j] for k in R)+sum(C[k][l][k]*C[i][j][l]-C[j][l][k]*C[i][k][l] for k in R for l in R)))
def hess(F,C): return sp.Matrix(3,3,lambda i,j: at0(sp.diff(F,x[i],x[j]))-sum(C[i][j][k]*at0(sp.diff(F,x[k])) for k in R))
Ig,Cg,dCg=christoffel_jet(g); Rg=ricci(Cg,dCg)
gam=sp.Matrix(3,3,lambda i,j: sp.exp(-2*u)*g[i,j]); Ih,Ch,dCh=christoffel_jet(gam); Rh=ricci(Ch,dCh)
g00=g.subs(zero); gam0=gam.subs(zero); Gam=sp.exp(u)
def simp(M): return sp.simplify(sp.expand(M))
du=sp.Matrix(u1); B=sp.Matrix(b0); E0=sp.exp(u0)
# equations in gamma
HG=hess(Gam,Ch); dG=sp.Matrix([at0(sp.diff(Gam,x[i])) for i in R]); b2h=sum(Ih[i,j]*B[i]*B[j] for i in R for j in R)
E5=sum(Ih[i,j]*HG[i,j] for i in R for j in R)-(-2*f0+2*e**2/E0+E0*b2h)
E6=Rh-(HG/E0-dG*dG.T/(2*E0**2)+(e**2/(2*E0**2)+b2h)*gam0-sp.Rational(3,2)*B*B.T)
# equations in g
Hu=hess(u,Cg); b2=sum(Ig[i,j]*B[i]*B[j] for i in R for j in R)
F3=sum(Ig[i,j]*Hu[i,j] for i in R for j in R)-(-2*f0*sp.exp(-3*u0)+2*e**2*sp.exp(-4*u0)+b2)
def F4(c1=sp.Rational(3,2),c2=2,c3=sp.Rational(3,2)): return Rg-(c1*(du*du.T-B*B.T)+(c2*f0*sp.exp(-3*u0)-c3*e**2*sp.exp(-4*u0))*g00)
report('(a) (1.5) = e^{3u} * third equation of (17.1)', simp(E5-sp.exp(3*u0)*F3)==0)
T=(E6-F4()-F3*g00).applyfunc(simp)
report('(a) (1.6) = fourth equation of (17.1) + (third equation) g', T==sp.zeros(3))
# first two equations: star operators at 0; vol_g = sqrt(det g) dx, orientation dx1 dx2 dx3
eps=lambda i,j,k: sp.LeviCivita(i,j,k)
def star1(w,G,I): # star of a 1-form: components (star w)_{jk} = sqrt(det G) eps_{ljk} G^{li} w_i
    s=sp.sqrt(G.det()); return sp.Matrix(3,3,lambda j,k: s*sum(eps(l,j,k)*I[l,i]*w[i] for l in R for i in R))
S_g=star1(B,g00,Ig); S_h=star1(B,gam0,Ih)
report('(a) star_gamma = e^{-u} star_g on 1-forms', (S_h-sp.exp(-u0)*S_g).applyfunc(simp)==sp.zeros(3))
divh=sum(Ih[i,j]*(at0(sp.diff(b[j],x[i]))-sum(Ch[i][j][k]*B[k] for k in R)) for i in R for j in R)
divg=sum(Ig[i,j]*(at0(sp.diff(b[j],x[i]))-sum(Cg[i][j][k]*B[k] for k in R)) for i in R for j in R)
report('(a) div_gamma b = e^{2u}( div_g b - <du,b>_g ), so div_gamma b = 0 iff d(e^{-u} star_g b) = 0', simp(divh-sp.exp(2*u0)*(divg-sum(Ig[i,j]*du[i]*B[j] for i in R for j in R)))==0)
# ---------------------------------------------------------------- (b) scaling g -> M^2 g, u and b fixed
M=sp.Symbol('M',positive=True)
F3M=sum(Ig[i,j]*Hu[i,j] for i in R for j in R)/M**2-(-2*(f0/M**2)*sp.exp(-3*u0)+2*(e/M)**2*sp.exp(-4*u0)+b2/M**2)
F4M=Rg-(sp.Rational(3,2)*(du*du.T-B*B.T)+(2*(f0/M**2)*sp.exp(-3*u0)-sp.Rational(3,2)*(e/M)**2*sp.exp(-4*u0))*M**2*g00)
SM=star1(B,M**2*g00,Ig/M**2)
report('(b) (17.1) is invariant under g -> M^2 g, e -> e/M, f0 -> f0/M^2', simp(F3M-F3/M**2)==0 and (F4M-F4()).applyfunc(simp)==sp.zeros(3) and (2*(e/M)*SM-2*e*S_g).applyfunc(simp)==sp.zeros(3))
# ---------------------------------------------------------------- (c) Lemma 17.1
k0,mu,p1,p2,tau=sp.symbols('kappa0 mu p1 p2 tau'); fn=dict(p1=p1,p2=p2,tau=tau)
D={(nm,a): sp.Symbol('D%d_%s'%(a,nm)) for nm in fn for a in R}
def der(ex,a): # derivative of an expression along e_a; mu, kappa0 are constant
    return sum(sp.diff(ex,fn[nm])*D[(nm,a)] for nm in fn)
# connection: G[a][i][j] = <nabla_{e_a} e_i, e_j>, frame e0 = n, e1, e2; nabla n = D + (kappa0/2) J with D = diag(mu,-mu), J e1 = e2 , J e2 = -e1
G=[[[0]*3 for _ in R] for _ in R]
def setc(a,i,j,v): G[a][i][j]=v; G[a][j][i]=-v
setc(1,0,1,mu); setc(1,0,2,k0/2); setc(2,0,1,-k0/2); setc(2,0,2,-mu)
setc(1,1,2,p1); setc(2,2,1,p2); setc(0,1,2,tau)
brk=[[[G[a][c][d]-G[c][a][d] for d in R] for c in R] for a in R]           # [e_a,e_c] = brk[a][c][d] e_d
def curv(a,c,i,d): # < R(e_a,e_c) e_i , e_d >
    s=der(G[c][i][d],a)-der(G[a][i][d],c)
    s+=sum(G[c][i][m]*G[a][m][d]-G[a][i][m]*G[c][m][d] for m in R)-sum(brk[a][c][m]*G[m][i][d] for m in R)
    return sp.expand(s)
Ric=lambda i,j: sp.expand(sum(curv(a,i,j,a) for a in R))
curl=[sum(eps(a,c,d)*G[c][0][d] for c in R for d in R) for a in R]
report('(c) the frame has curl n = kappa0 n, div n = 0, nabla_n n = 0', [sp.expand(c) for c in curl]==[k0,0,0] and sum(G[a][0][a] for a in R)==0 and G[0][0]==[0,0,0])
report('(c) Ric(n,n) = kappa0^2/2 - 2 mu^2', sp.expand(Ric(0,0)-(k0**2/2-2*mu**2))==0)
report('(c) <R(e1,n)n,e2> = -2 mu tau (and symmetric), <R(e1,n)n,e1> = <R(e2,n)n,e2>', sp.expand(curv(1,0,0,2)+2*mu*tau)*sp.expand(curv(1,0,0,2)-2*mu*tau)==0 and sp.expand(curv(1,0,0,2)-curv(2,0,0,1))==0 and sp.expand(curv(1,0,0,1)-curv(2,0,0,2))==0)
# in dimension 3: <R(e1,n)n,e2> = Ric(e1,e2) and <R(e1,n)n,e1> - <R(e2,n)n,e2> = Ric(e1,e1)-Ric(e2,e2)
report('(c) <R(e1,n)n,e2> = Ric(e1,e2)', sp.expand(curv(1,0,0,2)-Ric(1,2))==0)
s0={tau:0,**{D[('tau',a)]:0 for a in R}}
r1=sp.expand(Ric(1,0).subs(s0)); r2=sp.expand(Ric(2,0).subs(s0))
report('(c) with tau = 0: {Ric(n,e1), Ric(n,e2)} = {+-2 mu p2, +-2 mu p1}', {sp.factor(r1)**2,sp.factor(r2)**2}=={4*mu**2*p1**2,4*mu**2*p2**2})
s1={**s0,p1:0,p2:0,**{D[(nm,a)]:0 for nm in ('p1','p2') for a in R}}
RM=sp.Matrix(3,3,lambda i,j: sp.expand(Ric(i,j).subs(s1)))
report('(c) with tau = p1 = p2 = 0: Ric = diag(kappa0^2/2 - 2 mu^2, 0, 0)', RM==sp.diag(k0**2/2-2*mu**2,0,0))
ee=sp.symbols('ee',nonnegative=True); be=sp.symbols('beta',positive=True)   # e^2 >= 0 (e = 0 included), b = beta n, beta > 0
flat={u0:0,**{y:0 for y in u1},**{u2[i][j]:0 for i in R for j in R},b0[0]:be,b0[1]:0,b0[2]:0,f0:1}
def rhs4(**c): return (Rg-F4(**c)).applyfunc(lambda ex: sp.expand(sp.expand(ex.subs(flat)).subs(e**2,ee)))   # right side of the fourth equation of (17.1) for u = 0, b = beta n, orthonormal frame
third=sp.expand(sp.expand((-F3).subs(flat)).subs(e**2,ee))                                                  # third equation for u = 0:  0 = -2 + 2e^2 + beta^2
report('(c) third equation of (17.1) for u = 0: 0 = -2 + 2 e^2 + |b|^2', sp.expand(third-(-2+2*ee+be**2))==0)
def contradiction(**c):
    R4=rhs4(**c); m2=sp.solve(sp.Eq(2*ee-2*sp.Symbol('m2'),R4[0,0]),sp.Symbol('m2'))[0]    # Ric(n,n) = kappa0^2/2 - 2 mu^2 with kappa0 = 2e
    return sp.expand(m2-(3*ee+be**2)/4-third/2)==0 and ((3*ee+be**2)/4).is_positive and sp.expand(R4[1,1]-(ee/2+be**2)+third)==0 and (ee/2+be**2).is_positive and R4[1,1]==R4[2,2] and R4[0,1]==0==R4[1,2]
report('(c) mu^2 = (3 e^2 + |b|^2)/4 > 0 and Ric(e1,e1) = e^2/2 + |b|^2 > 0 (from (17.1)), a contradiction to Ric(e1,e1) = 0 for every e >= 0', contradiction())
R0=rhs4().subs(be,0).subs(ee,sp.solve(third.subs(be,0),ee)[0])
report('(c) b = 0: e^2 = 1, Ric = g/2, all sectional curvatures (Ric_ii + Ric_jj - Ric_kk)/2 = 1/4', sp.solve(third.subs(be,0),ee)==[1] and R0==sp.eye(3)/2 and all((R0[i,i]+R0[j,j]-R0[k,k])/2==sp.Rational(1,4) for i,j,k in ((0,1,2),(1,2,0),(2,0,1)))
       and sp.expand(curv(1,2,2,1)-(Ric(1,1)+Ric(2,2)-Ric(0,0))/2)==0)
# ---------------------------------------------------------------- (d) negative controls
ctl=[(E6-F4(c1=sp.Rational(1,2))-F3*g00).applyfunc(simp)!=sp.zeros(3),(E6-F4(c2=1)-F3*g00).applyfunc(simp)!=sp.zeros(3),(E6-F4(c3=1)-F3*g00).applyfunc(simp)!=sp.zeros(3),(E6-F4()+F3*g00).applyfunc(simp)!=sp.zeros(3)]
ctl+=[not contradiction(c1=sp.Rational(5,4)),not contradiction(c2=3),not contradiction(c3=1)]
report('(d) wrong coefficients are detected in (a) and (c)', all(ctl))
print('ALL OK' if not bad else 'FAILED: %d'%len(bad)); sys.exit(1 if bad else 0)
