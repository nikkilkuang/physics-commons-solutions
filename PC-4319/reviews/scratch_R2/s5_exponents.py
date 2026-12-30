"""Exact bookkeeping of the powers of m in Sections 5-8 (R2). |nu|=1/10, r1=m^(1/2), D=m^(1/3).
Everything is recomputed from the integrals, not copied.  A bound int_{lo}^{hi} rho^p d rho is represented by its dominant power."""
from fractions import Fraction as Q
nu=-Q(1,10); D=Q(1,3); r1=Q(1,2); m=Q(1); eps=D+(1-nu)*r1
def integral(p,lo,hi):
    """dominant exponent of int_lo^hi rho^p drho, lo<<hi, exponents of m (smaller exponent = larger quantity)"""
    if p==-1: return 0  # log
    return (p+1)*(hi if p>-1 else lo)
print('eps_m exponent',eps,'=',float(eps),' (claimed 5/6+|nu|/2 =',Q(5,6)+abs(nu)/2,')')
print('eps_m m^-|nu| ->0 :',eps-abs(nu)>0, float(eps-abs(nu)))
print('5.2(d): inner r1^(2-nu)<=eps:',(2-nu)*r1>=eps,'; annulus D r1^(1-nu) = eps:',D+(1-nu)*r1==eps,'; outer m<=eps:',1>=eps)
target=m+D; print('leading term B M_* gamma ~ m D : exponent',target,float(target))
def show(name,e): print(f'{name:58s} exponent {str(e):8s} = {float(e):.4f}   after division by m: {float(e-1):.4f}   o(m^(4/3)): {e>target}   <= m^(3/2): {e>=Q(3,2)}')
# J3: m^-|nu| eps^2 * m^nu
show('J3  = m^-|nu| eps^2 * int w^(nu-2)|T| ',-abs(nu)+2*eps+nu)
# J2, Z-term : eps^2 int w^(2nu-2) m rho^-2 rho^2 drho = eps^2 m * m^(2nu-1)
show('J2 Z-term = eps^2 * m * m^(2nu-1)',2*eps+1+(2*nu-1))
show('J2 a: eps*m*int_0^D (m+rho)^nu',eps+1+integral(nu,m,D))
show('J2 b: eps*m*D*int_r1^D rho^(nu-1)',eps+1+D+integral(nu-1,r1,D))
show('J2 c: eps*D^nu * m D^-4 * D^3',eps+1+(nu-1)*D)
print('   claimed final J2 exponent 3/2+|nu|/6 =',Q(3,2)+abs(nu)/6,' equals term c:',eps+1+(nu-1)*D==Q(3,2)+abs(nu)/6)
show('J1 outer: m*D * m * int rho^-2',1+D+1+integral(-2,r1,D)); show('J1 outer: m*m*log',Q(2))
show('J1 annulus, O(1) error in E: m r1^-2 r1^3',1+r1)
show('J1 annulus, quadratic terms O(D^2)',2*D+1+r1)
show('J1 annulus, DEin_in->DEin_fl on k: (m/r1)(D/r1)',(1-r1)+(D-r1)+1+r1)
show('J1 annulus, T_a remainder: (D/r1) m^2 r1^-3 r1^3',D-r1+2)
show('J1 annulus, metric/volume: (m/r1) m D',1-r1+1+D); show('J1 annulus, metric/volume: D r1 m D',D+r1+1+D)
show('A=1+O(D^2), gamma=..+O(D^3): m D^3',1+3*D)
# lambda step 2 of 6.1
print('Step 2: (m/r1)^(1-nu)',float((1-r1)*(1-nu)),' m^(1-nu) r1^(1+nu)',float(1-nu+(1+nu)*r1))
# range of theta (r1=m^theta) and nu for which the scheme closes, as a sanity check that the margin is not accidental
ok=[]
for th in [Q(k,60) for k in range(21,60)]:
    for an in [Q(k,60) for k in range(1,60)]:
        e=D+(1+an)*th
        c=[e-an>0, 2*e-2*an>target, e+1+(-an-1)*D>target, 1+th>target, 1+D-(1-0)*th+1>target, 1>=e]
        if all(c): ok.append((th,an))
print('admissible (theta,|nu|) on a 1/60 grid:',len(ok),'; contains (1/2,1/10):',(Q(1,2),Q(6,60)) in ok,'; theta range',float(min(o[0] for o in ok)),float(max(o[0] for o in ok)))
