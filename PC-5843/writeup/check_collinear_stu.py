"""Exact finite-order STU electric collinearity obstructions on homogeneous cuts."""
from types import SimpleNamespace

import mpmath as mp
import sympy as sp

from check_hopf_stu import gravitational_quartic
from stu_quadratic_exact import full_rows


n, v, k = sp.symbols("n v k")
a, b = sp.symbols("a b")
t, j = sp.symbols("t j")
r, mu, nu = sp.symbols("r mu nu")
L = n**2 + v
L2 = 4*L - 2*k
alpha, beta = sp.symbols("alpha beta")
H, s_h, b_h = sp.symbols("H s_h b_h")
ds = SimpleNamespace(one=sp.S.One, zero=sp.S.Zero)


def first_order():
    total = 2*a+b
    s = a+2*b
    x = a+b
    c = 2*(a-total/3)
    scalar = -8*total
    shape = 3-8*total
    D = 3*n+2-v
    B = -3*v**2-4*n**2*v-n**2
    M = v**2-n**2*shape/3
    E = scalar*B-3*D*(M-4*n**2*c)
    G = 3*(scalar*gravitational_quartic(v,L,0,shape)-144*scalar*c*c*L**2+48*c*c*B*D)
    F1 = (8*s-3)*n*n+3*(1-2*s)**2
    F2 = 8*x*x*(x*n+b)**2-b*(2*x*n+b)*(2*x*n+x+b)
    resultant = sp.resultant(E,G,v)
    ratio = sp.cancel(resultant/(n**6*(n+1)**2*a**3*total*F1*F2))
    assert ratio == -1981355655168
    # Verify the actual common roots as well as the eliminated curves.
    order = (1+3*t*t)/(4*t)
    s1 = 3*(1-t*t)/8
    one = {n:order, v:-t*order, a:(2*H-s1)/3, b:(2*s1-H)/3}
    x2 = t*(2*n+t)*(2*n+t+1)/(8*(n+t)**2)
    two = {v:n*(2*t-1)+t*(t-1), a:(1-t)*x2, b:t*x2}
    for sub in (one,two):
        assert all(sp.factor(row.subs(sub,simultaneous=True))==0 for row in (E,G))
    assert sp.factor((x2/t).diff(n)+((1-2*t)*n-t**2)/(4*(n+t)**3))==0
    print("The full cubic/quartic resultant factors exactly; both parametrized common roots pass.")


def augmented(rows):
    matrix,target=sp.linear_eq_to_matrix(rows,(alpha,beta))
    return matrix.row_join(-target)


# For a=x(1+u x^n Y+...) and H=x^2(1+h x^n Y+...) in moment coordinates.
# The horizon total H used in the parameter substitutions is a separate quantity.
u = -L
h = n-v
P = (n+2)*h-2*u
s1 = -((n+1)*(n+2)-L)*h-r*u
d1 = -r*n*P/4

def quadratic_matrix():
    """Compatibility, traced Maxwell and curvature at order 2n in (Y^2)_{L2}."""
    P2 = (2*n+2)*beta-2*alpha-u*P
    s2 = -((2*n+1)*(2*n+2)-L2)*beta-L2*h*h/2-u*s1-r*alpha
    d2 = -n*r*P2/2-n*P*s1/4+(v-k)*P**2/4
    closure = (2*n*(2*n+1)-L2)*alpha+L2*beta-L2*(h*h-u*h)
    mlx = ((2*n-1)*2*n-L2)*s2+2*n*(n-1)*s1*h-2*n*r*beta-mu*(d2+u*d1)
    div = ((2*n-1)*((L-k-n*(n-1))*P*s1+2*n*r*P2+r*n*P*h)
           -L2*r*(P2+s2)-(2*L-k)*s1*(s1+P))
    grv = div-2*nu*(((2*n-2)*(2*n-1)-L2)*d2+(2*n-1)*(n-2)*h*d1)
    return augmented((closure,mlx,grv))


