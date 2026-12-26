"""Raw electric and rotational fluxes, in the LNO orientation and with ell=1.

The symbolic large-radius calculation takes coefficients in the metric and gauge
potential of LNO Appendix B. Independent tests use the full five-dimensional
metric inverse at finite radii and Stokes' theorem on the magnetic polygon.
"""
import sympy as sp


def cclp_fluxes():
    z, u, d = sp.symbols("z u d", real=True)
    alpha, beta = u+d, u-d
    delta = u+d*z
    angular = (1-z*z)*delta
    lapse_term = (1-u-3*d*z)/12
    w0 = (1-delta)/2
    w1 = -(6*delta-alpha**2-beta**2+alpha*beta-4*u-1)/48
    y0 = d*(1-z*z)/2
    y1 = -y0*delta/4
    # t=1/r. W=2r+w+v/r, Y=y+x/r, f^{-1}=1+Ht, V=r+4r^2.
    t, H, w, v, y, x, G = sp.symbols("t H w v y x G")
    F_inv = 1+H*t
    wr, yr, vr = 2+w*t+v*t**2, y+x*t, 4+t
    subst = {H:lapse_term, w:w0, v:w1, y:y0, x:y1, G:angular}

    def polynomial(expr, order):
        return expr.series(t, 0, order+1).removeO().expand()

    row = [
        polynomial(vr*F_inv**2-wr**2/F_inv-t*vr*yr**2/(G*F_inv), 3)/t,
        polynomial(wr/F_inv, 2),
        polynomial(vr*yr/(G*F_inv), 2),
    ]
    assert sp.factor(row[0].expand().coeff(t, -1)) == 0
    leading = [sp.expand(c).coeff(t, 0) for c in row]
    assert sp.factor(leading[0].subs(subst)-alpha*beta/delta) == 0

    def density(angular_index):
        if angular_index is None:
            # A/(sqrt(3)/2), in slots dt, sigma, dchi. The axis-regular
            # Ricci gauge cancels both constant angular terms and the pole.
            fields = [
                polynomial(1/F_inv, 1),
                polynomial((wr/F_inv-2)/t+(u-1)/3, 1),
                polynomial(yr/F_inv-d*(1-z*z)/2, 1),
            ]
        else:
            sign = [-1, 1][angular_index]
            norm = [alpha, beta][angular_index]
            a, b = (1+sign*z)/norm, sign/norm
            projection = a*wr+b*t*yr
            fields = [
                polynomial(-projection/F_inv**2, 2),
                polynomial(vr*F_inv*a-projection*wr/F_inv**2, 3),
                polynomial(G*b*F_inv-projection*yr/F_inv**2, 2),
            ]
        fields = [f.expand() for f in fields]
        if angular_index is None:
            assert all(sp.factor(f.subs(t, 0).subs(subst)) == 0 for f in fields[1:])
        # Star density = -sum row(t) * d_t(field). Verify all uncancelled
        # negative powers, not only the constant term used in the charge.
        offsets = (0,0,0) if angular_index is None else (1,2,1)
        for exponent in [-4, -3, -2, -1, 0]:
            coefficient = sum(-power*field.coeff(t, power+offset)*c.expand().coeff(t, exponent+1-power)
                              for c,field,offset in zip(row, fields, offsets)
                              for power in [-2,-1,1])
            coefficient = sp.factor(coefficient.subs(subst))
            if exponent < 0:
                assert coefficient == 0
        return coefficient

    qpoly = (1+2*u)**2-9*alpha*beta
    lpoly = (27*d**3+27*d*d*u+9*d*u*u+36*d*u+9*d
             -7*u**3+12*u*u-3*u-2)
    qden = density(None)
    lden = density(0)
    assert sp.factor(qden-qpoly/72) == 0
    assert sp.factor(lden-(1-z)*lpoly/(216*alpha)) == 0
    assert sp.factor(density(1)-lden.subs({z:-z,d:-d}, simultaneous=True)) == 0
    print("CCLP: all divergent star flux coefficients vanish; outer electric and both Komar densities verified.")
    return qpoly, lpoly


