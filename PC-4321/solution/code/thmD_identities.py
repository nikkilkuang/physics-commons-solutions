#!/usr/bin/env python3
"""CAS check of the integrated identities used in part D (zero dipole charge, S^1xS^2 sections).
All identities are of the form  (combination of the reduced ODEs) = d/dx(boundary term) + integrand ; checked with jet variables.
Case 1: k not parallel to v  (k-frame, kap=1).   Case 2: k=0 (v-frame).   Case 3: k = v (v-frame, k1=1,k2=0), regularity at the poles built in."""
import sympy as sp
R=sp.Rational; l,C2,mu,c,be,e,a_,Ps=sp.symbols('l C2 mu c beta e astar Phistar')
def jets(names,N=4): return {n:[sp.Symbol(f'{n}_{i}') for i in range(N)] for n in names}
def mk(J):
    def Dx(f): return sum(sp.diff(f,J[n][i])*J[n][i+1] for n in J for i in range(len(J[n])-1))
    return Dx
Z=lambda z: sp.simplify(sp.together(z))==0
# ---- case 1 : unknowns Q,G,P,Ph  ; I1=G P b2=ct , I2=G P^2 w'=-bt
J=jets(['Q','G','P','Ph']); D=mk(J); Q,G,P,Ph=[J[n][0] for n in J]; Q1,G1,P1,p1=[J[n][1] for n in J]
ct=c+mu*Ph**2; bt=be+4*c*Ph+R(4,3)*mu*Ph**3; w1=-bt/(G*P**2); b2=ct/(G*P)
grad=Q*p1**2/P+ct**2/(G*P)
rhsG=-2*C2+2*l*G+P/G+R(8,3)*Ph**2/G+R(4,3)*grad                              # (Q G'/G)'
rhsP=G*P**2*w1**2+2*l*G-P/G-4*Q*p1**2/P-R(4,3)*Ph**2/G+R(4,3)*grad           # (Q P'/P)'
rhsQ=-2*C2+6*l*G; rhsPh=-ct*bt/(G*P**2)-Ph/G-2*mu*Ph*ct/(G*P)                 # Q'' ; (Q Ph'/P)'
# densities
Bd,Ad,Id,Ed,Md,Nd=bt**2/(G*P**2),P/G,G,Ph**2/G,Q*p1**2/P,ct**2/(G*P)
print('case 1 (i)  :',Z(rhsP-(Bd+2*l*Id-Ad-R(8,3)*Md-R(4,3)*Ed+R(4,3)*Nd)))
print('case 1 (ii) :',Z(rhsG-(-2*C2+2*l*Id+Ad+R(8,3)*Ed+R(4,3)*Md+R(4,3)*Nd)))
# (iv): d(Ph * Q Ph'/P) = Ph*rhsPh + M
print('case 1 (iv) :',Z(Ph*rhsPh+Md-(Md-Ed-Ph*ct*bt/(G*P**2)-2*mu*Ph**2*ct/(G*P))))
# final combination:  -(rhsQ) density = 2C2-6lG ; using (ii) then (i):  2C2-6lG = [A+8/3E+4/3M+4/3N]-4lG (mod total der.) = B-2lG+4/3E-4/3M+8/3N
lhs=(2*C2-6*l*G); step1=lhs+rhsG; step2=step1+rhsP
print('case 1 comb.:',Z(step2-(Bd-2*l*Id+R(4,3)*Ed-R(4,3)*Md+R(8,3)*Nd)))
#   replace E-M by -(Ph ct bt/(G P^2)+2mu Ph^2 ct/(G P)) and use int bt/(G P^2)=0 (density bt/(GP^2) times const beta):
qd=ct/(G*P)+Ph*bt/(G*P**2)                                                       # density of the dipole charge q
rest=Bd+R(4,3)*(-(Ph*ct*bt/(G*P**2)+2*mu*Ph**2*ct/(G*P)))+R(8,3)*Nd-R(8,3)*c*qd
print('case 1 final:  B+4/3(E-M)+8/3N-(8/3)c q = beta*int(bt/(G P^2)) :',Z(rest-be*bt/(G*P**2)))
# (D4) from the general W-equation of nh_vframe_check.py, W'=w'Z-Phi K1/G-2mu Phi b2, in the frame k=d_1 (k1=1,k2=0,K1=1), W=Q a1'/P, Z=G P b2=ct, a1'=Phi'
print('case 1 (D4) :',Z((w1*ct-Ph/G-2*mu*Ph*b2)-rhsPh))
# formula for q: a2'-w0 a1' = ct/(G P) + Phi bt/(G P^2) + d/dx[(w-w0) a1] - e bt/(G P^2),  a1=Phi-e, a2'=b2+w a1', w'=w1, int bt/(G P^2)=0, w=w0 at both poles
w_,w0=sp.symbols('w w0'); a1_=Ph-e
print('formula for q :',Z((b2+w_*p1-w0*p1)-(ct/(G*P)+Ph*bt/(G*P**2)+(w1*a1_+(w_-w0)*p1)-e*bt/(G*P**2))))
# ---- case 2 : k=0
J=jets(['Q','G','p','d']); D=mk(J); Q,G,p,d=[J[n][0] for n in J]; d1=J['d'][1]
f=Q/(G*p); Zz=2*mu*e*d; T=-4*mu*e*d**2; w1=T/(G*p**2); b2=Zz/(G*p)
print('case 2 Z\'=2 mu e a1\' and T\'=-4 a1\' Z :',Z(D(Zz)-2*mu*e*d1),Z(D(T)+4*d1*Zz))
W1=w1*Zz-2*mu*e*b2                                                                # W'
X4,X2=mu**2*e**2*d**4/(G*p**2),mu**2*e**2*d**2/(G*p); E0=e**2/G; G1d=Q*d1**2/p
print('case 2 d W\' = -(8X4+4X2) :',Z(d*W1+8*X4+4*X2))
rhsf=2*l*G-T**2/(G*p**2)-R(4,3)*e**2/G-R(8,3)*Zz**2/(G*p)+R(4,3)*G1d              # (Q f'/f)'
rhsG=-2*C2+2*l*G+R(8,3)*e**2/G+R(4,3)*(G1d+Zz**2/(G*p))
# integrals: G1d -> 8X4+4X2 (by parts).  [Q'] density = -2C2+6lG ;  subtract rhsG and add 2*rhsf... :
comb=(-2*C2+6*l*G)-rhsG-2*rhsf
print('case 2 [Q\'] - int(G-eq) - 2 int(f-eq) = -4 int(G1d - 8X4 - 4X2) (=0 by parts) :',Z(comb+4*(G1d-8*X4-4*X2)))
# k=0 with mu e != 0 or e=0, no assumption on q (lambda != 0): [Z]=2 mu e q ; e=0 => Z=T=0 and int(f-eq) = 2lI+(4/3) int Q a1'^2/p > 0
print('case 2 e=0: rhs of f-equation with Z=T=0 is 2lG+(4/3)Q a1\'^2/p :',Z(rhsf.subs(e,0)-(2*l*G+R(4,3)*G1d)))
# ---- case 3 : k=v
J=jets(['Q','G','F','Ph']); D=mk(J); Q,G,F,Ph=[J[n][0] for n in J]; Q1,G1,F1,p1=[J[n][1] for n in J]; p=Q/(G*F)
d=Ph-Ps; ct=mu*(Ph**2-Ps**2); bt=R(4,3)*mu*d**2*(Ph+2*Ps)
print('case 3 regularity: c=-mu Ph*^2, beta=(8mu/3)Ph*^3 give ct,bt:',Z(ct-(c+mu*Ph**2).subs(c,-mu*Ps**2)),Z(bt-(be+4*c*Ph+R(4,3)*mu*Ph**3).subs({c:-mu*Ps**2,be:R(8,3)*mu*Ps**3})))
rhsF=2*l*G-bt**2/(G*p**2)-R(4,3)*Ph**2/G-R(8,3)*ct**2/(G*p)+R(4,3)*Q*p1**2/p       # (Q F'/F)'
rhsPh=-ct*bt/(G*p**2)-Ph/G-2*mu*Ph*ct/(G*p)                                         # (Q Ph'/p)'
# identity A:  rhsF + (4/3) d * rhsPh  + ... :  int Q Ph'^2/p = - int d*rhsPh
idA=rhsF-R(4,3)*Q*p1**2/p+R(4,3)*(-d*rhsPh)
target=2*l*G-Ps*(R(4,3)*Ph/G+R(16,9)*mu**2*d**4*(Ph+2*Ps)/(G*p**2)+R(8,3)*mu**2*d**2*(Ph+Ps)/(G*p))
print('case 3 identity 2|L| int G = Ph* int{...}:',Z(idA-target))
