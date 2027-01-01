"""Extremal Chong-Cvetic-Lu-Pope black holes at g=0 (metric of hep-th/0506029): coefficients k^phi, k^psi of the near-horizon fibration over AdS_2 (d/dr of the frame dragging
functions at the horizon r=r0) for both extremal branches q=eps*r0^2-a*b; common zeros via the resultant.  The metric is compared numerically in cclp_static_num.py."""
import sympy as sp
a,b,r,r0=sp.symbols('a b r r0',real=True)
for eps in (1,-1):
    q=eps*r0**2-a*b; m2=a**2+b**2+2*r0**2
    def Npsi(a,b):
        R=r**2+a**2; f=m2*R-q**2; return -(q*a*R+f*b)/(2*q*a*b*R+f*b**2+R**2*(r**2+b**2))
    k2=sp.factor(sp.diff(Npsi(a,b),r).subs(r,r0)); k1=sp.factor(sp.diff(Npsi(b,a),r).subs(r,r0))
    print('eps',eps,'k_phi',k1,'\n      k_psi',k2)
    v={a:sp.Rational(3,10),b:sp.Rational(1,2)}; qv=sp.Rational(6,5)*eps; v[r0]=sp.sqrt(eps*(v[a]*v[b]+qv)); print('  check',sp.N(k1.subs(v),12),sp.N(k2.subs(v),12))
    n1,n2=sp.fraction(sp.together(k1))[0],sp.fraction(sp.together(k2))[0]; print('  numerators',sp.factor(n1),'|',sp.factor(n2)); print('  resultant in r0:',sp.factor(sp.resultant(sp.factor(n1),sp.factor(n2),r0)))
