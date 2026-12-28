"""T^2-symmetric reduction of the auxiliary family (coupling M): with S=al*be, dtau=dt/S, sigma=log S, X=e^{2sigma-4phi}, Y=e^{2sigma-6phi}:
 (log X)'' = (2M-24)X+(16-2M)Y,  (log Y)''=(3M-24)X+(16-3M)Y ;  at M=8 this is two decoupled Liouville equations and there is an exact ring family."""
import sympy as sp, sys
t=sp.symbols('t'); M=sp.symbols('M',positive=True); s,ph=sp.Function('s')(t),sp.Function('p')(t); d=sp.diff
V=2*(3*sp.exp(-4*ph)-2*sp.exp(-6*ph)); dV=24*(sp.exp(-6*ph)-sp.exp(-4*ph)); bc=24/M
# equations in tau: (log al)''=(log be)''=-S^2 V, phi''=S^2 V'/(2 bc)
s2=-2*sp.exp(2*s)*V; p2=sp.exp(2*s)*dV/(2*bc); X=sp.exp(2*s-4*ph); Y=sp.exp(2*s-6*ph)
z=[sp.simplify(sp.expand(2*s2-4*p2-((2*M-24)*X+(16-2*M)*Y))),sp.simplify(sp.expand(2*s2-6*p2-((3*M-24)*X+(16-3*M)*Y)))]; print(*z)
# explicit family at M=8, closing speed k=1 at both ends: log X = log(k^2/(4 cosh^2 k(tau-c))) , same for Y with shift -c
c,T=sp.symbols('c T',real=True); lX=sp.log(1/(4*sp.cosh(T-c)**2)); lY=sp.log(1/(4*sp.cosh(T+c)**2))
z+=[sp.simplify(d(lX,T,2)+8*sp.exp(lX)),sp.simplify(d(lY,T,2)+8*sp.exp(lY))]; print('Liouville:',*z[2:])
phi=(lX-lY)/2; sig=(3*lX-2*lY)/2     # 2 sigma-4phi=lX, 2 sigma-6phi=lY
e=[sp.limit(phi,T,-sp.oo),sp.limit(phi,T,sp.oo),sp.limit(d(sig,T),T,-sp.oo),sp.limit(d(sig,T),T,sp.oo)]; print('ends: phi(-inf)=',e[0],' phi(+inf)=',e[1],' sigma\'(-inf)=',e[2],' sigma\'(+inf)=',e[3]); z+=[sp.simplify(e[0]+2*c),sp.simplify(e[1]-2*c),e[2]-1,e[3]+1]
# constraint 2 a' b' = bc phi'^2 - S^2 V with a=(sigma+c0-T)/2.. : a'+b'=sigma', b'-a'=1*2/2 -> (sigma'^2-k^2)/2, k=2 (closing speed: b'(-inf)=2? check)
k=sp.symbols('k'); con=(d(sig,T)**2-k**2)/2-(3*d(phi,T)**2-(6*sp.exp(lX)-4*sp.exp(lY))); k2=sp.simplify(sp.solve(sp.simplify(con.rewrite(sp.exp)),k**2)[0]); print('constraint gives k^2 =',k2); z.append(k2-1)
ok=all(x==0 for x in z); print('ALL ZERO' if ok else 'NONZERO %s'%z); sys.exit(not ok)
