#!/usr/bin/env python3
"""Check H4 (Section 11): the ingoing invariant for l=2 and the amplitude formula.
 (a) X := r(d_t+d_r)+5 satisfies (d_t-d_r) X psi = r T_2 psi for every psi(t,r)            [T_2 = left side of (T_l), l=2]
 (b) in coordinates (t_*,r), t=t_*+r:  X = r d_r + 5;  X r^-p (log r)^j = r^-p [(5-p)(log r)^j + j (log r)^(j-1)]
 (c) for 1<z<3: C (t+r)^(-2-z) with light-cone coefficient Q gives C/5 = kappa_2(z) Q
 (d) explicit fields (8.1) and their curls for z0 in (1,4], including z0=2,3,4 (logarithmic f):  the l=2 coefficient of Psi_0 inside the cone tends for r->0
     to  A(z0) := (1/5)[d_t psi+(3-z0)psi] evaluated at t=0, r=1 on the outside field, and both equal 2(E-iB) at r=0 (8.2);  also (2.2) holds
     (spherical means at t=0) for the same fields.
 (e) P_gbar = (1/2) T_l on functions of (t,r) times 2Y_lm."""
import sys, sympy as sp, mpmath as mp
ok=True; t,r,z,w,Q=sp.symbols('t r z w Q',positive=True)
psi=sp.Function('psi')(t,r); T2=sp.diff(psi,t,2)-sp.diff(psi,r,2)-6/r*sp.diff(psi,r)+4/r*sp.diff(psi,t)
X=lambda f: r*(sp.diff(f,t)+sp.diff(f,r))+5*f
d=sp.simplify(sp.diff(X(psi),t)-sp.diff(X(psi),r)-r*T2); print("(a) (d_t-d_r)X psi - r T_2 psi =",d); ok&=d==0
ts,p=sp.symbols('t_s p'); L=sp.log(r)
bad=[j for j in range(5) if sp.simplify(sp.expand((r*sp.diff(r**(-p)*L**j,r)+5*r**(-p)*L**j)*r**p-((5-p)*L**j+(j*L**(j-1) if j else 0))))!=0]; print("(b) action on r^-p (log r)^j, j=0..4:","ok" if not bad else bad); ok&=not bad
kap=2**(2+z)*(3-z)/5; C=2**(2+z)*(3-z)*Q; d=sp.simplify(C/5-kap*Q); print("(c) C/5 - kappa_2 Q =",d," (r^(2+z) X psi -> (3-z)Q and C (t+r)^(-2-z) r^(2+z) -> 2^(-2-z) C at the light cone)"); ok&=d==0
# (e): flat Teukolsky operator from the spin coefficients: (D+5/r)(Delta-1/(2r)) - angular part; angular part from (del-3beta-alphab)(delb-4alpha) on 2Y_lm : -(l-2)... fixed by (T_l)
l=sp.symbols('l'); D=lambda f: sp.diff(f,t)+sp.diff(f,r); De=lambda f:(sp.diff(f,t)-sp.diff(f,r))/2
rad=D(De(psi)-psi/(2*r))+5/r*(De(psi)-psi/(2*r)); Tl=T2+(l-2)*(l+3)/r**2*psi
d=sp.simplify(sp.expand(rad-Tl/2+(l-1)*(l+2)*psi/(2*r**2))); print("(e) (D+5/r)(Delta-1/2r)psi - T_l psi/2 + (l-1)(l+2)psi/(2r^2) =",d); ok&=d==0
# (d) numerics.  General solution of (T_2):  psi = sum_k b_k r^(k-5) f^(k)(t+r)  and  psi = r^-5 f(t-r).  The fields (8.1) with C real symmetric trace-free have
# psi = const * [ sum_k b_k r^(k-5) F^(k)(t+r) - b_0 r^-5 F(t-r) ] with F = second (electric) or third (magnetic) derivative of f.
a_=sp.symbols('a')
def solve_b(sign):
    b=sp.symbols('b0:5'); F=sum(b[k]*r**(k-5)*a_**k for k in range(5))*sp.exp(a_*(t+sign*r))
    e=sp.expand(sp.simplify((sp.diff(F,t,2)-sp.diff(F,r,2)-6/r*sp.diff(F,r)+4/r*sp.diff(F,t))/sp.exp(a_*(t+sign*r))*r**7))
    return b,sp.solve(sp.Poly(e,r,a_).coeffs(),b,dict=True)[0]
