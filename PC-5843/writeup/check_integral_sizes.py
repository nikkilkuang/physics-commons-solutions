"""An exact exclusion of algebraic-integer size on fixed scalar rays."""
from itertools import combinations, product
from math import gcd
from functools import reduce

import numpy as np
import sympy as sp

from check_edge_modes import universal
from check_fixed_moduli_strength import A, J, e2, e3, determinant, spectral_polynomial, triples
from check_hopf_stu import polynomial_matrix


one=sp.S.One
v=sp.Symbol("v")
x,y,z=variables=sp.symbols("x y z")


def simplex_coefficients(expression,ordered=False):
    """Homogenize with t=(x,y,z)/sum or the ascending positive triple."""
    shares=(x,x+y,x+y+z) if ordered else variables
    weights=sp.Poly(sum(shares),*variables)
    pairs=sp.Poly(sum(shares[i]*shares[k] for i in range(3) for k in range(i)),*variables)
    triple=sp.Poly(sp.prod(shares),*variables)
    terms=sp.Poly(expression,e2,e3).terms()
    degree=max(2*i+3*j for (i,j),c in terms)
    homogeneous=sum((c*pairs**i*triple**j*weights**(degree-2*i-3*j)
                     for (i,j),c in terms),sp.Poly(0,*variables))
    return homogeneous.coeffs()


def sign_certificate(value,sign):
    # A nonzero nonnegative-coefficient homogeneous polynomial is positive
    # when x,y,z>0. In ordered coordinates y and z may vanish, so also
    # explicitly check the common-scalar value for the pure x power.
    test=sp.expand(sign*value)
    if all(c>0 for c in simplex_coefficients(test)):
        return
    assert all(c>0 for c in simplex_coefficients(test,ordered=True))
    assert test.subs({e2:one/3,e3:one/27})>0


def matrix_inertias():
    # Signs of the shifted characteristic coefficients in descending order.
    cases=[
        (2,2,one/2,"+--++--++"),(2,2,one*10/3,"+++++++++"),
        (3,3,one*9/4,"+++++++++"),(2,3,2,"+++---+-+"),
        (2,3,3,"+++++----"),(2,3,6,"++++++++-"),(2,3,7,"+++++++++"),
        (3,4,2,"+++++----"),(3,4,one*173/50,"+++++++++"),
        (4,5,2,"++++++---"),(4,5,3,"+++++++++"),
        (5,6,2,"++++++++-"),(5,6,one*5/2,"+++++++++"),
        (6,7,2,"+++++++++"),(7,8,2,"+++++++++"),
    ]
    for j,n,size,signs in cases:
        a=sp.sympify(size)
        ell=a*j*(j+1)
        w=ell-n*n+v
        r=(1-a)**2*(one/6-e2/2)
        h=(1-a)**3*(one/36-e2/8+3*e3/8)
        # The squared radial order here varies when shifting v.
        shifted=sp.Poly(determinant(w,ell,sp.sqrt(ell-w),1+2*a,r,h),v)
        for coef,sign in zip(shifted.all_coeffs(),signs,strict=True):
            sign_certificate(coef,1 if sign=="+" else -1)
    j=sp.Symbol("j")
    assert all(c>0 for c in sp.Poly(((j*j-11)**2-30*j*(j+1)).subs(j,j+8),j).all_coeffs())
    assert spectral_polynomial(triples[0],3,4).eval(one*119/200)>0
    assert spectral_polynomial(triples[0],2,3).eval(one*49/100)>0
    assert (1-one*119/200)*(one*173/50-1)<1
    assert (1-one*3/5)*(3-1)<1
    assert (1-one*2/3)*(one*5/2-1)<1
    assert 12*one/5+sp.sqrt(3*(one*7/5)*12*one/5)+2*(one*7/5)<9
    print("Fifteen shifted 8 by 8 characteristic polynomials have the "
          "certified sign patterns on the whole open scalar simplex.")


