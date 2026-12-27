"""Covered spherical projection and the signed central-circle entropy at equal spins."""

from itertools import combinations

import mpmath as mp
import sympy as sp

from check_nonspherical_inverse import surface_flux
from check_page_area import direct_quadrature
from check_angular_charge_transfer import intrinsic_angular_charges


def pair_sum(values):
    return sum(a * b for a, b in combinations(values, 2))


def reference_identity():
    S, P, R, d, j, area, x = sp.symbols("S P R d j area x", real=True)
    C = 1 + d*S
    B = 2*C + 1
    ed = 3 + 4*d*S + d**2*(S*S + P)
    D2 = C**2 + d**2*P + d**3*(S*P - R)
    l = C + d*j
    l2 = C + d*d*(P-area)/2
    # D^2 [2D(x^2-Ex+B-1)-(C+d*j)((B+3)x-4E)] / D,
    # cleared using D*x=2*l2, D*E=ed. This keeps the sign of the projection.
    residual = 8*l2*l2 - 4*ed*l2 + 2*D2*(B-1) - l*((B+3)*2*l2 - 4*ed)
    Rmodel = (1+S)*P - j*j - 2*(1+S)*j
    A0 = P-2*j
    assert sp.factor(residual.subs({R:Rmodel,area:A0}) +
                     4*d**2*(d-1)*A0*(1+d*(S+j))) == 0
    gap, t = sp.symbols("gap t")
    coeff = P + 2*S**2 + S*j - 4*j + (4*S+3*j)*t + 2*t*t
    poly = gap**2 + coeff*gap - 2*A0*(1-t)*(S+j+t)
    assert sp.factor((residual/(2*d**4)).subs({R:Rmodel,area:A0+gap,d:1/t})-poly) == 0
    h = sp.symbols("q1 q2 q3")
    p = [a+b for a,b in combinations(h,2)]
    tpol = t*(S+j-t)**2 - sp.prod(t-u for u in p)
    symmetric = t*(S+j-t)**2 - (t**3-2*S*t*t+(S**2+P)*t-(S*P-R))
    assert sp.factor((tpol-symmetric).subs({S:sum(h),P:pair_sum(h),R:sp.prod(h)})) == 0
    assert sp.factor(symmetric.subs(R,Rmodel) -
                     ((t+1)*(S*P-R-2*j*t)).subs(R,Rmodel)) == 0
    T = sp.Rational(4,3)
    q = (T*T-1)/2
    jo = T**3-1-3*q
    Ao = 3*q*q - 2*jo
    bmax = coeff.subs({P:3*q*q,S:3*q,j:jo,t:sp.Rational(1,2)})
    cmin = Ao*(3*q+jo)
    trial = sp.Rational(1,108)
    assert (q,jo,Ao) == (sp.Rational(7,18),sp.Rational(11,54),sp.Rational(5,108))
    assert cmin-trial*(bmax+trial) == sp.Rational(179,17496)
    assert Ao+trial == sp.Rational(1,18) and 2*jo > trial


def curvature_character():
    # A single oriented isothermal chart through all three signs of K.
    u,v,K,delta = sp.symbols("u v K delta", real=True)
    den = 1+K*(u*u+v*v)
    phi = sp.log(2/den)
    conn = [sp.diff(phi,v),-sp.diff(phi,u)]
    alpha = [-2*v/den,2*u/den]
    curl = lambda pair: sp.diff(pair[1],u)-sp.diff(pair[0],v)
    assert sp.simplify(curl(conn)-K*4/den**2) == 0
    assert sp.simplify(curl(alpha)-4/den**2) == 0
    assert all(sp.simplify(l-K*r)==0 for l,r in zip(conn,alpha))
    # The flat pullback connection conn+(K/delta) Z has only (K/delta) du_fiber.
    chi,e,k,b,TX = sp.symbols("chi e k b TX", nonzero=True)
    base = 2*sp.pi*chi/k
    beta = base**2/(4*sp.pi**2*e)
    current = -base**3*(TX*k+8)/(4*sp.pi**3*e**2)
    assert sp.factor(chi*current + 2*beta**2*k*(8+k*TX)) == 0


