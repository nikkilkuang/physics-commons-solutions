"""Checks for the 'hook around a rod' example in solution/comparison_16152.md (sympy).
1. radial component of a rigid field along a helix on a round cylinder: f(t)
2. f(t)+f(t+pi) is a pure sinusoid without constant term
3. mean curvature of a bent tube on its inner side: 1/a - 1/R for centre line radius R+a
"""
import sympy as sp
R,h,t,a1,a2,a3,b1,b2,b3=sp.symbols('R h t a1 a2 a3 b1 b2 b3',real=True)
y=sp.Matrix([R*sp.cos(t),R*sp.sin(t),h*t]); a=sp.Matrix([a1,a2,a3]); b=sp.Matrix([b1,b2,b3])
nu=sp.Matrix([sp.cos(t),sp.sin(t),0])
f=sp.simplify((a.cross(y)+b).dot(nu))
target=(b1+a2*h*t)*sp.cos(t)+(b2-a1*h*t)*sp.sin(t)
assert sp.simplify(sp.expand_trig(f-target))==0
s=sp.simplify(sp.expand_trig(f+f.subs(t,t+sp.pi)))
assert sp.simplify(sp.expand_trig(s-(-a2*h*sp.pi*sp.cos(t)+a1*h*sp.pi*sp.sin(t))))==0
print("radial component:",target); print("f(t)+f(t+pi) =",sp.simplify(s))
# mean curvature of a tube of radius r around a circle of radius c: surface of revolution (torus)
c,r,ph,th=sp.symbols('c r phi theta',positive=True)
X=sp.Matrix([(c+r*sp.cos(ph))*sp.cos(th),(c+r*sp.cos(ph))*sp.sin(th),r*sp.sin(ph)])
n=sp.Matrix([sp.cos(ph)*sp.cos(th),sp.cos(ph)*sp.sin(th),sp.sin(ph)])   # outward normal of the tube
Xp,Xt=X.diff(ph),X.diff(th); np_,nt=n.diff(ph),n.diff(th)
H=sp.simplify(np_.dot(Xp)/Xp.dot(Xp)+nt.dot(Xt)/Xt.dot(Xt))
assert sp.simplify(H-(1/r+sp.cos(ph)/(c+r*sp.cos(ph))))==0
Hin=sp.simplify(H.subs(ph,sp.pi).subs(c,sp.Symbol('R_',positive=True)+r))
print("H at the inner side of the hook:",Hin)
assert sp.simplify(Hin-(1/r-1/sp.Symbol('R_',positive=True)))==0
print("ok")
