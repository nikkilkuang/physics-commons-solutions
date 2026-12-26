"""One-horizon spin fan exclusions. All decisions use exact arithmetic."""
from fractions import Fraction as F
from math import gcd

import sympy as sp

from indicial import eigenvalue


E1 = (1, 0)
E2 = (0, 1)


def det(left, right):
    return left[0]*right[1] - left[1]*right[0]


def add(left, right):
    return tuple(a+b for a,b in zip(left,right))


def ancestors(ray):
    """Rays forced in every smooth subdivision containing ray."""
    left, right = E1, E2
    forced = set()
    while ray not in (left,right):
        middle = add(left,right)
        forced.add(middle)
        turn = det(middle,ray)
        if turn == 0:
            assert middle == ray
            break
        if turn > 0:
            left = middle
        else:
            right = middle
    return forced


def fan_with_cone(u,v):
    all_rays = ancestors(u) | ancestors(v) | {E1,E2,u,v}
    rays = [r for r in all_rays if det(u,r)<=0 or det(r,v)<=0]
    rays.sort(key=lambda r: F(r[1],sum(r)))
    for left,right in zip(rays,rays[1:]):
        assert (left,right)==(u,v) or det(left,right)==1
    return tuple(rays)


def dual_one(left,right):
    d = det(left,right)
    return F(right[1]-left[1],d), F(left[0]-right[0],d)


def background(fan):
    """Signed electric area and the two angular first moments."""
    vertices = [(0,0)]
    for left,right in zip(fan,fan[1:]):
        vertices.append(tuple(1-x for x in dual_one(left,right)))
    vertices.append((0,0))
    edges=list(zip(vertices,vertices[1:]))
    electric = 2*sum(det(a,b) for a,b in edges)
    angular = tuple(F(4,9)*sum(det(a,b)*(a[i]+b[i]) for a,b in edges) for i in range(2))
    return electric, angular


def horizon_forms(fan, u, v):
    """Each form is C+c_g g(k)+c_d d(k); the spin bound requires all >=0."""
    order=det(u,v)
    qt, lt = background(fan)
    dual = dual_one(u,v)
    q = (qt,F(1,order),0)
    l = [(lt[i],F(2,3*order)*(1-x),-x/order) for i,x in enumerate(dual)]
    return [tuple(x-m*y-n*z for x,y,z in zip(q,*l)) for m,n in [(0,0),(0,1),(1,0),(1,1)]]


def linear_interval(a,lo,hi):
    return (a*lo,a*hi) if a>=0 else (a*hi,a*lo)


def form_interval(form,klo,khi):
    blo,bhi=1/khi-1,1/klo-1
    def g(b):
        return b*(b+6)
    def d(b):
        return 2*b*b+4*b**3/9
    const,cg,cd=form
    gl,gh=linear_interval(cg,g(blo),g(bhi))
    dl,dh=linear_interval(cd,d(blo),d(bhi))
    return const+gl+dl,const+gh+dh


def candidate_roots():
    k=sp.symbols("k")
    upper=sp.Rational(4711,10000)
    assert (1-upper)*(5*upper+1)<8*upper**2
    assert 3*((1-upper)*6-upper)**2>10*(1+2*upper) and 2>3*upper
    # Independently count all roots in this interval including both parities.
    low=sp.Rational(1,7)
    assert 3*((1-low)*3-low)**2>10*(1+2*low)
    for n in (1,2):
        for l in range(1,n+1):
            poly=sp.Poly(eigenvalue(n+1,l*(l+1),k),k)
            while poly.eval(0)==0:
                poly=poly.exquo(sp.Poly(k,k))
            assert poly.count_roots(0,low)==0
    roots=[]
    for n in range(1,6):
        for l in range(1,n+1):
            poly=sp.Poly(eigenvalue(n+1,l*(l+1),k),k)
            intervals=poly.intervals(inf=low,sup=upper,eps=sp.Rational(1,10**18))
            assert len(intervals)==poly.count_roots(low,upper)
            for ((a,b),multiplicity) in intervals:
                assert multiplicity==1
                roots.append((n,l,F(a),F(b)))
    roots.sort(key=lambda r:r[2])
    assert all(s[3]<t[2] for s,t in zip(roots,roots[1:]))
    print("Nonradial roots between 1/7 and 0.4711, with (n,l) and bracket numerator over 10^12:")
    for n,l,lo,hi in roots:
        a=(lo*10**12).__floor__()
        assert hi<F(a+1,10**12)
        print(f"  ({n},{l}) in ({a}, {a+1})")
    return roots


