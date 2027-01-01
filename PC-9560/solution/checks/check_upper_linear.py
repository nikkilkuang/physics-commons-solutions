#!/usr/bin/env python3
"""CAS checks for the linear identities used in the upper bound (Section 2 of solution.md).
Flat R^3, s=|y|, spherical coordinates (s,th,ph); all functions generic.
 (1) L(u ds^2) = 2 s^-2 d_s(s u) - s^-2 Lap_{S^2} u,       L(h)=d_i d_j h_ij - Lap tr h
 (2) flux identity  (div h)(n) - d_n tr h = -2 H'_h - <II,h^T> - div_S( h(n,.)^T )
 (3) split of D(k) = div k - d tr k along spheres
 (4) the l=1 family and the Bowen-York field
Run: python3 check_upper_linear.py   (< 1 min)
"""
import sympy as sp, sys
s,th,ph,e = sp.symbols('s theta phi epsilon', positive=True)
X = (s,th,ph); g = sp.diag(1,s**2,s**2*sp.sin(th)**2); gi = g.inv(); R3 = range(3)
Gam = [[[sp.simplify(sum(gi[a,d]*(sp.diff(g[d,b],X[c])+sp.diff(g[d,c],X[b])-sp.diff(g[b,c],X[d])) for d in R3)/2) for c in R3] for b in R3] for a in R3]
def cov2(T):   # nabla_c T_ab
    return [[[sp.diff(T[a,b],X[c]) - sum(Gam[d][a][c]*T[d,b]+Gam[d][b][c]*T[a,d] for d in R3) for c in R3] for b in R3] for a in R3]
def cov1(V):
    return sp.Matrix(3,3,lambda a,c: sp.diff(V[a],X[c]) - sum(Gam[d][a][c]*V[d] for d in R3))
tr = lambda T: sum(gi[a,a]*T[a,a] for a in R3)
def div2(T):
    D = cov2(T); return [sum(gi[b,b]*D[a][b][b] for b in R3) for a in R3]
def div1(V):
    D = cov1(V); return sum(gi[a,a]*D[a,a] for a in R3)
def lap(f): return div1([sp.diff(f,t) for t in X])
def L(h): return sp.simplify(div1(div2(h)) - lap(tr(h)))
def D(k): 
    dv = div2(k); t = tr(k); return [sp.simplify(dv[a]-sp.diff(t,X[a])) for a in R3]
ok=True
def chk(n,z):
    global ok
    z = sp.simplify(sp.expand_trig(sp.simplify(z))); good = z==0; ok &= good; print('PASS' if good else 'FAIL', n, '' if good else z)
F = lambda n: sp.Function(n)(s,th,ph)
u=F('u'); lapS = lambda f: sp.diff(sp.sin(th)*sp.diff(f,th),th)/sp.sin(th)+sp.diff(f,ph,2)/sp.sin(th)**2
h = sp.zeros(3); h[0,0]=u
chk('(1) L(u ds^2)', L(h) - (2*sp.diff(s*u,s)/s**2 - lapS(u)/s**2))
# generic h
names = {(0,0):'h11',(0,1):'h12',(0,2):'h13',(1,1):'h22',(1,2):'h23',(2,2):'h33'}
h = sp.Matrix(3,3,lambda i,j: F(names[min(i,j),max(i,j)]))
# mean curvature of {s=const} in g+e h to first order: H = div nu, nu = grad s/|grad s|
ge = g+e*h; gei = gi - e*gi*h*gi                       # inverse to O(e)
det = sp.series(ge.det(),e,0,2).removeO(); sq = s**2*sp.sin(th)*(1+e*tr(h)/2)
gss = gei[0,0]; N = (1 + e*gi[0,0]*h[0,0]*gi[0,0]/2)   # |grad s|^-1 = (g^ss)^(-1/2) to O(e)
nu = [gei[0,a]*N for a in R3]
Hm = sum(sp.diff(sq*nu[a],X[a]) for a in R3)/sq
H1 = sp.simplify(sp.diff(Hm,e).subs(e,0)); chk('(2a) H at e=0 is 2/s', Hm.subs(e,0)-2/s)
flux = div2(h)[0] - sp.diff(tr(h),s)
IIhT = (h[1,1]/s**2 + h[2,2]/(s**2*sp.sin(th)**2))/s
divS = (sp.diff(sp.sin(th)*h[0,1],th)/sp.sin(th) + sp.diff(h[0,2],ph)/sp.sin(th)**2)/s**2
chk('(2) flux identity', flux - (-2*H1 - IIhT - divS))
chk('(2b) H-prime of u ds^2 is -u/s', H1.subs({h[0,1]:0,h[0,2]:0,h[1,1]:0,h[1,2]:0,h[2,2]:0,h[0,0]:u}).doit()+u/s)
# (3) split of D(k)
k = sp.Matrix(3,3,lambda i,j: F(names[min(i,j),max(i,j)].replace('h','k')))
pS = k[1,1]/s**2 + k[2,2]/(s**2*sp.sin(th)**2); kap = k[0,0]
divom = (sp.diff(sp.sin(th)*k[0,1],th)/sp.sin(th) + sp.diff(k[0,2],ph)/sp.sin(th)**2)/s**2
Dk = D(k)
chk('(3) D(k)_s = div_S om + 2 kappa/s - p/s - d_s p', Dk[0]-(divom+2*kap/s-pS/s-sp.diff(pS,s)))
# tangential components: D(k)_A = d_s om_A + (2/s) om_A + D^B k_AB - d_A(kappa+p)
S = sp.diag(s**2,s**2*sp.sin(th)**2); Y=(th,ph); Si=S.inv()
G2=[[[sum(Si[a,d]*(sp.diff(S[d,b],Y[c])+sp.diff(S[d,c],Y[b])-sp.diff(S[b,c],Y[d])) for d in range(2))/2 for c in range(2)] for b in range(2)] for a in range(2)]
def divT(A):
    T=lambda a,b:k[a+1,b+1]
    return sum(Si[b,b]*(sp.diff(T(A,b),Y[b]) - sum(G2[d][A][b]*T(d,b)+G2[d][b][b]*T(A,d) for d in range(2))) for b in range(2))
