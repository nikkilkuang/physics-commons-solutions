"""A one-event inverse for physical positive-electric horizons."""
from itertools import combinations
import mpmath as mp
import sympy as sp


def null_frame_test():
    # The negative-boost components z_i need not vanish in the original spacetime.
    e, b, z1, z2, z3 = sp.symbols("E b z_1 z_2 z_3", real=True)
    eta = sp.eye(5)
    eta[:2, :2] = sp.Matrix([[0, 1], [1, 0]])
    form = sp.zeros(5)
    form[0, 1] = e
    form[1, 2], form[1, 3], form[1, 4], form[2, 3] = z1, z2, z3, b
    form -= form.T
    op = eta * form
    sq = op**2
    intensity = -sp.trace(sq) / 2
    assert sp.expand(intensity - b*b + e*e) == 0
    assert sp.expand(sp.trace(sq**2) - intensity**2 - (e*e + b*b)**2) == 0
    projector = (sq*(sq + b*b*sp.eye(5))).applyfunc(sp.factor)/(e**2*(e**2 + b**2))
    assert (projector**2 - projector).applyfunc(sp.factor) == sp.zeros(5)
    assert (eta*projector - projector.T*eta).applyfunc(sp.factor) == sp.zeros(5)
    assert sp.factor(sp.trace(projector)) == 2
    assert (sq*projector - e**2*projector).applyfunc(sp.factor) == sp.zeros(5)
    # Sectional curvature directly from a generic GNC 2-jet at the point.
    r, v, x, y, z = coords = sp.symbols("r v x y z")
    alpha, h1, h2, h3 = sp.symbols("alpha h_1 h_2 h_3")
    point = dict.fromkeys(coords, 0)
    g = sp.eye(5)
    g[0, 0] = 0
    g[0, 1] = g[1, 0] = 1
    g[1, 1] = -r**2*(alpha+x+2*y+3*z+4*r)**2
    for i, h in enumerate((h1,h2,h3), 2):
        g[1, i] = g[i, 1] = r*(h + i*r + x - 2*y + i*z)
        g[i, i] += r*i + y*i + z - x
    g[2, 3] = g[3, 2] = r-x+2*z
    ig = g.subs(point).inv()
    def connection(i,j):
        return sp.Matrix([(sp.diff(g[i,k],coords[j])+sp.diff(g[j,k],coords[i])
                           -sp.diff(g[i,j],coords[k])).subs(point)/2 for k in range(5)])
    def curv(i,j,k,l):
        second = (g[i,l].diff(coords[j],coords[k])+g[j,k].diff(coords[i],coords[l])
                  -g[i,k].diff(coords[j],coords[l])-g[j,l].diff(coords[i],coords[k]))/2
        return sp.expand(second.subs(point)+(connection(j,k).T*ig*connection(i,l))[0]
                         -(connection(i,k).T*ig*connection(j,l))[0])
    assert sp.expand(curv(1,0,1,0)-alpha**2-(h1*h1+h2*h2+h3*h3)/4) == 0
    for i in range(2,5):
        assert curv(1,0,1,i) == 0
        for j in range(2,5):
            assert curv(1,i,1,j) == 0
    print("Electric projector, unrestricted transverse Maxwell entries and the three null-curvature blocks verified.")


