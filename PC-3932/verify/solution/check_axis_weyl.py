"""Transverse Weyl discriminant at an ordinary axis or a bifurcate Killing horizon."""

from functools import lru_cache
from itertools import product

import mpmath as mp
import sympy as sp

x, y = sp.symbols("x y", real=True)
R = sp.Rational
indices = range(4)


def zero(expr):
    assert sp.cancel(sp.expand(expr)) == 0


def symbolic_splitting():
    """Expand the Gauss and curl blocks in the arclength conformal coordinates."""
    K, B, l = [sp.Function(name)(x) for name in ("K", "B", "l")]
    L, Knn = sp.symbols("Lambda K_nn")
    c = (K - L) / 6
    eta4 = (K.diff(x, 2) + 2*K**2 - Knn)/12
    eta = -K*y**2 + eta4*y**4
    Hinv = 1 + K*y**2
    radius = y*(1 + c*y**2)
    a = -B
    b = -B*(c+K/2) + (B.diff(x, 2) + l.diff(x)*B.diff(x))/8
    kx, ky = a*y + b*y**3, B.diff(x)*y**2/4
    # Covariant derivatives of a meridional covector in h=exp(eta)(dx^2+dy^2).
    def nabla(i, j, ux, uy):
        v = (ux, uy)
        coord = (x, y)
        delta = int(i == j)
        return (v[j].diff(coord[i])
                - (eta.diff(coord[i])*v[j]+eta.diff(coord[j])*v[i]
                   - delta*(eta.diff(x)*ux+eta.diff(y)*uy))/2)

    # Multiply expressions by the axial radius where it occurs in a denominator.
    gauss12 = -Hinv*(nabla(0, 1, radius.diff(x), radius.diff(y))+radius*kx*ky)
    gauss_gap = ((K+Knn*y**2/2)*radius
                 + Hinv*(nabla(0, 0, radius.diff(x),radius.diff(y))+radius*kx**2))
    curl12 = Hinv*(radius*nabla(1, 1, kx, ky)+2*radius.diff(y)*ky)
    curl_gap = Hinv*(radius*(-2*nabla(0, 1, kx, ky)+nabla(1, 0, kx, ky))
                     -radius.diff(x)*ky-radius.diff(y)*kx)
    def coeff(expr, n):
        return sp.expand(expr).coeff(y, n)
    zero(coeff(gauss12, 2)+K.diff(x))
    zero(coeff(curl12, 2)-B.diff(x))
    for gap in (gauss_gap, curl_gap):
        zero(coeff(gap, 1))
    horizontal_identity = 3*K**2-L*K-3*B**2-K.diff(x,2)/4-3*l.diff(x)*K.diff(x)/4
    zero(coeff(gauss_gap, 3).subs(Knn, horizontal_identity)
         - (K.diff(x,2)-l.diff(x)*K.diff(x))/4)
    zero(coeff(curl_gap, 3)+(B.diff(x,2)-l.diff(x)*B.diff(x))/4)

    u, v, w = sp.symbols("u v w")
    block = sp.Matrix([[u, w, 0], [w, v, 0], [0, 0, -u-v]])
    factored = ((u-v)**2+4*w**2)*((2*u+v)*(u+2*v)-w**2)**2
    zero(sp.trace(block**2)**3/2-3*sp.trace(block**3)**2-factored)
    E = sp.Function("E")(x)
    obs = 3*E*E.diff(x, 2)-4*E.diff(x)**2
    Y = 6*E**2
    zero(6*Y*Y.diff(x,2)-7*Y.diff(x)**2-144*E**2*obs)
    Z = sp.Function("Z")(x)
    zero((E**2*obs**2).subs(E,Z/2).doit()
         - Z**2*(3*Z*Z.diff(x,2)-4*Z.diff(x)**2)**2/64)
    print("PASS Gauss and curl splitting for arbitrary axis profiles, trace discriminant and affine-null invariant")


def taylor_x(expr, degree):
    return sum(expr.diff(x, j).subs(x, 0)*x**j/sp.factorial(j) for j in range(degree+1))


