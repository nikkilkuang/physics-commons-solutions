"""Homogeneous electric inverse and transverse tensor orders on Seifert cuts."""
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
from math import gcd, lcm
import mpmath as mp
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

mp.mp.dps = 65


def algebra():
    x, y, k, scale = sp.symbols("x y K beta", nonzero=True)
    fields = [x, y, 1/(x*y)]
    total = sum(fields)
    pair = sum(a*b for a,b in combinations(fields, 2))
    delta_sq = k - total**2 + 4*pair
    weights = [4/(k*a) for a in fields]
    charges = [scale*(k/a + 2*(total-2*a)) for a in fields]
    scaled = [val*4/(scale*k**2) for val in charges]
    for i,a in enumerate(fields):
        j,h = (i+1)%3,(i+2)%3
        b,c = fields[j],fields[h]
        from_page = scale*(delta_sq/a - b*c*(total-2*b)*(total-2*c))
        assert sp.factor(charges[i]-from_page) == 0
        assert sp.factor(k+4/a-delta_sq-(a-b-c)**2) == 0
        assert sp.factor(1+scaled[i]+scaled[j]-(1+weights[i])*(1+weights[j])) == 0
        assert sp.factor((charges[h]+charges[j]).subs(k,0)-4*scale*a) == 0
    assert sp.factor(k**3*sp.prod(weights)-64) == 0


def invert(charges, e, chi):
    if chi:
        scaled = [4*e*q/chi**2 for q in charges]
        pair = lambda i,j: 1+scaled[i]+scaled[j]
        w = [-1-mp.sqrt(pair(i,(i+1)%3)*pair(i,(i+2)%3)/pair((i+1)%3,(i+2)%3))
             for i in range(3)]
        k = -4/mp.root(-mp.fprod(w),3)
        fields = [4/(k*wi) for wi in w]
        area = 2*mp.pi*chi/k
    else:
        sums = [sum(charges)-q for q in charges]
        beta = mp.root(mp.fprod(sums),3)/4
        fields = [v/(4*beta) for v in sums]
        k, area = 0, 2*mp.pi*mp.sqrt(beta*e)
    delta = mp.sqrt(k-sum(fields)**2+4*sum(a*b for a,b in combinations(fields,2)))
    return fields,k,delta,area,delta*area/e


def surface_flux(fields, delta, k, area, length):
    # Hodge duals on the actual five-dimensional Gaussian-null metric.
    # Evaluate the density on a regular local patch, dividing by its volume
    # density. Homogeneity gives the integral on the quotient from its volume.
    def chart(coords):
        v,r,t,x,y = coords
        if k > 0:
            den = 1+k*(x*x+y*y)
            h = 4/den**2
            z = mp.matrix([1,2*delta*y/den,-2*delta*x/den])
        elif k < 0:
            z = mp.matrix([1,0,delta/(abs(k)*x)])
            h = 1/(abs(k)*x*x)
        else:
            z = mp.matrix([1,delta*y/2,-delta*x/2])
            h = 1
        gamma = z*z.T+mp.diag([0,h,h])
        g=mp.zeros(5)
        g[0,1],g[1,0],g[0,0] = 1,1,-delta**2*r*r
        for i in range(3):
            g[0,i+2] = g[i+2,0] = -r*sum(fields)*z[i]
            for j in range(3):
                g[i+2,j+2] = gamma[i,j]
        a = [mp.matrix([r*delta*s,0,*list(-s*(sum(fields)-2*s)/delta*z)]) for s in fields]
        return g,a

    point=list(map(mp.mpf,("0.2","0","0.7","1.62","-0.52")))
    def two_form(one):
        def partial(i,j):
            return mp.diff(lambda p: one(point[:i]+[p]+point[i+1:])[j],point[i])
        return mp.matrix([[partial(i,j)-partial(j,i) for j in range(5)] for i in range(5)])
    g,a = chart(point)
    inv = g**-1
    density = mp.sqrt(abs(mp.det(g)))
    f = [two_form(lambda xx, i=i: chart(xx)[1][i]) for i in range(3)]
    speed=length/(2*mp.pi)
    dm=two_form(lambda xx: speed*chart(xx)[0][:,2])
    dual = lambda form: density*(inv*form*inv.T)[0,1]
    def wedge(u,F):
        return u[2]*F[3,4]+u[3]*F[4,2]+u[4]*F[2,3]
    q, ang = [],dual(dm)
    for i,s in enumerate(fields):
        j,h = (i+1)%3,(i+2)%3
        electric=dual(f[i])/(2*s*s)
        cs=wedge(a[j],f[h])+wedge(a[h],f[j])
        q.append((electric+cs/4)*length*area/(density*2*mp.pi**2))
        ang+=speed*a[i][2]*(2*electric+cs/3)
    return q,ang*length*area/(density*4*mp.pi**2)


