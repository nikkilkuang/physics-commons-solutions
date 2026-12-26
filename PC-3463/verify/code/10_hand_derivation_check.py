"""Checks every line of the pen-and-paper derivation (pure EM, lambda=0) used in solution.md, Section 3."""
import sympy as sp, pickle
from cas import *
L0=lambda y: L_op(y).subs(lam,0)
z0=lambda e: sp.simplify(e)==0
H=lambda y: sp.diff(De*sp.diff(y,x),x)-2*y
b1=-q/x; bp=sp.diff(b1,x)
# --- order alpha
print('O(a): L0 b1 = (2/x^3) q s ... source (16/x^3)(q/8) J1 with J1=s :',z0(L0(b1)-(16/x**3)*(q/8)*s))
# --- order alpha^2: h2
src=(16/x**2)*(-(4/x)*(s-sp.Rational(3,2)*q**2/x)**2+3*q**2/x-3*q**2*De/x**3)
print('h2-source = -(64/x^5)(s^2x^2-15/4 q^2 s x+3q^4):',z0(src+64/x**5*(s**2*x**2-sp.Rational(15,4)*q**2*s*x+3*q**4)))
h20=[c.subs(lam,0) for c in h2]
R=add(add(der(scal(De,der(h20))),scal(-2,h20)),[-src]); print('(Delta h2\')\'-2h2 = source :',all(z0(c) for c in R))
# --- V2 from the U equation
C=sp.Symbol('C1')
U2x=add(scal(sp.Rational(3,64)*(2*x-s),h20),[(sp.Rational(3,2)*s**2+sp.Rational(9,4)*q**2)/x**2-sp.Rational(15,4)*q**2*s/x**3+sp.Rational(9,4)*q**4/x**4+sp.Rational(9,4)*C])
w0=-sp.Rational(3,32)*(x**2-q**2); w2=add(scal(-x**2/16,h20),[(2/x)*(s-sp.Rational(3,2)*q**2/x)**2+sp.Rational(3,2)*q**2/x])
rhs=add(add(scal(sp.Rational(9,64)*De/3-w0/2,der(h20)),[-sp.Rational(9,64)*De*16*bp**2]),scal(-sp.Rational(3,2)/x,w2)); rhs=scal(1/x,rhs)
print('(U2/x)\' equation :',all(z0(c) for c in add(der(U2x),rhs,-1)))
V0=x**2*De/16
V2=add(scal(sp.Rational(4,9)*x**3,U2x),scal(-sp.Rational(2,3)*x*V0,der(h20)))
d=pickle.load(open('pert.pkl','rb')); v2=add(scal(2,d['P2']),d['F2'],-1); V2cas=[c.subs(lam,0) for c in scal(V0,v2)]
dif=add(V2,V2cas,-1); Csol=sp.solve(sp.numer(sp.together(dif[0])),C); print('V2 agrees with CAS result for one constant C1 =',sp.factor(Csol[0]),':',all(z0(c.subs(C,Csol[0])) for c in dif))
# --- order alpha^3
S3=scal(q/x**3,add(add(scal(-De/3,der(h20)),scal(-sp.Rational(2,3)*(x+s),h20)),[(sp.Rational(64,3)*s**2+48*q**2)/x**2-sp.Rational(112,3)*q**2*s/x**3+16*q**4/x**4+32*C]))
S3cas=[c.subs(lam,0) for c in d['S3']]
print('compact S3 = CAS S3 :',all(z0(c.subs(C,Csol[0])) for c in add(S3,S3cas,-1)))
print('S31 = 64(3x^2-s^2+q^2)/(3 q x^3):',z0(S3[1]-sp.Rational(64,3)*(3*x**2-s**2+q**2)/(q*x**3)))
P=sp.Poly(sp.expand(sp.cancel(S3[0]*x**5)),x); print('S30 coefficients  x^-5: 160q^3/3 ->',z0(P.coeff_monomial(1)-160*q**3/3),'  x^-4: -64qs/3 ->',z0(P.coeff_monomial(x)+sp.Rational(64,3)*q*s),'  x^-2: 64 x_-/q ->',z0(P.coeff_monomial(x**3)-64*xm/q),'  x^-3 =',sp.factor(P.coeff_monomial(x**2)))
y1=-64/q+32*(s**2+8*q**2)/(3*q*s*x); print('L0 y1 = S31 :',z0(L0(y1)-S3[1]))
c0,cm=-64/q,32*(s**2+8*q**2)/(3*q*s)
T=-c0*xm/x**2+(2*c0*q**2-3*cm*xm)/x**3+4*cm*q**2/x**4
Tex=sp.diff(De/x*y1*dl,x)+De/x*sp.diff(y1,x)*dl; print('T formula :',z0(T-Tex))
St=sp.expand(sp.cancel((S3[0]-Tex)*x**5)); PS=sp.Poly(St,x); s5,s4,s3,s2=[PS.coeff_monomial(x**k) for k in (0,1,2,3)]
print('sigma5=160q^3/3:',z0(s5-160*q**3/3),' sigma4=-(64/3)qs-(128/3)q(s^2+8q^2)/s:',z0(s4+sp.Rational(64,3)*q*s+sp.Rational(128,3)*q*(s**2+8*q**2)/s),' sigma2=0:',z0(s2))
print('sigma4+6 s (32 q/3) = -(1024/3) q^3/s :',z0(s4+64*q*s+1024*q**3/(3*s)))
c1=(32*q-s3)/(2*s); g=sp.Function('g')(x); Ob=-1024*q**3/(3*s)
b3l=[32*q/(3*x**2)+c1/x,y1]
r=add(add(add(der(scal(De/x,der(b3l))),scal(-1/x-3*q**2/x**3,b3l)),[Ob/x**4]),S3,-1); print('b3 = y1 l + 32q/(3x^2) + c1/x + Ob g*,  L0 g*=x^-4  solves L0 b3=S3 :',all(z0(c) for c in r))
print('c1 =',sp.factor(c1.subs(C,Csol[0])))

