#!/usr/bin/env python3
"""CAS check of the two algebraic facts behind the candidate limit.
(1) For k = Hess f:  |k|^2-(tr k)^2 = div( grad f . Hess f - Lap f grad f ).
(2) For a symmetric k whose momentum tensor pi = k - (tr k) delta is divergence free, the Fourier
    transform satisfies |khat|^2-|tr khat|^2 = |pihat_TF|^2 >= 0, where TF = trace-free part in the plane
    orthogonal to xi.
Run: python3 check_quadratic_form.py
"""
import sympy as sp, sys
x = sp.symbols('x1:4', real=True); f = sp.Function('f')(*x); ok = True
H = sp.hessian(f, x); lap = H.trace(); g = [sp.diff(f,t) for t in x]
V = [sum(g[j]*H[i,j] for j in range(3)) - lap*g[i] for i in range(3)]
lhs = sum(H[i,j]**2 for i in range(3) for j in range(3)) - lap**2
e1 = sp.simplify(sp.expand(lhs - sum(sp.diff(V[i],x[i]) for i in range(3))))
print('PASS' if e1==0 else 'FAIL', '(1) |Hess f|^2-(Lap f)^2 is a divergence'); ok &= (e1==0)
# choose xi along e3 (rotation invariance): div pi = 0  <=>  pi_{i3}=0
a,b,c = sp.symbols('a b c', complex=True)
pi = sp.Matrix([[a,b,0],[b,c,0],[0,0,0]])
k = pi - sp.Rational(1,2)*pi.trace()*sp.eye(3)
ab = lambda z: z*sp.conjugate(z)
q = sum(ab(k[i,j]) for i in range(3) for j in range(3)) - ab(k.trace())
tf = pi[:2,:2] - sp.Rational(1,2)*pi.trace()*sp.eye(2)
e2 = sp.simplify(sp.expand(q - sum(ab(tf[i,j]) for i in range(2) for j in range(2))))
e3 = sp.simplify(sp.expand((k - k.trace()*sp.eye(3)) - pi))
print('PASS' if e2==0 else 'FAIL', '(2) quadratic form = |pi_TF|^2'); ok &= (e2==0)
print('PASS' if e3==sp.zeros(3) else 'FAIL', '(2b) k and pi are related by pi = k - (tr k) delta'); ok &= (e3==sp.zeros(3))
sys.exit(0 if ok else 1)