def primitive_columns(polys):
    den=sp.ilcm(*[c.q for p in polys for c in p.all_coeffs()])
    degree=max(p.degree() for p in polys)
    cols=[[int(den*p.nth(k)) for k in range(degree+1)] for p in polys]
    common=reduce(gcd,[abs(c) for col in cols for c in col])
    return [[c//common for c in col] for col in cols]


def original_columns(j):
    residual=sp.Poly(universal(A,j,j+1),A).exquo(sp.Poly((A-1)**3,A))
    f=sp.Poly(residual.as_expr(),e2,e3)
    return primitive_columns([sp.Poly(f.coeff_monomial(x),A) for x in [e2,e2**2,e3,1]])


def independent_columns(j):
    """Recover the same coefficients by direct matrix determinants and interpolation."""
    chosen=triples+((one/5,one/5,3*one/5),)
    size=sp.Symbol("size")
    samples=[]
    symmetric_values=[]
    for t in chosen:
        E=sum(t[i]*t[k] for i in range(3) for k in range(i))
        symmetric_values.append([E,E**2,sp.prod(t),1])
        values=[]
        for a in map(sp.Integer,range(2,8)):
            g=[a+(1-a)*u for u in t]
            ell=a*j*(j+1)
            h=sp.Matrix(polynomial_matrix(g,ell,0,1+2*a))
            values.append((a,((ell-(j+1)**2)*sp.eye(8)-h).det()/(a-1)**3))
        samples.append(sp.interpolate(values,size))
    entries=sp.Matrix(symmetric_values).inv()*sp.Matrix(samples)
    return primitive_columns([sp.Poly(p,size) for p in entries])


def dipole_bounds():
    P=sp.Poly(-universal(A,1,2),A).exquo(sp.Poly((A-1)**3,A))
    assert sp.factor(P.LC()-2304*(e2-e3))==0
    sign_certificate(P.eval(one/3-e2/16),1)
    for a in [3,4,3+8*e2]:
        sign_certificate(P.eval(a),-1)
    poly=sp.Poly(sp.cancel(e2**4*P.as_expr().subs(A,3/e2+v)),v)
    for coef in poly.all_coeffs():
        sign_certificate(coef,1)
    P=P.monic()
    assert sp.factor(P.eval(one/3)*81-(8*one/3)*(e2**2-36*e2-54*e3)/(e2-e3))==0
    ratio=e3/(e2-e3)
    assert sp.factor(3*P.nth(1)+11*P.nth(0)+15+34*ratio)==0
    assert sp.factor(P.nth(0)-9/(e2-e3)+ratio)==0
    assert (8*one/3)*(36-one/20)/(8+24*one/20)>10
    assert (8*one/3)*(36+54*one/60)/((1-one/60)*8)<13
    assert one/3+9*one/16<1
    # The full quartic can only be integral for finitely many parameter pairs.
    tested=0
    for k in range(1,5):
        p=one*k/34
        for m in range(1,int(3*(1+p)**2/p-p)+1):
            Z=(m+p)/9
            E,D=(1+p)/Z,p/Z
            if E<=one/3 and E*E>=3*D:
                tested+=1
                coeffs=[coef.subs({e2:E,e3:D}) for coef in P.all_coeffs()]
                assert any(coef.q!=1 for coef in coeffs)
    print("Dipole lower, upper and cubic norm bounds and",tested,
          "full-quartic coefficient choices certified.")
    full=sp.Poly(universal(A,2,3),A).exquo(sp.Poly((A-1)**3,A)).monic()
    assert sp.factor(full.eval(1)-(40+5*e2+2*e3)/8)==0


def candidates(j,degree):
    # A coefficient box followed by the signs at the lower and upper
    # endpoints of the small-root interval, and at the next root interval.
    if degree==3:
        tmax,smax,nmax=(64,262,80) if j==1 else (11,27,11)
        l,b=(31,100) if j==1 else (49,100)
        h,k=(1,3) if j==1 else (1,2)
        z=3 if j==1 else 2
        for t in range(1,tmax+1):
            for s in range(1,smax+1):
                lower=l**3-t*l*l*b+s*l*b*b
                upper=h**3-t*h*h*k+s*h*k*k
                middle=z**3-t*z*z+s*z
                lo=max(1,lower//b**3+1)
                hi=min(nmax,(upper-1)//k**3,middle-1)
                for m in range(lo,hi+1):
                    yield (-m,s,-t,1)
        return
    l,b=49,100
    for t in range(1,14):
        for s in range(1,59):
            for r in range(1,90):
                lower=l**4-t*l**3*b+s*l*l*b*b-r*l*b**3
                upper=1-2*t+4*s-8*r
                middle=16-8*t+4*s-2*r
                lo=max(1,(-lower)//b**4+1)
                hi=min(32,(-upper-1)//16,-middle-1)
                for m in range(lo,hi+1):
                    yield (m,-r,s,-t,1)


def direct_box(j,degree):
    """An independent Cartesian grid enumeration using signed Horner values."""
    if degree==3:
        limits=(64,262,80) if j==1 else (11,27,11)
        sizes=[(31,100),(1,3),(3,1)] if j==1 else [(49,100),(1,2),(2,1)]
    else:
        limits=(13,58,89,32)
        sizes=[(49,100),(1,2),(2,1)]
    # Chunk the first coefficient. No integer here approaches int64 overflow.
    rest=np.array(list(product(*[range(1,k+1) for k in limits[1:]])),dtype=np.int64).T
    blocks=[]
    for t in range(1,limits[0]+1):
        coeffs=[np.ones(rest.shape[1],dtype=np.int64),-t*np.ones(rest.shape[1],dtype=np.int64)]
        coeffs.extend(row*(-1)**(i+2) for i,row in enumerate(rest))
        fits=np.ones(rest.shape[1],dtype=bool)
        for i,(numer,den) in enumerate(sizes):
            value=coeffs[0]
            for k,coef in enumerate(coeffs[1:],1):
                value=value*numer+coef*den**k
            fits &= value*((-1)**degree if i==0 else (-1)**(degree-1))>0
        blocks.append(np.array(coeffs[::-1],dtype=np.int64).T[fits])
    return np.concatenate(blocks)


def remainder(values,monic):
    a=values[:]
    degree=len(monic)-1
    for k in range(len(a)-1,degree-1,-1):
        leading=a[k]
        for i in range(degree):
            a[k-degree+i]-=leading*monic[i]
    return a[:degree]


def det3(a,b,c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))


def exact_exclusion(monic,cols):
    a,b,c,f=[remainder(col,monic) for col in cols]
    for rows in combinations(range(len(a)),3):
        e,x,d,rhs=([col[i] for i in rows] for col in (a,b,c,[-w for w in f]))
        delta=det3(e,x,d)
        value=det3(rhs,x,d)
        square=det3(e,rhs,d)
        if value**2!=delta*square:
            return True
    return False


def modular_filter(rows,columns,prime):
    """Independently eliminate D first, then take a quadratic resultant in E."""
    degree=rows.shape[1]-1
    rem=[]
    for col in columns:
        r=np.zeros((len(rows),degree),dtype=np.int64)
        for coef in reversed(col):
            lead=r[:,-1,None]
            shift=np.roll(r,1,axis=1)
            shift[:,0]=coef%prime
            r=(shift-lead*rows[:,:degree])%prime
        rem.append(r)
    possible=np.ones(len(rows),dtype=bool)
    for i in range(degree):
        for h,k in combinations([t for t in range(degree) if t!=i],2):
            cs=[]
            for t in [h,k]:
                cs.append([(rem[2][:,i]*col[:,t]-rem[2][:,t]*col[:,i])%prime
                           for col in [rem[1],rem[0],rem[3]]])
            a,b,c=cs[0]
            d,e,f=cs[1]
            resultant=(((a*f-c*d)%prime)**2-((a*e-b*d)%prime)*((b*f-c*e)%prime))%prime
            possible &= resultant==0
    return rows[possible]


def exhaustive_checks():
    for j,d,expected in [(1,3,36131),(2,3,21),(2,4,8282)]:
        cols=original_columns(j)
        independent=independent_columns(j)
        assert independent==cols
        filtered=list(candidates(j,d))
        assert len(filtered)==expected
        assert all(exact_exclusion(p,cols) for p in filtered)
        rows=direct_box(j,d)
        assert set(map(tuple,rows.tolist()))==set(filtered)
        remaining=[]
        for prime in [101,1009,10007,65521]:
            rows=modular_filter(rows,independent,prime)
            remaining.append(len(rows))
        assert not len(rows)
        print("j",j,"degree",d,"both coefficient enumerations counted",expected,
              "polynomials; modular quadratic-resultant survivors",remaining)


def physical_example():
    root = sp.real_root(36, 3)
    scalars = [q / root for q in (2, 3, 6)]
    delta_squared = (23 + 144 * sp.sqrt(2)) / root**2
    total = sum(1 / x for x in scalars)
    size = sp.simplify(1 - 4 * total / (delta_squared + sum(scalars)**2))
    fractions = [sp.simplify(1 / (x * total)) for x in scalars]
    charges = [sp.simplify((1 / size - 1) * t) for t in fractions]
    assert sp.simplify(sp.prod(scalars) - 1) == 0 and fractions == list(triples[2])
    assert sp.simplify(size - 2 + sp.sqrt(2)) == 0
    assert sp.factor(sp.minpoly(size, A)) == A**2 - 4*A + 2
    assert charges == [sp.sqrt(2) / q for q in (4, 6, 12)]
    # Invert the model parameter relations independently.
    charge_product = sp.prod(charges)
    charge_pairs = sum(charges[i] * charges[j] for i in range(3) for j in range(i))
    discriminant = 4 * charge_product * (1 + sum(charges)) - charge_pairs**2
    assert discriminant > 0
    assert all(sp.simplify(charge_product**(one/3) / q - value) == 0
               for q, value in zip(charges, scalars))
    assert sp.simplify(discriminant / charge_product**(4*one/3) - delta_squared) == 0
    print("Three-species data (892) give A=2-sqrt(2) by both parameter maps.")


if __name__=="__main__":
    physical_example()
    matrix_inertias()
    dipole_bounds()
    exhaustive_checks()
