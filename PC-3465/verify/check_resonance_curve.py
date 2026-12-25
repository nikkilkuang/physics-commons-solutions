"""Finiteness of the resonances at a=b (input for Siegel's theorem) and the cone condition, solution.md Sec. 7.2.
 With Y=m^2-a k(k+1), beta^2=(4/3)(1+2a), kap=k+1/2:  resonance <=> Q_±(m,Y)=Y^2+2aY-(1+2a)m^2 ∓ beta m (Y-1)=0 for one sign, and a kap^2=m^2-Y+a/4."""
import sympy as sp, random
a,m,Y,b,k,e0,e1=sp.symbols('a m Y beta k e0 e1'); sg=sp.symbols('sg')         # sg=±1
Q=Y**2+2*a*Y-(1+2*a)*m**2-sg*b*m*(Y-1)
# (i) product of the two signs = 2 c(m,k;a)
K=k*(k+1); Ym=m**2-a*K; c=sp.Rational(1,2)*(Ym*(Ym-1)-(1+2*a)*a*K)**2-sp.Rational(2,3)*(1+2*a)*(Ym-1)**2*m**2
pr=sp.expand((Q.subs(sg,1)*Q.subs(sg,-1)).subs(Y,Ym)); assert sp.simplify(pr.subs(b,sp.sqrt(sp.Rational(4,3)*(1+2*a)))-2*c)==0
# (ii) the conic Q_± is non-degenerate for 0<a<1
D=sp.Matrix(3,3,lambda i,j: sp.Rational(1,2)*sp.diff(sp.expand(Q.subs(m,m)),[Y,m][i],[Y,m][j]) if i<2 and j<2 else 0)
D[0,2]=D[2,0]=a; D[1,2]=D[2,1]=sg*b/2; D[2,2]=0
det=sp.factor(sp.expand(D.det()).subs(b**2,sp.Rational(4,3)*(1+2*a)).subs(sg**2,1)); print('(ii) det of the conic =',det); assert sp.simplify(det-(1+2*a)*(3*a+1)*(a-1)/3)==0
# (iii) the double cover kap^2=(m^2-Y+a/4)/a of the conic: branch quartic in m; it is a square only for a=1, so the curve is irreducible for 0<a<1,
#       of genus 1, or of genus 0 with four points at infinity (the cover is unramified over the two points at infinity of the conic).
q4=sp.expand(Q.subs(Y,m**2+a/4)); q4=sp.expand(q4.subs(b**2,sp.Rational(4,3)*(1+2*a))); P=sp.Poly(q4,m); assert P.degree()==4 and P.LC()==1
sq=sp.Poly(sp.expand((m**2+e1*m+e0)**2),m); c3=P.coeff_monomial(m**3); r=sp.solve(sq.coeff_monomial(m**3)-c3,e1)[0]
E0=sp.solve(sq.coeff_monomial(m**2).subs(e1,r)-P.coeff_monomial(m**2),e0)[0]; E0=sp.simplify(E0.subs(b**2,sp.Rational(4,3)*(1+2*a)).subs(sg**2,1)); cond=sp.factor(sp.simplify(E0**2-P.coeff_monomial(1))); lin=sp.simplify((sq.coeff_monomial(m).subs({e1:r,e0:E0})-P.coeff_monomial(m))/(sg*b)); print('(iii) constant term matches iff',cond,'=0 ; linear term iff',sp.factor(lin),'=0'); assert set(sp.solve(cond,a))&set(sp.solve(lin,a))=={sp.Integer(1)}
# points at infinity of the conic: Y/m=r with r^2-+beta r-(1+2a)=0, discriminant beta^2+4(1+2a)>0 : two distinct real points
# (iv) signs at the ends of the interval used for density: c>0 at Y=1, c<0 at Y^2+2aY=(1+2a)m^2 (m>=2)
M=sp.symbols('M',positive=True); cY=lambda y: sp.Rational(1,2)*(y*(y-1)-(1+2*a)*(M-y))**2-sp.Rational(2,3)*(1+2*a)*(y-1)**2*M
assert sp.simplify(cY(sp.Integer(1))-(1+2*a)**2*(M-1)**2/2)==0
y2=-a+sp.sqrt(a**2+(1+2*a)*M); assert sp.simplify(cY(y2)+sp.Rational(2,3)*(1+2*a)*M*(y2-1)**2)==0; print('(iv) end point signs: PASS')
# (v) examples: exceptional a near prescribed values, with sqrt(a) k<m
f=sp.lambdify((a,m,k),c)
for target in (.05,.2,.5,.8,.95):
    mm=60; kk=round((mm*mm/target)**.5); lo,hi=sorted(((mm*mm-1)/(kk*(kk+1)),(mm*mm-(3**.5*mm+1))/(kk*(kk+1))))
    A,B=hi,None; n=2000; xs=[hi-(hi-lo)*i/n for i in range(n+1)]
    for x0,x1 in zip(xs,xs[1:]):
        if f(x0,mm,kk)>0>f(x1,mm,kk): B=x1; A=x0; break
    for _ in range(80):
        mid=(A+B)/2
        if f(mid,mm,kk)>0: A=mid
        else: B=mid
    print('    target %.2f: (m,k)=(%d,%d) a=%.12f  a k^2/m^2=%.4f'%(target,mm,kk,A,A*kk*kk/mm/mm)); assert A*kk*kk<mm*mm
print('PASS')
