"""Exact check for the remark at the end of 2.16 (a sealed cavity in case (A)).
Enneper disc S(u,v) = (u-u^3/3+uv^2, -v+v^3/3-vu^2, u^2-v^2), unit normal N = (2u,2v,u^2+v^2-1)/(1+u^2+v^2), c = (1-r^2)/(1+r^2), r^2 = u^2+v^2.
Checks (sympy, rational arithmetic): (1) N is the unit normal, S is minimal, |A|^2 = 8/(1+r^2)^4, and
J w = Lap_S w + |A|^2 w = (|A|^2/2) * L F for w = F(c), L F = (1-c^2)F'' - 2cF' + 2F;
(2) embeddedness for r < sqrt(3): x^2+y^2+(4/3)z^2 = r^2(1+r^2/3)^2, and x = r cos(p)(1-(r^2/3)(4cos^2 p-3)), y = -r sin(p)(1+(r^2/3)(3-4 sin^2 p)), z = r^2 cos 2p;
(3) for F = (c+1/3)^2 (6-4c+c^2): L F > 0 and 6-4c+c^2 > 0 on [-2/5,1] (Sturm sequences).
Check (4) is numerical: s = 0.002 is small enough (mean curvature of S +- s w N on a grid)."""
import sympy as sp
u,v,c=sp.symbols('u v c',real=True); r2=u**2+v**2
S=sp.Matrix([u-u**3/3+u*v**2,-v+v**3/3-v*u**2,u**2-v**2]); N=sp.Matrix([2*u,2*v,r2-1])/(1+r2)
Su,Sv=S.diff(u),S.diff(v); z=lambda e: sp.simplify(e)==0
E=sp.factor(Su.dot(Su)); assert z(Sv.dot(Sv)-E) and z(Su.dot(Sv)) and z(N.dot(Su)) and z(N.dot(Sv)) and z(N.dot(N)-1)
e,f,g=[sp.simplify(sp.diff(S,a,b).dot(N)) for a,b in ((u,u),(u,v),(v,v))]
assert z(e+g); A2=sp.simplify((e**2+2*f**2+g**2)/E**2)
print('conformal factor E =',E,'  |A|^2 =',sp.factor(A2))
r,p=sp.symbols('r p',positive=True); P=S.subs({u:r*sp.cos(p),v:r*sp.sin(p)},simultaneous=True)
assert z(sp.expand(S[0]**2+S[1]**2+sp.Rational(4,3)*S[2]**2-r2*(1+r2/3)**2))
assert z(sp.expand_trig(P[0]-r*sp.cos(p)*(1-r**2/3*(4*sp.cos(p)**2-3)))) and z(sp.expand_trig(P[1]+r*sp.sin(p)*(1+r**2/3*(3-4*sp.sin(p)**2)))) and z(sp.expand_trig(P[2]-r**2*sp.cos(2*p)))
cc=(1-r2)/(1+r2)
def lapS(w): return (sp.diff(w,u,2)+sp.diff(w,v,2))/E
def LF(F): return sp.expand((1-c**2)*sp.diff(F,c,2)-2*c*sp.diff(F,c)+2*F)
for k in range(6):   # identity J F(c) = (|A|^2/2) L F, linear in F: check on monomials
    F=c**k; w=F.subs(c,cc); assert z(lapS(w)+A2*w-A2/2*LF(F).subs(c,cc))
q=6-4*c+c**2; F=sp.expand((c+sp.Rational(1,3))**2*q); G=sp.Poly(LF(F),c)
a,b=sp.Rational(-2,5),sp.Integer(1)
print('L F =',G.as_expr()); print('roots of L F in [-2/5,1]:',G.count_roots(a,b),'  L F(-1/3) =',G.eval(sp.Rational(-1,3)),' L F(1) =',G.eval(1))
print('roots of q in [-2/5,1]:',sp.Poly(q,c).count_roots(a,b),'  q(0) =',q.subs(c,0))
assert G.count_roots(a,b)==0 and G.eval(0)>0 and sp.Poly(q,c).count_roots(a,b)==0
m=min([G.eval(1),G.eval(a)]+[G.as_expr().subs(c,x) for x in sp.real_roots(G.diff(c)) if a<=x<=b],key=lambda x:sp.N(x)); print('min of L F on [-2/5,1] =',sp.N(m,8))
print('c = -1/3 <-> r = sqrt(2):',sp.solve(sp.Eq((1-c)/(1+c),2),c))
# (4) numerical check (floating point, grid in r <= sqrt(7/3)): for X = S +- s w N, s = 0.002, the mean curvature H = div(nu) for the unit normal nu that points into the gap (nu.N < 0 for +, nu.N > 0 for -) is positive
import numpy as np
sv=sp.Float('0.002'); w=F.subs(c,cc); rr=np.linspace(0,np.sqrt(7/3),801)[:,None]; ph=np.linspace(0,2*np.pi,721)[None,:]; U,V=rr*np.cos(ph),rr*np.sin(ph)
for sign in (1,-1):
    X=S+sign*sv*w*N; D=[X.diff(u),X.diff(v),X.diff(u,2),X.diff(u,v),X.diff(v,2),N]
    Xu,Xv,Xuu,Xuv,Xvv,Nn=[np.stack([np.broadcast_to(np.asarray(sp.lambdify((u,v),comp,'numpy',cse=True)(U,V),float),U.shape) for comp in d]) for d in D]
    dot=lambda a,b:(a*b).sum(0); nu=np.cross(Xu,Xv,axis=0); nu=nu/np.sqrt(dot(nu,nu)); nu=nu*(-sign*np.sign(dot(nu,Nn)))
    E1,F1,G1=dot(Xu,Xu),dot(Xu,Xv),dot(Xv,Xv); H=-(dot(Xuu,nu)*G1-2*dot(Xuv,nu)*F1+dot(Xvv,nu)*E1)/(E1*G1-F1**2)
    print('s = 0.002, sign %+d: min H = %.3e, max H = %.3e'%(sign,H.min(),H.max())); assert H.min()>0
print('PASS')
