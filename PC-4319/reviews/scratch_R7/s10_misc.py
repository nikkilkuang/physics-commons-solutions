import sympy as sp, random, itertools
random.seed(2)
r=sp.symbols('r',positive=True); f=1-2/r; fp=sp.diff(f,r)
print('f\'\'=-2f\'/r:',sp.simplify(sp.diff(f,r,2)+2*fp/r)==0)
# l=1 even
b0=r**2/(r-2); a0=r**2/(r-2)**2
print('l=1 gauge family: I',sp.simplify(a0+sp.diff(b0,r)-2*b0/r),' J',sp.simplify(2*f/r*a0-2*b0/r**2),' A-(r-2)^-2:',sp.simplify(fp*a0/2-(r-2)**-2))
b=sp.Function('b')(r); J=sp.Function('J')(r)
bp=((2*f-1)*b-r**2*J/2)/(r*f)
print('(b/b0)\'=-J/2:',sp.simplify(sp.diff(b/b0,r).subs(sp.diff(b,r),bp)+J/2)==0, ' a=2b/r-b\' consistent with b=rfa-r^2J/2:',sp.simplify(r*f*(2*b/r-bp)-r**2*J/2-b)==0)
# l=0
c1,c2,am,a1,a2,a3=sp.symbols('c1 c2 a_m a_1 a_2 a_3'); y=sp.symbols('y'); R=2+y
a=am/y+a1+a2*y+a3*y**2; F=f.subs(r,R); Fp=fp.subs(r,R)
A=c2-c1/y+Fp*a/2; B=2*c1/y+2*F*sp.diff(a,y)+Fp*a
print('l=0 residue of A:',sp.simplify(sp.limit(A*y,y,0)),' residue of B:',sp.simplify(sp.limit(B*y,y,0)))
e=sp.series(sp.simplify((2*A-B).subs(am,4*c1)),y,0,1).removeO(); print('2A(2)-B(2) with a_-1=4c1:',sp.simplify(e))
# phi_v harmonic, isotropic relation
print('phi_v harmonic:',sp.simplify(sp.diff(r**2*f*1,r)-2*(r-1))==0)
q=sp.symbols('q',positive=True); print('r-1=|y|+1/(4|y|):',sp.simplify(q*(1+1/(2*q))**2-1-q-1/(4*q))==0)
# Killing/Nariai/dS numbers and surface gravity
x=sp.symbols('x',positive=True); N0=(1-x**2/4)/(1+x**2/4); print('|dN0| at |x|=2:',sp.simplify(sp.Abs(sp.diff(N0,x)*(1+x**2/4)).subs(x,2)))
# fundamental solution of P_fl
X=sp.symbols('x1:4',real=True); rho=sp.sqrt(sum(v**2 for v in X))
G=sp.Matrix(3,3,lambda i,j:-(1 if i==j else 0)/(4*sp.pi*rho)+sp.diff(rho,X[i],X[j])/(16*sp.pi))
P=sp.Matrix(3,3,lambda i,j:sum(sp.diff(G[i,j],v,2) for v in X)+sp.diff(sum(sp.diff(G[k,j],X[k]) for k in range(3)),X[i]))
print('P_fl G=0 away from 0:',sp.simplify(P)==sp.zeros(3))
# flux test of the delta: int_{|x|=1} (d_r G_ij + n_i d_k G_kj) = delta_ij
th,ph=sp.symbols('th ph',real=True); sub={X[0]:sp.sin(th)*sp.cos(ph),X[1]:sp.sin(th)*sp.sin(ph),X[2]:sp.cos(th)}
def flux(i,j):
    e=sum(X[k]*sp.diff(G[i,j],X[k]) for k in range(3))+X[i]*sum(sp.diff(G[k,j],X[k]) for k in range(3))
    e=sp.simplify(e.subs(sub)*sp.sin(th)); return sp.simplify(sp.integrate(sp.integrate(e,(ph,0,2*sp.pi)),(th,0,sp.pi)))
print('flux:',flux(0,0),flux(2,2),flux(0,1),flux(0,2))
# (5.1) and (5.3)
mu,m,c,Rr,Ha,dl=sp.symbols('mu m c R H_a d',positive=True)
PhiR=1+Rr**2/4; N0R=(1-Rr**2/4)/PhiR; AA=1/((1-mu*c)**2*PhiR); BB=N0R*(1-mu*c)/(1+mu*c)
print('A mu=m B <=> (5.1):',sp.simplify(AA*m*(1-Rr**2/4)*(1-mu*c)**3/(1+mu*c)-m*BB)==0)
H=Ha+c+dl; psi=1+mu/(1-mu*c)*H; phi=1-mu/(1+mu*c)*H
print('(5.3):',sp.simplify(psi-(1+mu*Ha)*(1+mu*dl/(1+mu*Ha))/(1-mu*c))==0,sp.simplify(phi-(1-mu*Ha)*(1-mu*dl/(1-mu*Ha))/(1+mu*c))==0)
print('d_R log N0:',sp.simplify(sp.diff(sp.log((1-Rr**2/4)/(1+Rr**2/4)),Rr)+Rr/(1-Rr**4/16))==0)
# Lemma 10.1 on Schwarzschild-de Sitter: trace over TS: Ric(n,n)=3-K_S
M=sp.symbols('M',positive=True); V=1-2*M/r-r**2; Ricnn=-sp.diff(V,r)/r; rh=sp.symbols('r_h',positive=True)
print('Ric(n,n)-(3-1/r^2) at V=0:',sp.simplify((Ricnn-3+1/r**2).subs(M,(1-r**2)*r/2)))
