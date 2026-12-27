"""All rational-area tests at the minimal critical peak e=27."""

from fractions import Fraction
from math import gcd, isqrt

import mpmath as mp
import sympy as sp

from check_homogeneous_sizes import gravity_modes, matter_modes
from check_peak_area_bound import direct_geometry
from check_rotation_electric_inverse import published_horizon


def collision_certificate():
    q,z,r=sp.symbols('q z r')
    A=(q-3)*(q+1)*(q+3)*(q*q-2*q+9)
    F=A-16*z*(q-1)
    B=-(q+1)*(q**5-10*q**4+46*q**3-216*q*q+585*q-918)
    C=(q-3)*(q+3)*(q*q-2*q+9)*(q*q-q-8)
    S=(q*q-1)/4
    Y=q*(S-2)/2
    s=A/(16*(q-1))
    assert sp.factor(Y*Y-(S**3-sp.Rational(15,4)*S**2+3*S+1))==0
    assert sp.factor((S**3-3*S-2+2*Y)/S-s)==0
    p=S*S-s
    M=3+2*S-s/S
    assert sp.factor((S+2*M*p/(3-p))*S/s-B/C)==0
    content,P=sp.Poly(sp.resultant(F,r*C-B,q),r).primitive()
    assert content==2**29 and P.degree()==5
    assert sp.factor(P.LC()-z**4*(16*z*z-33*z-99))==0
    base=z**14*(z*z+27)*(16*z**3+207*z*z+1404*z+1944)
    remaining=sp.cancel(P.discriminant()/(-228509902503936*base))
    fac=sp.factor_list(remaining,z)
    assert fac[0]==1 and len(fac[1])==1 and fac[1][0][1]==2
    J=sp.Poly(fac[1][0][0],z)
    assert J.degree()==13 and J.LC()==1024
    coeff_mod=[int(c%17) for c in J.all_coeffs()]
    assert coeff_mod==[4,0,7,1,2,11,7,9,0,16,9,12,5,11]
    residues=[int(J.eval(k)%17) for k in range(17)]
    assert 0 not in residues and J.LC()%17!=0
    assert sp.discriminant(16*z*z-33*z-99,z)==225*33
    print("Degree-five direction resultant: constant content",content,
          "and collision factor projective residues mod 17",residues+[int(J.LC()%17)])


def physical_fraction(a,b):
    k=a-b
    Q=k*k+8*b*b
    denominator=(a-3*b)*(a+b)*(a+3*b)*Q
    if not denominator or gcd(a,b)!=1:
        return None
    area=Fraction(16*k*b**4,denominator)
    root=Fraction(a*a-b*b,4*b*b)
    if area<=0 or root<=0 or root*root<=1/area:
        return None
    return (a,b,area,root)


def enumerate_by_box(maximum):
    out=set()
    for b in range(1,isqrt(16*maximum)+1):
        for k in range(-isqrt(128*maximum),isqrt(128*maximum)+1):
            if k*k+8*b*b<=128*maximum:
                ans=physical_fraction(b+k,b)
                if ans and ans[2].denominator<=maximum:
                    out.add(ans)
    return out


def enumerate_by_divisors(maximum):
    out=set()
    for den in range(1,maximum+1):
        for ell in sp.divisors(128*den):
            for b in range(1,isqrt(ell//8)+1):
                k=isqrt(ell-8*b*b)
                if k*k+8*b*b!=ell: continue
                for a in (b-k,b+k):
                    ans=physical_fraction(a,b)
                    if ans and ans[2].denominator==den:
                        out.add(ans)
    return out


def threshold_and_fields():
    box=enumerate_by_box(88)
    div=enumerate_by_divisors(88)
    assert box==div=={(-5,1,Fraction(3,88),Fraction(6))}
    assert isqrt(16*88)==37 and isqrt(128*88)==106
    S=Fraction(6);s=Fraction(88,3);p=S*S-s;L=p/S;M=3+L+S
    a,b=S/M,(S-L)/M
    R=(S+2*M*p/(3-p))/(S-L)
    assert (L,M,a,b,R)==(Fraction(10,9),Fraction(91,9),Fraction(54,91),
                           Fraction(44,91),Fraction(-1523,242))
    assert (242*a+1523*b)/2==440
    assert not gravity_modes(Fraction(3,2)) and not matter_modes(Fraction(3,2))
    print("Box and divisor enumerations agree exactly through denominator 88:",box,
          "and the homogeneous gravitational/matter lists at C=3/2 are empty.")
    mp.mp.dps=95
    to_mp=lambda t:mp.mpf(t.numerator)/t.denominator
    U=[mp.mpf(1)]*3
    aa,bb=to_mp(a),to_mp(b)
    d2,V,k=direct_geometry(aa,bb,U)
    _,_,drift=published_horizon(aa,bb,k,mp.mpf('0.427'))
    errors=[abs(d2-27),abs(V/mp.sqrt(d2)-to_mp(Fraction(3,88))),
            abs(drift[0]/drift[1]-to_mp(R)),abs((242*aa+1523*bb)/2-440)]
    assert max(errors)<mp.mpf('1e-85')
    print("Independent spherical metric at the sharp datum: max discrepancy",
          mp.nstr(max(errors),7),"and first nonmodel dilation order 441.")


def other_rational_parameters():
    mp.mp.dps=95
    worst=mp.mpf(0)
    for a,b in ((-7,1),(4,1),(11,3),(-5,1)):
        _,_,area,S=physical_fraction(a,b)
        s=1/area
        p=S*S-s
        L=p/S
        M=3+L+S
        to_mp=lambda v:mp.mpf(v.numerator)/v.denominator
        aa,bb=to_mp(S/M),to_mp((S-L)/M)
        expected=(S+2*M*p/(3-p))/(S-L)
        e,V,k=direct_geometry(aa,bb,[mp.mpf(1)]*3)
        _,_,drift=published_horizon(aa,bb,k,mp.mpf('-0.138'))
        worst=max(worst,abs(e-27),abs(V/mp.sqrt(e)-to_mp(area)),
                  abs(drift[0]/drift[1]-to_mp(expected)))
    assert worst<mp.mpf('1e-84')
    print("Four regular rational parameters with both signs of rotation independently "
          "verified. Maximum absolute discrepancy",mp.nstr(worst,6))


if __name__=="__main__":
    collision_certificate()
    threshold_and_fields()
    other_rational_parameters()
