#!/usr/bin/env python3
"""Exponents n of the SO(3)xU(1)-invariant modes r^n about the horizons of type I and II (equations (b),(c),(m),(i) of part E, all |lambda|), exact.
Planar limit (S^2 -> R^2, 1/a^2 -> 0) against the exponent alpha=-1/2+sqrt(81-8b^2)/6 of D'Hoker and Kraus, arXiv:0911.4518, section 5 (their k is mu, q=E0, b=B0, q^2+2b^2=6, l=4);
lambda=0, type II: the mode with exponent n=1 of Theorem A."""
import sympy as sp
r,n,l,mu,E0,B0,e=sp.symbols('r n l mu E0 B0 epsilon'); amp=sp.symbols('D1 B1 A1'); R=sp.Rational
def matrix(E,w1,k,h0):                                             # k=1/a^2 ; returns [background residuals], matrix of the linear equations for (D1,B1,A1)
    p=B0/k; D=-sp.log(k)/2+e*amp[0]*r**n; B=e*amp[1]*r**n; az=e*amp[2]*r**n; U=sp.exp(B+2*D); Q=E/k; J=w1/k; f=h0*r**2; Bm=p*sp.exp(-2*D); P=sp.diff(az,r)
    El=(Q-2*mu*p*az)/U; wp=(J-4*Q*az+4*mu*p*az**2)/(U*sp.exp(2*B))
    be=l+R(2,3)*Bm**2-R(2,3)*El**2-sp.exp(2*B)*wp**2/2-R(4,3)*f*sp.exp(-2*B)*P**2
    ga=l+sp.exp(-2*D)-R(4,3)*Bm**2-R(2,3)*El**2+R(2,3)*f*sp.exp(-2*B)*P**2
    eqs=[sp.diff(U*f*sp.diff(B,r),r)-U*be, sp.diff(U*f*sp.diff(D,r),r)-U*ga, sp.diff(U*f*sp.exp(-2*B)*P,r)+U*El*(wp+2*mu*p/U)]
    return [sp.simplify(q.subs(e,0)) for q in eqs], sp.Matrix(3,3,lambda i,j: sp.simplify(sp.diff(sp.diff(eqs[i],e).subs(e,0),amp[j])/r**n))
N=sp.symbols('N')
k=R(4,3)*B0**2-l; z,M=matrix(0,sp.sqrt(2*l+R(4,3)*B0**2),k,2*l+R(4,3)*B0**2); d=sp.factor(sp.simplify(M.det()*k**3))
print('type I : background solves (b),(c),(m):',z==[0,0,0]); print('   det*(1/a^2)^3 =',d)
print('   planar limit l=(4/3)B0^2 vanishes at n=-1/2+sqrt(57)/6 :',sp.simplify(sp.expand(d.subs(l,4*B0**2/3).subs(n,-R(1,2)+sp.sqrt(57)/6)))==0)
L=R(2,3)*(E0**2-(1-3*mu**2)*B0**2); k=2*(1-mu**2)*B0**2; z,M=matrix(E0,-2*mu*B0,k,2*E0**2+4*mu**2*B0**2); d=sp.factor(sp.simplify(M.subs(l,L).det()*k**3))
print('type II: background solves (b),(c),(m):',[sp.simplify(q.subs(l,L)) for q in z]==[0,0,0]); print('   det*(1/a^2)^3 =',d)
print('   planar limit mu=1, E0^2=6-2B0^2, vanishes at n=-1/2+sqrt(81-8B0^2)/6 :',sp.simplify(sp.expand(d.subs(mu,1).subs(E0,sp.sqrt(6-2*B0**2)).subs(n,-R(1,2)+sp.sqrt(81-8*B0**2)/6)))==0)
print('   lambda=0:',sp.factor(d.subs(mu,0)))
