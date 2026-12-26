# symbolic check: for the axisymmetric harmonic map equations with target CH^2 (U, v, chi, psi), renormalised,
# alpha_rho = rho(T_rr - T_zz), alpha_z = 2 rho T_rz :  (i) d(d alpha)=0,  (ii) Lap_2 alpha = 3A + B - |grad U|^2
import sympy as sp
r,z=sp.symbols('rho z',positive=True)
U,v,X,Y=[sp.Function(n)(r,z) for n in ('U','v','chi','psi')]
g=lambda f:(sp.diff(f,r),sp.diff(f,z))
om=[g(v)[i]+X*g(Y)[i]-Y*g(X)[i] for i in (0,1)]
a=sp.exp(4*U)/r**4; b=sp.exp(2*U)/r**2
gU,gX,gY=g(U),g(X),g(Y)
T=lambda i,j: gU[i]*gU[j]+a*om[i]*om[j]+b*(gX[i]*gX[j]+gY[i]*gY[j])
ar=r*(T(0,0)-T(1,1)); az=2*r*T(0,1)
div=lambda F: sp.diff(r*F[0],r)/r+sp.diff(F[1],z)
A=a*(om[0]**2+om[1]**2); B=b*(gX[0]**2+gX[1]**2+gY[0]**2+gY[1]**2)
# Euler-Lagrange equations of  |dU|^2 + a|om|^2 + b(|dX|^2+|dY|^2)
EU=div(gU)-(2*A+B)
Ev=div([a*o for o in om])
# variation wrt chi: L = a|dv+X dY - Y dX|^2 + b|dX|^2 ; dL/dX = 2a om.dY ; dL/d(dX) = -2a Y om + 2 b dX
EX=div([-a*Y*om[i]+b*gX[i] for i in (0,1)])-a*(om[0]*gY[0]+om[1]*gY[1])
EY=div([ a*X*om[i]+b*gY[i] for i in (0,1)])+a*(om[0]*gX[0]+om[1]*gX[1])
sol=sp.solve([EU,Ev,EX,EY],[sp.diff(U,r,2),sp.diff(v,r,2),sp.diff(X,r,2),sp.diff(Y,r,2)],dict=True)[0]
sub=lambda e: sp.simplify(e.subs(sol))
print('closed:',sub(sp.expand(sp.diff(ar,z)-sp.diff(az,r))))
lap=sp.diff(ar,r)+sp.diff(az,z)
print('Lap2 alpha -(3A+B-|dU|^2):',sub(sp.expand(lap-(3*A+B-gU[0]**2-gU[1]**2))))
