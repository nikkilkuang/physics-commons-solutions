import sympy as sp
x,y,dl=sp.symbols('x y delta'); al=sp.symbols('a1:13')
cs=[0,1,3]; ls=[3,1,4]
f=[y-c*x**2 for c in cs]
P=sp.expand(sum(ls[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
Q=sp.expand(2*x*sum(cs[i]*ls[i]*sp.prod([f[j] for j in range(3) if j!=i]) for i in range(3)))
print(P,'|',Q)
Nx=[1,x,y]; Ny=[1,x,x**2,x**3,x**4,y,x*y,x**2*y,y**2]
mx=[(a,b) for a in range(4) for b in range(3) if a+2*b<=3]; my=[(a,b) for a in range(5) for b in range(3) if a+2*b<=4]
def j(u,v):
    pu=sp.Poly(u,x,y); pv=sp.Poly(v,x,y)
    return [pu.coeff_monomial(x**a*y**b) for a,b in mx]+[pv.coeff_monomial(x**a*y**b) for a,b in my]
rows=[j(n,0) for n in Nx]+[j(0,n) for n in Ny]
def br(X,V): # [X,V]=DV X - DX V
    return [sp.expand(sum(sp.diff(V[i],s)*X[k] for k,s in enumerate((x,y)))-sum(sp.diff(X[i],s)*V[k] for k,s in enumerate((x,y)))) for i in range(2)]
V=[P,Q]
for X in ([1,0],[0,x],[0,1]):
    u=br([sp.sympify(X[0]),sp.sympify(X[1])],V); rows.append(j(*u))
M=sp.Matrix(rows); print('15x15 det',M.shape,M.det())
# T curve
vals={al[0]:-657*dl**2/361, al[2]:73*dl/19, al[4]:-1836*dl**2/361, al[6]:540*dl/19, al[9]:-366*dl/19}
Pa=P+al[0]+al[1]*x+al[2]*y; Qa=Q+sum(al[3+k]*Ny[k] for k in range(9))
Pa=sp.expand(Pa.subs(vals).subs({a:0 for a in al})); Qa=sp.expand(Qa.subs(vals).subs({a:0 for a in al}))
for c in cs:
    g=18*dl/19+c*(x**2-dl)
    print('invariant parabola',c,sp.simplify(sp.expand((Qa-sp.diff(g,x)*Pa).subs(y,g))))
t=sp.symbols('t',positive=True)
Pt,Qt=[sp.expand(e.subs(dl,t**2)) for e in (Pa,Qa)]
for s in (1,-1):
    pt={x:s*t,y:sp.Rational(18,19)*t**2}
    print('zero 1-jet at',s,[sp.simplify(e.subs(pt)) for e in (Pt,Qt,sp.diff(Pt,x),sp.diff(Pt,y),sp.diff(Qt,x),sp.diff(Qt,y))])
print('other zeros on x=0:',sp.solve(Pt.subs(x,0),y), 'Q(0,y)=',sp.factor(Qt.subs(x,0)))
print('expected',[(-73+s*19*sp.sqrt(73))/304 for s in (1,-1)])
import mpmath as mp
print('m=',mp.log(mp.log(mp.mpf(16)/3)/mp.log(mp.mpf(9)/4)), mp.log(mp.log(mp.mpf('2.89')/mp.mpf('1.5'))/mp.log(mp.mpf('2.25')/mp.mpf('1.7'))))
