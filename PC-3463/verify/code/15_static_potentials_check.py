"""Support for (PU), Section 7: S-deformed static potentials of Kodama-Ishibashi (hep-th/0308128, Sec. 6) for n=3, K=1, Lambda=0 (charged RNT5).
   Checks (a) the S-deformation identities  V + f dS/dr - S^2 = Vtilde  for the vector and scalar potentials exactly as printed there,
          (b) positivity of all Vtilde outside a non-extremal horizon for l>=2 (l=1 for V_{V+}).
   Notation of that paper: f = 1 - 2M/r^2 + Q^2/r^4, x=2M/r^2, m = k^2-3, k^2 = l(l+2), m_V = k_V^2-2, k_V^2 = l(l+2)-1."""
import sympy as sp
r,M,Q,m,de,mV=sp.symbols('r M Q m delta m_V',positive=True); n=3
f=1-2*M/r**2+Q**2/r**4
# vector
kV2=mV+(n-1); D2=(n**2-1)**2*M**2+2*n*(n-1)*mV*Q**2; D=sp.sqrt(D2)
for sg,name in ((1,'V+'),(-1,'V-')):
    mu=-sp.Rational(n**2+2,2)*M+sg*D
    V=f/r**2*(kV2+sp.Rational(n**2-2*n+4,4)+sp.Rational(n*(5*n-2),4)*Q**2/r**(2*n-2)+mu/r**(n-1)); S=n*f/(2*r)
    Vt=f/r**2*(mV+((n**2-1)*M+sg*D)/r**(n-1)); print('  vector %s : V+fS\'-S^2-Vt ='%name,sp.simplify(V+f*sp.diff(S,r)-S**2-Vt))
h=(n**2-1)*M-2*n*(n-1)*Q**2/r**(n-1)+D
print('  vector V-: Vt - (f/r^2) m_V h/((n^2-1)M+Delta) =',sp.simplify(mV+((n**2-1)*M-D)/r**2-mV*h/((n**2-1)*M+D)))
# scalar, Q^2=(n+1)^2 M^2 delta(1+m delta), x=2M/r^2
X=2*M/r**2; fs=1-X+4*X**2*de*(1+m*de); k2=m+n
Hp=1-6*de*X; Hm=m+6*(1+m*de)*X
Up=(-de**3*n**3*(3*n-2)*(n+1)**4*(1+m*de)*X**4+4*de**2*n**2*(n+1)**2*((n+1)*(3*n-2)*m*de+4*n**2+n-2)*X**3
    +4*de*(n+1)*((n-2)*(n-4)*(n+1)*(m+n**2)*de-7*n**3+7*n**2-14*n+8)*X**2+(16*(n+1)*(-4*m+3*n**2*(n-2))*de-16*(3*n-2)*(n-2))*X+64*m+16*n*(n+2))
Um=(-n**3*(3*n-2)*(n+1)**4*de*(1+m*de)**3*X**4-4*n**2*(n+1)**2*(1+m*de)**2*((n+1)*(3*n-2)*m*de-n**2)*X**3
    +4*(n+1)*(1+m*de)*(m*(n-2)*(n-4)*(n+1)*(m+n**2)*de+4*n*(2*n**2-3*n+4)*m+n**2*(n-2)*(n-4)*(n+1))*X**2
    -16*m*((n+1)*m*(-4*m+3*n**2*(n-2))*de+3*n*(n-4)*m+3*n**2*(n+1)*(n-2))*X+64*m**3+16*n*(n+2)*m**2)
for H,U,Vt,name in ((Hp,Up,k2*fs/(2*r**2*Hp)*((n-2)*(n+1)*de*X+2),'S+'),(Hm,Um,k2*fs/(2*r**2*Hm)*(2*m-(n+1)*(n-2)*(1+m*de)*X),'S-')):
    hh=sp.sqrt(r)*H; S=fs*sp.diff(hh,r)/hh; V=fs*U/(64*r**2*H**2); print('  scalar %s : V+fS\'-S^2-Vt ='%name,sp.simplify(sp.together(V+fs*sp.diff(S,r)-S**2-Vt)))
# positivity.  Horizon: x_H = root of 1-x+4 x^2 delta(1+m delta)=0 that is <= 2 (non-extremal: x_H<2); 4 delta(1+m delta) = Q^2/(4M^2)=:c in [0,1/4)
c,l=sp.symbols('c l',positive=True); xH=(1-sp.sqrt(1-4*c))/(2*c); mm=l*(l+2)-3; dl=(-1+sp.sqrt(1+mm*c))/(2*mm)      # 4 d(1+m d)=c  -> d=(-1+sqrt(1+mc))/(2m)
print('  check delta: 4d(1+md)-c =',sp.simplify(4*dl*(1+mm*dl)-c))
import itertools
mn=lambda e:min(float(e.subs({c:cv,l:lv})) for cv,lv in itertools.product([sp.Rational(i,400) for i in range(1,100)]+[sp.Rational(2499,10000)],[2,3,4,5,8,20]))
print('  min over 0<Q/M<1, l=2..20 of  2m-4(1+m delta)x_H  (S-) = %.4f'%mn(2*mm-4*(1+mm*dl)*xH),'; extremal l=2 value =',sp.simplify((2*mm-4*(1+mm*dl)*xH).subs({c:sp.Rational(1,4),l:2})))
print('  min of 1-6 delta x_H (H_+>0) = %.4f'%mn(1-6*dl*xH))
hh=8-12*(4*c)*(xH/2)+sp.sqrt(64+12*(l*(l+2)-3)*4*c)      # h(r_H)/M with Q^2/M^2=4c, 1/r_H^2=x_H/(2M)
print('  min of h(r_H)/M (V-) = %.4f'%mn(hh))
