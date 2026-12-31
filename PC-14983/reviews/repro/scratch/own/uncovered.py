# Own symbolic checks of statements of sections 1-3 that check_algebra.py does NOT assert. General c_i, l_i. No author code used.
import sympy as sp
x,y,c,d,X,t=sp.symbols('x y c d X t',real=True); C=sp.symbols('c1:4',real=True); l=sp.symbols('l1:4',positive=True); L=sum(l)
o=lambda i:[j for j in range(3) if j!=i]
G=sp.expand(sum(l[i]*sp.prod([c-C[j] for j in o(i)]) for i in range(3))); H=sp.expand(2*sum(C[i]*l[i]*sp.prod([c-C[j] for j in o(i)]) for i in range(3))); F=-2*L*sp.prod([c-C[j] for j in range(3)])
p1,p2=sp.Poly(G,c).coeff_monomial(c),sp.Poly(G,c).coeff_monomial(1)
f=[y-C[i]*x**2 for i in range(3)]; P=sp.expand(sum(l[i]*sp.prod([f[j] for j in o(i)]) for i in range(3))); Q=sp.expand(2*x*sum(C[i]*l[i]*sp.prod([f[j] for j in o(i)]) for i in range(3)))
z=lambda e: sp.simplify(sp.expand(e))==0
# Lemma 1: dim W=3 symbolically. brackets [d_x,v],[x d_y,v],[d_y,v]
br=lambda w:[sp.expand(sum(sp.diff(v,s)*w[k]-0 for k,s in enumerate((x,y)))-(sp.diff(w[n],x)*P+sp.diff(w[n],y)*Q)) for n,v in enumerate((P,Q))]
rows=[br([sp.Integer(1),sp.Integer(0)]),br([sp.Integer(0),x]),br([sp.Integer(0),sp.Integer(1)])]
co=lambda r,m: sp.Poly(r[0],x,y).coeff_monomial(m)
M=sp.Matrix([[co(r,m) for m in (x*y,x**3,y)] for r in rows]); D=sp.factor(M.det())
print('Lemma 1: 3x3 minor of W on (xy,x^3,y)d_x =',D); assert z(D-4*L*(p1**2-4*L*p2))
disc=sp.expand(p1**2-4*L*p2)
# discriminant of G positive for all l>0 and distinct c: -4L*G(c2) > 0 suffices since L>0 and G(c2)<0 : disc = (2L c2 + p1)^2 - 4L G(c2)
assert z(disc-((2*L*C[1]+p1)**2-4*L*G.subs(c,C[1]))); print('disc(G)=(2L c2+p1)^2-4L G(c2), G(c2)=l2(c2-c1)(c2-c3)<0 -> disc>0 for all l_i>0: Lemma 1 rank statement TRUE')
# text: a[d_x,v*]+b[x d_y,v*]=0 gives 2a p1+2bL=0 and 4a p2+b p1=0
a,b=sp.symbols('a b'); e=sp.expand(a*rows[0][0]+b*rows[1][0]); assert z(sp.Poly(e,x,y).coeff_monomial(x*y)-(2*a*p1+2*b*L)) and z(sp.Poly(e,x,y).coeff_monomial(x**3)-(4*a*p2+b*p1)); print('Lemma 1: the two linear equations confirmed')
# (2.6),(2.7) line invariance: quadratic parts (d^2x^2 G, d^2x^2 S) at p with c=-y/(dx); at q with c=y/(dx')
s0,s1,s2=sp.symbols('s0:3'); S=s2+s1*c+s0*c**2
Pq=lambda sgn: sp.expand(d**2*(p2*x**2+sgn*p1*x*y/d+L*y**2/d**2)); Qq=lambda sgn,A: sp.expand(d**2*(A[0]*x**2+sgn*A[1]*x*y/d+A[2]*y**2/d**2))
Sp=(s2,s1,s0); hh=sp.Poly(H,c); Sq=tuple(sp.expand(Sp[k]+d*hh.coeff_monomial(c**k)) for k in range(3)); SQ=Sq[0]+Sq[1]*c+Sq[2]*c**2
at_p=sp.expand((Qq(-1,Sp)-(-d*c)*Pq(-1)).subs(y,-d*c*x)); at_q=sp.expand((Qq(1,Sq)-(d*c)*Pq(1)).subs(y,d*c*x))
assert z(at_p-d**2*x**2*(S+d*c*G)) and z(at_q-d**2*x**2*(SQ-d*c*G)); print('(2.6),(2.7): c=const invariant iff n_p=S+dcG=0 resp. n_q=S_q-dcG=0: TRUE (not asserted by check_algebra.py)')
assert z(sp.Poly(sp.expand(S+d*c*G),c).LC()-d*L) and z(sp.Poly(sp.expand(SQ-d*c*G),c).LC()+d*L); print('leading coefficients of n_p, n_q: +dL, -dL (text: positive / negative): TRUE')
# (2.1) polar ratio -(sum l)/l_i, checked for l_1=v (u-axis) with general other lines
u,v=sp.symbols('u v'); m2,m3=sp.symbols('m2 m3'); ell=[v,v-m2*u,v-m3*u]; J=lambda w:(sp.diff(w,v),-sp.diff(w,u))
Qb=[sp.expand(sum(l[i]*sp.prod([ell[j] for j in o(i)])*J(ell[i])[n] for i in range(3))) for n in (0,1)]
th=sp.symbols('th'); R=sp.simplify((Qb[0]*sp.cos(th)+Qb[1]*sp.sin(th)).subs({u:sp.cos(th),v:sp.sin(th)},simultaneous=True)); T=(-Qb[0]*sp.sin(th)+Qb[1]*sp.cos(th)).subs({u:sp.cos(th),v:sp.sin(th)},simultaneous=True)
assert sp.simplify(sp.diff(T,th).subs(th,0)/R.subs(th,0)+L/l[0])==0; print('(2.1): angular/radial eigenvalue = -(sum l)/l_i: TRUE')
# 1.4: x Q*-2y P*=x^6 F(c); 2.4: eigenvalues at (0,c_i),(1,c_i); 
assert z((x*Q-2*y*P).subs(y,c*x**2)-x**6*F); 
Z=X*(X-1)
for i in range(3):
    g=G.subs(c,C[i]); Xp=Z*G; cp=(X-sp.Rational(1,2))*F
    for X0,sg in ((0,-1),(1,1)):
        A=sp.Matrix([[sp.diff(w,s).subs({X:X0,c:C[i]}) for s in (X,c)] for w in (Xp,cp)]); assert z(A[0,1]) and z(A[1,0]) and z(A[0,0]-sg*g) and z(A[1,1]+sg*L*g/l[i])
print('1.4 xQ-2yP=x^6F and 2.4 eigenvalues -+G, +-LG/l_i at (0,c_i),(1,c_i): TRUE')
# (3.4) sums from (3.2)
k=dict(I=(2,3),S1=(3,1),M=(1,2),Ip=(1,2),S2=(3,1),Mp=(2,3)); q=lambda n: l[k[n][0]-1]/l[k[n][1]-1]
assert z(q('S2')*q('S1')*q('M')-l[2]**2/(l[0]*l[1])) and z(q('S2')*q('S1')*q('Mp')-l[1]*l[2]/l[0]**2); print('(3.4) from (3.2): TRUE')
