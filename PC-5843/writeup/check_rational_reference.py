"""Identify the rational equal-spin reference T=62/55 by exhaustive integer tests.

Two different partitions of the full degree range are checked. The second uses
only finite-field square tables until the final exact tests. All bounds in the
orbifold search come from the Euler characteristic and sorted cone orders.
"""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt

import mpmath as mp
import numpy as np
import sympy as sp

from check_angular_charge_transfer import intrinsic_angular_charges
from check_homogeneous_sizes import gravity_modes, matter_modes
from check_linearized_base import C as size_symbol, L as angular_symbol, s as order_symbol, curvature_linearization
from check_nonspherical_inverse import surface_flux
from check_page_area import direct_quadrature


class CoverTest:
    def __init__(self):
        d=sp.Symbol('d')
        self.T=sp.Rational(62,55)
        self.q=(self.T**2-1)/2
        self.spin=self.T**3-1-3*self.q
        S,P,I=3*self.q,3*self.q**2,8*self.q**3
        self.area=P-2*self.spin
        self.t=I/(2*self.spin)
        assert (self.q,self.spin,self.area,self.t)==(
            sp.Rational(819,6050),sp.Rational(8771,332750),
            sp.Rational(82663,36602500),sp.Rational(11211291,29781125))
        special=3*self.spin/(P-S*self.spin)
        assert special==sp.Rational(541475,303147) and 1<special<2
        # Start from the unfactored quadratic in the squared angular direction.
        pair=1+2*d*self.q
        b=3*pair+3;k=3*pair-1
        H=3*pair**2;Z=pair**3;ell=1+d*(S+self.spin)
        y=sp.Symbol('y')
        angular=(b*b*y-k*k)*ell**2-16*H*y*ell+Z*(b*y-k)**2+4*H*H*y*(1-y)
        D=sp.Poly(sp.cancel(sp.discriminant(angular,y)/(4*(b*ell-2*H)**2)),d)
        self.scale=1006568750
        N=sp.Poly(self.scale**2*D.as_expr(),d,domain=sp.ZZ)
        self.coeffs=tuple(map(int,N.all_coeffs()))
        assert self.coeffs==(93186751362032601,1011827422940484150,4097709550334255625,
                             6903975839289375000,4052722593906250000)
        a=isqrt(int(N.nth(4)));assert a*a==N.nth(4)
        b=N.nth(3)/(2*a);c=(N.nth(2)-b*b)/(2*a)
        self.Q=int(sp.ilcm(b.q,c.q))
        self.s2,self.s1,self.s0=map(int,(a*self.Q,b*self.Q,c*self.Q))
        gap=sp.Poly((self.s2*d**2+self.s1*d+self.s0)**2-self.Q**2*N.as_expr(),d)
        self.e1,self.e0=map(int,gap.all_coeffs())
        assert min(self.s2,self.s1,self.s0,self.e1,self.e0)>0
        self.stride=gcd(self.Q,self.s1)
        assert self.s2%self.stride==0
        self.first=self.s0%self.stride or self.stride
        assert (self.Q,self.stride,self.first)==(5591414240749,315027001,222736961)

    def N(self,d):
        a,b,c,h,k=self.coeffs
        return (((a*d+b)*d+c)*d*d+h*d+k)

    def upper(self,cut):
        return (self.e1*cut+self.e0)//(2*self.s2*cut*cut)

    def large_discriminant(self,u):
        b=2*u*self.s1-self.e1
        c=2*u*self.s0-u*u-self.e0
        return b*b-8*u*self.s2*c


def square(value):
    return value>=0 and isqrt(value)**2==value


def exhaustive_degrees(test):
    cut=4_000_000
    small=[d for d in range(1,cut) if square(test.N(d))]
    upper=test.upper(cut)
    large=range(test.first,upper+1,test.stride)
    # Even the discriminant condition, before testing the integral root in d,
    # has no survivors on this interval of the complementary variable.
    survivors=[u for u in large if square(test.large_discriminant(u))]
    assert small==[1] and not survivors
    assert (upper,len(large))==(987093626263087,3133362)
    print('Integer square roots: small degrees',cut-1,'square list',small,
          '; complementary candidates',len(large),'square discriminants',survivors)


