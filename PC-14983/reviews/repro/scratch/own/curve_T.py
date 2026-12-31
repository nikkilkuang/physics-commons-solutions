# Own derivation of the curve T for the example of 6.3 (c=(0,1,3), l=(3,1,4)); nothing imported from the author.
# Method different from the author's: impose the 12 zero-1-jet equations at p=(-s,h), q=(s,h) directly on the 12-parameter family with unknown h
# and then test by substitution.  delta=s^2.
import sympy as sp
x,y,s,h=sp.symbols('x y s h',real=True); a=sp.symbols('a1:13')
P=8*y**2-19*x**2*y+9*x**4+a[0]+a[1]*x+a[2]*y
Q=26*x*y**2-30*x**3*y+a[3]+a[4]*x+a[5]*x**2+a[6]*x**3+a[7]*x**4+a[8]*y+a[9]*x*y+a[10]*x**2*y+a[11]*y**2
eq=[]
for x0 in (-s,s):
    for e in (P,Q):
        for g in (e,sp.diff(e,x),sp.diff(e,y)): eq.append(sp.expand(g.subs({x:x0,y:h})))
# the P-equations decide h: P_y=0 -> 16h-19 s^2+a3=0 ; P_x=0 at +-s: -38 x0 h+36 x0^3 + a2=0 -> a2=0, h=18 s^2/19
solP=sp.solve(eq[0:3]+eq[6:9],[a[0],a[1],a[2],h],dict=True); print('P-equations:',solP)
assert len(solP)==1; sp_=solP[0]
eqQ=[sp.expand(e.subs(sp_)) for e in eq[3:6]+eq[9:12]]
solQ=sp.solve(eqQ,a[3:12],dict=True)[0]
free=sorted({v for w in solQ.values() for v in w.free_symbols if v in a},key=str)+[v for v in a[3:12] if v not in solQ]
free=sorted(set(free),key=str); print('Q-equations leave the free parameters',free)
D=sp.symbols('delta',positive=True)
claim={a[0]:-sp.Rational(657,361)*D**2,a[1]:0,a[2]:sp.Rational(73,19)*D,a[3]:0,a[4]:-sp.Rational(1836,361)*D**2,a[5]:0,a[6]:sp.Rational(540,19)*D,a[7]:0,a[8]:0,a[9]:-sp.Rational(366,19)*D,a[10]:0,a[11]:0}
r=sp.sqrt(D)
assert all(sp.simplify(e.subs(claim).subs({h:sp.Rational(18,19)*D,s:r}))==0 for e in eq); print('text values satisfy all 12 jet equations at (-+sqrt(delta), 18 delta/19)')
Pt,Qt=[sp.expand(e.subs(claim)) for e in (P,Q)]
# invariance of the three parabolas -> three connections between p and q
for c in (0,1,3):
    g=y-(sp.Rational(18,19)*D+c*(x**2-D)); lie=sp.expand(sp.diff(g,x)*Pt+sp.diff(g,y)*Qt); q_,rm=sp.div(sp.Poly(lie,y),sp.Poly(g,y)); assert rm.is_zero
print('three parabolas invariant')
# direction of motion on them between p and q, and the residues at p and q computed by partial fractions of the quadratic part
for c in (0,1,3):
    xd=sp.factor(Pt.subs(y,sp.Rational(18,19)*D+c*(x**2-D))); print('  x-velocity on parabola c=%d: %s'%(c,xd))
for x0 in (-r,r):
    u,v,m=sp.symbols('u v m')
    q2=[sp.expand(sum(sp.diff(e,x,2-k,y,k).subs({x:x0,y:sp.Rational(18,19)*D})*u**(2-k)*v**k/(sp.factorial(2-k)*sp.factorial(k)) for k in range(3))) for e in (Pt,Qt)]
    # invariant slopes: Q2(1,m)-m P2(1,m)=0 ; residue of slope m_i: with v=m u, P2(1,m)/(prod(m-m_j)) = sum l_i/(m-m_i)  since P2(1,m)=sum l_i prod_{j!=i}(m-m_j)
    N=sp.factor(q2[1].subs({u:1,v:m})-m*q2[0].subs({u:1,v:m})); sl=sp.roots(sp.Poly(N,m)); Pm=q2[0].subs({u:1,v:m})
    res={sp.simplify(k):sp.simplify(Pm.subs(m,k)/sp.prod([k-w for w in sl if w!=k])) for k in sl}
    print('  at x0=%s: invariant slopes and residues'%x0,res)
# multiplicities: resultant and Jacobian
R=sp.factor(sp.resultant(Pt,Qt,y)); print('Res_y =',R)
J=sp.expand(sp.diff(Pt,x)*sp.diff(Qt,y)-sp.diff(Pt,y)*sp.diff(Qt,x)); ys=sp.solve(Pt.subs(x,0),y)
for y0 in ys: print('  singular point (0,%s): Q=%s, Jacobian=%s'%(y0,sp.simplify(Qt.subs({x:0,y:y0})),sp.simplify(J.subs({x:0,y:y0}))))
# local intersection multiplicity at p and q = 4 because the two quadratic parts have no common factor
for x0 in (-r,r):
    u,v=sp.symbols('u v'); q2=[sp.expand(sum(sp.diff(e,x,2-k,y,k).subs({x:x0,y:sp.Rational(18,19)*D})*u**(2-k)*v**k/(sp.factorial(2-k)*sp.factorial(k)) for k in range(3))) for e in (Pt,Qt)]
    print('  resultant of the quadratic parts at x0=%s: %s'%(x0,sp.factor(sp.resultant(q2[0].subs(u,1),q2[1].subs(u,1),v))))