def numerical_inverse():
    worst = mp.mpf(0)
    samples = [
        (["1","1","1"],"1",False), (["1","1","1"],".99999",False),
        (["1.2",".85",None],".71",False), ([".61","1.4",None],".43",False),
        (["1","1","1"],None,True), (["1.17",".89",None],None,True),
    ]
    for index,(vals, electric, flat) in enumerate(samples):
        fields=list(map(mp.mpf,vals[:2]))
        fields.append(1/mp.fprod(fields))
        k0=sum(fields)**2-4*sum(a*b for a,b in combinations(fields,2))
        delta=mp.sqrt(-k0) if flat else mp.mpf(electric)
        k=0 if flat else delta**2+k0
        chi=0 if flat else -mp.mpf(1)/42
        e=abs(chi) if not flat else mp.mpf(7)/6
        area=mp.mpf("3.73") if flat else 2*mp.pi*chi/k
        length=delta*area/e
        q,j=surface_flux(fields,delta,k,area,length)
        out,curv,d,ar,l=invert(q,e,chi)
        expected=fields+[k,delta,area,length]
        reconstructed=out+[curv,d,ar,l]
        worst=max(worst,*(abs(a-b)/(1+abs(a)) for a,b in zip(expected,reconstructed)))
        if index==0:
            assert max(abs(x) for x in q) < mp.mpf("1e-59")
            assert abs(j+mp.mpf(1)/84)<mp.mpf("1e-59")
            assert abs(length*area/(2*mp.pi**2)-mp.mpf(1)/84)<mp.mpf("1e-59")
    assert worst < mp.mpf("1e-55")
    print("Six inversions using five-dimensional coordinate fluxes; maximum scaled discrepancy",mp.nstr(worst,8))


def presentation_test():
    # Orbifold line classes: alpha_i x_i = x for a regular point class x.
    # Pullback to the circle kills the Seifert line. In the finite group,
    # ord(T) = index(relations)/index(relations + T), computed via Smith form.
    cases=0
    nil_orders=set()
    for genus,orders in [(0,(2,3,7)),(0,(3,4,5)),(0,(2,2,3,5)),(1,(2,3)),
                         (0,(2,3,6)),(0,(2,4,4)),(0,(3,3,3)),(0,(2,2,2,2)),(1,())]:
        v=len(orders)
        chi=Fraction(2-2*genus-v)+sum(Fraction(1,a) for a in orders)
        for beta in product(*([b for b in range(1,a) if gcd(a,b)==1] for a in orders)):
            for central in (1,2,4):
                e=central-sum((Fraction(b,a) for a,b in zip(orders,beta)),Fraction(0))
                if e<=0:
                    continue
                ratio=-chi/e
                u,vden=ratio.numerator,ratio.denominator
                predicted=vden*lcm(*(a//gcd(a,u*b-vden) for a,b in zip(orders,beta)))
                rows=[[-1]+[a*int(i==j) for j in range(v)] for i,a in enumerate(orders)]
                rows.append([-central,*beta])
                t=[2-2*genus-v,*([1]*v)]
                def index(rs):
                    smith=smith_normal_form(sp.Matrix(rs),domain=sp.ZZ)
                    return abs(int(sp.prod(smith[i,i] for i in range(v+1))))
                direct=Fraction(index(rows),index(rows+[t]))
                assert predicted==direct
                if chi==0:
                    assert predicted==lcm(*orders)
                    nil_orders.add(predicted)
                cases+=1
    assert nil_orders=={1,2,3,4,6}
    triangles=[abs(1-sum(Fraction(1,x) for x in vals))
               for vals in combinations_with_replacement(range(2,33),3)
               if sum(Fraction(1,x) for x in vals)<1]
    assert min(triangles)==Fraction(1,42)
    print("Transverse torsion order versus independent Smith presentations:",cases,
          "fixtures. Euclidean orders",sorted(nil_orders))


if __name__=="__main__":
    algebra()
    numerical_inverse()
    presentation_test()
