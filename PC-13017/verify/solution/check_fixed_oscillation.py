"""Exact 36-center moments and direct high-precision curvature of the complete metrics."""
import mpmath as mp
import sympy as sp


def polynomial_data():
    z, rho, k = sp.symbols("z rho k")
    q = rho**2-1
    coeff = -q/2+sp.Rational(3,16)*q**2+(k-sp.Rational(9,2))*q**3/48
    axis = 0
    for j in range(4):
        axis += (-1)**j*z**(2*j)*coeff.subs(rho,0)/sp.factorial(2*j)
        coeff = sp.cancel(sp.diff(coeff,rho,2)+sp.diff(coeff,rho)/rho)
    heights = [sp.factor(axis.coeff(z,2*j)) for j in (1,2,3)]
    print("Axial solid-harmonic coefficients:", ", ".join(str(h) for h in heights))
    u, x1, x2, x3 = sp.symbols("u x1 x2 x3")
    m1 = (1+2*x1)/3
    m2 = (8*x2+30*m1-3)/35
    m3 = (16*x3+315*m2-105*m1+5)/231
    moments = (sp.Integer(1),m1,m2,m3)
    for l, target in zip((2,4,6),(x1,x2,x3)):
        poly = sp.Poly(sp.legendre(l,sp.sqrt(u)),u)
        assert sp.expand(sum(poly.nth(j)*moments[j] for j in range(l//2+1))-target) == 0
    P1, P2, P3 = (3*m for m in moments[1:])
    e2=(P1**2-P2)/2
    e3=(P1**3-3*P1*P2+2*P3)/6
    poly = u**3-P1*u**2+e2*u-e3
    baseline = sp.factor(poly.subs({x1:0,x2:0,x3:0}))
    assert sp.expand(baseline-(u**3-u**2+u/5-sp.Rational(1,105))) == 0
    for a,b in [(sp.Rational(1,16),sp.Rational(1,12)),
                (sp.Rational(1,6),sp.Rational(1,5)),
                (sp.Rational(3,4),sp.Rational(4,5))]:
        assert baseline.subs(u,a)*baseline.subs(u,b)<0
    for l in range(7):
        for m in range(1,l+1):
            # Six equal longitudes clear all m except six; the two reflected
            # rings then have the relative sign (-1)^(l+m) cos(m*pi/6).
            assert m%6 or 1+(-1)**(l+m)*sp.cos(m*sp.pi/6)==0
    print("All degree-six spherical moments, latitude root intervals and the 36-point longitude cancellations are exact.")
    return sp.lambdify(k, heights,modules="mpmath")


def centers_at(k, heights):
    scale=mp.mpf(k)
    b=scale**(-4)
    eps=b**6/scale**2
    a2,a4,a6=[2*eps*h/b**l for h,l in zip(heights(scale),(2,4,6))]
    m1=(1+2*a2)/3
    m2=(8*a4+30*m1-3)/35
    m3=(16*a6+315*m2-105*m1+5)/231
    p1,p2,p3=3*m1,3*m2,3*m3
    roots=mp.polyroots([1,-p1,(p1**2-p2)/2,-(p1**3-3*p1*p2+2*p3)/6],maxsteps=100)
    assert 0<roots[0]<roots[1]<roots[2]<1
    ret=[]
    for root in roots:
        for south in [False,True]:
            for j in range(6):
                angle=mp.pi*(2*j+int(south))/6
                ret.append(mp.matrix([mp.sqrt(1-root)*mp.cos(angle),
                                      mp.sqrt(1-root)*mp.sin(angle),
                                      (-1 if south else 1)*mp.sqrt(root)]))
    return ret,b,eps/b**2


def coordinates(centers, point, curvature_scale):
    V=mp.mpf('.5')
    grad=mp.zeros(3,1)
    hessian=mp.zeros(3,3)
    eye=mp.eye(3)
    for center in centers:
        sep=point-center
        r=mp.norm(sep)
        V+=1/(72*r)
        grad-=sep/(72*r**3)
        hessian+=(3*sep*sep.T-r**2*eye)/(72*r**5)
    return (V*hessian+(grad.T*grad)[0]*eye-3*grad*grad.T)/(V**3*curvature_scale)


def finite_metrics(heights):
    for k in [40,160,640]:
        sites,b,scale=centers_at(k,heights)
        largest=mp.mpf(0)
        for phi in map(mp.mpf, ['0','.129','.37']):
            cs,sn=mp.cos(phi),mp.sin(phi)
            frame=mp.matrix([[cs,0,-sn],[sn,0,cs],[0,1,0]])
            for sx,sy in [('0','0'),('.49','0'),('-.35','.35'),('.54','.02'),('.13','-.64')]:
                X,Y=mp.mpf(sx),mp.mpf(sy)
                rho=b*(1+X/k)
                W=frame.T*coordinates(sites,mp.matrix([rho*cs,rho*sn,b*Y/k]),scale)*frame
                model=mp.matrix([[mp.mpf('.5')+X,-Y,0],[-Y,mp.mpf('.5')-X,0],[0,0,-1]])
                largest=max(largest,mp.norm(W-model))
                assert abs(sum(W[i,i] for i in range(3)))<mp.mpf('1e-45')
                if k>=160 and abs(X**2+Y**2-mp.mpf('.25'))>mp.mpf('.02'):
                    assert (mp.det(W)>0)==(X**2+Y**2>mp.mpf('.25'))
        assert largest<6/mp.mpf(k)
        print("Actual 36-pole matrices, k="+str(k)+", maximum sampled Frobenius error "+mp.nstr(largest,7)+".")


if __name__=="__main__":
    mp.mp.dps=115
    finite_metrics(polynomial_data())
