"""Independent metric, two-form and Gaussian-tube tests for conical rod work."""
from itertools import combinations

import mpmath as mp

from check_ring_mean import data


def charges(m, n, lam, scale):
    lh, ld, jr, jp, k, wr, wp, cone = data(m, n, lam, scale)
    f = 1-lam*m-lam*n+m*n
    p = m-lam*n+m*n-lam*m*m
    x = m+lam*n-m*n-lam*m*m
    mass = 3*mp.pi*scale**2*lam*(m+n)*(1-m)*f/(2*(1-lam)*(1-m*n)*p)
    area = (16*mp.pi**2*scale**3*(m+n)*(1-m)*x/((1-lam)*(1+m)*(1-m*n)**mp.mpf('1.5'))
            *mp.sqrt(2*lam*(1+lam)*(1-n)/(f*p)))
    return mp.matrix([1/k, wr/k, wp/k, cone, mass, jr, jp, area, 2*mp.pi*ld/(k*cone)])


def cht_metric(x, y, m, n, b, L, *, root=mp.sqrt, column=mp.matrix):
    # Original metric (3.1)-(3.4), in the slot order t,ring,polar.
    f = 1-b*m-b*n+m*n
    p = m-b*n+m*n-b*m*m
    xi = m+b*n-m*n-b*m*m
    def G(v):
        return (1-v*v)*(1+m*v)*(1+n*v)
    def H(v,w):
        return (f*p+n*(b-m)*(1+b)*f+n*p*xi*(v*w)**2
                +n*(m+n)*(b-m)*(1-b*m)*(1-b*m*(v*w)**2)
                +b*(m+n)*(1-b*m-n*(b-m)*v*w)*((1-b*m)*v+n*(b-m)*w))
    def F(v,w):
        q = p+n*(b-m)*(1+n)
        first = m*(1-b*b)*q*q-(m+n)*(1-b*m)*(1+n*w)*(p*xi-b*m*(b-m)*q)
        second = ((b-m)*(1-b*m)*(b*(m+n)**2*(1-b*m)+q*(m+n-m*n*v)*v)
                  +(p*xi+b*m*f*(f-1)*(f-p+xi))*(1+(m+n)*v)*v*v
                  +m*n*f*(p*xi-b*m*(m+n)*(b-m)*(1-b*m))*v**4)
        return 2*L**2*(G(v)*(w*w-1)*first+n*G(w)*second)/(m*n*(1-m*n)*f*(v-w)**2)
    J = (2*L**2*(m+n)*root(n*(b-m)*(1-b*m))*(1-x*x)*(1-y*y)/((1-m*n)*f*(x-y))
         *(f*p+n*(b-m)*(1+b)*f-n*p*xi*x*y+n*(m+n)*(b-m)*(1-b*m)*(1+b*x+b*y+b*m*x*y)))
    h, rev = H(x,y), H(y,x)
    wr = (L*(m+n)*(1+y)/rev*root(2*b*(b-m)*(1+b)*(1-b*m)*f*xi/((1-b)*(1-m*n)*p))
          *(f*(1+n*x*x*y)+n*(1-m)*(1+b*x-x*y*(x+b))))
    wp = L*(m+n)*(1-x*x)*y/rev*root(2*n*b*(1-b*b)*f*p*xi/(1-m*n))
    time_row = column([1,-wr,-wp])
    orbit = -rev/h*time_row*time_row.T
    orbit[1,1] -= F(x,y)/rev
    orbit[1,2] -= J/rev
    orbit[2,1] -= J/rev
    orbit[2,2] += F(y,x)/rev
    meridional = 2*L**2*(1-m)**2*(1-n)*h/((1-b)*(1-m*n)*f*p*(x-y)**2)
    return orbit, meridional, G(x), G(y)


def axis_density(y,m,n,b,L):
    orbit, meridional, _, gy = cht_metric(1,y,m,n,b,L)
    return mp.sqrt(mp.det(orbit[:2,:2])*meridional/gy)


def corner_check(point):
    m,n,_,L = point
    a, br, bp, cone = list(charges(*point))[:4]
    boost = mp.matrix([a,br,bp])
    eps = mp.mpf('1e-17')
    worst_ratio = worst_det = mp.mpf(0)
    for axis, corner in ((1,'nut'),(1,'horizon'),(-1,'horizon')):
        for dx,dy in ((eps,eps),(eps**2,eps),(eps,eps**2)):
            x = axis*(1-dx)
            y = -1-dy if corner=='nut' else -1/m+dy
            orbit, mer, gx, gy = cht_metric(x,y,*point)
            coeff = cone**2 if axis==1 else 1
            tested = orbit[2,2]*gx/(4*dx**2*mer*coeff)
            worst_ratio = max(worst_ratio, abs(tested-1))
            if corner=='nut':
                tested = -orbit[1,1]*gy/(4*dy**2*mer)
            else:
                tested = (boost.T*orbit*boost)[0]*gy/(4*dy**2*mer)
            worst_ratio = max(worst_ratio, abs(tested-1))
            rho2 = -4*L**4*gx*gy/((1-m*n)**2*(x-y)**4)
            worst_det = max(worst_det, abs(mp.det(orbit)/(-rho2)-1))
    return worst_ratio,worst_det