def slope_matrix():
    """Coefficient of the radial slope times the first angular amplitude."""
    Pnext = (n+3)*beta-2*alpha-3*u
    snext = -((n+2)*(n+3)-L)*beta-L*h+6*u-r*alpha
    dnext = -((n+1)*r*Pnext+3*s1)/4
    closure = ((n+1)*(n+2)-L)*alpha+L*beta-L*(2*h-u)
    mlx = (n*(n+1)-L)*snext+(n*n-1)*s1-(n+1)*r*beta
    mlx -= mu*(dnext-3*r*u/4)+s_h/H*(s1+r*u)
    div = n*(r*((n+1)*Pnext+n*P)-3*(n-1)*s1+3*r*h)-L*r*(Pnext+snext)+3*L*s1
    grv = div-2*nu*((n*(n-1)-L)*dnext+n*(n-2)*d1+3*n*r*h/4)
    grv += 3*b_h/s_h*((n*(n-1)-L)*s1-n*r*h)
    return augmented((closure,mlx,grv))


def det_at(matrix,sub):
    specialized=matrix.applyfunc(lambda x:sp.factor(x.subs(sub,simultaneous=True)))
    return sp.factor(specialized.det(method="domain-ge"))


def branch_one(total):
    order=(1+3*t*t)/(4*t)
    s=3*(1-t*t)/8
    return {n:order,v:-t*order,r:-8*total,mu:4*(total+s)/(3*total),
            nu:2*(total+s)/(3*s),H:total,s_h:s,b_h:(2*s-total)/3}


def branch_two():
    x=t*(2*n+t)*(2*n+t+1)/(8*(n+t)**2)
    return {v:n*(2*t-1)+t*(t-1),r:-8*x*(2-t),mu:4/(2-t),nu:2/(1+t),
            H:x*(2-t),s_h:x*(1+t),b_h:x*t}


def slope_checks():
    mat=slope_matrix()
    first=det_at(mat,branch_one(H))
    positive=(H**2*(t+1)**3*(3*t*t+1)**4*(3*t*t+2*t+1)
              *(8*H+15*t*t+18*t+3)/(144*t**7*(t-1)))
    assert sp.factor(first-positive)==0
    second=det_at(mat,branch_two())
    factor=(-n**2*t*(2*n+t)**2*(t-2)**2*(2*n+t+1)**2/((n+t)**4*(t+1)))
    high=sp.cancel(second/factor)
    m,y=sp.symbols('m y')
    coeff=sp.Poly(sp.cancel(high.subs({n:m+1,t:y/(2*(1+y))})*(2*(1+y))**6),m,y)
    assert len(coeff.terms())==42 and min(coeff.coeffs())==512
    assert sp.factor(high.subs(t,sp.Rational(1,2)))!=0
    print("The slope matrices are nonsingular; the second sign certificate has 42 "
          "positive coefficients, minimum 512.")


def positive_on_positive_ray(polynomial,var):
    poly=sp.Poly(polynomial,var)
    coeffs=poly.all_coeffs()
    return all(x>=0 for x in coeffs) and any(x>0 for x in coeffs)


def check_root_certificate(resultant,var,factors,degree,prime,residue_set):
    linear=sp.prod(f**power for f,power in factors)
    quotient=sp.cancel(resultant/linear)
    residual=sp.Poly(quotient,var).primitive()[1]
    if residual.LC()<0: residual=-residual
    assert residual.degree()==degree
    residues={int(residual.eval(i))%prime for i in range(prime)}
    assert residues==residue_set or residues=={(-i)%prime for i in residue_set}
    assert 0 not in residues
    print("Residual degree",degree,"has no integer root modulo",prime,
          "with attained residues",sorted(residues))


