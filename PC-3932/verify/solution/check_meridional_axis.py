"""Check reconstruction of rotation from the curvature of the orbit metric on an axis."""
import sympy as sp

R = sp.Rational
r, p, x, y = sp.symbols("r p x y", real=True)
lam, b, acc, m, n, eps, k = sp.symbols("lambda b alpha m n epsilon k", real=True)
I = sp.I
d = sp.diff


def check_intrinsic_expansion():
    # Use the horizontal xx equation and the two scalar vertical equations
    # in the conformal chart in which x is proper length on the axis.
    K = sp.Function("K")(x)
    L = sp.Function("L")(x)  # log of the physical axis lapse
    K_nn, rotation = sp.symbols("K_nn rotation")
    Lpp = 2 * K - 3 * lam - d(L, x)**2
    z2 = -(3 * lam + 2 * K) / 6
    v2 = (4 * K - 3 * lam) / 6
    assert sp.expand(6 * z2 + Lpp + d(L, x)**2 + 6 * lam) == 0
    assert sp.expand(4 * v2 + 2 * z2 - Lpp - d(L, x)**2) == 0

    n2 = -K
    n4 = (d(K, x, 2) + 2*K**2 - K_nn) / 12
    log_h = n2*y**2 + n4*y**4
    curv = -(d(log_h, x, 2) + d(log_h, y, 2)) * (1-n2*y**2)/2
    assert sp.expand(2 * curv.expand().coeff(y, 2) - K_nn) == 0
    z = sp.log(y) + L + z2*y**2
    v = sp.log(y) - L + v2*y**2
    hess_xx = d(z,x,2) - d(log_h,x)*d(z,x)/2 + d(log_h,y)*d(z,y)/2
    sxx = 2*(K + K_nn*y**2/2-3*lam)*(1+n2*y**2) - 2*hess_xx - d(z,x)**2
    target_xx = d(v,x)**2-y**2*rotation
    diff_xx = sp.expand(sxx-target_xx)
    assert sp.simplify(diff_xx.coeff(y,0).subs(d(L,x,2),Lpp)) == 0
    obtained = sp.solve(diff_xx.coeff(y,2),rotation)[0]
    D = 12*K**2-12*lam*K-4*K_nn-d(K,x,2)-3*d(L,x)*d(K,x)
    assert sp.simplify(3*obtained-D) == 0
    print("PASS intrinsic Gauss and horizontal xx identities through the second transverse order")


def polynomials():
    fourth = acc**2*k+lam
    P = k+2*n*p-eps*p**2+2*acc*m*p**3-fourth*p**4
    Q = k-2*m*r+eps*r**2-2*acc*n*r**3-fourth*r**4
    return P,Q


def reduce_at_root(expr, P):
    # Remove P(b)=0 only after extracting numerators. The denominator of k(b)
    # stays nonzero on the open comparison set near b=0.
    numerator = sp.fraction(sp.together(expr))[0]
    return sp.rem(numerator,P.subs(p,b),k).cancel()


def check_pd_axis():
    P,Q = polynomials()
    S = r**2+b**2
    h = 1-acc*b*r
    q = Q/(h**2*S)
    w = -d(P,p).subs(p,b)/(2*S)-b*Q/S**2
    def dx(f):
        return h**2*d(f,r)
    re = -(dx(dx(q))+2*lam)/4
    im = dx(w)/2
    value = (m+I*n)*(h*(r-I*b))**3/S**3
    target_re, target_im = sp.expand_complex(value).as_real_imag()
    assert reduce_at_root(re-target_re,P) == 0
    assert reduce_at_root(im-target_im,P) == 0
    # Check orientation and elementary flatness directly from the original
    # Killing block. Y=c*(partial_sigma-b**2*partial_tau), c=-2/P'(b).
    p_slope = d(P,p).subs(p,b)
    c = -2/p_slope
    cross = c*(-Q*(p**2-b**2)-P*S)
    axial = c**2*(-Q*(p**2-b**2)**2+P*S**2)
    shift_limit = -d(cross,p).subs(p,b)/d(axial,p).subs(p,b)
    assert sp.cancel(shift_limit-w) == 0
    conicity_squared = c**2*p_slope**2/4
    assert sp.cancel(conicity_squared-1) == 0

    # The six real parameters of the ordinary-pole axis data vary freely.
    # This is the Jacobian at b=origin=0, where the first four values are
    # C=m+i*n, c0=eps, c1=-2*acc*n. The first four derivatives in the b
    # column do not affect full rank because d(Im zeta)/db=-1.
    origin = sp.symbols("origin",real=True)
    C = (m+I*n)/(1+I*acc*b**2)**3
    zeta = origin-I*b/(1+I*acc*b**2)
    zero = {b:0,origin:0}
    assert sp.simplify(d(zeta,b).subs(zero)) == -I
    vec = sp.Matrix([m,n,eps+2*acc*n*origin-lam*origin**2,
                     -2*acc*n+2*lam*origin,origin])
    jac = vec.jacobian([m,n,eps,acc,origin]).subs(zero)
    assert jac.det() == -2*n
    assert C.subs(zero)==m+I*n
    print("PASS full accelerated NUT-charged vacuum family, both complex components, period and parameter rank")


