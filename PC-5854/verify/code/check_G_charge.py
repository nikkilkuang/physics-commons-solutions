"""G. The conserved charge on H+ for m = 0, s = -1, from the normal form (3.4) at z = x = 0."""
import sympy as sp
w,th,z=sp.symbols('omega theta z'); s=-1; m=0
kap=2*w-m; kp=w; sig=s; half=sp.Rational(1,2)
b=half-sig-2*sp.I*w
c0ext=(half-sig)**2-4*sp.I*w*(half-sig)+2*kap*kp      # without -A(omega)
Apert=w**2*sp.sin(th)**2+2*s*w*sp.cos(th)-2*m*w        # A(omega)-A_0
# at z = 0:  -2 i kap psi_z + (c0ext - A_0 - Apert) psi = 0.  w -> i d_tau
expr=sp.expand(c0ext-Apert); print('coefficient of psi (besides -A_0):',sp.collect(expr,w))
dt=sp.symbols('d_tau'); e2=sp.expand(expr.subs(w,sp.I*dt)); k2=sp.expand((-2*sp.I*kap).subs(w,sp.I*dt))
print('time domain: ',k2,'* d_z phi + (',sp.collect(e2,dt),' - A_0) phi = 0')
target=4*dt; ok=sp.simplify(k2-target)==0
want=sp.Rational(9,4)+6*dt+2*sp.I*sp.cos(th)*dt-(4-sp.sin(th)**2)*dt**2
ok&=sp.simplify(e2-want)==0
# A_0 S_1 = (9/4) S_1 for S_1 = sin(theta), spin -1, m = 0
S=sp.sin(th); A0S=-sp.diff(sp.sin(th)*sp.diff(S,th),th)/sp.sin(th)+((m+s*sp.cos(th))**2/sp.sin(th)**2-s)*S+(s+half)**2*S
ok&=sp.simplify(A0S-sp.Rational(9,4)*S)==0; print('A_0 sin = 9/4 sin:',sp.simplify(A0S-sp.Rational(9,4)*S)==0)
print('ALL PASS' if ok else 'SOME CHECK FAILED')