def symbolic_inverse():
    g, phi, k, m = sp.symbols("g phi k m", positive=True)
    tau, s, u, w = sp.symbols("tau s u w")
    p0 = 1-m*tau**2/(4*g**2)-k*k/m
    n = 4*p0
    h2 = m-k**2+phi**2*n
    hz = (m*tau/g+phi*n)/2
    b2 = h2+4*phi**2-4*phi*hz
    p_rec = (h2-hz**2)/(b2+k**2)
    assert sp.factor(p_rec-p0) == 0
    assert sp.factor(k**2+h2-4*phi**2*p_rec-m) == 0
    assert sp.factor(2*g*(hz-2*phi*p_rec)-m*tau) == 0
    sectional = -k**2-h2/4
    discriminant = 4*(sectional+k*k)+3*b2+6*phi**2
    assert sp.factor(discriminant-2*(h2-6*phi*hz+9*phi**2)) == 0
    gram = sp.Matrix([[m-k*k,-k*tau],[-k*tau,4*g*g/m-tau*tau]])
    Y,T = sp.Matrix([1,0]),sp.Matrix([-tau,k])
    B,C = u*Y+T,w*Y+T
    assert ((B-C)/(u-w)-Y).applyfunc(sp.factor)==sp.zeros(2,1)
    assert sp.factor((T.T*gram*T)[0]-4*g*g*(1-p0)) == 0
    assert sp.factor((T.T*gram*Y)[0]+m*tau) == 0
    h1,h2c = sp.symbols("H_1 H_2")
    H = 1+h1*s+h2c*s*s+s**3
    Pi = H-m*(s+tau)**2/(4*g*g)-k*k/m
    D = k*H**(-sp.Rational(2,3))
    Bx = 4*g*g*Pi/H**sp.Rational(1,3)
    D1, D2 = (D.diff(s,j).subs(s,0) for j in (1,2))
    grad2, lap = (Bx*D.diff(s)**2).subs(s,0),(Bx*D.diff(s)).diff(s).subs(s,0)
    b0 = grad2/D1**2
    b1 = (lap-b0*D2)/D1
    p1 = (b1+h1*b0/3)/(4*g*g)
    tau_m = 2*g*g*(h1-p1)
    assert sp.factor(tau_m-m*tau) == 0
    assert sp.factor((k*k+tau_m**2/(4*g*g))/(1-b0/(4*g*g))-m) == 0
    print("Curvature, two-species magnetism and the electric two-jet invert the same two coefficients identically.")