def enumerate_fans(roots):
    survivors={}
    tested=0
    for order in range(2,18):
        below=[(i,j) for i in range(1,order+1) for j in range(i)
               if gcd(i,j)==1 and (i+j)%2]
        above=[(j,i) for i,j in below]
        for u in below:
            for v in above:
                if det(u,v)!=order or u>v[::-1]:
                    continue
                fan=fan_with_cone(u,v)
                if any(sum(r)%2==0 for r in fan):
                    continue
                tested+=1
                symmetric=fan==tuple(r[::-1] for r in reversed(fan)) and u==v[::-1]
                qt,_=background(fan)
                assert -qt/2>=2
                for r in fan[1:-1]:
                    assert -qt/2>=F((sum(r)-1)**2,r[0]*r[1])
                forms=horizon_forms(fan,u,v)
                allowed=[]
                for n,l,klo,khi in roots:
                    if l%2==0 and not symmetric:
                        continue
                    box=[form_interval(form,klo,khi) for form in forms]
                    if all(lo>=0 for lo,hi in box):
                        allowed.append((n,l,(10**12*klo).__floor__()))
                    else:
                        assert any(hi<0 for lo,hi in box)
                if allowed:
                    survivors[order,u,v]=allowed
    odd=(3,3,287854226376)
    even=(2,2,143573873253)
    dipole=(2,1,313068228783)
    expected={(2,E1,(1,2)):[odd]}
    for order in (3,5,7,9):
        j=(order-1)//2
        expected[order,(j+1,j),(j,j+1)]=([even,odd,dipole] if j==1 else [even])
        fan=fan_with_cone((j+1,j),(j,j+1))
        assert fan==tuple([(i+1,i) for i in range(j+1)]+[(i,i+1) for i in reversed(range(j+1))])
        qt,_=background(fan)
        assert qt==F(8,order)-8
    assert survivors==expected,survivors
    print(f"Enumerated {tested} spin normal chains up to exchange through determinant 17.")
    print("Spin one-horizon survivors (det, two incident normals, allowed grades and root brackets):")
    for (order,u,v),modes in sorted(survivors.items()):
        print(f"  {order}: {u}, {v}: {modes}")
    smallest=F(518920827378,10**12)
    upper=smallest+F(1,10**12)
    for (order,u,v),modes in survivors.items():
        for n,l,bracket in modes:
            _,_,klo,khi=next(r for r in roots if r[:2]==(n,l) and int(r[2]*10**12)==bracket)
            def area_squared(k):
                b=1/k-1
                return b**3*(b+4)/(27*order**2)
            assert area_squared(khi)>smallest**2
            if (order,bracket)==(3,dipole[2]):
                assert area_squared(klo)<upper**2
            else:
                assert area_squared(khi)>upper**2
    print("Spin one-lens minimum candidate area / (pi^2 ell^3) in (0.518920827378, 0.518920827379), at order 3.")


def check_refinement():
    a,b,d=sp.symbols("a b d",positive=True)
    h=a+b-1
    # Change in the conventional signed area when a ray a*u+b*v is inserted.
    first=sp.Matrix([0,h/b])
    second=sp.Matrix([h/a,0])
    assert sp.factor(first.row_join(second).det()/(2*d)+h**2/(2*a*b*d))==0
    assert sp.expand(h**2-2*a*b-(a-1)**2-(b-1)**2+1)==0
    for fan in [(E1,(1,2),E2),(E1,(2,1),(3,2),(1,1),(1,2),E2)]:
        direct_q,_=background(fan)
        coarse=[E1,E2]
        charges=[0]
        for i,r in enumerate(fan[1:-1]):
            left=coarse[i]
            right=coarse[i+1]
            det0=det(left,right)
            a0=F(det(r,right),det0)
            b0=F(det(left,r),det0)
            charges.append(charges[-1]-2*(a0+b0-1)**2/(a0*b0*det0))
            coarse.insert(i+1,r)
        assert direct_q==charges[-1]
    print("Triangle refinement law agrees with direct oriented polygon areas.")


if __name__=="__main__":
    check_refinement()
    enumerate_fans(candidate_roots())
