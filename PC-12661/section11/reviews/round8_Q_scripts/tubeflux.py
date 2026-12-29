# item 1c: own finite element solution near nothing else than the circle is not needed; verify with a model that keeps the local structure:
# qbar = dt^2 + G(t,s)^2 ds^2 (Fermi coordinates of qbar on the circle), b = t(1+b1 t+b2 t^2), rho_bar = t r1(s) + t^2 r2(s)+..., r2 from harmonicity.
import sympy as sp
t,s=sp.symbols('t s'); k0=sp.Function('k0')(s); k1=sp.Function('k1')(s); b1=sp.Function('b1')(s); b2=sp.Function('b2')(s); r1=sp.Function('r1')(s); r2=sp.Function('r2')(s); r3=sp.Function('r3')(s); g0=sp.Function('g0')(s)
Gs=g0*(1+k0*t+k1*t**2); b=t*(1+b1*t+b2*t**2); rb=t*(r1+r2*t+r3*t**2)
lap=lambda u:(sp.diff(Gs*sp.diff(u,t),t)+sp.diff(sp.diff(u,s)/Gs,s))/Gs
r2s=sp.solve(sp.series(sp.together(lap(rb)),t,0,1).removeO(),r2)[0]; print('harmonic: r2 =',sp.simplify(r2s))
rb=rb.subs(r2,r2s).doit(); U=sp.log(sp.cancel(rb/t))-sp.log(sp.cancel(b/t)); grad=sp.sqrt(sp.diff(rb,t)**2+(sp.diff(rb,s)/Gs)**2); al=U-sp.log(grad)
print('alpha at t=0:',sp.simplify(sp.limit(al.subs(sp.sqrt(r1**2),r1),t,0).subs(sp.sqrt(r1**2),r1)))
print('d_t alpha at t=0:',sp.simplify(sp.diff(al,t).subs(t,0).doit().subs(sp.sqrt(r1**2),r1)),'  d_t U at t=0:',sp.simplify(sp.diff(U,t).subs(t,0).doit()))
R=-2*sp.diff(Gs,t,2)/Gs-2*lap(b)/b
print('t*Rbar at t=0:',sp.simplify(sp.limit(sp.together(t*R),t,0)),'   (so e^U Rbar b = rho_bar*Rbar ->',sp.simplify(sp.limit(sp.together(R*t),t,0)*r1),')')
