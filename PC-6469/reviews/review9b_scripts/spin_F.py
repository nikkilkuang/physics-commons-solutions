"""Prop. 6 uses F_r = D|K|/(8T_r) = T_r S_r. Test with S2 spin chi (pure AdS, same local formula)."""
import sympy as sp
R,mu,ch=sp.symbols('R mu chi',positive=True); pi=sp.pi; s=sp.sqrt(1-ch**2); u=R**2
K=sp.sqrt((1+u)/(2+3*u)); D=R*sp.sqrt(1+u); T=K*s/(4*pi*mu*(1+s)); O2=K*ch/(2*mu*(1+s)); S=4*pi**2*mu**2*R*sp.sqrt(2+3*u)*(1+s); J2=2*pi*R*mu**2*ch*sp.sqrt(2+3*u)
M=3*pi*mu*R*(1+u)**sp.Rational(3,2); J1=pi*mu*u*sp.sqrt((1+3*u)*(2+3*u)); O1=sp.sqrt((1+u)*(1+3*u)/(u*(2+3*u)))
G=sp.simplify(M-T*S-O1*J1-O2*J2); kap=2*pi*T
print('Gibbs F_r/(pi mu D) =',sp.simplify(G/(pi*mu*D)),' T S/F_r =',sp.simplify(T*S/G),' (D|K|/8T)/F_r =',sp.simplify(D*K/(8*T)/G),' (TS+O2J2)/F_r =',sp.simplify((T*S+O2*J2)/G))
gen=pi*D*K/(2*(kap+sp.sqrt(kap**2+O2**2))); print('pi D|K|/(2(kappa+sqrt(kappa^2+O2^2)))/F_r =',[sp.N((gen/G).subs({R:sp.Rational(13,10),mu:sp.Rational(1,50),ch:c}),12) for c in (sp.Rational(1,5),sp.Rational(3,5),sp.Rational(9,10))],' (M-O1J1)/F_r =',sp.simplify((M-O1*J1)/G))