def regular_metric(q, w, lam):
    """Cartesian four-metric jet from (18)-(20), before any curvature contractions."""
    t, u, v = sp.symbols("t u v", real=True)
    h0 = taylor_x(1/q, 4)
    n0p = taylor_x(-q.diff(x)*h0, 3)
    b = -lam*h0
    v2 = taylor_x(-n0p.diff(x)/4-b/2, 2)
    n2 = taylor_x(3*b/2-h0.diff(x,2)*q/4, 2)
    c = taylor_x(3*b**2/4-b.diff(x,2)/8, 0)
    v4 = taylor_x((-v2.diff(x,2)-b.diff(x)*n0p-4*b*v2-4*c+2*b**2-h0**2*w.diff(x)**2)/16, 0)
    n4 = taylor_x((4*c-4*v4-n0p*v2.diff(x)-2*v2**2+h0**2*w.diff(x)**2/2-n2.diff(x,2))/12,0)
    w2 = taylor_x(-(w.diff(x,2)+2*n0p*w.diff(x))/8, 1)
    rho2 = u**2+v**2
    lapse2 = q+taylor_x(q*(b-v2),2)*rho2+taylor_x(q*(c-b*v2-v4+v2**2/2),0)*rho2**2
    s2 = taylor_x(h0*(b+v2),2)
    s4 = taylor_x(h0*(c+b*v2+v4+v2**2/2),0)
    S = h0+s2*rho2+s4*rho2**2
    H = h0+taylor_x(h0*n2,2)*rho2+taylor_x(h0*(n4+n2**2/2),0)*rho2**2
    diff = sp.cancel((H-S)/rho2)
    shift = w+w2*rho2
    metric = sp.diag(-lapse2+rho2*S*shift**2,H,S+diff*u**2,S+diff*v**2)
    metric[0,2]=metric[2,0]=S*shift*v
    metric[0,3]=metric[3,0]=-S*shift*u
    metric[2,3]=metric[3,2]=diff*u*v
    return (t,x,u,v),metric


def curvature_input(coords, metric, fixed, variable):
    # Evaluate first and second coordinate derivatives directly. Only nonzero
    # quantities enter the routine computing the Christoffel symbols below.
    targets = []
    fields = []
    for i in indices:
        for j in range(i,4):
            if metric[i,j] == 0:
                continue
            for deriv in [()]+[(k,) for k in indices]+[(k,l) for k in indices for l in range(k,4)]:
                val = sp.diff(metric[i,j],*(coords[k] for k in deriv)).subs(fixed) if deriv else metric[i,j].subs(fixed)
                if val != 0:
                    targets.append((i,j,deriv))
                    fields.append(val)
    evaluate = sp.lambdify(variable,fields,"mpmath",cse=True)
    def jet(value):
        data = {}
        for (i,j,deriv), val in zip(targets,evaluate(value)):
            for a,b in {(i,j),(j,i)}:
                data[a,b,*deriv]=data[a,b,*reversed(deriv)]=mp.mpf(val)
        return data
    return jet


def physical_weyl(data):
    def g(*idx):
        return data.get(idx,0)
    metric = mp.matrix([[g(i,j) for j in indices] for i in indices])
    inverse = metric**-1
    @lru_cache(None)
    def first(i,j,k):
        return (g(i,j,k)+g(i,k,j)-g(j,k,i))/2
    @lru_cache(None)
    def contracted(a,b,c,d):
        return sum(first(k,a,b)*inverse[k,l]*first(l,c,d)
                   for k,l in product(indices,repeat=2) if inverse[k,l])
    @lru_cache(None)
    def riemann(a,b,c,d):
        return ((g(a,d,b,c)+g(b,c,a,d)-g(a,c,b,d)-g(b,d,a,c))/2
                +contracted(a,d,b,c)-contracted(a,c,b,d))
    height = g(3,3)
    shift = -g(0,3)/height
    lapse = mp.sqrt(-g(0,0)+g(0,3)**2/height)
    frame = [{0:1/lapse,3:shift/lapse},{1:1/mp.sqrt(g(1,1))},
             {2:1/mp.sqrt(g(2,2))},{3:1/mp.sqrt(height)}]
    @lru_cache(None)
    def rm(i,j,k,l):
        return sum(va*vb*vc*vd*riemann(a,b,c,d)
                   for a,va in frame[i].items() for b,vb in frame[j].items()
                   for c,vc in frame[k].items() for d,vd in frame[l].items())
    sign = (-1,1,1,1)
    rc = [[sum(sign[a]*rm(a,i,a,j) for a in indices) for j in indices] for i in indices]
    scalar = sum(sign[i]*rc[i][i] for i in indices)
    def flat(i,j):
        return sign[i] if i==j else 0
    def schouten(i,j):
        return (rc[i][j]-scalar*flat(i,j)/6)/2
    def weyl(i,j,k,l):
        return (rm(i,j,k,l)-flat(i,k)*schouten(j,l)+flat(i,l)*schouten(j,k)
                +flat(j,k)*schouten(i,l)-flat(j,l)*schouten(i,k))
    pairs = [(2,3),(3,1),(1,2)]
    Q = mp.matrix([[weyl(i,0,j,0)-1j*weyl(*pairs[i-1],j,0)
                    for j in (1,2,3)] for i in (1,2,3)])
    assert max(abs(Q[i,j]-Q[j,i]) for i,j in product(range(3),repeat=2))<mp.mpf("1e-50")
    assert abs(sum(Q[i,i] for i in range(3)))<mp.mpf("1e-50")
    def trace(matrix):
        return sum(matrix[k,k] for k in range(3))
    return trace(Q**2)**3/2-3*trace(Q**3)**2, Q