def angular_checks():
    mat=quadratic_matrix()
    highest=sp.Poly(mat.det(method='domain-ge'),k)
    assert highest.degree()==5
    assert sp.factor(highest.LC()+8*n*n*nu*(3*n+2-v)**2)==0
    # On the first curve n=1, j>=1, A=2/(3j(j+1)).
    JJ=j*(j+1)
    sub={n:1,v:-sp.Rational(1,3),k:sp.Rational(2,3)/(j+1)}
    total=(1-sp.Rational(2,3)/JJ)/4
    s=sp.Rational(1,3)
    sub.update({r:-8*total,mu:4*(total+s)/(3*total),nu:2*(total+s)/(3*s)})
    first_sphere=det_at(mat,sub)
    for factor,exp in sp.factor_list(sp.numer(first_sphere))[1]:
        assert factor.subs(j,1)!=0
        assert (positive_on_positive_ray(factor.subs(j,j+1),j)
                or positive_on_positive_ray(-factor.subs(j,j+1),j))
    # For flat surface frequencies the maximum Fourier frequency in Y^2
    # has eigenvalue 4L, hence k=0 even on a nontrivial flat quotient.
    sub=branch_one(sp.Rational(1,4));sub[k]=0
    first_flat=det_at(mat,sub)
    for factor,exp in sp.factor_list(sp.numer(first_flat))[1]:
        assert factor.subs(t,sp.Rational(1,3))!=0
        f=sp.cancel(factor.subs(t,t/(3*(1+t)))*(3*(1+t))**sp.degree(factor,t))
        assert positive_on_positive_ray(f,t) or positive_on_positive_ray(-f,t)
    print("First-curve sphere at order one and first-curve flat surfaces at every order pass exact unit-interval signs.")
    # Remove the known nonzero row factors only. The remaining polynomial
    # is used in both eliminations, so that all source code defines the certificate.
    second=branch_two()
    x=-second[r]/(8*(2-t))
    A=1-4*x*(2-t)
    ell=(n+t)*(n+t-1)
    mask=-4*(t-2)**2*(2*n+t+1)**2*n**2/((n+t)**6*(t+1))
    det_flat=det_at(mat,second|{k:0})
    pol_flat=sp.cancel(det_flat/mask)
    eq=sp.factor(A).as_numer_denom()[0]
    resultant=sp.resultant(eq,pol_flat,t)
    check_root_certificate(resultant,n,[(n,27),(n+1,5),(n+2,2)],10,5,{1,3})
    sub={sym:expr.subs(n,1) for sym,expr in second.items()}
    sub.update({n:1,k:ell.subs(n,1)/(j+1)})
    det_sph=det_at(mat,sub)
    pol_sph=sp.factor(det_sph/mask.subs(n,1)).as_numer_denom()[0]
    eq=sp.factor((A*JJ-ell).subs(n,1)).as_numer_denom()[0]
    resultant=sp.resultant(eq,pol_sph,t)
    check_root_certificate(resultant,j,[(j,3),(j-1,4),(j+1,18),(j-2,1),(j+2,1)],
                           25,11,{1,3,4,7,8,9})
    assert sp.Poly(sp.gcd(eq.subs(j,1),pol_sph.subs(j,1)),t).monic().as_expr()==t+2
    assert sp.Poly(sp.gcd(eq.subs(j,2),pol_sph.subs(j,2)),t).monic().as_expr()==t+3


