# independent symbolic checks: (L3) from the jets, k_g+q=H/sin(gamma), Young/log-Caccioppoli constants, phi_0 combination
import sympy as sp
# (L3): local orthonormal frame nu, e; unknown scalars: t, a=d_nu t, b=d_e t, K, psi, psi1=psi', psi2=psi'', eps
t,a,b,eps,K,v,k=sp.symbols('t a b epsilon K v k',positive=True)
p0=sp.Function('p0')(v)
w=t**2/(eps**2+t**2); w1=sp.diff(w,t); m=1+2*w
psi=p0**2; ps1=sp.diff(psi,v); ps2=sp.diff(psi,v,2)
divnu=-m*a/t                      # from (L2)
Dv=a+t*divnu
assert sp.simplify(Dv+2*w*a)==0
# |grad phi|^2 with phi=p0(v) sqrt(w(t)), grad v=t nu, grad t=a nu+b e
phi_nu=sp.diff(p0,v)*t*sp.sqrt(w)+p0*sp.diff(sp.sqrt(w),t)*a
phi_e=p0*sp.diff(sp.sqrt(w),t)*b
LHS=phi_nu**2+phi_e**2+K*psi*w
# Z = (b/t) e - divnu nu ; div Z=K ; div(phi^2 Z)=phi^2 K+<grad phi^2,Z>
F=psi*w
Fnu=ps1*t*w+psi*w1*a; Fe=psi*w1*b
divF=F*K+Fnu*(-divnu)+Fe*(b/t)
# div(w psi' grad v)= w' a psi' t + w psi'' t^2 + w psi' Dv
div2=w1*a*ps1*t+w*ps2*t**2+w*ps1*Dv
RHS=divF+sp.Rational(3,2)*div2+w*t**2*(sp.diff(p0,v)**2-sp.Rational(3,2)*ps2)-sp.Rational(3,2)*ps1*w1*t*a-psi*(w1/t)*(a**2*(m-(1-w)/2)+b**2*(1+w)/2)
print("L3 residual:",sp.simplify(LHS-RHS))
z,R=sp.symbols('z R',positive=True)
c=sp.cos(sp.pi*z/(2*R)); e=sp.diff(c,z)**2-sp.Rational(3,2)*sp.diff(c**2,z,2)
print("phi0 residual:",sp.simplify(e-(sp.pi**2/R**2)*(sp.Rational(3,4)-sp.Rational(5,4)*sp.sin(sp.pi*z/(2*R))**2)))
# k_g+q
g,kb,IIT,IIn=sp.symbols('g kb IIT IIn')
ATT=sp.sin(g)*kb-sp.cos(g)*IIT; kg=sp.cos(g)*kb+sp.sin(g)*IIT
q=IIn/sp.sin(g)+sp.cot(g)*(-ATT)
print("k_g+q-H/sin:",sp.simplify(kg+q-(IIT+IIn)/sp.sin(g)))
c1,y=sp.symbols('c1 y',positive=True)
print("Young:",sp.factor(2*y**4+sp.Rational(27,8)*c1**4-4*c1*y**3), sp.factor(3*y**2+sp.Rational(4,3)*c1**2-4*c1*y))
# Einstein tensor ij-part of -dt^2+g_t at a point with R^3-slices constant in space: G_ij-(1/2)(gdd-tr(gdd)g) independent of gdd