def check_direct_meridian(params):
    # Compute the Gaussian curvature from the actual 2D metric for independent
    # accelerated examples. Take derivatives before restricting to the axis.
    P,Q = polynomials()
    branch = dict(params)
    b0 = branch[b]
    k0 = sp.solve(P.subs(branch).subs(p,b0),k)[0]
    branch[k]=k0
    P,Q = P.subs(branch),Q.subs(branch)
    a0, lam0 = branch[acc],branch[lam]
    f = 1-a0*p*r
    H = (r**2+p**2)/f**2
    def second_flat(u, var, polynomial):
        return polynomial*d(u,var,2)+d(polynomial,var)*d(u,var)/2
    K = sp.factor(-(second_flat(sp.log(H),r,Q)+second_flat(sp.log(H),p,P))/(2*H))
    logH_r = d(H,r)/H
    Kss = (Q*d(K,r,2)+(d(Q,r)-Q*logH_r)*d(K,r)/2)/H
    Knn = (d(P,p)*d(K,p)+Q*logH_r*d(K,r))/(2*H)
    h = 1-a0*b0*r
    S = r**2+b0**2
    q = Q/(h**2*S)
    w = -d(P,p).subs(p,b0)/(2*S)-b0*Q/S**2
    r0 = R(5,4)
    base = {p:b0,r:r0}
    assert P.subs(p,b0)==0 and Q.subs(r,r0)>0 and d(P,p).subs(p,b0)!=0
    drift = (Q/H)*d(q,r)*d(K,r)/(2*q)
    measured = (12*K**2-12*lam0*K-4*Knn-Kss-3*drift).subs(base)/3
    expected = ((h**2*d(w,r))**2).subs(r,r0)
    assert sp.cancel(measured-expected)==0 and expected>0
    print(f"Independent Gaussian curvature test at lambda={lam0}, alpha={a0}, b={b0}: (dw/dxi)^2={expected}")


def check_edge_cases():
    C, zeta = sp.symbols("C zeta")
    u = C/(x-zeta)**3
    assert sp.factor(3*u*d(u,x,2)-4*d(u,x)**2)==0
    # The exact ordinary-axis collar from Section 14 uses q=1, w=x^2.
    trial = -lam/2+I*x
    assert sp.expand(3*trial*d(trial,x,2)-4*d(trial,x)**2)==4
    # Kerr BL, including L not set to one. Nonzero spin in a nonrotating
    # boundary frame differs by a constant from the unadjusted BL shift.
    S=r**2+b**2
    q=1-lam*r**2-2*m*r/S
    w=lam*b+2*m*b*r/S**2
    curvature_combo=-(d(q,r,2)+2*lam)/4+I*d(w,r)/2
    assert sp.cancel(curvature_combo-m/(r+I*b)**3)==0
    print("PASS Kerr axis invariant, its affine inverse cube root, and non-Kerr analytic collar defect 4")


if __name__=="__main__":
    check_intrinsic_expansion()
    check_pd_axis()
    for params in [
        {acc:0, n:0, m:R(1,4), b:R(1,3), eps:1-R(1,6)*R(1,9),lam:R(1,6)},
        {acc:R(1,7), n:R(1,8), m:R(1,4), b:R(1,3), eps:1,lam:-1},
        {acc:R(1,5), n:R(1,7), m:R(1,8), b:-R(1,4), eps:1,lam:R(1,9)}
    ]:
        check_direct_meridian(params)
    check_edge_cases()
