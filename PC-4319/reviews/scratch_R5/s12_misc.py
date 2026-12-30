import sympy as sp
y=sp.symbols('y1:4',real=True); R=sp.sqrt(sum(v**2 for v in y))
G=sp.Matrix(3,3,lambda i,j: -(1 if i==j else 0)/(4*sp.pi*R)+sp.diff(R,y[i],y[j])/(16*sp.pi))
lap=lambda F: sum(sp.diff(F,v,2) for v in y)
# away from 0: P_fl G = 0
print('P_fl G=0 off 0:',all(sp.simplify(lap(G[i,j])+sp.diff(sum(G[k,j]*0+sp.diff(G[k,j],y[k]) for k in range(3)),y[i]))==0 for i in range(3) for j in range(3)))
# strength of delta: flux of  T_ik = d_k G_ij + delta_ik div G_.j   (P_fl xi_i = d_k(d_k xi_i + delta_ik div xi))
th,ph,r=sp.symbols('theta phi r',positive=True); sub={y[0]:r*sp.sin(th)*sp.cos(ph),y[1]:r*sp.sin(th)*sp.sin(ph),y[2]:r*sp.cos(th)}
M=sp.zeros(3,3)
for i in range(3):
    for j in range(3):
        div=sum(sp.diff(G[k,j],y[k]) for k in range(3)); F=sum((sp.diff(G[i,j],y[k])+(div if i==k else 0))*y[k]/R for k in range(3))
        F=sp.simplify(F.subs(sub)*r**2*sp.sin(th)); M[i,j]=sp.simplify(sp.integrate(sp.integrate(sp.expand(sp.expand_trig(F)),(ph,0,2*sp.pi)),(th,0,sp.pi)))
print('flux matrix (should be identity):',M)
# phi_v harmonic, T^(v) coefficients: a=1,b=r-1 in (4.5), l=1
r=sp.symbols('r',positive=True); f=1-2/r; fp=sp.diff(f,r); a=sp.Integer(1); b=r-1
print('T^(v): A,B,I,J =',[sp.simplify(e) for e in (fp*a/2,2*f*sp.diff(a,r)+fp*a,a+sp.diff(b,r)-2*b/r,2*f/r*a-2*b/r**2)],' trace:',sp.simplify(2*fp*a/2+fp*a+2*(2*f/r-2*b/r**2)))
# c_* > 0 and |T|^2; exponents of the error terms
nu=sp.Rational(-1,10); n=-nu
print('exponents: main 4/3; J3,Z:',sp.Rational(5,3)-n,' J2:',sp.Rational(3,2)+n/6,' eps_m:',sp.Rational(5,6)+n/2,' J2 pieces:',[sp.Rational(5,6)+n/2+e for e in (1+(1+nu)/3, 1+sp.Rational(1,3)+nu/2, 1+(nu-1)/3)],' J1 outer: 11/6, m^2 log m;  quad terms D^2*m*r1^{-2}*r1^3:',sp.Rational(2,3)+1+sp.Rational(1,2))
# Nariai, de Sitter checks of (1.1), and Lemma 10.1 trace identity on Schwarzschild-de Sitter
M_,rr=sp.symbols('M r',positive=True)
F=1-2*M_/rr-rr**2
# static metric h=dr^2/F+r^2 Omega,N=sqrt F : Ric_h(n,n)=-F'/r, K_S=1/r^2 on S (F=0): check Ric(n,n)=3-K_S
Fp=sp.diff(F,rr); expr=(-Fp/rr)-(3-1/rr**2)
print('SdS horizon: Ric(n,n)-(3-K_S) on F=0:',sp.simplify(expr.subs(M_,rr*(1-rr**2)/2)))
