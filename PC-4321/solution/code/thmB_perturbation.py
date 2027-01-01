#!/usr/bin/env python3
"""Theorem B (zero dipole charge, k=v, |lambda|<1): exact computer-algebra checks.
 (1) Q*constraint is a first integral of the ODEs (B1)-(B4); it vanishes because Q=0 at the poles and the constraint is bounded there
 (2) base solution (extreme Kerr string throat) and phi_1 ; (3) kernel of the linearised Gamma-equation
 (4) second-order functions f2,g2 ; (5) third-order boundary value phi_3(1)=4/9-mu^2/3=(4/9)(1-lambda^2) => |Lambda| = eps^4 (1-lambda^2)/9"""
import sympy as sp
R=sp.Rational; Z=lambda z: sp.simplify(sp.together(z))==0
# ---------- (1)
l,mu,Ps=sp.symbols('l mu Phistar'); nm=['Q','G','F','Ph']; J={n:[sp.Symbol(f'{n}_{i}') for i in range(4)] for n in nm}
def Dx(f): return sum(sp.diff(f,J[n][i])*J[n][i+1] for n in nm for i in range(3))
Q,G,F,Ph=[J[n][0] for n in nm]; Q1,G1,F1,p1=[J[n][1] for n in nm]
d=Ph-Ps; ct=mu*(Ph**2-Ps**2); bt=R(4,3)*mu*d**2*(Ph+2*Ps); p=Q/(G*F)
rQ=-2+6*l*G
rF=2*l*G-R(4,3)*Ph**2/G+R(4,3)*G*F*p1**2-R(8,3)*ct**2*F/Q-bt**2*G*F**2/Q**2
rG=-2+2*l*G+Q/(G**2*F)+R(8,3)*Ph**2/G+R(4,3)*G*F*p1**2+R(4,3)*ct**2*F/Q
rP=-Ph/G-2*mu*Ph*ct*F/Q-ct*bt*G*F**2/Q**2
sol=sp.solve([J['Q'][2]-rQ,Dx(Q*F1/F)-rF,Dx(Q*G1/G)-rG,Dx(G*F*p1)-rP],[J[n][2] for n in nm],dict=True)[0]
P1=Dx(p)/p; w1=-bt/(G*p**2); b2=ct/(G*p)      # P'/P, omega', b2
Con=4-6*l*G-G*p**2*w1**2-4*G*p*b2**2+P1*Q1-4*Q*p1**2/p-Q*P1**2+2*G1/G*Q1-G1/G*P1*Q-p/G-4*Ph**2/G-Q*(G1/G)**2   # constraint/(G^2P^2), C^2=1
dCon=sp.simplify(sp.together((Dx(Con)+Q1/Q*Con).subs(sol))); print("(1) (Q*constraint)'=0 modulo (B1)-(B4):",dCon==0)
# value at a pole: Q=0, d=Q*u (u regular)
u,q1=sp.symbols('u q1'); eps=sp.symbols('eps')
at=lambda e: sp.limit(sp.simplify(e),Q,0)
Cp=sp.simplify(sp.together(Con.subs(p1,q1).subs(Ph,Ps+Q*u))); Cp0=sp.simplify(sp.limit(Cp,Q,0))
rF0=sp.limit(sp.simplify(rF.subs(p1,q1).subs(Ph,Ps+Q*u)),Q,0); rG0=sp.limit(sp.simplify(rG.subs(p1,q1).subs(Ph,Ps+Q*u)),Q,0)
print('    at a pole: constraint = 0 when Q\'F\'/F=rhs_F, Q\'G\'/G=rhs_G :',Z(Cp0.subs({F1:F*rF0/Q1,G1:G*rG0/Q1})))
# ---------- (2)
x=sp.symbols('x',real=True); G0=1+x**2; F0=R(1,4); Q0=1-x**2
print('(2) base solution:',Z(sp.diff(Q0*sp.diff(sp.log(G0),x),x)+2-Q0/(G0**2*F0)))
f1=(1-x**2)/(1+x**2); df1=sp.diff(f1,x); print('    phi_1:',Z(sp.diff(G0*F0*df1,x)+f1/G0),' phi_1(1)=',f1.subs(x,1),' int phi_1/G0 =',sp.integrate(sp.apart(sp.simplify(f1/G0),x),(x,-1,1)))
# ---------- (3)
Lop=lambda y: sp.diff((1-x**2)*sp.diff(y,x),x)+8*(1-x**2)/(1+x**2)**2*y
ka=-R(1,2)+sp.atanh(x)*2*x/(1+x**2); kb=2*x/(1+x**2)
print('(3) kernel functions (even one is log-divergent at the poles, the other is odd):',Z(Lop(ka)),Z(Lop(kb)))
# ---------- (4)
f2=R(2,3)/(1+x**2)-R(2,3)                      # normalised f2(0)=0
print('(4) f2:',Z(sp.diff(Q0*sp.diff(f2,x),x)+R(4,3)*(f1**2/G0-G0*F0*df1**2)))
S=-Q0/(G0**2*F0)*f2+R(8,3)*f1**2/G0+R(4,3)*G0*F0*df1**2
g2=(1-3*x**2)/(6*(1+x**2))+R(1,3)
print('    g2:',Z(Lop(g2)-S))
# ---------- (5)
A=sp.integrate(sp.apart(sp.simplify(G0*F0*(g2+f2)*df1**2+g2*f1**2/G0),x),(x,-1,1)); B=-R(1,2)*sp.integrate(sp.apart(sp.simplify(f1**4/(1-x**2)),x),(x,-1,1))
A,B=sp.simplify(A),sp.simplify(B); lam=sp.symbols('lambda')
print('(5) phi_3(1) = A + B mu^2 with A =',A,', B =',B,' =>',sp.factor((A+B*mu**2).subs(mu,2*lam/sp.sqrt(3))))
print('    2 l int G0 = eps^4 (4/3) phi_3(1) int phi_1/G0 , int G0 =',sp.integrate(G0,(x,-1,1)),' => l = eps^4 *',sp.factor((A+B*mu**2).subs(mu,2*lam/sp.sqrt(3))*R(4,3)/(2*R(8,3))))
