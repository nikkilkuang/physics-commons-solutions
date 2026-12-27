"""Local degree restrictions for an ordinarily smooth potential at an equal-spin tip."""

import math

import sympy as sp
from numpy.polynomial.legendre import Legendre, leggauss
from sympy.polys.rings import ring
from check_gravitational_collars import C as size_symbol, highest_gravity_source
from check_homogeneous_sizes import grav_polynomial

ring_jets, C, eta = ring('C,eta',sp.QQ)
indices = (0,1)


def moment_derivative(f, weight, axis):
    d = f.diff(eta)
    return weight*f-eta*d if axis == 0 else d


def matrix(func):
    return [[func(i,j) for j in indices] for i in indices]


def product(a,b):
    return matrix(lambda i,j:sum(a[i][l]*b[l][j] for l in indices))


def quadratic_curvature(n,profile):
    """Abreu coordinates; index of each series coefficient counts the input amplitudes."""
    cone=[[C,C*eta],[C*eta,C*eta**2+1-eta**2]]
    hessian=matrix(lambda i,j:moment_derivative(moment_derivative(profile,n+1,j),n,i))
    linear=product(cone,hessian)
    first=product(linear,cone)
    orbit=[cone,matrix(lambda i,j:-first[i][j]),product(linear,first)]
    ricci=[]
    scalar=[]
    for level,gram in enumerate(orbit):
        potential=[-sum(moment_derivative(gram[i][l],1+level*n,l) for l in indices)/2
                   for i in indices]
        endomorphism=matrix(lambda i,l:moment_derivative(potential[l],level*n,i))
        ricci.append(endomorphism)
        scalar.append(2*(endomorphism[0][0]+endomorphism[1][1]))

    def divergence_gradient(matrices,weight_a,functions,weight_b,level):
        result=0
        for order in range(level+1):
            A=matrices[order]
            f=functions[level-order]
            for i in indices:
                flux=sum(A[i][l]*moment_derivative(f,weight_b+(level-order)*n,l) for l in indices)
                result+=moment_derivative(flux,weight_a+weight_b-1+level*n,i)
        return result

    W=[]; raised_ricci=[]
    for level in range(3):
        det=sum(ricci[j][0][0]*ricci[level-j][1][1]-ricci[j][0][1]*ricci[level-j][1][0]
                for j in range(level+1))
        W.append(divergence_gradient(orbit,1,scalar,-1,level)/2-8*det/3)
        rows=[product(orbit[j],ricci[level-j]) for j in range(level+1)]
        raised_ricci.append(matrix(lambda i,l:sum(M[i][l] for M in rows)))
    return [divergence_gradient(orbit,1,W,-2,j)+divergence_gradient(raised_ricci,0,scalar,-1,j)
            for j in range(3)]


def gravity_obstruction():
    c,e=C.as_expr(),eta.as_expr()
    critical=c**3-10*c**2+22*c-6
    cubic=c**3-20*c**2+106*c-150
    p=grav_polynomial
    assert sp.Poly(critical,c).count_roots(sp.Rational(20,3),7)==1
    assert sp.Poly(critical,c).count_roots(7,sp.oo)==0
    assert sp.Poly(cubic,c).is_irreducible
    assert sp.Poly(cubic,c).count_roots(12,13)==1
    rows=quadratic_curvature(2,(5*eta**3-3*eta)/2)
    assert rows[0]==0
    assert sp.factor(rows[1].as_expr()-sp.legendre(3,e)*p(c,4,12)/6)==0
    coeff=sp.factor(rows[2].as_expr().coeff(e,6))
    expected=-3600*(c-1)*(92*c**4-1026*c**3+3957*c**2-6230*c+3360)
    assert sp.factor(coeff-expected)==0 and sp.gcd(coeff,cubic)==1
    fixed_complex = coeff+sp.Rational(25,8)*(9*c-9)*p(c,16,42)/6
    reduced=sp.rem(fixed_complex,cubic,c)
    assert sp.expand(reduced-16200*(28998*c**2-218527*c+348730))==0
    # An independent computation uses a highest harmonic and ordinary holomorphic
    # derivatives of the metric determinant; there is no symplectic inversion.
    direct=highest_gravity_source(2,3).subs(size_symbol,c)
    assert sp.rem(sp.Rational(25,4)*direct-fixed_complex,cubic,c)==0
    assert sp.gcd(reduced,cubic)==1
    u=sp.symbols('u',nonnegative=True)
    assert min(sp.Poly((17*c*c-128*c+108).subs(c,u+sp.Rational(20,3)),u).coeffs())>0
    for j,f in [(1,9*c*c-30*c+4),(2,critical),(3,cubic)]:
        ratio=sp.cancel(p(c,4,j*(j+1))/((c-1)*f))
        assert ratio==(32*c if j==1 else 288)
    print('The sole extra cubic-size octupole has nonzero degree-six forcing in both coordinate systems.')
    print('The fixed-complex result checked independently from the Hermitian determinant reduces to',sp.factor(reduced))


def matter_obstruction():
    c,n,j=sp.symbols('C n j')
    L=j*(j+1); high=2*j*(2*j+1); m=1-2*n
    v=c*n*n; h=c*n-L
    det=c*n*n*(c*n-j)
    Tv=(v*v-h*h)/4-det/6
    Th=-(v*v-h*h)/4-det/6
    source=sp.factor(c*m*m*Tv+(c*m-high)*Th+c*m*n*(v+h)*j*(2*j+1))
    resonance=3*(c*n*n-L)**2-c*(c+2)*n*n
    resultant=sp.resultant(12*source,resonance,c)
    divisor=-48*j**3*n**6*(j+1)**3*(j-n)*(j-n+1)
    positive=sp.cancel(resultant/divisor)
    u,w=sp.symbols('u w')
    poly=sp.Poly(positive.subs({n:u+1,j:u+w+2}),u,w)
    assert len(poly.terms())==25 and min(poly.coeffs())==39 and poly.eval({u:0,w:0})==1592
    # Check the actual weak Hessian pairing with a different computation on S^2.
    # Using the larger exact positive root keeps each test on the indicial surface.
    y,weights=leggauss(64)
    for nn,jj in [(1,3),(2,6),(3,8)]:
        l=jj*(jj+1)
        roots=sp.Poly(resonance.subs({n:nn,j:jj}),c).all_roots()
        ci=float(max(roots)); mm=1-2*nn
        Y=Legendre.basis(jj)(y); dY=Legendre.basis(jj).deriv()(y)
        test=Legendre.basis(2*jj)(y); dtest=Legendre.basis(2*jj).deriv()(y)
        G=1-y*y
        vj=ci*nn*nn*Y; hj=(ci*nn-l)*Y
        detj=vj*hj-ci*nn*nn*G*dY*dY
        vt=(vj*vj-hj*hj)/4-detj/6; ht=-(vj*vj-hj*hj)/4-detj/6
        cross=ci*mm*nn*(vj+hj)*G*dY*dtest
        paired=weights@(ci*mm*mm*test*vt+(ci*mm-2*jj*(2*jj+1))*test*ht+cross)
        def lead(idx):
            return math.comb(2*idx,idx)/2**idx
        top=float(source.subs({c:ci,n:nn,j:jj}))
        target=top*lead(jj)**2/lead(2*jj)*2/(4*jj+1)
        assert abs(paired-target)/(1+abs(target))<1e-10
    print('The divided matter resultant has 25 positive coefficients after j=n+1+w, n=1+u; minimum 39 and constant 1592. Three independent sphere stress pairings passed.')


if __name__=='__main__':
    gravity_obstruction()
    matter_obstruction()
