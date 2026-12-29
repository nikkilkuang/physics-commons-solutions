# identities used in B5, B7, (b15), 5.5
import sympy as sp
G=sp.symbols('G',positive=True); N=sp.symbols('N',positive=True); f1,f2=sp.symbols('f1 f2',real=True); q11,q12,q22=sp.symbols('q11 q12 q22',real=True)
# general chart
q=sp.Matrix([[q11,q12],[q12,q22]]); qb=q+N**2*sp.Matrix([f1,f2])*sp.Matrix([[f1,f2]]); A=sp.sqrt(qb.det())*qb.inv()
print('det A = 1 in every chart:',sp.simplify(A.det()-1)==0)
# Fermi coordinates of q based on sigma={x1=0}: q=dx1^2+G^2 dx2^2
AF=sp.simplify(A.subs({q11:1,q12:0,q22:G**2})); print('Fermi: A^12 =',sp.factor(AF[0,1]),' -> 0 if f2=0:',sp.simplify(AF[0,1].subs(f2,0))==0,'; A^11, A^22 at f2=0:',sp.simplify(AF[0,0].subs(f2,0)),',',sp.simplify(AF[1,1].subs(f2,0)))
# non-orthogonal chart: A^12 on sigma with f2=0 does not vanish if q12 != 0
print('chart with q12!=0, f2=0: A^12*sqrt(det)=',sp.simplify((A[0,1]*sp.sqrt(qb.det())).subs(f2,0)))
P=sp.diag(-1,1); a=sp.Matrix(sp.symbols('a1 a2')); b=sp.Matrix(sp.symbols('b1 b2')); M=sp.Matrix(2,2,sp.symbols('m11 m12 m21 m22'))
print('(PMP)(Pa).(Pb) = Ma.b for every M (symmetry not needed):',sp.expand(((P*M*P)*(P*a)).dot(P*b)-(M*a).dot(b))==0)
# |I - t a|^2 = 1-2det/|a|^2 for t = tr/|a|^2, symmetric 2x2, in any chart
x,y,z=sp.symbols('x y z',real=True); S=sp.Matrix([[x,y],[y,z]]); n2=x**2+2*y**2+z**2; t=(x+z)/n2; D=sp.eye(2)-t*S; print('5.5 bracket:',sp.simplify(sum(e**2 for e in D)-(1-2*S.det()/n2))==0)
# (b15): F=u+iv orientation preserving and conformal for qb  =>  A grad u = (v_2,-v_1).  Conformal: v = star u, i.e. dv = * du for the metric qb
u1,u2=sp.symbols('u1 u2',real=True); Au=A*sp.Matrix([u1,u2]); v1,v2=-Au[1],Au[0]
# check that then qb is proportional to du^2+dv^2 and the Jacobian is positive
H=sp.Matrix([[u1**2+v1**2,u1*u2+v1*v2],[u1*u2+v1*v2,u2**2+v2**2]]); J=u1*v2-u2*v1
pr=[sp.simplify(H[0,0]*qb[0,1]-H[0,1]*qb[0,0]),sp.simplify(H[0,0]*qb[1,1]-H[1,1]*qb[0,0])]; print('(b15): du^2+dv^2 proportional to qb:',pr,'; Jacobian = A grad u . grad u:',sp.simplify(J-(A*sp.Matrix([u1,u2])).dot(sp.Matrix([u1,u2])))==0)
Av=A*sp.Matrix([v1,v2]); print('(b15): A grad v = -(u_2,-u_1):',sp.simplify(Av[0]+u2)==0,sp.simplify(Av[1]-u1)==0)
r,e=sp.symbols('r e',positive=True); print('(b5): Dirichlet integral =',sp.simplify(sp.integrate(2*sp.pi*r*(1/(r*sp.log(1/e)))**2,(r,e**2,e))))
