#!/usr/bin/env python3
"""Check of Theorem E: brute-force Taylor expansion at the horizon in exact rational arithmetic, starting from the reduced equations (a)-(i).
It sees only formal power series; modes r^n with non-integer n are outside its scope.
Unknown Taylor coefficients of f,B,D,w,az (E=(Q-2mu p az)/U is eliminated) up to order K are determined order by order from (a),(b),(c),(w),(m).
Printed: the solution space at first order and the coefficients of D up to order K; and whether the remaining field equation S'+B'^2+2D'^2+2e^{-2B}P^2=0
holds up to order K-2 (the highest order that the computed coefficients determine).   Usage: thmE_series.py [case]  (default: all cases)"""
import sympy as sp, sys
r=sp.symbols('r')
def run(name,mu,b0,l,e0,w1,K=5):
    ia2=sp.Rational(4,3)*b0**2+sp.Rational(2,3)*e0**2-l; h0=l+sp.Rational(2,3)*b0**2+sp.Rational(4,3)*e0**2+w1**2/2
    assert ia2>0 and e0*(w1+2*mu*b0)==0 and l+sp.Rational(2,3)*b0**2-sp.Rational(2,3)*e0**2-w1**2/2==0
    # rescale U by a^2: U=e^{B+2d}, d=D-ln a, p->b0, Q->e0
    c={k:[sp.Symbol(f'{k}{i}') for i in range(K+3)] for k in 'fBdwA'}; val={c['f'][0]:0,c['f'][1]:0,c['f'][2]:h0,c['B'][0]:0,c['d'][0]:0,c['w'][0]:0,c['w'][1]:w1,c['A'][0]:0}
    N=K+3
    def tr(e,n): return sum(sp.expand(e).coeff(r,i)*r**i for i in range(n+1))
    def ex(p,n):                       # exp of a polynomial p(0)=0 truncated
        s,t=sp.Integer(1),sp.Integer(1)
        for i in range(1,n+1): t=tr(t*p/i,n); s+=t
        return s
    free=[]
    for n in range(1,K+1):             # order n: unknown f_{n+2},B_n,d_n,w_{n+1},A_n
        ser={k:sum(val.get(c[k][i],c[k][i])*r**i for i in range((n+2 if k=='f' else n+1 if k=='w' else n)+1)) for k in 'fBdwA'}
        f,B,d,w,A=[ser[k] for k in 'fBdwA']; m=n
        U=ex(B+2*d,m); Ui=ex(-B-2*d,m); e2B=ex(2*B,m); em2B=ex(-2*B,m); D=lambda q: sp.diff(q,r)
        E=tr((e0-2*mu*b0*A)*Ui,m); b2=b0**2*ex(-4*d,m); W2=tr(e2B*tr(D(w)**2,m),m); P2=tr(f*em2B*D(A)**2,m)
        eqs=[tr(D(U*D(f))-2*U*(l+sp.Rational(2,3)*b2+sp.Rational(4,3)*E**2+W2/2+sp.Rational(2,3)*P2),m),
             tr(D(U*f*D(B))-U*(l+sp.Rational(2,3)*b2-sp.Rational(2,3)*E**2-W2/2-sp.Rational(4,3)*P2),m),
             tr(D(U*f*D(d))-U*(l+ia2*ex(-2*d,m)-sp.Rational(4,3)*b2-sp.Rational(2,3)*E**2+sp.Rational(2,3)*P2),m),
             tr(D(tr(U*e2B,m+1)*D(w))+4*tr(U*E,m)*D(A),m-1),
             tr(D(U*f*em2B*D(A))+tr(U*E,m)*D(w)+2*mu*b0*E,m)]
        un=[c['f'][n+2],c['B'][n],c['d'][n],c['w'][n+1],c['A'][n]]
        co=[sp.expand(q).coeff(r,n if i!=3 else n-1) for i,q in enumerate(eqs)]
        sol=sp.solve(co,un,dict=True)
        if not sol: print(name,'order',n,'NO SOLUTION'); return
        s=sol[0]; fr=[u for u in un if u not in s]; free+=fr
        for u in un: val[u]=sp.factor(s.get(u,u))
        if n==1: print(f"{name}: order 1: "+', '.join(f"{k}={val[c[q][i]]}" for k,q,i in (("B'(0)",'B',1),("D'(0)",'d',1),("az'(0)",'A',1),("w''(0)/2",'w',2))))
    ser={k:sum(val[c[k][i]]*r**i for i in range((K+2 if k=='f' else K+1 if k=='w' else K)+1)) for k in 'fBdwA'}; B,d,A=ser['B'],ser['d'],ser['A']; D=lambda q: sp.diff(q,r)
    con=[sp.simplify(z) for z in sp.Poly(tr(D(D(B)+2*D(d))+D(B)**2+2*D(d)**2+2*tr(ex(-2*B,K-2)*D(A)**2,K-2),K-2)+r**(K-1),r).all_coeffs()[1:]]
    print(f"{name}: remaining equation up to order {K-2}:",'satisfied' if all(z==0 for z in con) else con)
    print(f"{name}: free parameters: {free};  Taylor coefficients of D-ln a, orders 1..{K}: {[sp.simplify(val[c['d'][i]]) for i in range(1,K+1)]}")
R=sp.Rational
cases={'II-a':('type II,  lambda^2=3/16 (mu=1/2), l=1/2',R(1,2),R(1),R(1,2),R(1),R(-1)),
 'II-b':('type II,  mu=4/5 (lambda^2=0.48), E0<0',R(4,5),R(1),R(2,3)*(1+R(23,25)),R(-1),R(-8,5)),
 'II-0':('type II,  lambda=0',R(0),R(1),R(2),R(2),R(0)),
 'I-ex':('type I,   exceptional y=1, mu=3/4',R(3,4),R(1),(R(9,4)-R(4,3))/2,R(0),R(3,2)),
 'I-1' :('type I,   lambda=1 (mu^2=4/3 -> mu*b0 rational via b0=sqrt3), w1=+3',2/sp.sqrt(3),sp.sqrt(3),(R(9)-4)/2,R(0),R(3)),
 'I-2' :('type I,   lambda=1, w1=-3',2/sp.sqrt(3),sp.sqrt(3),(R(9)-4)/2,R(0),R(-3)),
 'I-s' :('type I,   |lambda|>1: mu=3/2, y=-2 (S2 radius not constant, decreasing)',R(3,2),R(1),R(11,24),R(0),R(-3,2)),
 'I-s3':('type I,   |lambda|>1: mu=9/4 (lambda^2=3.80), y=-3',R(9,4),R(1),R(11,24),R(0),R(-3,2)),
 'I-s4':('type I,   |lambda|>1: mu=3 (lambda^2=6.75), y=-4',R(3),R(1),R(11,24),R(0),R(-3,2),7)}
for k in (sys.argv[1:] or cases): run(*cases[k])