def sphere_integrals():
    worst = mp.mpf(0)
    for vstrings,degree in [(("1.33","1.33","1.33"),2),(("1.79","2.09","1.92"),3),
                            (("2.2","2.05","1.89"),7),(("1.47","1.94","1.65"),11)]:
        V = list(map(mp.mpf,vstrings))
        q = [(V[i]*V[(i+1)%3]+V[i]*V[(i+2)%3]-V[(i+1)%3]*V[(i+2)%3]-1)/2
             for i in range(3)]
        S = sum(q)
        j = mp.fprod(V)-1-S
        ref_area = pair_sum(q)-2*j
        d = mp.mpf(degree)
        Pij = [1+d*(S-h) for h in q]
        D = mp.sqrt(mp.fprod(Pij))
        U = [D/b for b in Pij]
        C = 1+d*S
        x = 2*(C+d*d*j)/D
        s = (x-mp.sqrt(x*x-4))/2
        assert 1/min(U)<s<1
        c = 1/(sum(U)-x)
        a,b = c/s,c*s
        k = [3*c*ui-1-a-b for ui in U]
        vol, covered_q, _, _ = direct_quadrature(a,b,k,52)
        spins = intrinsic_angular_charges(a,b,k,52)
        obs = [-sum(spins[:,i])/d for i in range(2)]
        poly = lambda z: 2*z*z-2*sum(U)*z+pair_sum(U)+1
        p1,p2 = poly(s),s*s*poly(1/s)
        direct = (p1*obs[0]+p2*obs[1])/(p1+p2)-j
        W = (pair_sum(U)+3)*x-4*sum(U)
        target = -4*d*(d-1)*ref_area*(1+d*(S+j))/(D*W)
        assert direct<0 and ref_area>0
        worst = max(worst,abs(direct-target),abs((vol/d)**2-ref_area),
                    *(abs(h/d-qi) for h,qi in zip(covered_q,q)))
    return worst


def central_integrals():
    worst = mp.mpf(0)
    # The independent Hodge/Komar integrals use the original 5D fields.
    for xs,delta0,chi0,e0 in [(("1","1"),"2","2","1"),(("1.3",".85"),"2.4","2","3"),
                               (("1","1"),".31","-.5","0.25"),
                               (("1","1"),"1.6","-1","1"),
                               (("1.21",".83"),"1.04","-0.75","0.25")]:
        fields = list(map(mp.mpf,xs))
        fields.append(1/mp.fprod(fields))
        delta,chi,e = map(mp.mpf,(delta0,chi0,e0))
        K = delta**2+sum(fields)**2-4*pair_sum(fields)
        base = 2*mp.pi*chi/K
        length = delta*base/e
        assert base>0
        q,current = surface_flux(fields,delta,K,base,length)
        A = (base*length/(2*mp.pi**2))**2
        val = chi*current+2*(pair_sum(q)-A)
        worst = max(worst,abs(val)/(1+abs(current)))
    # An absolute-character-only obstruction really admits this spurious case.
    q,ao,j = mp.sqrt(3)/4,mp.mpf(1)/16,mp.mpf(1)/4
    delta = 2-mp.sqrt(3)
    K = delta**2-3
    chi,e = mp.mpf(-4),mp.mpf(4)
    base = 2*mp.pi*chi/K
    length = delta*base/e
    h,current = surface_flux([mp.mpf(1)]*3,delta,K,base,length)
    assert max(abs(a+q) for a in h)<mp.mpf("1e-48")
    assert abs((base*length/(2*mp.pi**2))**2-ao)<mp.mpf("1e-48")
    # Negative electric sign conjugates the tensor. Its actual phase sum is chi/e.
    assert abs(current-j)<mp.mpf("1e-48") and chi/e*j<0
    return worst


if __name__ == "__main__":
    mp.mp.dps=68
    reference_identity()
    curvature_character()
    s_error,c_error=sphere_integrals(),central_integrals()
    assert s_error<mp.mpf("1e-35") and c_error<mp.mpf("1e-48"),(s_error,c_error)
    print("Exact entropy residual, gap polynomial, hyperbolic root and curvature character passed.")
    print("Four 5D covered-sphere integrals at the reference area; maximum error",mp.nstr(s_error,9))
    print("Five 5D central-circle charge/area identities; maximum scaled error",mp.nstr(c_error,9))
    print("Opposite-sign equality fixture q=sqrt(3)/4, A=1/16 fails the signed test.")
    print("Rational recognition window q=7/18, j=11/54, A<=1/18; certified margin 179/17496.")
