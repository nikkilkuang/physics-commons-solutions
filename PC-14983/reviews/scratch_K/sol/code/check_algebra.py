#!/usr/bin/env python3
"""Exact (sympy, rational/symbolic) checks of the formulas of solution.md.
Usage: python3 check_algebra.py        (about 10 s)
Every check prints PASS or raises AssertionError. Covered: (1.1), F'(c_i), scaling and mirror symmetry; Lemma 1 (rank, all l_i>0) and condition (B) for the
example; Lemma 3 (example); (2.1), (2.5)-(2.7), both symmetries of Lemma 4, (2.10), (2.11), Lemma 5, Prop. 1 (c), Lemma 6; (3.1), Lemma 8, Lemma 10; chi in Lemma 11;
(3.2)-(3.4); the change of coordinates in the proof of (4.1); the level formulas (a)-(c) of Proposition 5, (4.4) and the example of levels for l=(3,1,4)."""
import itertools, sympy as sp
from sympy import Rational as R

def ok(name): print("PASS ", name, flush=True)
def zero(e): return sp.simplify(sp.expand(sp.together(e))) == 0

x,y,c,X,Y,d,a,b,g0 = sp.symbols('x y c X Y d a b g0', real=True)
C = sp.symbols('c1:4', real=True); Ls = sp.symbols('l1:4', positive=True); L = sum(Ls)
def P_(f): return sum(Ls[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3))
f  = [y-C[i]*x**2 for i in range(3)]
Ps = sp.expand(P_(f))
Qs = sp.expand(2*x*sum(C[i]*Ls[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
G = sp.expand(sum(Ls[i]*sp.prod([c-C[j] for j in range(3) if j!=i]) for i in range(3)))
H = sp.expand(2*sum(C[i]*Ls[i]*sp.prod([c-C[j] for j in range(3) if j!=i]) for i in range(3)))
F = -2*L*sp.prod([c-C[j] for j in range(3)])
p1 = sp.Poly(G,c).coeff_monomial(c); p2 = sp.Poly(G,c).coeff_monomial(1)

# ---------- 1.1
assert zero(Ps.subs(y,c*x**2)-x**4*G) and zero(Qs.subs(y,c*x**2)-x**5*H)
assert zero(H-2*c*G-F)
for i in range(3):
    assert zero(sp.diff(F,c).subs(c,C[i])+2*L*G.subs(c,C[i])/Ls[i])
assert zero(sum(Ls[i]*(Qs-2*C[i]*x*Ps)*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
ok("(1.1): P*=x^4 G, Q*=x^5 H, H-2cG=F, F'(c_i)=-2L G(c_i)/l_i, first integral prod|f_i|^l_i")
# scaling and mirror symmetry
s,t = sp.symbols('s t', nonzero=True)
newC=[C[i]*t/s**2 for i in range(3)]; newL=[Ls[i]*s/t**2 for i in range(3)]
sub={**{C[i]:newC[i] for i in range(3)},**{Ls[i]:newL[i] for i in range(3)}}
assert zero(s*Ps.subs({x:x/s,y:y/t},simultaneous=True)-Ps.subs(sub,simultaneous=True))
assert zero(t*Qs.subs({x:x/s,y:y/t},simultaneous=True)-Qs.subs(sub,simultaneous=True))
rev={**{C[i]:-C[2-i] for i in range(3)},**{Ls[i]:Ls[2-i] for i in range(3)}}
assert zero(Ps.subs(y,-y)-Ps.subs(rev,simultaneous=True)) and zero(-Qs.subs(y,-y)-Qs.subs(rev,simultaneous=True))
ok("1.1: (x,y)->(sx,ty): c_i->(t/s^2)c_i, l_i->(s/t^2)l_i ; mirror y->-y: c->-c reversed, l reversed")

# ---------- 1.2: brackets and dim W, condition (B) for an explicit family
mons_x=[(0,0),(1,0),(2,0),(3,0),(0,1),(1,1)]              # x^a y^b d_x, a+2b-1<=2
mons_y=[(0,0),(1,0),(2,0),(3,0),(4,0),(0,1),(1,1),(2,1),(0,2)]  # x^a y^b d_y, a+2b-2<=2
allm=[('x',m) for m in mons_x]+[('y',m) for m in mons_y]; assert len(allm)==15
def bracket(xi,v):   # [xi,v] = Dv xi - Dxi v
    return [sp.expand(sum(sp.diff(v[k],z)*xi[n]-sp.diff(xi[k],z)*v[n] for n,z in enumerate((x,y)))) for k in range(2)]
def jet(v):
    pol=[sp.Poly(v[0],x,y),sp.Poly(v[1],x,y)]
    return [pol[0 if w=='x' else 1].coeff_monomial(x**m[0]*y**m[1]) for w,m in allm]
vst=[Ps,Qs]
Bx=bracket([1,0],vst); Bxy=bracket([0,x],vst); By=bracket([0,1],vst)
assert zero(Bx[0]-(2*p1*x*y+4*p2*x**3)) and zero(Bxy[0]-(2*L*x*y+p1*x**3)) and zero(By[0]-(2*L*y+p1*x**2))
disc=sp.expand(p1**2-4*L*p2)
# discriminant of G is positive: G(c1)>0>G(c2)<0<G(c3)  (values l_i prod(c_i-c_j)); check the identity
for i in range(3): assert zero(G.subs(c,C[i])-Ls[i]*sp.prod([C[i]-C[j] for j in range(3) if j!=i]))
ok("1.2: brackets of d_x, x d_y, d_y with v*; dim W=3 iff p1^2 != 4 L p2 (G has two different real roots)")
# Lemma 1 for all l_i>0, and also for v_0=v*+(terms of degree>=4): these change only the degree 2 components (t1,t2) of the third vector
t1,t2=sp.symbols('t1 t2'); cols3=[allm.index(('x',m)) for m in ((0,1),(1,1),(3,0))]; W3=sp.Matrix([[jet(v)[k_] for k_ in cols3] for v in (By,Bx,Bxy)]); W3[0,1]+=t1; W3[0,2]+=t2
assert zero(W3.det()-4*L*disc) and zero(disc-((2*L*C[1]+p1)**2-4*L*G.subs(c,C[1]))) and zero(G.subs(c,C[1])+Ls[1]*(C[1]-C[0])*(C[2]-C[1]))
ok("Lemma 1 (all l_i>0): dim W=3; minor y d_x, xy d_x, x^3 d_x: 4L(p1^2-4L p2), p1^2-4L p2=(2L c_2+p1)^2+4L l_2(c_2-c_1)(c_3-c_2)>0")
ex={C[0]:0,C[1]:1,C[2]:3,Ls[0]:3,Ls[1]:1,Ls[2]:4}
assert disc.subs(ex)>0
W=sp.Matrix([jet([sp.expand(e.subs(ex)) for e in v]) for v in (Bx,Bxy,By)])
assert W.rank()==3
sel=None
for cols in itertools.combinations(range(15),3):
    degs=sorted((allm[k][1][0]+2*allm[k][1][1]-(1 if allm[k][0]=='x' else 2)) for k in cols)
    if degs==[1,2,2] and W[:,list(cols)].det()!=0: sel=cols; break
N=[k for k in range(15) if k not in sel]
M15=sp.zeros(15,15)
for r,k in enumerate(N): M15[r,k]=1
M15[12:15,:]=W
det=M15.det(); assert abs(det)==2774                       # the sign depends on the order of rows and columns
print("      explicit family: c=(0,1,3), l=(3,1,4), v*=", sp.expand(Ps.subs(ex)),"d_x +",sp.expand(Qs.subs(ex)),"d_y")
print("      N_1..N_12 =", ["x^%d y^%d d_%s"%(allm[k][1]+(allm[k][0],)) for k in N])
print("      determinant of the 15x15 matrix of (B) =", det)
ok("(B) holds for the explicit family v*+sum alpha_j N_j (exact rational determinant != 0)")
l0=[ex[q] for q in Ls]
assert l0[1]<l0[0] and l0[1]<l0[2] and l0[2]**2>l0[0]*l0[1] and l0[0]**2>l0[1]*l0[2]
ok("(3,1,4) is in Lambda (integer arithmetic); A1=ln(16/3), A2=ln(9/4), m=%s"%sp.N(sp.Abs(sp.log(sp.log(R(16,3))/sp.log(R(9,4)))),12))
print("      for l=(3/2,1,17/10): m=%s ; for l=(3,1,3): A1=A2, m=0"%sp.N(sp.Abs(sp.log(sp.log(R(289,150))/sp.log(R(225,170)))),12))

# ---------- Lemma 3: multiplicity 10 of v* (example), via the order of the resultant
res=sp.factor(sp.resultant(Ps,Qs,y)); q,rem=sp.div(sp.Poly(res,x),sp.Poly(x**10,x)); assert rem.is_zero and q.degree()==0 and q.subs(ex)!=0
ok("Lemma 3: Res_y(P*,Q*)=const*x^10, const!=0 for the example")

# ---------- 2.2: contact functions, exact versions for constant coefficients
s0,s1,s2=sp.symbols('s0 s1 s2'); z=x*(x-d); S=lambda u: s2+s1*u+s0*u**2
Hh=sp.Poly(H,c); h0,h1,h2=[Hh.coeff_monomial(m) for m in (c**2,c,1)]
Pt=z**2*p2+z*y*p1+L*y**2
Qt=z**2*(s2+x*h2)+z*y*(s1+x*h1)+y**2*(s0+x*h0)
for i in range(3):
    hd=(Qt-C[i]*(2*x-d)*Pt).subs(y,C[i]*z)
    assert zero(hd-z**2*(S(C[i])+d*C[i]*G.subs(c,C[i])))
ok("(2.5): derivative of y-c_i z along the flow on y=c_i z equals z^2 (S(c_i)+d c_i G(c_i))")
lp=lambda e: sp.expand(e)
qp=[sp.Poly(sp.expand(v),x,y) for v in (Pt,Qt)]
quad=lambda p: sum(p.coeff_monomial(m)*m for m in (x**2,x*y,y**2))
assert all(p.coeff_monomial(m)==0 for p in qp for m in (1,x,y))
assert zero(quad(qp[0]).subs(y,-d*x*c)-d**2*x**2*G) and zero(quad(qp[1]).subs(y,-d*x*c)-d**2*x**2*S(c))
qq=[sp.Poly(sp.expand(v.subs(x,x+d)),x,y) for v in (Pt,Qt)]
assert all(p.coeff_monomial(m)==0 for p in qq for m in (1,x,y))
assert zero(quad(qq[0]).subs(y,d*x*c)-d**2*x**2*G) and zero(quad(qq[1]).subs(y,d*x*c)-d**2*x**2*(S(c)+d*H))
n_p=S(c)+d*c*G; n_q=S(c)+d*H-d*c*G                       # x*(second component)-y*(first component) on the lines y=-dcx (at p), y=dcx' (at q)
assert zero((x*quad(qp[1])-y*quad(qp[0])).subs(y,-d*x*c)-d**2*x**3*n_p) and zero((x*quad(qq[1])-y*quad(qq[0])).subs(y,d*x*c)-d**2*x**3*n_q)
for i in range(3):
    E=S(C[i])+d*C[i]*G.subs(c,C[i]); assert zero(n_p.subs(c,C[i])-E) and zero(n_q.subs(c,C[i])-E)
ok("(2.6),(2.7): quadratic parts at p and q in the variable c; a line c=const is invariant iff n_p(c)=0 (n_q(c)=0); n_p(c_i)=n_q(c_i)=xi_i")
# symmetries used in Lemma 4
Pm=Pt.subs(x,d-x); Qm=-Qt.subs(x,d-x)
sub2={s2:-(s2+d*h2),s1:-(s1+d*h1),s0:-(s0+d*h0)}
assert zero(Pm-Pt) and zero(Qm-Qt.subs(sub2,simultaneous=True))
for i in range(3):
    E=S(C[i])+d*C[i]*G.subs(c,C[i]); assert zero(E.subs(sub2,simultaneous=True)+E)
def npq(P,Q):                                              # the polynomials n_p(c), n_q(c) of a field with zero 1-jets at p=(0,0), q=(d,0), from its quadratic parts
    out=[]
    for x0,sg in ((0,-1),(d,1)):
        a,b=[quad(sp.Poly(sp.expand(v.subs(x,x+x0)),x,y)) for v in (P,Q)]; out.append(sp.cancel((x*b-y*a).subs(y,sg*d*x*c)/(d**2*x**3)))
    return out
hdot=lambda P,Q,ci: (Q-ci*(2*x-d)*P).subs(y,ci*z)          # derivative of y-ci z on y=ci z
Pr=Pt.subs(y,-y); Qr=-Qt.subs(y,-y)                        # the field after y->-y; c_i becomes -c_i
v=npq(Pt,Qt); assert zero(v[0]-n_p) and zero(v[1]-n_q)
v=npq(Pm,Qm); assert zero(v[0]+n_q) and zero(v[1]+n_p)
v=npq(Pr,Qr); assert zero(v[0]+n_p.subs(c,-c)) and zero(v[1]+n_q.subs(c,-c))
for i in range(3):
    assert zero(hdot(Pm,Qm,C[i])+hdot(Pt,Qt,C[i]).subs(x,d-x)) and zero(hdot(Pr,Qr,-C[i])+hdot(Pt,Qt,C[i]))
ok("Lemma 4: (x,t)->(d-x,-t) preserves the form, changes xi_i to -xi_i and (n_p,n_q) to (-n_q,-n_p); y->-y changes n_p(c),n_q(c) to -n_p(-c),-n_q(-c); both change the sign of the derivative of h_i")

# ---------- (2.10),(2.11)
e0,e1,e2=sp.symbols('e0 e1 e2'); ec=e2+e1*c+e0*c**2; Z=X*(X-1)
Se=sp.expand(ec-c*G-F/2); assert sp.Poly(Se,c).degree()<=2
Ph=Z**2*G; Qh=Z**2*(X*H+Se)
assert zero(Ph/Z-Z*G) and zero((Qh/Z**2-c*(2*X-1)*Ph/Z**2)-((X-R(1,2))*F+ec))
PhY=sp.expand(sp.cancel(Ph.subs(c,Y/Z))); QhY=sp.expand(sp.cancel(Qh.subs(c,Y/Z)))
assert sp.Poly(PhY,X,Y) and sp.Poly(QhY,X,Y)
for v in (PhY,QhY):
    for X0 in (0,1):
        assert all(zero(w.subs({X:X0,Y:0})) for w in (v,sp.diff(v,X),sp.diff(v,Y)))
diffP=sp.Poly(PhY-Ps.subs({x:X,y:Y},simultaneous=True),X,Y); diffQ=sp.Poly(QhY-Qs.subs({x:X,y:Y},simultaneous=True),X,Y)
assert all(m[0]+2*m[1]-1<=2 for m,co in diffP.terms() if co!=0) and all(m[0]+2*m[1]-2<=2 for m,co in diffQ.terms() if co!=0)
ok("(2.10),(2.11): polynomial fields with zero 1-jets at (0,0),(1,0), principal part v*; c'=(X-1/2)F+e")
# independence of the 12+3 affine conditions on the 15-dimensional space
A=[];
for w,m in allm:
    mm=X**m[0]*Y**m[1]; row=[]
    for comp in ('x','y'):
        for X0 in (0,1):
            for w2 in (mm,sp.diff(mm,X),sp.diff(mm,Y)): row.append(w2.subs({X:X0,Y:0}) if w==comp else 0)
    # free parameters of Q: values on Q of (s2,s1,s0) for elements with zero jets are read off below
    A.append(row)
A=sp.Matrix(A); assert A.rank()==12
assert sp.Matrix([[sp.Poly(sp.diff(QhY,ei),X,Y).coeff_monomial(mo) for mo in (X**4,X**2*Y,Y**2)] for ei in (e2,e1,e0)])==sp.eye(3)
ok("Lemma 5 (d=0): the 12 jet conditions are independent on the 15-dimensional space, 3 parameters e remain")
f3=[Y-C[i]*Z for i in range(3)]
V0=[P_(f3), sum(C[i]*sp.diff(Z,X)*Ls[i]*sp.prod([f3[j] for j in range(3) if j!=i]) for i in range(3))]
assert zero(V0[0]-PhY.subs({e0:0,e1:0,e2:0})) and zero(V0[1]-QhY.subs({e0:0,e1:0,e2:0}))
ok("Prop. 1(c): e=0 is the field sum l_i prod_{j!=i}(Y-c_j Z) J grad(Y-c_i Z)")

# ---------- Lemma 6: linearised gap
k=sp.symbols('k',positive=True)   # k = L/l_i
de=sp.Function('de')
expr=(X*(1-X))**k*de(X)
rhs=-(k)*(1/X+1/(X-1))*de(X)+g0/(X*(X-1))
assert zero((sp.diff(expr,X).subs(sp.diff(de(X),X),rhs)+g0*(X*(1-X))**(k-1))/(X*(1-X))**(k-1))
assert zero((X-R(1,2))/Z-(1/X+1/(X-1))/2)
ok("Lemma 6: (|Z|^k delta)' = -e_i |Z|^(k-1)/G(c_i), k=L/l_i")

# ---------- (2.1), residues, vertices of the triangles, exponents
A1,B1,A2_,B2_=sp.symbols('A1 B1 A2 B2'); h=sp.symbols('h1:4')
l_1=A1*x+B1*y; l_2=A2_*x+B2_*y; mu,nu=sp.symbols('mu nu'); l_3=mu*l_1+nu*l_2
lf=[l_1,l_2,l_3]; J=lambda u:(sp.diff(u,y),-sp.diff(u,x))
Qb=[sp.expand(sum(Ls[i]*sp.prod([lf[j] for j in range(3) if j!=i])*J(lf[i])[n] for i in range(3))) for n in range(2)]
assert zero(x*Qb[1]-y*Qb[0]+L*sp.prod(lf))
ok("(2.1): x Q2 - y Q1 = -(sum l_i) l_1 l_2 l_3")
th=sp.symbols('th'); tk=sp.symbols('th1:4')                 # Lemma 11: lines l_i=y-th_i x, slope th=y/x, d th/d ln x = Xi(th)=N(th)/D(th), D=Q1(1,th), N=Q2(1,th)-th*Q1(1,th)
Dn=sum(Ls[i]*sp.prod([th-tk[j] for j in range(3) if j!=i]) for i in range(3)); Nn=sum(Ls[i]*tk[i]*sp.prod([th-tk[j] for j in range(3) if j!=i]) for i in range(3))-th*Dn
for i in range(3): assert sp.expand(Nn.subs(th,tk[i]))==0 and sp.expand(Ls[i]*sp.diff(Nn,th).subs(th,tk[i])+L*Dn.subs(th,tk[i]))==0
ok("Lemma 11: Xi=0 and Xi'=-(sum l_j)/l_i at the slope of the line l_i=0, i=1,2,3")
La=[lf[i]+h[i] for i in range(3)]
qh=[sp.expand(sum(Ls[i]*sp.prod([La[j] for j in range(3) if j!=i])*J(La[i])[n] for i in range(3))) for n in range(2)]
for i,j in ((0,1),(1,2),(0,2)):
    m=3-i-j; w=J(La[i])[0]*sp.diff(La[j],x)+J(La[i])[1]*sp.diff(La[j],y)   # J grad L_i . grad L_j
    # L_i' = (qh.grad L_i), L_j' = (qh.grad L_j); at L_i=L_j=0 the linearisation is diagonal in (L_i,L_j)
    LiD=sp.expand(sum(qh[n]*sp.diff(La[i],(x,y)[n]) for n in range(2))); LjD=sp.expand(sum(qh[n]*sp.diff(La[j],(x,y)[n]) for n in range(2)))
    Ki=sp.cancel(LiD/La[i]); Kj=sp.cancel(LjD/La[j]); so=sp.solve([La[i],La[j]],[x,y],dict=True)[0]
    assert zero((Ki.subs(so)*Ls[i]+Kj.subs(so)*Ls[j]))
ok("Lemma 8: lines L_i=0 invariant; at L_i=L_j=0 the eigenvalues K_i,K_j satisfy l_i K_i + l_j K_j = 0")
#  incoming separatrix on L_i=0: transversal rate K_i=mu_+ , tangential rate K_j=-mu_-;  lambda=mu_-/mu_+=-K_j/K_i=l_i/l_j
# ---------- barycentric identity of Lemma 8
u=sp.symbols('u1:4'); pp=sp.symbols('p12 p13 p23'); qqs=sp.symbols('q12 q13 q23')
fp=lambda w: w[0]*u[0]*u[1]+w[1]*u[0]*u[2]+w[2]*u[1]*u[2]
cr=(pp[1]*qqs[2]-pp[2]*qqs[1], pp[2]*qqs[0]-pp[0]*qqs[2], pp[0]*qqs[1]-pp[1]*qqs[0])
def jac(vertex,free):   # Jacobian w.r.t. (u_free0,u_free1) with u_vertex=1-sum
    s_={u[vertex]:1-u[free[0]]-u[free[1]]}; p_=sp.expand(fp(pp).subs(s_)); q_=sp.expand(fp(qqs).subs(s_)); zz={u[free[0]]:0,u[free[1]]:0}
    return sp.expand(sp.Matrix([[sp.diff(p_,u[k_]) for k_ in free],[sp.diff(q_,u[k_]) for k_ in free]]).det()).subs(zz)
assert zero(jac(2,(0,1))-cr[0]) and zero(jac(1,(2,0))-cr[1]) and zero(jac(0,(1,2))-cr[2])
ok("Lemma 8: vector product of the coefficient vectors = (J(V_3),J(V_2),J(V_1)) up to the common area factor")

# ---------- Lemma 10: rank 3 of omega, kernel = derivatives with respect to h
num={A1:1,B1:0,A2_:0,B2_:1,mu:-1,nu:-1,h[0]:0,h[1]:0,h[2]:1,Ls[0]:3,Ls[1]:1,Ls[2]:4}
LaN=[e.subs(num) for e in La]; qN=[sp.expand(e.subs(num)) for e in qh]
verts={(0,1):None,(1,2):None,(0,2):None}
for key in verts: verts[key]=sp.solve([LaN[key[0]],LaN[key[1]]],[x,y],dict=True)[0]
co=sp.symbols('w1:7'); qd=[co[0]+co[1]*x+co[2]*y, co[3]+co[4]*x+co[5]*y]
eta=sp.symbols('eta')
def omega(k_):
    vs=[v for key,v in verts.items() if k_ in key]
    pts=[]
    for v in vs:
        Jm=sp.Matrix(2,2,lambda r,cc: sp.diff(qN[r],(x,y)[cc]).subs(v)); rhsv=-sp.Matrix([e.subs(v) for e in qd])
        dv=Jm.LUsolve(rhsv); pts.append(sp.Matrix([v[x],v[y]])+eta*dv)
    # affine function vanishing at both perturbed vertices, normalised to equal L_k at eta=0
    aa,bb,cc_=sp.symbols('aa bb cc_')
    dirv=pts[1]-pts[0]; Lk=(dirv[1]*(x-pts[0][0])-dirv[0]*(y-pts[0][1])); Lk0=Lk.subs(eta,0); ra=sp.simplify(LaN[k_]/Lk0); Lk=sp.expand(Lk*ra)
    par=sp.symbols('par'); pt=pts[0]+par*dirv
    val=sum((qN[n]+eta*qd[n])*sp.diff(Lk,(x,y)[n]) for n in range(2)).subs({x:pt[0],y:pt[1]},simultaneous=True)
    first=sp.expand(sp.series(sp.expand(val),eta,0,2).removeO().coeff(eta,1)); q_,r_=sp.div(sp.Poly(first,par),sp.Poly(par*(1-par),par)); assert r_.is_zero and q_.degree()<=0
    return sp.expand(q_.as_expr())
om=[omega(k_) for k_ in range(3)]
Om=sp.Matrix([[sp.diff(o,w) for w in co] for o in om]); assert Om.rank()==3
for i in range(3):
    dq=[sp.expand(sp.diff(e,h[i]).subs(num)) for e in qh]
    vec={co[0]:dq[0].subs({x:0,y:0}),co[1]:sp.diff(dq[0],x),co[2]:sp.diff(dq[0],y),co[3]:dq[1].subs({x:0,y:0}),co[4]:sp.diff(dq[1],x),co[5]:sp.diff(dq[1],y)}
    assert all(zero(o.subs(vec)) for o in om)
ok("Lemma 10 (example l=(3,1,4)): omega has rank 3 and vanishes on the derivatives of (3.1) with respect to h")

# the same for all l_i>0: by an affine change of coordinates the lines are x=0, y=0, x+y=1 (the form of (3.1) is kept up to a common factor of the l_i)
def lemma10_general():
    LL=[x,y,1-x-y]; JJ=lambda w:(sp.diff(w,y),-sp.diff(w,x)); hh=sp.symbols('hh1:4')
    fld=lambda M:[sp.expand(sum(Ls[i]*sp.prod([M[j] for j in range(3) if j!=i])*JJ(M[i])[n] for i in range(3))) for n in (0,1)]
    q0=fld(LL); qd_=[co[0]+co[1]*x+co[2]*y, co[3]+co[4]*x+co[5]*y]
    V={(0,1):(0,0),(0,2):(0,1),(1,2):(1,0)}; D=sp.Matrix(q0).jacobian([x,y]); dV={}; s_=sp.symbols('s_'); W=[]
    for k_,(X0,Y0) in V.items():
        A=D.subs({x:X0,y:Y0}); assert zero(A.det()+Ls[k_[0]]*Ls[k_[1]])                       # simple saddles
        dV[k_]=-A.inv()*sp.Matrix([e.subs({x:X0,y:Y0}) for e in qd_])                          # first order displacement
    for k_ in range(3):
        e0,e1=[v for v in V if k_ in v]; P0,P1=sp.Matrix(V[e0]),sp.Matrix(V[e1]); dr=P1-P0; g_=sp.Matrix([sp.diff(LL[k_],x),sp.diff(LL[k_],y)])
        v0,v1=[-(g_.T*dV[v])[0] for v in (e0,e1)]                                             # values of m_k at the two vertices
        mk=v0+(v1-v0)*((x-P0[0])*dr[0]+(y-P0[1])*dr[1])/(dr[0]**2+dr[1]**2); Kk=sp.cancel(sp.expand(q0[0]*g_[0]+q0[1]*g_[1])/LL[k_])
        ex=sum(qd_[n]*g_[n]+q0[n]*sp.diff(mk,(x,y)[n]) for n in (0,1))-Kk*mk
        w=sp.cancel(sp.together(sp.expand(ex.subs({x:P0[0]+s_*dr[0],y:P0[1]+s_*dr[1]},simultaneous=True)))/(s_*(1-s_))); assert not w.has(s_); W.append(sp.expand(w))
    M=sp.Matrix([[sp.diff(w,v) for v in co] for w in W])
    assert zero(M[:,[0,1,3]].det()-(Ls[0]+Ls[2])*(Ls[1]+Ls[2])*L**3/(Ls[0]*Ls[1]**2*Ls[2]**2))   # a 3x3 minor, positive for all l_i>0
    qh_=fld([LL[i]+hh[i] for i in range(3)])
    for i in range(3):
        dq=[sp.expand(sp.diff(e,hh[i]).subs({t:0 for t in hh})) for e in qh_]
        vec=sp.Matrix([dq[0].subs({x:0,y:0}),sp.diff(dq[0],x),sp.diff(dq[0],y),dq[1].subs({x:0,y:0}),sp.diff(dq[1],x),sp.diff(dq[1],y)])
        assert all(zero(t) for t in M*vec)
lemma10_general()
ok("Lemma 10 (all l_i>0, affine normal form): a 3x3 minor of omega is (l1+l3)(l2+l3)L^3/(l1 l2^2 l3^2)>0; omega vanishes on the derivatives with respect to h")

# ---------- (3.2)-(3.4) from the graph and the lines
inc={'I':2,'S1':3,'M':1,"I'":1,'S2':3,"M'":2}; out={'I':3,'S1':1,'M':2,"I'":2,'S2':1,"M'":3}
line={('S1','M'):1,('S1',"I'"):1,('S2',"I'"):1,('M','I'):2,("I'",'I'):2,("I'","M'"):2,('I','S1'):3,('I','S2'):3,("M'",'S2'):3}
for (v,w),li in line.items(): assert out[v]==li and inc[w]==li
lam={v:Ls[inc[v]-1]/Ls[out[v]-1] for v in inc}
assert zero(lam['S2']*lam['S1']*lam['M']-Ls[2]**2/(Ls[0]*Ls[1])) and zero(lam['S2']*lam['S1']*lam["M'"]-Ls[1]*Ls[2]/Ls[0]**2)
tri=[('I','S1','M'),("I'",'I','S1'),('I','S2',"I'"),("I'","M'",'S2')]
for T in tri: assert zero(sp.prod([lam[v] for v in T])-1)
ok("(3.2)-(3.4): exponents of the six saddles, products l3^2/(l1 l2) and l2 l3/l1^2; product over each of the four triangles is 1")

# ---------- change of coordinates in the proof of (4.1): X=x e^B(y), Y=y e^A(x), x'=x, y'=-y(la+g)
la_,g_,xA,yB=sp.symbols('la_ g_ xA yB')                    # xA=x A'(x), yB=y B'(y)
q41=(xA-g_-la_*yB*(la_+g_))/(1-yB*(la_+g_)); assert zero(la_+(-(la_+g_)+xA)/(1-yB*(la_+g_))-q41)
assert zero(q41.subs({xA:g_,yB:0})) and zero(q41.subs({xA:0,yB:-g_/(la_*(la_+g_))}))
ok("proof of (4.1): lambda+d ln Y/d ln X vanishes for y=0 (x A'=g) and for x=0 (y B'=-g/(la(la+g)))")
# ---------- levels (Prop. 5 (2)): incoming line i, outgoing line j, exponent (l_i/l_j)(1+t), x_0=exp(-eta_0/l_i), t=exp(-eta_in/l_i), level of T = l_j ln(1/T)
li_,lj_,h0_,hi_,tt=sp.symbols('li_ lj_ h0_ hi_ tt',positive=True); lm=li_/lj_*(1+tt)
assert zero(lj_*((lm-1)*h0_/li_+hi_/li_)-((lj_/li_)*(hi_-h0_)+(1+tt)*h0_))    # (b) first line and (c): T=x_0^(lambda-1) t
assert zero(lj_*lm*hi_/li_-(1+tt)*hi_) and zero(lj_*lm*h0_/li_-(1+tt)*h0_)      # (a) and (b) second line: T=t^lambda;  (c) for t near x_0: T=x_0^lambda
ok("levels (a)-(c) of Prop. 5: eta_out from T=t^lambda, T=x_0^(lambda-1)t, T=x_0^lambda")
# ---------- (4.4)
et,ea,ka=sp.symbols('eta eta_a kappa')
l1,l2,l3=Ls
eb=et+(l2/l1)*(ea-et); ecc=et+(l3/l2)*(eb-et); ed=ecc; ee=ka*et+(l3/l2)*(ed-ka*et); eg=ee
assert zero(eg-ea-((1-ka)*(l3/l2-1)*et+(l3**2/(l1*l2)-1)*(ea-et)))
ok("(4.4): level map without error terms")
# reversed time (Prop. 5 (4)): I (line 3->2, reference level eta), I' (2->1, eta), S2 (1->3), M' (3->2) keep the level, I' outer (2->1, eta/2), S1 (1->3)
_l={1:sp.Symbol('l1',positive=True),2:sp.Symbol('l2',positive=True),3:sp.Symbol('l3',positive=True)}; _e,_a=sp.symbols('eta_ a_',positive=True)
_bc=lambda i,j,x,x0: _l[j]/_l[i]*(x-x0)+x0
_g=_bc(2,1,_bc(2,1,_bc(3,2,_a,_e),_e),_e/2)
assert sp.simplify(_g-_a-((_l[1]/_l[2]-1)*_e/2+(_l[1]**2/(_l[2]*_l[3])-1)*(_a-_e)))==0
ok("(4.4) in reversed time: the same with l1 and l3 exchanged")
# example l=(3,1,4), eta=1: levels of w, w_2 and (reversed time) of w', w'_2
_v={1:3,2:1,3:4}; _c=lambda i,j,x,x0: R(_v[j],_v[i])*(x-x0)+x0           # case (c), and case (b) for x>=x0
_b=lambda i,j,x,x0: _c(i,j,x,x0) if x>=x0 else x
w1=_c(2,3,R(1),R(1,2)); w2=_b(1,2,w1,1); w3=_c(2,3,w2,1); assert (w1,w2,w3)==(R(5,2),R(3,2),3) and w2>1 and _b(1,2,R(1,2),1)==R(1,2)
v1=_c(2,1,R(1),R(1,2)); v2=_b(3,2,v1,1); v3=_c(2,1,v2,1); assert (v1,v2,v3)==(2,R(5,4),R(7,4)) and v2>1 and _b(3,2,R(1,2),1)==R(1,2)
ok("example l=(3,1,4): levels of w: eta, 5eta/2, 3eta/2, 3eta; of w' (reversed time): eta, 2eta, 5eta/4, 7eta/4; w_2, w'_2: eta/2")
print("ALL CHECKS PASSED")
