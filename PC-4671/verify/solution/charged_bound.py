"""Spin-c Nester identity checks and sharpened double-horizon bounds."""
from fractions import Fraction as F
from math import isqrt

import sympy as sp

from double_orders import possible, rows
from spin_fans import candidate_roots


def clifford_checks():
    I = sp.I
    sx = sp.Matrix([[0,1],[1,0]])
    sy = sp.Matrix([[0,-I],[I,0]])
    sz = sp.diag(1,-1)
    product = sp.kronecker_product
    spatial = [I*product(sx,sp.eye(2)),I*product(sy,sp.eye(2)),
               I*product(sz,sx),I*product(sz,sy)]
    g = [-spatial[0]*spatial[1]*spatial[2]*spatial[3],*spatial]
    assert g[4] == g[0]*g[1]*g[2]*g[3]
    unit = sp.eye(4)
    zero = sp.zeros(4)
    for i in range(5):
        for j in range(5):
            assert g[i]*g[j]+g[j]*g[i] == (2*unit if i==j==0 else -2*unit if i==j else zero)
    # All fields are arbitrary real indeterminates. Fix a local gauge A_i=0 at the test point.
    E = sp.symbols("E1:5",real=True)
    B = sp.zeros(4)
    for i in range(4):
        for j in range(i+1,4):
            B[i,j] = sp.Symbol(f"B{i+1}{j+1}",real=True)
            B[j,i] = -B[i,j]
    def pieces(magnetic, sign):
        field = sp.zeros(5)
        field[1:,1:] = magnetic
        for i in range(4):
            field[i+1,0] = E[i]
            field[0,i+1] = -E[i]
        cliff = sum((2*field[i,j]*g[i]*g[j] for i in range(5) for j in range(i+1,5)),zero)
        fterms = [(-cliff*g[i]/4 - sum((field[i,j]*g[j] for j in range(5)),zero)/2)/sp.sqrt(3)
                  for i in range(1,5)]
        dirac = sum((g[i+1]*fterms[i] for i in range(4)),zero)
        # The Gauss constraint converts the differentiated electric term to the Pfaffian.
        pfaffian = magnetic[0,1]*magnetic[2,3]-magnetic[0,2]*magnetic[1,3]+magnetic[0,3]*magnetic[1,2]
        bij = sum((magnetic[i,j]*spatial[i]*spatial[j] for i in range(4) for j in range(i+1,4)),zero)
        derivative = -2*pfaffian*g[0]+sign*I*sp.sqrt(3)*bij
        matter = (sum(e**2 for e in E)/2+sum(magnetic[i,j]**2 for i in range(4) for j in range(i+1,4))/2)*unit
        matter -= sum((magnetic[i,j]*E[j]*g[0]*spatial[i] for i in range(4) for j in range(4)),zero)
        quadratic = sum((fterms[i].H*spatial[i]*spatial[j]*fterms[j]
                         for i in range(4) for j in range(4) if i!=j),zero)
        # The adjoint sum in the gauging term is dirac-dirac.H since gamma_i is skew-Hermitian.
        matrix = matter+derivative+sign*3*I*(dirac-dirac.H)/2-quadratic
        assert matrix.applyfunc(sp.expand) == zero
        return dirac-2*sign*I*unit
    a = pieces(B,1)
    b = pieces(-B,-1)
    assert (a.H-b).applyfunc(sp.expand) == zero
    # Mean curvature zero makes the only additional zero-order extrinsic trace vanish.
    print("Arbitrary electric and magnetic data give M=M'=0 and the stated Dirac formal adjoint in dimension five.")
    q,j,h=sp.symbols("q j h",real=True)
    charge = I*j*g[0]*g[1]*g[2]+I*h*g[0]*g[3]*g[4]-q*g[0]
    assert set(charge.eigenvals())=={-q+j+h,-q-j-h,q+j-h,q-j+h}
    print("Four boundary eigenvalues give the charged sum and difference angular inequalities.")