for A in range(2):
    chk(f'(3) tangential component {A+1}', Dk[A+1]-(sp.diff(k[0,A+1],s)+2*k[0,A+1]/s+divT(A)-sp.diff(kap+pS,Y[A])))
# (4) l=1 family in Cartesian coordinates: k = C.n nn + (B^T n + n B^T) + (A.n)/2 (delta-nn), A,B,C functions of s times fixed vector c
y=sp.symbols('y1:4',real=True); sc=sp.sqrt(sum(t**2 for t in y)); n=[t/sc for t in y]
c=sp.symbols('c1:4'); z=sp.Symbol('z',positive=True)
Af=sp.Function('Af'); Ph=sp.Function('Ph'); j=sp.Function('j')
A_=Af(z); B_=(A_+3*Ph(z)/(4*sp.pi*z**2))/2; C_=j(z)*z/2+B_+A_/2+z*sp.diff(A_,z)/2   # source D(k)=j(s) c
at=lambda f: f.subs(z,sc)
cn=sum(c[i]*n[i] for i in R3); dl=lambda i,m:1 if i==m else 0
Af0,Af1,Af2,P0,P1,P2,j0,j1=sp.symbols('Af0 Af1 Af2 P0 P1 P2 j0 j1')
def kcart(i,m):
    BT=lambda q:(c[q]-cn*n[q])
    return at(C_)*cn*n[i]*n[m] + at(B_)*(BT(i)*n[m]+BT(m)*n[i]) + at(A_)*cn*(dl(i,m)-n[i]*n[m])/2
kk=sp.Matrix(3,3,kcart); trk=kk.trace()
pt={y[0]:sp.Rational(2),y[1]:sp.Rational(3),y[2]:sp.Rational(6)}   # |y|=7
for i in R3:
    expr=sum(sp.diff(kk[i,m],y[m]) for m in R3)-sp.diff(trk,y[i])
    val=expr.subs(pt).doit() if False else expr
    # conservation law: Phi' = 4 pi s^2 j
    val=val.subs(pt)
    val=sp.simplify(val.doit())
    rep=sp.simplify(val)
    # replace Phi'(7) by 4 pi 49 j(7)
    dP=[a for a in rep.atoms(sp.Subs,sp.Derivative) if a.has(Ph)]
    for a in dP: rep=rep.subs(a,4*sp.pi*49*j(7))
    chk(f'(4) l=1 family solves D(k)=j c, component {i+1} (at |y|=7)', sp.simplify(rep-j(7)*c[i]))
P=sp.symbols('P1:4'); Pn=sum(P[i]*n[i] for i in R3)
BY=sp.Matrix(3,3,lambda i,m:sp.Rational(3,2)/sc**2*(P[i]*n[m]+P[m]*n[i]-(dl(i,m)-n[i]*n[m])*Pn))
for i in R3: chk(f'(4) Bowen-York divergence free, comp {i+1}', sum(sp.diff(BY[i,m],y[m]) for m in R3))
chk('(4) Bowen-York trace', BY.trace())
fam=sp.Matrix(3,3,lambda i,m: 3*Pn*n[i]*n[m]/sc**2+sp.Rational(3,2)/sc**2*((P[i]-Pn*n[i])*n[m]+(P[m]-Pn*n[m])*n[i])-sp.Rational(3,2)/sc**2*Pn*(dl(i,m)-n[i]*n[m]))
chk('(4) Bowen-York is the member A=-3P/s^2, Phi=8 pi P', sum(sp.simplify(BY[i,m]-fam[i,m])**2 for i in R3 for m in R3))
print('ALL PASS' if ok else 'SOME FAILED'); sys.exit(0 if ok else 1)
