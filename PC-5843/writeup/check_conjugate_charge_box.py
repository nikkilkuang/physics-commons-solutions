"""Certify all real conjugates in a fixed parameter cube by rational Bernstein bounds."""
from itertools import product
from math import comb

import mpmath as mp
import sympy as sp

from check_angular_charge_transfer import intrinsic_angular_charges
from check_finite_equal_areas import quartic
from check_page_area import direct_quadrature


def charges(V):
    return [(V[i]*(V[(i+1)%3]+V[(i+2)%3])-V[(i+1)%3]*V[(i+2)%3]-1)/2
            for i in range(3)]


def bernstein_certificate():
    variables=sp.symbols('x y z')
    V=[sp.Poly(-2-v,*variables,domain=sp.QQ) for v in variables]
    # Multiplication by 1/2 in the polynomial domain keeps the representation.
    q=[(V[i]*(V[(i+1)%3]+V[(i+2)%3])-V[(i+1)%3]*V[(i+2)%3]-1
        ).mul_ground(sp.Rational(1,2)) for i in range(3)]
    S=sum(q); P=sum(q[i]*q[(i+1)%3] for i in range(3))
    j=V[0]*V[1]*V[2]-1-S;A=P-2*j
    linear, quadratic = 4*S+3*j, 2*S*S+S*j-P
    correction=4*A*(2*S+j+2)
    D=[sp.Poly(4,*variables,domain=sp.QQ),4*linear,linear**2+4*quadratic,
       2*linear*quadratic+correction,quadratic**2+S*correction]
    expected=[(16796,876784),(52956,2256000),(53163,2053632),
              (21762,799744),(3159,113664)]
    grid=list(product(range(5),repeat=3))
    table=[]
    for exponent in range(5):
        coeffs=(-4*sum(comb(i,exponent)*2**(i-exponent)*D[i]
                       for i in range(exponent,5))).as_dict()
        for axis in range(3):
            transformed={}
            for degrees,value in coeffs.items():
                power=degrees[axis]
                for k in range(power,5):
                    key=(*degrees[:axis],k,*degrees[axis+1:])
                    transformed[key]=transformed.get(key,0)+value*sp.Rational(comb(k,power),comb(4,power))
            coeffs=transformed
        assert set(coeffs)==set(grid)
        assert (min(coeffs.values()),max(coeffs.values()))==expected[exponent]
        table.append(coeffs)
    # Independent reconstruction at rational nodes using the unsimplified
    # angular discriminant after removing its squared linear factor.
    for ui,vi,wi,h in [('0','1','1/3',2),('1/3','1/4','3/5',5),
                       ('9/10','1/6','4/5',0),('1','1','1',37)]:
        xyz=list(map(sp.Rational,(ui,vi,wi)))
        bern=[[comb(4,l)*u**l*(1-u)**(4-l) for l in range(5)] for u in xyz]
        val=sum(h**e*sum(t[key]*bern[0][key[0]]*bern[1][key[1]]*bern[2][key[2]]
                         for key in grid) for e,t in enumerate(table))
        d=h+2
        par=[-2-u for u in xyz];q=charges(par);S=sum(q);j=sp.prod(par)-1-S
        P=sum(q[i]*q[(i+1)%3] for i in range(3));k=2+2*d*S;b=k+4
        H=3+4*d*S+d*d*(S*S+P);Z=sp.prod(1+d*(S-qi) for qi in q)
        ell=1+d*(S+j)
        assert val==-(4*H**2+4*H*(k-4)*ell-16*Z*k+b*b*ell**2)
        assert val==-4*quartic(d,S,P,j)
    print('The 625 rational Bernstein coefficients have bounds',expected,
          '; all four direct rational reconstructions passed.')


def real_examples():
    root29=sp.sqrt(29);root5=sp.sqrt(5)
    V1=[(1+root29)/2]*3
    V2=[root5,root5+sp.Rational(1,10),root5+sp.Rational(1,5)]
    q=[(13+root29)/4]*3
    q2=[sp.Rational(199,100),sp.Rational(201,100)+root5/10,
        sp.Rational(201,100)+root5/5]
    data=[(V1,root29,q,(1+13*root29)/4,(293-13*root29)/8),
          (V2,root5,q2,(472*root5-551)/100,
           sp.Rational(231599,10000)-206*root5/25)]
    worst=mp.mpf(0)
    for V,r,q,j,A in data:
        assert all(sp.expand(x-z)==0 for x,z in zip(charges(V),q))
        assert sp.expand(sp.prod(V)-1-sum(q)-j)==0
        assert sp.expand(sum(q[i]*q[(i+1)%3] for i in range(3))-2*j-A)==0
        assert A>0 and min(V)>1
        image=[v.subs(r,-r) for v in V]
        assert min(image)>=-3 and max(image)<=-2
        conj_q=charges(image);conj_j=sp.prod(image)-1-sum(conj_q)
        assert min(conj_q)>0 and conj_j<0
        vals=[mp.mpf(str(v.evalf(84))) for v in V]
        a=1/(sum(vals)-2);k=[3*a*v-1-2*a for v in vals]
        vol,measured,_,_=direct_quadrature(a,a,k,40)
        angular=intrinsic_angular_charges(a,a,k,40)
        target=lambda val:mp.mpf(str(sp.sympify(val).evalf(84)))
        worst=max(worst,abs(vol**2-target(A)),
                  *(abs(measured[i]-target(q[i])) for i in range(3)),
                  *(abs(-sum(angular[:,i])-target(j)) for i in range(2)))
    assert worst<mp.mpf('1e-56')
    print('Two distinct parameter fixtures, 5D electric, angular and volume integrals:',mp.nstr(worst,9))


if __name__=='__main__':
    mp.mp.dps=75
    bernstein_certificate()
    real_examples()