def extra_form(p,q):
    a = p+q-1
    t = F(-2*a*a,p*q)
    # From -L_1-L_2 in the coefficient order G_1,G_2,d_1,d_2,1.
    return (-F(2*a,3*q*q),-F(2*a,3*p*p),F(1,q)-F(p-1,q*q),
            F(1,p)-F(q-1,p*p),-F(2*a,9)*t*(F(1,p)+F(1,q)))


def rectangle_count(p,q,box):
    forms = [*rows(p,q),extra_form(p,q)]
    count = depth = 0
    stack = [(*box,0)]
    while stack:
        x,X,y,Y,j = stack.pop()
        count += 1
        depth = max(depth,j)
        if not possible(forms,x,X,y,Y):
            continue
        assert j<28,(p,q,x,X,y,Y)
        if j%2==0:
            c = (x+X)/2
            stack.extend([(x,c,y,Y,j+1),(c,X,y,Y,j+1)])
        else:
            c = (y+Y)/2
            stack.extend([(x,X,y,c,j+1),(x,X,c,Y,j+1)])
    return count,depth


def order_checks():
    cap = F(99,40)
    for p,q,box in [(2,3,(0,cap,0,cap)),(1,2,(0,F(9,8),0,cap)),(1,3,(0,F(9,8),0,cap))]:
        count,depth = rectangle_count(p,q,box)
        print(f"({p},{q}), b bounds {box}: excluded in {count} rational rectangles, maximum depth {depth}.")


def sphere_checks():
    # On 0<=b<=9/8 the inequality p(b)>=-2b is slightly too strong. Use the exact endpoint.
    coef = lambda x: 4-4*x/3-4*x*x/9
    first = F(9,8)
    assert coef(first) == F(31,16)
    assert F(8,9)/coef(first)<F(1,2)
    assert coef(F(1,2))==F(29,9)
    B = F(8,29)
    assert F(10,3)*B*(B+6)+2*B*B+F(4,9)*B**3 < F(64,9)
    roots = candidate_roots()
    assert [r[:2] for r in roots if r[1]%2 and r[2]<F(8,17)]==[(3,3),(2,1)]
    # Bound limiting observables using an outward bracket on sqrt(21).
    digits=10**32
    root=isqrt(21*digits**2)
    lo,hi=(2+F(root,digits))/3,(2+F(root+1,digits))/3
    def polynomials(b):
        g=b*(b+6)
        d=2*b*b+F(4,9)*b**3
        return g-2,4*g/3+d-F(28,9),b**3*(b+4)/27
    left,right=polynomials(lo),polynomials(hi)
    grid=10**12
    nums=[15979629476558,35185746058640,1556762482135]
    for i,n in enumerate(nums):
        mod=2 if i==2 else 1
        assert F(n,grid)**mod<left[i]<=right[i]<F(n+1,grid)**mod
    # At the limiting pair all causal inequalities and the additional BPS row are strict.
    from double_gaps import inequalities
    for b in [lo,hi]:
        k=1/(1+b)
        assert min(inequalities(k,F(1),F(1)))>0
    assert possible([extra_form(1,1)],lo,hi,0,0)
    gmin,dmin=lo*(lo+6),2*lo*lo+F(4,9)*lo**3
    assert dmin+F(8,9)>F(2,3)*hi*(hi+6)
    print("Only k_o and (15-3 sqrt(21))/4 remain for the larger spherical component.")
    print("Infimum grid numerators / 10^12 for Q/S, mass and area:",nums)
    import mpmath as mp
    mp.mp.dps=60
    k = mp.findroot(lambda k:4*k*k-30*k+9,mp.mpf("0.31"))
    q = (1+2*k)**2/k**2-11
    d = 2*(1-k)**2*(7*k+2)/(9*k**3)
    mass = 4*(q+2)/3+d-mp.mpf(28)/9
    area=(1-k)*mp.sqrt((1-k)*(1+3*k))/(3*mp.sqrt(3)*k**2)
    assert all(n<x*grid<n+1 for n,x in zip(nums,[q,mass,area]))
    print("Independent 60-digit reference-flux and area formulas agree with all three enclosures.")


if __name__=="__main__":
    clifford_checks()
    order_checks()
    sphere_checks()