def check_cht():
    mp.mp.dps = 78
    t = mp.mpf('.94583367088773')
    # q/p=2 gives 1/u+u=2(1+t)/sqrt(t).
    z = (1+t)/mp.sqrt(t)
    u = 1/(z+mp.sqrt(z*z-1))
    points = [(u,u*t,2*u/(1+u*u),mp.mpf(1))]
    for point in (('.26','.085','.35','1.2'),('.26','.085','.62','.7'),
                  ('.73','.7298','.91','1.4')):
        points.append(tuple(map(mp.mpf,point)))

    max_first = max_wedge = max_metric = max_response = mp.mpf(0)
    nodes, weights = mp.gauss_quadrature(88, 'legendre')
    max_corner = max_det = mp.mpf(0)
    for point_id, point in enumerate(points):
        a, br, bp, C, M, jr, jp, area, V = charges(*point)
        # Symmetric differences of the original unsquared observables.
        D = mp.matrix(9,4)
        with mp.workdps(140):
            step = mp.mpf('1e-42')
            for j in range(4):
                plus, minus = list(point), list(point)
                plus[j] += step
                minus[j] -= step
                D[:,j] = (charges(*plus)-charges(*minus))/(2*step)
        for i in range(4):
            terms = (D[7,i]/(8*mp.pi),-a*D[4,i],br*D[5,i],bp*D[6,i],-V*D[3,i]/4)
            max_first = max(max_first,abs(sum(terms))/sum(map(abs,terms)))
        for i,j in combinations(range(4),2):
            def wedge(f,g):
                return D[f,i]*D[g,j]-D[f,j]*D[g,i]
            terms = (wedge(4,0),-wedge(5,1),-wedge(6,2),-wedge(8,3)/4)
            max_wedge = max(max_wedge,abs(sum(terms))/sum(map(abs,terms)))
        tangent = mp.lu_solve(D[:4,:], mp.matrix([0,0,0,1]))
        slope = (D[4:5,:]*tangent)[0]
        max_response = max(max_response, abs(slope/(-3*V/(4*a))-1))
        if point_id == 0:
            physical_response = slope*C/M
        corner, det = corner_check(point)
        max_corner, max_det = max(max_corner,corner),max(max_det,det)
        m = point[0]
        center, radius = -(1/m+1)/2, (1/m-1)/2
        integral = radius*sum(w*axis_density(center+radius*s,*point) for s,w in zip(nodes,weights))
        max_metric = max(max_metric, abs(2*mp.pi*a*integral/V-1))
    residuals = (max_first,max_wedge,max_metric,max_response)
    assert max(residuals) < mp.mpf('1e-60'), [mp.nstr(v,7) for v in residuals]
    print("Four rings, four first-law columns, six flux pairs and integrated original-metric axis volumes")
    print("Maximum relative residuals, first law, reciprocity, volume and fixed-intensive response:",
          *(mp.nstr(v,7) for v in (max_first,max_wedge,max_metric,max_response)))
    print("Fixed-intensive logarithmic mass response at the midpoint shape:", mp.nstr(physical_response,15))
    assert max_corner < mp.mpf('1e-9') and max_det < mp.mpf('1e-34'), (max_corner,max_det)
    print("Anisotropic approaches to all three corners: maximum normal-ratio and Gram-determinant errors",
          mp.nstr(max_corner,8),mp.nstr(max_det,8))


def trace(m):
    return sum(m[i,i] for i in range(m.rows))


def check_tube():
    # Differentiate the Einstein-Hilbert potential itself in Gaussian normal
    # gauge. The normal connection, transverse volume and cone angle all vary.
    mp.mp.dps = 55
    flat = mp.diag([-1,1,1])
    def sigma(r,p,q):
        A = mp.matrix([[1+p,r*r/4, 0],[q,2+q/2, p],[r*r,-q,1+p/3]])
        return A.T*flat*A + r*r*mp.diag([p,1,q])

    def cone(p,q):
        return 1+p/4-q/3

    def gamma(r,p,q):
        rad2 = r*r*(cone(p,q)+r*r*(1-q))**2
        conn = mp.matrix([1,1+p-r*r,q+2*r*r,1+p*q])
        result = rad2*conn*conn.T
        result[1:,1:] += sigma(r,p,q)
        return result

    def potential(r,p,q,slot):
        g = gamma(r,p,q)
        inv = g**-1
        args = [r,p,q]
        def derivative(j):
            return mp.matrix([[mp.diff(lambda v: gamma(*(args[:j]+[v]+args[j+1:]))[a,b],args[j])
                               for b in range(4)] for a in range(4)])
        dr, h = derivative(0), derivative(slot)
        def contracted(rad):
            def h_entry(s,i,j):
                return mp.diff(lambda v: gamma(rad,v,q)[i,j],p) if s==1 else mp.diff(
                    lambda v: gamma(rad,p,v)[i,j],q)
            return trace(gamma(rad,p,q)**-1*mp.matrix([[h_entry(slot,i,j) for j in range(4)]
                                                       for i in range(4)]))
        return -mp.sqrt(-mp.det(g))*(trace(inv*dr*inv*h)/2+mp.diff(contracted,r))

    p,q = mp.mpf('.12'),mp.mpf('-.09')
    def volume(p,q):
        return mp.sqrt(-mp.det(sigma(0,p,q)))
    target = 2*(mp.diff(lambda v:cone(v,q),p)*mp.diff(lambda v:volume(p,v),q)
                -mp.diff(lambda v:cone(p,v),q)*mp.diff(lambda v:volume(v,q),p))
    errors = []
    for r in map(mp.mpf,('.01','.001','.0001')):
        flux = mp.diff(lambda v:potential(r,v,q,2),p)-mp.diff(lambda v:potential(r,p,v,1),q)
        errors.append(abs(flux/target-1))
    assert errors[0] < mp.mpf('.001') and all(95<a/b<105 for a,b in zip(errors,errors[1:]))
    print("Direct Einstein potential, relative tube errors at radii .01, .001, .0001:",
          *(mp.nstr(v,8) for v in errors))


if __name__ == "__main__":
    check_cht()
    check_tube()