def as_mp(expr):
    real,imag=sp.expand_complex(expr).as_real_imag()
    return mp.mpc(str(real.evalf(65)),str(imag.evalf(65)))


def direct_axis(q,w,lam,label):
    coords,metric=regular_metric(q,w,lam)
    _,_,u,v=coords
    jet=curvature_input(coords,metric,{x:0,v:0},u)
    E=-(q.diff(x,2)+2*lam)/4+sp.I*w.diff(x)/2
    O=3*E*E.diff(x,2)-4*E.diff(x)**2
    target=as_mp((9*E**2*O**2/16).subs(x,0))
    assert target != 0
    on_axis,Q0=physical_weyl(jet(0))
    assert abs(on_axis)<mp.mpf("1e-55") and abs(Q0[2,2]-as_mp(E.subs(x,0)))<mp.mpf("1e-55")
    errors=[]
    for scale in ("1e-2","1e-4","1e-6"):
        radial=mp.mpf(scale)
        disc,_=physical_weyl(jet(radial))
        errors.append(abs(disc/(radial**4*target)-1))
    assert errors[-1]<mp.mpf("1e-9") and errors[-1]<errors[1]/1000<errors[0]/10**6
    print(label,"Cartesian 4D axis coefficient",mp.nstr(target,14),
          "relative residual at 1e-6",mp.nstr(errors[-1],5))

    # Double continuation acts on an actual Killing-plane block. Test it
    # directly at a nonzero distance, before taking a near-horizon limit.
    phi=sp.symbols("phi",real=True)
    cylindrical=sp.diag(metric[0,0],metric[1,1],metric[2,2],u**2*metric[3,3]).subs(v,0)
    cylindrical[0,3]=cylindrical[3,0]=u*metric[0,3].subs(v,0)
    dual=sp.diag(-cylindrical[3,3],cylindrical[1,1],cylindrical[2,2],-cylindrical[0,0])
    dual[0,3]=dual[3,0]=-cylindrical[0,3]
    djet=curvature_input((coords[0],x,u,phi),dual,{x:0},u)
    radial=mp.mpf("0.013")
    disc,_=physical_weyl(jet(radial))
    swapped,_=physical_weyl(djet(radial))
    assert min(abs(disc-swapped),abs(disc-mp.conj(swapped)))<mp.mpf("1e-48")
    print("PASS physical Weyl discriminant of exchanged horizon block",label)


def exact_kerr():
    t,r,p,phi=coords=sp.symbols("t r p phi", real=True)
    for lam in (R(-1,3),R(1,20)):
        a,m=R(1,4),R(2,5)
        xi=1+lam*a**2
        sigma=r**2+a**2*p**2
        radial=(r**2+a**2)*(1-lam*r**2)-2*m*r
        angular=(1-p**2)*(1+lam*a**2*p**2)
        metric=sp.diag((-radial+a**2*angular)/sigma,sigma/radial,sigma/angular,
                       ((r**2+a**2)**2*angular-radial*a**2*(1-p**2)**2)/(sigma*xi**2))
        metric[0,3]=metric[3,0]=a*(radial*(1-p**2)-(r**2+a**2)*angular)/(sigma*xi)
        jet=curvature_input(coords,metric,{r:R(5,4)},p)
        for value in ("0.37","0.999999"):
            disc,Q=physical_weyl(jet(mp.mpf(value)))
            assert abs(disc)<mp.mpf("1e-50") and abs(Q[2,2])>mp.mpf("0.01")
        print("PASS four-dimensional Kerr Weyl degeneracy, generic latitude and polar cap, lambda =",lam)


if __name__=="__main__":
    symbolic_splitting()
    with mp.workdps(75):
        direct_axis(sp.Integer(1),x**2,R(1,6),"local dS germ")
        direct_axis(2+x/3-x**2/2+x**3/5-x**4/7,
                    R(1,7)+x/2+2*x**2/3-x**3/4,-1,"unequal lapse and spin jets in AdS")
        exact_kerr()