def independent_modular_test(test):
    cut=2**22
    upper=test.upper(cut)
    size=(upper-test.first)//test.stride+1
    low=np.arange(1,cut,dtype=np.int64)
    high=np.arange(size,dtype=np.int64)
    used=[]
    for prime in sp.primerange(17,500):
        prime=int(prime)
        squares={x*x%prime for x in range(prime)}
        low_flags=np.zeros(prime,dtype=bool);high_flags=low_flags.copy()
        for x in range(prime):
            value=0
            for coeff in test.coeffs:
                value=(value*x+coeff)%prime
            low_flags[x]=value in squares
            u=(test.first+test.stride*x)%prime
            # The discriminant is evaluated modulo p from the three quadratic
            # coefficients, independently of the integer-square implementation.
            a=2*u*test.s2%prime;b=(2*u*test.s1-test.e1)%prime
            c=(2*u*test.s0-u*u-test.e0)%prime
            high_flags[x]=(b*b-4*a*c)%prime in squares
        low=low[low_flags[low%prime]];high=high[high_flags[high%prime]]
        used.append(prime)
        if low.size==1 and high.size==0:break
    assert low.tolist()==[1] and high.size==0
    print('Independent congruence-only sieve: split',cut,'large candidates',size,
          'primes',len(used),'through',used[-1],'; only degree',int(low[0]))


def orbifold_certificates(t):
    t=Fraction(t)
    stats=Counter();solutions=[];factor_solutions=[]
    def search(n,genus,orders,remaining,z,first):
        if remaining==1:
            stats['single']+=1
            if z.numerator==1 and z.denominator>=first:
                solutions.append((n,genus,orders+(z.denominator,)))
            return
        lower=max(first,1//z+1);upper=remaining//z
        if remaining==2:
            stats['pairs']+=1
            # Independently solve 1/x+1/y=A/B by (Ax-B)(Ay-B)=B^2.
            A,B=z.numerator,z.denominator
            for v in sp.divisors(B*B):
                if v>B:break
                w=B*B//v
                if (B+v)%A or (B+w)%A:continue
                x,y=(B+v)//A,(B+w)//A
                if x>=first:factor_solutions.append((n,genus,orders+(x,y)))
        for order in range(lower,upper+1):
            search(n,genus,orders+(order,),remaining-1,z-Fraction(1,order),order)
    max_n=int(168*t)
    assert max_n==63 and 4*t<2
    for n in range(1,max_n+1):
        deficit=4*t/n
        for genus in (0,1):
            for cones in range(1,int(2*(2-2*genus+deficit))+1):
                z=cones+2*genus-2-deficit
                if not 0<z<=Fraction(cones,2):continue
                search(n,genus,(),cones,z,2)
                if cones==1 and z.numerator==1 and z.denominator>=2:
                    factor_solutions.append((n,genus,(z.denominator,)))
    assert not solutions and not factor_solutions
    assert stats=={'pairs':249,'single':696}
    print('Orbifold integers n=1..63, both possible genera,',stats['single'],
          'one-reciprocal tests and',stats['pairs'],'two-denominator factorizations: no signatures.')


def independent_modes(test):
    size=3*test.T-2
    assert size==sp.Rational(76,55)
    assert gravity_modes(Fraction(size))==[] and matter_modes(Fraction(size))==[]
    assert size*(size+2)*55**2/3==4712 and not square(4712)
    # The finite all-order n bound is (215). Factor the original angular
    # polynomial directly for every such n, without using its divisor list.
    curvature=curvature_linearization()[0].subs(size_symbol,size)
    matches=[]
    for n in range(1,78):
        for root in sp.Poly(curvature.subs(order_symbol,n+1),angular_symbol).ground_roots():
            if root.is_Integer and root>0 and square(1+4*int(root)):
                matches.append((n,root))
    assert not matches
    print('C=76/55: original gravity polynomial through n=77 and exact divisor tests give no positive-degree kernels; matter numerator 4712 is nonsquare.')


def field_integrals(test):
    number=lambda x:mp.mpf(str(x.evalf(84)))
    T=number(test.T);q=number(test.q);j=number(test.spin)
    a=1/(3*T-2);k=[mp.mpf(0)]*3
    vol,flux,_,_=direct_quadrature(a,a,k,40)
    angular=intrinsic_angular_charges(a,a,k,40)
    errs=[abs(vol**2-number(test.area)),*(abs(v-q) for v in flux),
          *(abs(-sum(angular[:,i])-j) for i in range(2))]
    # Test the would-be hyperbolic local data using its metric and fields,
    # before the separate global quotient test. These real area factors do
    # not specify an existing compact quotient.
    t=number(test.t);v=mp.sqrt(3*q*q+8*q**3)
    delta=mp.sqrt(1+(q/v)**2)-q/v;K=delta**2-3
    chi=-4*t;e=-chi
    area=2*mp.pi*chi/K;length=area*delta/e
    h,_=surface_flux([mp.mpf(1)]*3,delta,K,area,length)
    errs.extend([*(abs(x+q) for x in h),abs(area*length/(2*mp.pi**2)-v)])
    assert max(errs)<mp.mpf('1e-58')
    print('Five-dimensional surface and volume comparisons on both local branches:',mp.nstr(max(errs),9))


if __name__=='__main__':
    mp.mp.dps=75
    test=CoverTest()
    exhaustive_degrees(test)
    independent_modular_test(test)
    orbifold_certificates(test.t)
    independent_modes(test)
    field_integrals(test)