def unified_control():
    """Differentiate the published functions in primitive 2pi angles, including the magnetic potentials."""
    mp.mp.dps = 80
    Q = lambda a,b: mp.mpf(a)/b
    fixtures = [(Q(2,7),Q(1,4),[Q(1,8),-Q(1,24),-Q(1,12)]),
                (Q(3,7),Q(2,5),[Q(1,12),Q(1,12),-Q(1,6)]),
                (Q(5,17),Q(8,17),[0,0,0])]
    worst = mp.mpf(0)
    samples = pairs = 0
    for a,b,k in fixtures:
        c1 = sum(k[i]*k[j] for i,j in combinations(range(3),2))/3
        c2 = mp.fprod(k)
        kap = mp.sqrt(-9*a*a*b*b+6*a*b*(a+b+1)**2-(a+b+1)**3*(a+b-Q(1,3))
                      +4*c2/3-2*c1*(a*a+b*b-a*b+c1/2-1))
        assert kap>0
        def fields(t):
            D1=(a+b+(a-b)*t)/2
            D2=1-(a+b)/2-3*(a-b)*t/2
            D3=1-2*D2+a*b-a*a-b*b-c1
            C=[D2+ki for ki in k]
            H=mp.fprod(C)
            h=mp.root(H,3)
            G=(1-t*t)*D1
            sigma=mp.matrix([(1-t)/a,(1+t)/b])
            ta=G*mp.matrix([1/a,-1/b])
            # Pole limits of the contractions are taken from inside the interval.
            metric=(D3**2+kap**2)/(16*G*h*h)*(ta*ta.T)
            metric+=(4*H-3*D3**2)/(48*h*h)*(sigma*sigma.T)
            metric+=3*D3*(a-b)/(16*h*h)*(ta*sigma.T+sigma*ta.T)
            hvec=3*kap*D3/(4*H)*sigma-9*(a-b)*kap/(4*H)*ta
            hr=3*(a-b)*(D2*D2+c1)/(2*H)
            potentials=[]
            for ki,ci in zip(k,C):
                # Sum over the two complementary STU indices in the published potential.
                potentials.append(-D3/(4*ci)*sigma+t*(2-a-b-ki)/(6*G)*ta
                                  +(a-b)/4*(3/ci+1/D1)*ta)
            return h,mp.matrix([h/ci for ci in C]),3*kap/h**2,metric,hvec,hr,potentials,h/(12*G)
        for t in [-1+mp.mpf('1e-20'),-Q(3,5),0,Q(3,8),1-mp.mpf('1e-20')]:
            t=mp.mpf(t)
            h,X,d,M,hv,hr,potentials,grr=fields(t)
            ph=sum(X)/3
            a_h=hr**2/grr+(hv.T*mp.inverse(M)*hv)[0]
            dp=[mp.matrix([mp.diff(lambda q:fields(q)[6][i][j],t) for j in range(2)]) for i in range(3)]
            mag=mp.matrix(3)
            for i in range(3):
                for j in range(3):
                    mag[i,j]=(dp[i].T*mp.inverse(M)*dp[j])[0]/grr
            u=[1/xi for xi in X]
            Bsq=(mp.matrix(u).T*mag*mp.matrix(u))[0]/9
            hz=(a_h+4*ph**2-Bsq)/(4*ph)
            p0=(a_h-hz**2)/(Bsq+d*d)
            mass=d*d+a_h-4*ph**2*p0
            shift=2*(hz-2*ph*p0)/mass
            err=[]
            for i,j in combinations(range(3),2):
                if abs(u[i]-u[j])<mp.mpf("1e-55"):
                    continue
                Y=mp.matrix(3,1)
                Y[i],Y[j]=u[i]**2/(u[i]-u[j]),-u[j]**2/(u[i]-u[j])
                T=-u[i]*Y
                T[i]+=u[i]**2
                err.extend([abs(d*d+(Y.T*mag*Y)[0]-mass),
                            abs((Y.T*mag*T)[0]+mass*shift)])
                pairs+=1
            # Scalar Laplacian independently from the full metric determinant.
            d1=mp.diff(lambda q:fields(q)[2],t)
            def flux(q):
                data=fields(q)
                return mp.sqrt(mp.det(data[3])/data[7])*mp.diff(lambda v:fields(v)[2],q)
            lap=mp.diff(flux,t)/mp.sqrt(mp.det(M)*grr)
            dh=-2*d*sum(X)/3
            ddh=d*(10*sum(X)**2/9-4*sum(u)/3)
            bx=d1*d1/grr/dh**2
            pix=((lap-bx*ddh)/dh+sum(X)*bx/3)/4
            err.extend([abs(bx/4-p0),abs(2*(sum(X)-pix)-mass*shift)])
            # Reconstruct roots via Vieta and evaluate the original cubic at the
            # three known roots from the unified parameter map. The monic scale
            # is normalized by sigma(p)=1, so sum(x_i)=mass/4.
            mean=sum(u)/3
            target=[(1-2*max(a,b)+min(a,b))/3,(1+max(a,b)-2*min(a,b))/3,(1+a+b)/3]
            loc=[z*mass/4-mean for z in target]
            err.extend(abs(mp.fprod(s+ui for ui in u)-mass*(s+shift)**2/4-d*d/mass) for s in loc)
            err.extend(abs(3*(ui-mean)/(mass/4)-ki) for ui,ki in zip(u,k))
            assert loc[0]<=0<=loc[1] and min(loc[0]+ui for ui in u)>0
            worst=max(worst,*err)
            samples+=1
    print("Published primitive-angle metric and gauge fields:",samples,"samples,",pairs,
          "distinct-species pairs, maximum absolute reconstruction discrepancy",mp.nstr(worst,5))
    assert worst<mp.mpf("1e-47")


if __name__=="__main__":
    null_frame_test()
    symbolic_inverse()
    unified_control()