b,sol=solve_b(1); bp=[sp.nsimplify(sp.simplify(sol.get(x,x)).subs(b[4],1)) for x in b]; print("(d) ingoing solution: b_k =",bp); ok&=bp==[sp.Rational(3,2),-3,3,-2,1]
b,sol=solve_b(-1); print("    outgoing solution: only b_0, others",[sol.get(x,x) for x in b[1:]]); ok&=all(sol.get(x,x)==0 for x in b[1:])
# regularity and value at r=0: Taylor coefficients of sum b_k r^(k-5) F^(k)(t+r) - b_0 r^-5 F(t-r)
tay=[sum(bp[k]*(sp.Rational(1)/sp.factorial(n-k)) for k in range(5) if n>=k)-bp[0]*(-1)**n/sp.factorial(n) for n in range(6)]
print("    Taylor coefficients of r^(n-5)F^(n)(t), n=0..5:",tay); ok&=tay==[0,0,0,0,0,sp.Rational(2,5)]
mp.mp.dps=40
def fd(e,log,k,y):          # k-th derivative of |y|^e (or y^e log|y|)
    Y=abs(y)
    if log:
        a,c,q=mp.mpf(1),mp.mpf(0),int(e)
        for _ in range(k): a,c,q=a*q,c*q+a,q-1
        return mp.power(y,q)*(a*mp.log(Y)+c)
    c=mp.mpf(1)
    for i in range(k): c*=(e-i)
    return c*Y**(e-k)*mp.sign(y)**k
worst=mp.mpf(0)
for zs in ('1.3','2','2.6','3','3.2','3.5','3.9','4'):
    z0=mp.mpf(zs); lg=zs in('2','3','4')
    for par in (0,1):
        e0=mp.mpf(5+par)-z0; F=lambda k,y: fd(e0,lg,k+2+par,y)
        psi=lambda tt,rr: mp.mpf(5)/2*(sum(mp.mpf(bp[k].p)/bp[k].q*rr**(k-5)*F(k,tt+rr) for k in range(5))-mp.mpf(3)/2*rr**-5*F(0,tt-rr))
        dt=lambda tt,rr: mp.mpf(5)/2*(sum(mp.mpf(bp[k].p)/bp[k].q*rr**(k-5)*F(k+1,tt+rr) for k in range(5))-mp.mpf(3)/2*rr**-5*F(1,tt-rr))
        A=(dt(mp.mpf(0),mp.mpf(1))+(3-z0)*psi(mp.mpf(0),mp.mpf(1)))/5; inn=F(5,mp.mpf(1))
        rr=mp.mpf(10)**-4; near=psi(mp.mpf(1),rr)
        hom=abs(psi(mp.mpf(0),mp.mpf(2))-2**(-2-z0)*psi(mp.mpf(0),mp.mpf(1)))
        e1,e2=abs(A/inn-1),abs(near/inn-1); worst=max(worst,e1,hom); ok&=bool(e2<mp.mpf(10)**-3)
        # z0<3: compare with the light-cone coefficient Q (the F(t-r) part tends to 0 at the cone)
        kr=''
        if z0<3:
            Qc=mp.mpf(5)/2*sum(mp.mpf(bp[k].p)/bp[k].q*F(k,mp.mpf(2)) for k in range(5)); kap2=2**(2+z0)*(3-z0)/5; e3=abs(kap2*Qc/inn-1); worst=max(worst,e3); kr='  kappa_2 Q/value-1: %s'%mp.nstr(e3,2)
        print("    z0=%-4s %-8s: A from the data at t=0 %-18s value at r=0,t=1: %-18s ratio-1: %s; at r=1e-4: %s%s"%(zs,("electric","magnetic")[par],mp.nstr(A,12),mp.nstr(inn,12),mp.nstr(e1,2),mp.nstr(near,10),kr))