def independent_stress_identity():
    # Work in two real toric logarithms, with a non-diagonal Hessian Kähler
    # metric. Calculate the differentiated density before comparing adjoints.
    y,z=sp.symbols("y z",positive=True)
    derivatives=[lambda f:y*sp.diff(f,y),lambda f:z*sp.diff(f,z)]
    def hessian(f):
        return sp.Matrix(2,2,lambda i,j:sp.factor(derivatives[i](derivatives[j](f))))
    metric=hessian(y+z+y*z/5)
    volume=sp.factor(metric.det())
    inv=metric.inv().applyfunc(sp.factor)
    ricci=(-inv*hessian(sp.log(volume))/2).applyfunc(sp.factor)
    scalar=sp.factor(2*ricci.trace())
    determinant=sp.factor(ricci.det())
    shift=sp.Rational(5,7)
    mag=ricci+shift*sp.eye(2)
    half=mag.trace()/2
    stress=(half*(mag-half*sp.eye(2))-mag.det()*sp.eye(2)/6).applyfunc(sp.factor)
    density=(volume*stress*inv).applyfunc(sp.factor)
    direct=sp.factor(sum(derivatives[i](derivatives[j](density[i,j]))
                         for i in range(2) for j in range(2))/volume)
    flux=(volume*ricci*inv*sp.Matrix([derivative(scalar) for derivative in derivatives])).applyfunc(sp.factor)
    div=sp.factor(sum(derivatives[i](flux[i]) for i in range(2))/volume)
    simplified=div/4-(inv*hessian(determinant)).trace()/6+shift*(inv*hessian(scalar)).trace()/6
    assert sp.factor(direct-simplified)==0
    assert direct.subs({y:2,z:3})==sp.Rational(1067599,437500000)
    print("Independent non-diagonal Kähler density gives the exact shifted stress "
          "identity and nonzero value 1067599/437500000.")


def independent_nonlinear_control():
    a,b=sp.Rational(1,27),sp.Rational(4,27)
    total=2*a+b
    A=1-4*total; scalar=-8*total; c=2*(a-total/3)
    ell=6*A; ell2=20*A
    p=-c*(6-ell)/scalar
    raw=sp.Matrix(full_rows(1,2,[sp.S.One,p,p],[alpha,beta,beta],
                            domain=ds,spin=A,centered=[c,c,-2*c]))
    assert raw[:2,:]==sp.zeros(2,3)
    solution=sp.solve([raw[2,0],raw[2,1]],(alpha,beta),dict=True)[0]
    assert solution=={alpha:sp.Rational(1990,1099),beta:sp.Rational(3712,29673)}
    U_squared=2**4+(2-ell)**2-2*A*4*4
    rank=(6-ell2)*(beta+c/scalar*((12-ell2)*alpha-U_squared/2))
    assert sp.factor(rank.subs(solution))==sp.Rational(571540,267057)
    sub={n:1,v:ell-1,k:2*A,r:scalar,mu:4*(a+b)/total,nu:2*(a+b)/(a+2*b)}
    determinant=det_at(quadratic_matrix(),sub)
    assert determinant==-sp.Rational(275415040,4782969)
    print("In independent fixed-complex coordinates the unrestricted quadratic "
          "solution gives a nonzero rank residual 571540/267057; in moment coordinates "
          "the augmented determinant is -275415040/4782969.")


def hyperbolic_mean_check():
    mp.mp.dps=65
    worst=mp.mpf(0)
    for value in (mp.mpf("0.09"),mp.mpf("0.25"),mp.mpf("2")):
        a=(1+mp.sqrt(1-4*value))/2
        for theta in (mp.mpf("0.75"),mp.mpf("1.4")):
            z=mp.sin(theta)**2
            # Positive recurrence and a geometric tail majorant for these z.
            term=mp.mpf(1);total=term
            for h in range(20000):
                term*=z*(h*(h+1)+value)/(h+1)**2
                total+=term
                if h>4 and term/(1-z)<mp.mpf('1e-55'):break
            else:raise AssertionError("tail")
            exact=mp.hyp2f1(a,1-a,1,z)
            worst=max(worst,abs(exact-total))
    assert worst<mp.mpf('1e-55')
    print("Six complementary- or principal-series spherical mean checks, absolute discrepancy",
          mp.nstr(worst,8))


if __name__=='__main__':
    first_order()
    slope_checks()
    angular_checks()
    independent_stress_identity()
    independent_nonlinear_control()
    hyperbolic_mean_check()
