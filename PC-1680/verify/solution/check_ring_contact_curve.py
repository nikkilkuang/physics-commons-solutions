"""Check the contact curve directly from the original five-dimensional metric."""
from functools import cache
from math import comb
from pathlib import Path

from flint import fmpz_mpoly_ctx
import mpmath as mp

from check_ring_frame import direct_determinant


def gram_elimination():
    # In PS (1), H(x,y) det Gram(T,Z)=F(x,y)+2d J(x,y)-d^2 F(y,x).
    # Clear the denominators in (3) of PS with X=lambda*x, Y=lambda*y, L=lambda^2.
    ctx = fmpz_mpoly_ctx.get(("r","X","Y","L"))
    r,X,Y,L = ctx.gens()
    d=2
    nu=r*r
    E=1-nu

    def numerator_f(x,y):
        def metric_g(z):
            return (L-z*z)*(L*(1+z)+nu*z*z)

        first = (E**2-L)*(1+nu)+y*(1-L+2*nu-3*nu**2)
        second = (2*L**3+x*L**2*(E**2+L)+x**2*L*(E**2-L)*(1+nu)
                  +x**3*L*(1-L-3*nu**2+2*nu**3)-x**4*E*nu*(-1+L+nu**2))
        return L*metric_g(x)*(L-y**2)*first+metric_g(y)*second

    j = r*L*(X-Y)*(L-X*X)*(L-Y*Y)*(L*(1+L-nu**2+2*(X+Y)*nu)-X*Y*nu*(1-L-nu**2))
    gram = numerator_f(X,Y)+2*d*j-d*d*numerator_f(Y,X)
    num,den = r*E**2,(d-r)*(1-d*r)
    n=gram.degrees()[3]
    physical = sum(ctx.from_dict({(i,j,k,0):a})*num**l*den**(n-l)
                   for (i,j,k,l),a in gram.terms())
    physical,rem=divmod(physical,(1-d*r)*Y+E)
    assert not rem
    free=[f for f,m in physical.factor()[1] if f.degrees()[2]>0]
    assert len(free)==1 and tuple(free[0].degrees())==(19,4,3,0)
    along_y=[f for f,m in free[0].discriminant("Y").factor()[1] if f.degrees()[1]>0]
    assert len(along_y)==1 and tuple(along_y[0].degrees())==(52,16,0,0)
    along_x=along_y[0].discriminant("X")
    # Compare the degree-84 factor including all coefficients, and its multiplicity.
    expected=ctx.constant(0)
    for line in Path(__file__).with_name("ring_contact_curve.txt").read_text().splitlines():
        if line and not line.startswith("#"):
            i,j,a=map(int,line.split())
            expected += a*2**i*sum(comb(j,k)*r**(42-j+2*k) for k in range(j+1))
    expected //= expected.content()
    factor=[(f,m) for f,m in along_x.factor()[1] if f.degrees()[0]==84]
    assert len(factor)==1 and factor[0][1]==1 and factor[0][0] in (expected,-expected)
    print("Unseparated PS Gram determinant: degrees (19,4,3), projected degrees (52,16), same simple 84-degree factor.")


@cache
def full_metric_shape(d):
    qx=mp.sqrt(1-d**-2)
    def shape(b):
        return (1-b*qx)/(1+b*qx)

    def determinant(X,j,b):
        t=shape(b)
        u=2*mp.sqrt(t)/(d*(1+t)+mp.sqrt(d**2*(1+t)**2-4*t))
        x=(X-u)/(1-u*X)
        _,scaled=direct_determinant(u,t,x,j)
        return scaled*(1-u*X)**4/(1-u)**6

    def equations(X,j,b):
        point=(X,j,b)
        return (determinant(*point),mp.diff(determinant,point,(1,0,0)),
                mp.diff(determinant,point,(0,1,0)))

    root=tuple(mp.findroot(equations,tuple(map(mp.mpf,(".003",".66",".032"))),tol=mp.mpf("1e-75")))
    assert max(abs(v) for v in equations(*root)) < mp.mpf("1e-71")
    return shape(root[2])


def numerical_checks():
    mp.mp.dps=110
    quartic=list(map(mp.mpf,(65808660359,755544592,27119307,1401094,107968)))
    coeff=mp.mpf(".09014848354886890649269928843989698191491282")
    for d in map(mp.mpf,("1.000000000001","1.000001","1.02","2","10","100")):
        t=full_metric_shape(d)
        x=1-d**-2
        beta=(1-t)/(1+t)
        # Recover y directly from beta^2=x*y^2/(4+4*y+x*y^2).
        k=beta**2/(x*(1-beta**2))
        measured=2*(k+mp.sqrt(k*k+k))
        approx=mp.polyval(quartic[::-1],x)/10**12
        assert abs(measured-approx)<mp.mpf("1e-9")
        print("Five-dimensional metric d, shape, quartic y error:",mp.nstr(d,16),mp.nstr(t,23),
              mp.nstr(measured-approx,9))
        if d==2:
            assert mp.mpf(".945850540797048463206139246797884698619391229235994424790573") < t
            assert t < mp.mpf(".945850540797048463206139246797884698619391229235994424790575")
        if d<mp.mpf("1.000002"):
            h=d-1
            subleading=(t-1+coeff*mp.sqrt(h))/h
            assert abs(subleading-coeff**2/2)<mp.sqrt(h)
            print("Equal-velocity subleading term from the metric:",mp.nstr(subleading,14))
    d=mp.mpf(2)
    est=[]
    for h in map(mp.mpf,(".0001",".00005")):
        est.append((full_metric_shape(d+h)-2*full_metric_shape(d)+full_metric_shape(d-h))/h**2)
    assert est[0]>0 and abs(est[1]-est[0])<mp.mpf("1e-8")
    print("Five-dimensional metric second shape derivative at d=2, two differences:",
          *(mp.nstr(v,12) for v in est))


if __name__ == "__main__":
    gram_elimination()
    numerical_checks()