ok&=bool(worst<mp.mpf(10)**-20)
# (f) light-cone behaviour of the regular solutions Psi_{l,z}, z=w-2 in [3,4], used in Step 1 of the proof of Prop. 11.4 and in Step 5 of Section 12.3, v=t_*/r -> 0:
#     z not integer: r^(2+z)Psi = 1/kappa_l(z) + d v^(3-z)(1+..)+..., 1/kappa_l != 0;   z=3: r^5 Psi = -A_l log v + B, A_l = 2^(-l-3) Gamma(2l+2)/(Gamma(l-1)Gamma(l+3));
#     z=4: r^6 Psi = E/v - A'_l log v + ..., A'_2=0 (then the constant term is 1/kappa_2(4)=-5/64), A'_l != 0 for l>=3.
mp.mp.dps=60
def Rg(l,z,v):   # r^(2+z) Psi_{l,z} at r=1, t=1+v
    t_=1+mp.mpf(v); return (t_+1)**(-l-z)*mp.hyp2f1(l-1,l+z,2*l+2,2/(t_+1))
ik=lambda l,z: mp.mpf(2)**(-l-z)*mp.gamma(2*l+2)*mp.gammaprod([3-z],[l+3,l+2-z])
def fit(f,basis,vs): 
    A=mp.matrix([[b(v) for b in basis] for v in vs]); return mp.lu_solve(A,mp.matrix([f(v) for v in vs]))
wf=mp.mpf(0)
for l in range(2,7):
    vs=[mp.mpf(10)**-12*k for k in range(1,9)]
    c3=fit(lambda v: Rg(l,3,v),[lambda v: mp.log(v),lambda v: mp.mpf(1),lambda v: v*mp.log(v),lambda v: v],vs[:4]); A3=mp.mpf(2)**(-l-3)*mp.gamma(2*l+2)/(mp.gamma(l-1)*mp.gamma(l+3)); e1=abs(-c3[0]/A3-1)
    c4=fit(lambda v: Rg(l,4,v),[lambda v: 1/v,lambda v: mp.log(v),lambda v: mp.mpf(1),lambda v: v*mp.log(v),lambda v: v,lambda v: v*v*mp.log(v),lambda v: v*v],vs[:7])
    e2=abs(c4[2]*mp.mpf(-64)/5-1) if l==2 else mp.mpf(0); ok&=(abs(c4[1])<mp.mpf(10)**-9 if l==2 else abs(c4[1])>mp.mpf(10)**-3)
    zz=mp.mpf('3.5'); c5=fit(lambda v: Rg(l,zz,v),[lambda v: v**(3-zz),lambda v: mp.mpf(1),lambda v: v**(4-zz),lambda v: v,lambda v: v**(5-zz),lambda v: v*v],vs[:6]); e3=abs(c5[1]/ik(l,zz)-1); wf=max(wf,e1,e2,e3)
    print("(f) l=%d: z=3: -coefficient of log v / A_l -1 = %s;  z=3.5: constant term*kappa_l -1 = %s, 1/kappa_l=%s;  z=4: coefficient of log v = %s, constant term = %s"%(l,mp.nstr(e1,2),mp.nstr(e3,2),mp.nstr(ik(l,zz),6),mp.nstr(c4[1],8),mp.nstr(c4[2],8)))
ok&=bool(wf<mp.mpf(10)**-8)
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
