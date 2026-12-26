"""System used in the existence theorem (pure EM, lambda=0; also checked for general lambda).
   Unknowns h=ln(B/A), b, V=P^2/F in the gauge A=x/4.  With g=(3+x h')/2, B=(x/4)e^h, j=J+(3/2)q b-8 lam b^3, e=q/8-2 lam b^2,
     w  = -B(2A-B/2)+j^2/(2B)+6e^2+6Bb^2,   Sh = 2B w_B - A w_A,   SP = 2w+Sh,   Sb = w_b/12
     (h)  V h'' + [V/x - x SP/3 + 4xV b'^2/B] h' = Sh - 12 V b'^2/B
     (b)  V b'' + [V/x - x SP/3 + 4xV b'^2/B - V(h'+1/x)] b' = B Sb
     (U)  U=V g^2/x^2 :  U' = U[h'+3/(2x)-6x b'^2/B]/g - (g/x) w
     (P)  (ln P)' = 1/x - x SP/(3V) + 4x b'^2/B ,    F=P^2/V
   Claim: these imply ALL Euler-Lagrange equations of L_eff=P K-F w/P (F,B,A,P,b)."""
import sympy as sp
x,J,q,lam=sp.symbols('x J q lambda'); R=sp.Rational
h,b,V=[sp.Function(n)(x) for n in 'hbV']; h0,h1,b0,b1,V0,P0=sp.symbols('h0 h1 b0 b1 V0 P0'); E=sp.Symbol('E')   # E=e^h
Fs,Bs,As,Ps,bs=[sp.Function(n)(x) for n in ['F','B','A','P','bb']]
D=lambda z: sp.diff(z,x)
j_=lambda b_: J+R(3,2)*q*b_-8*lam*b_**3; e_=lambda b_: q/8-2*lam*b_**2
wf=lambda A,B,b_: -B*(2*A-B/2)+j_(b_)**2/(2*B)+6*e_(b_)**2+6*B*b_**2
K=D(Fs)*D(Bs)/(2*Fs*Bs)+D(Fs)*D(As)/(Fs*As)+D(As)*D(Bs)/(As*Bs)+D(As)**2/(2*As**2)-6*D(bs)**2/Bs
Leff=Ps*K-Fs*wf(As,Bs,bs)/Ps
EL={n:sp.diff(Leff,y)-D(sp.diff(Leff,D(y))) for n,y in dict(F=Fs,B=Bs,A=As,P=Ps,b=bs).items()}
# algebraic data at a point, first-order system for (h0,h1,b0,b1,V0,lnP0)
A=x/4; B=x/4*E; As_,Bs_,bs_=sp.symbols('A_ B_ b_')
w_=wf(As_,Bs_,bs_); sb={As_:A,Bs_:B,bs_:b0}
w=w_.subs(sb); Sh=(2*Bs_*sp.diff(w_,Bs_)-As_*sp.diff(w_,As_)).subs(sb); SP=2*w+Sh; Sb=(sp.diff(w_,bs_)/12).subs(sb)
c=V0/x-x*SP/3+4*x*V0*b1**2/B
h2=sp.cancel((Sh-12*V0*b1**2/B-c*h1)/V0); b2=sp.cancel((B*Sb-(c-V0*(h1+1/x))*b1)/V0)
g=(3+x*h1)/2; g1=(h1+x*h2)/2; U=V0*g**2/x**2; Up=U*(h1+R(3,2)/x-6*x*b1**2/B)/g-(g/x)*w
V1=sp.cancel((Up*x**2+2*x*U)/g**2-2*V0*g1/g)             # from V=U x^2/g^2
lP=1/x-x*SP/(3*V0)+4*x*b1**2/B
def Dt(ex): return sp.diff(ex,x)+sp.diff(ex,E)*E*h1+sp.diff(ex,h1)*h2+sp.diff(ex,b0)*b1+sp.diff(ex,b1)*b2+sp.diff(ex,V0)*V1+sp.diff(ex,P0)*P0*lP
F=P0**2/V0
val={As:A,Bs:B,bs:b0,Ps:P0,Fs:F}
def sub(ex):
    der={}
    for f,vv in val.items():
        d1=Dt(vv); d2=Dt(d1); der[f]=(vv,d1,d2)
    ex=ex.subs({sp.Derivative(f,(x,2)):der[f][2] for f in val})
    ex=ex.subs({sp.Derivative(f,x):der[f][1] for f in val}); return ex.subs({f:der[f][0] for f in val})
import random
random.seed(5)
for n in EL:
    ex=sub(EL[n]); bad=0
    for _ in range(4):
        pt={s_:R(random.randint(1,60),random.randint(7,23)) for s_ in (x,J,q,lam,E,h1,b0,b1,V0,P0)}
        r=ex.subs(pt)
        bad+= (sp.simplify(r)!=0)
    print('EL[%s] vanishes identically at 4 random rational points:'%n,bad==0)
# linearisation about RNT at J=0
eps=sp.Symbol('epsilon'); s,=sp.symbols('s,'); De=x**2-s*x+q**2; V_=x**2*De/16
H,Bb=[sp.Function(n)(x) for n in ['H','Y']]
def Rh(hf,bf,Vf):
    E_=sp.exp(hf); r={E:E_,h1:D(hf),b0:bf,b1:D(bf),V0:Vf,J:0}
    return Vf*D(D(hf))+(c*h1).subs(r)-(Sh-12*V0*b1**2/B).subs(r), Vf*D(D(bf))+((c-V0*(h1+1/x))*b1-B*Sb).subs(r)
r1,r2=Rh(eps*H,eps*Bb,V_)
L1=sp.simplify(sp.diff(r1,eps).subs(eps,0)-(x**2/16)*(D(De*D(H))-2*H)); L2=sp.simplify(sp.diff(r2,eps).subs(eps,0)-(x**3/16)*(D(De/x*D(Bb))-Bb/x-3*q**2*Bb/x**3+2*lam*q*Bb/x**2))
print('linearisation: h-eq - (x^2/16)[(Delta H\')\'-2H] =',L1,';  b-eq - (x^3/16) L_lam Y =',L2)
print('U-equation on RNT: ',sp.simplify((Up-sp.diff(R(9,64)*De,x)).subs({E:1,h1:0,b0:0,b1:0,J:0,V0:V_})))
print('SP (lam=0) =',sp.factor(sp.expand(SP.subs(lam,0))),'  -- independent of J:',sp.simplify(sp.diff(SP,J))==0)
