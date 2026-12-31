import sympy as sp
x,y,s,th=sp.symbols('x y s theta')
l=sp.symbols('l1:4',positive=True); m=sp.symbols('m1:4',real=True)   # lines ell_i=y-m_i x
ell=[y-mi*x for mi in m]
P=sum(l[i]*sp.prod([ell[j] for j in range(3) if j!=i])*sp.diff(ell[i],y) for i in range(3))
Q=sum(-l[i]*sp.prod([ell[j] for j in range(3) if j!=i])*sp.diff(ell[i],x) for i in range(3))
# (2.1): xQ2-yQ1=-(sum l) prod ell
print('xQ2-yQ1=-(Sum l)prod ell :',sp.expand(x*Q-y*P+sum(l)*sp.prod(ell))==0)
Xi=(Q/P).subs({x:1,y:th})-th
for i in range(3):
    print('  Xi(m_i)=0:',sp.simplify(Xi.subs(th,m[i]))==0,' Xi\'(m_i)+Sum(l)/l_i=0:',sp.simplify(sp.diff(Xi,th).subs(th,m[i])+sum(l)/l[i])==0,' xdot on the line / x^2 =',sp.factor(P.subs({x:1,y:m[i]})))
# Lemma 10: affine case ell_i -> ell_i+h_i ; K_k restricted to L_k=0 and tangential component, leading coefficients along the line
h=sp.symbols('h1:4',real=True); L=[ell[i]+h[i] for i in range(3)]
PP=sum(l[i]*sp.prod([L[j] for j in range(3) if j!=i])*sp.diff(L[i],y) for i in range(3)); QQ=sum(-l[i]*sp.prod([L[j] for j in range(3) if j!=i])*sp.diff(L[i],x) for i in range(3))
for k in range(3):
    K=sp.cancel(sp.together(sp.expand(PP*sp.diff(L[k],x)+QQ*sp.diff(L[k],y))/L[k]))
    on={x:s,y:m[k]*s-h[k]}
    r1=sp.Poly(sp.expand(K.subs(on,simultaneous=True)),s).coeff_monomial(s)
    r2=sp.Poly(sp.expand(PP.subs(on,simultaneous=True)),s).coeff_monomial(s**2)
    print('  k=%d r1-r2 ='%(k+1),sp.factor(r1-r2))
# (B) for the example c=(0,1,3), l=(3,1,4): omitted monomials x^2, xy, x^3 in the first component
c=(0,1,3);lv=(3,1,4)
f=[y-ci*x**2 for ci in c]; Pp=sp.expand(sum(lv[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
print('P* =',Pp,'  Q* =',sp.expand(2*x*sum(c[i]*lv[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3))))
rows=[sp.Poly(sp.diff(Pp,x),x,y),sp.Poly(x*sp.diff(Pp,y),x,y),sp.Poly(sp.diff(Pp,y),x,y)]
print('3x3 determinant on (x^2,xy,x^3):',sp.Matrix([[r.coeff_monomial(mm) for mm in (x**2,x*y,x**3)] for r in rows]).det())