def direct_equal_reference():
    r,k,z = sp.symbols("r k z", positive=True)
    f = r/(r+(1-k)/12)
    G = k*(1-z*z)
    V = r*(1+4*r)
    W = 2*r+(1-k)/2+(1-k)**2/(48*r)
    # Use the volume form dt dr dz dpsi dchi. The coframe below has sigma
    # = dpsi+z dchi, and the original two angle periods supply a factor 2/k^2.
    base = sp.diag(0,1/V,r/G,V,r*G)
    dt, _, _, sig, chi = [sp.eye(5)[:,j] for j in range(5)]
    shift = dt+W*sig
    g = base/f-f**2*shift*shift.T
    # g is in the noncoordinate coframe (dt,dr,dz,sigma,dchi). On fixed-r
    # surfaces only F_{r,mu} enters the pullback of star F.
    two = sp.Integer(2)
    asig = sp.factor(sp.sqrt(3)*f*W/two+(k-1-6*r)/(two*sp.sqrt(3)))
    gauge = sp.sqrt(3)*f*dt/two+asig*sig
    assert sp.limit(asig,r,sp.oo) == 0
    qref = sp.pi**2*(1-k)*(5*k+1)/(3*sp.sqrt(3)*k**2)
    lref = -2*sp.pi**2*(1-k)**2*(7*k+2)/(27*k**3)

    def flux(field):
        tpsi = g.extract([0,3],[0,3]).inv()
        tr = -g[1,1]**-1*(tpsi[0,0]*sp.diff(field[0],r)+tpsi[0,1]*sp.diff(field[3],r))
        return sp.factor(8*sp.pi**2*r*tr/(k**2*f))

    electric = sp.factor(2*flux(gauge))  # uniform z density
    komar = sp.factor(2*flux(g*sig)/k)   # <1+/-z> = 1
    assert sp.factor(sp.limit(electric,r,sp.oo)-qref) == 0
    assert sp.factor(sp.limit(komar,r,sp.oo)-lref) == 0
    # The finite-r magnetic arc has endpoints (0,2h) and (2h,0).
    h = asig/k
    factor = 16*sp.pi**2/sp.sqrt(3)
    # For a shell between r and infinity the inner arc is traversed from
    # z=1 to -1. The signed area is -2 h^2, centroid (2h/3,2h/3).
    assert sp.factor((qref-electric)/(factor*(-2*h*h))) == 1
    assert sp.factor((lref-komar)/(4*h*electric+4*factor*(-2*h*h)*2*h/3)) == 1
    print("GR: direct finite-radius electric and Komar fluxes satisfy both signed-area identities for every r,k.")


def polygon_test():
    """Direct integration on the oriented corners, including horizon shifts."""
    Q = sp.Rational
    factor = 16*sp.pi**2/sp.sqrt(3)
    c = 1/(2*sp.sqrt(3))
    def moments(points):
        area, first = 0, sp.zeros(2,1)
        for a,b in zip(points, points[1:]+points[:1]):
            cross = a[0]*b[1]-a[1]*b[0]
            area += cross/2
            first += cross*(a+b)/6
        return sp.simplify(area), first.applyfunc(sp.simplify)
    v = sp.Matrix
    O = v([0,0])
    for p,q,ks in [(1,2,[Q(2,7)]),(1,5,[Q(4,7)]),(1,1,[Q(1,3),Q(2,5)]),
                   (2,3,[Q(2,7),Q(3,8)])]:
        a=p+q-1
        B,C = v([0,c*a/q]),v([c*a/p,0])
        qt = -2*a*a*sp.pi**2/(3*sp.sqrt(3)*p*q)
        area,first = moments([O,B,C])
        assert sp.simplify(factor*area-qt) == 0
        assert (factor*first-(B+C)*qt/3).applyfunc(sp.simplify).is_zero_matrix
        points = [O]
        total_h, total_k = 0,sp.zeros(2,1)
        expected_q,expected_l = qt,4*(B+C)*qt/3
        for k,P,M in zip(ks,[B,C],[v([[1,0],[p,q]]),v([[p,q],[0,1]])]):
            deg = M.det()
            h = -c*(1-k)/(4*k)
            qr = sp.pi**2*(1-k)*(5*k+1)/(3*sp.sqrt(3)*k**2)
            lr = -2*sp.pi**2*(1-k)**2*(7*k+2)/(27*k**3)
            qh = qr+2*factor*h*h
            lh = lr-4*h*qh+4*factor*2*h*h*2*h/3
            points.extend([P+M.inv()*v([0,2*h]),P+M.inv()*v([2*h,0])])
            total_h += qh/deg
            total_k += (M.inv()*v([lh,lh])+4*(P+M.inv()*v([h,h]))*qh)/deg
            expected_q += qr/deg
            expected_l += (M.inv()*v([lr,lr])+4*P*qr)/deg
        if len(ks)==1:
            points.append(C)
        area,first=moments(points)
        assert sp.simplify(total_h+factor*area-expected_q)==0
        assert (total_k+4*factor*first-expected_l).applyfunc(sp.simplify).is_zero_matrix
        if len(ks)==2:
            # Compare (30) directly to the incident-matrix/Stokes result.
            scale=sp.pi**2/(3*sp.sqrt(3))
            x,y=[1/k-1 for k in ks]
            g1,g2=[b*(b+6) for b in (x,y)]
            r1,r2=[2*b*b+4*b**3/9 for b in (x,y)]
            t=qt/scale
            l1=-r1/q+(q-1)*r2/p**2+2*a*g2/(3*p*p)+2*a*t/(9*p)
            l2=(p-1)*r1/q**2-r2/p+2*a*g1/(3*q*q)+2*a*t/(9*q)
            assert (expected_l/scale/sp.sqrt(3)-v([l1,l2])).applyfunc(sp.simplify).is_zero_matrix
    print("Direct magnetic polygons agree at lens orders 2,5 and double orders (1,1),(2,3).")


if __name__ == "__main__":
    cclp_fluxes()
    direct_equal_reference()
    polygon_test()