# --- formulas (2.6) of the text for F=(D/x^2)(1+al^2 F2), P=(D/4)(1+al^2 P2), and the Heun form of L0 -----------------------------------------
import pickle as _pk, sympy as _sp, cas as _c
_d=_pk.load(open('pert.pkl','rb')); _X,_u,_v,_lp=_c.x,_c.u,_c.v,_c.lp; _xp,_xm=_u**2,_v**2; _q=_u*_v; _s=_xp+_xm; _D=(_X-_xp)*(_X-_xm)
_P20=16*(2*_lp*(_xp-_xm)**2*_X**2-2*_q**4+_q**2*(3*_xp+7*_xm)*_X-(3*_q**2+5*_xm**2)*_X**2)/(3*_q**2*_X*_D); _P21=-32*(_s*_X**2-4*_q**2*_X+_q**2*_s)/(3*_q**2*_D)
_F20=16*(2*_lp*(_xp-_xm)**2*_X**4+3*_q**6-6*_q**4*_s*_X+3*_q**2*(_s**2-_q**2)*_X**2+2*_q**2*(_xp+5*_xm)*_X**3-(5*_q**2+7*_xm**2)*_X**4)/(3*_q**2*_X**3*_D); _F21=-32*(2*_X-_s)*(_s*_X-2*_q**2)/(3*_q**2*_D)
print('explicit F2, P2 of (2.6):',all(_sp.simplify(_sp.together(a-b.subs(_c.lam,0)))==0 for a,b in zip((_P20,_P21,_F20,_F21),_d['P2']+_d['F2'])))
_U=_sp.Function('U'); _y=_U(_X)/_X
_L=_sp.diff(_D/_X*_sp.diff(_y,_X),_X)-(1/_X+3*_q**2/_X**3)*_y
_H=_sp.diff(_U(_X),_X,2)+(-3/_X+1/(_X-_xm)+1/(_X-_xp))*_sp.diff(_U(_X),_X)-2*_s/(_X*_D)*_U(_X)
print('Heun form of L0 (y=u/x):',_sp.simplify(_sp.expand(_L*_X**2/_D-_H))==0)
