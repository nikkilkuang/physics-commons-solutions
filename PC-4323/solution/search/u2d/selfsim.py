"""Self-similar singular profile at an isolated deep minimum of Gamma = 1/z and its linear perturbations, SO(3)-symmetric: g = dr^2+R(r)^2 dOmega^2 (NOTES.md).
Potentials V_1 = (b z^3-3 z^b)/(2(b-3)), Q = b(z^b-z^3)/(2(b-3)). For z -> infinity only the largest term is kept: s = max(b,3) is its exponent, and V_1 = -(3/s) Q, Q = c z^s with c = b/(2|b-3|) > 0 in both cases
(b > 3: V_1 = -3 z^b/(2(b-3)), Q = b z^b/(2(b-3)); b < 3: V_1 = -b z^3/(2(3-b)), Q = b z^3/(2(3-b))).  Last line ALL OK."""
import sympy as sp
r,s,t,b,Z=sp.symbols('r s t b Z',positive=True); e,a,h=sp.symbols('e a h',real=True); ok=[]
# the leading terms: V_1+(3/s)Q is of lower order
V1f=(b*Z**3-3*Z**b)/(2*(b-3)); Qf=b*(Z**b-Z**3)/(2*(b-3))
for b0 in (sp.Rational(27,10),sp.Rational(29,10),sp.Rational(7,2),sp.Integer(4)): s0=max(b0,3); c=b0/(2*abs(b0-3)); l=[sp.limit(x.subs(b,b0)/Z**s0,Z,sp.oo) for x in (Qf,V1f)]; ok.append(l==[c,-3*c/s0]); print('b = %s: s = %s, Q/z^s -> %s, V_1/z^s -> %s'%(b0,s0,*l))
al=1/sp.sqrt(1-6/s**2); R=al*r*(1+e*a*r**t); f=2/s*sp.log(r)+e*h*r**t; k=4/s**2      # phi = -ln z; c z^s = (s/2) (4/s^2) r^-2 exp(-s e h r^t)
zs=k/r**2*sp.exp(-s*e*h*r**t); V1=-sp.Rational(3,2)*zs; Q=s/2*zs; D=lambda g: sp.diff(g,r)
E=[-2*D(D(R))/R-sp.Rational(3,2)*D(f)**2-V1, -D(D(R))/R+(1-D(R)**2)/R**2-V1, D(D(f))+2*D(R)/R*D(f)-Q]
B=[sp.simplify(x.subs(e,0)) for x in E]; ok.append(B==[0,0,0]); print('the profile phi=(2/s)ln r+const, R=r/sqrt(1-6/s^2) solves the equations:',B)
L=[sp.simplify(sp.diff(x,e).subs(e,0)*r**2/r**t) for x in E]; sol=sp.solve(L[0],a)[0]; p=t**2+t+2-12/s**2
c=[sp.simplify(L[2].subs(a,sol)/h-p),sp.simplify(L[1].subs(a,sol)/h-3*p/(s*t))]; ok.append(c==[0,0]); print('perturbations r^t: a = %s h ; phi equation = (t^2+t+2-12/s^2) h, angular equation = 3/(s t) times this; differences:'%sp.factor(sol/h),c)
S=sp.Symbol('S'); z=sp.solve(S**2+S+2-12/s**2,S); d=[sp.simplify(q-(-s+w*sp.sqrt(48-7*s**2))/(2*s)) for q,w in zip(z,(-1,1))]; ok.append(d==[0,0]); print('exponents t = (-s -+ sqrt(48-7s^2))/(2s): differences',d); ok.append(48-7*9<0); print('48-7s^2 < 0 for s >= 3, so they are complex for every b; for b < 3 they are',[sp.simplify(q.subs(s,3)) for q in z])
print('ALL OK' if all(ok) else 'FAILED'); raise SystemExit(0 if all(ok) else 1)
