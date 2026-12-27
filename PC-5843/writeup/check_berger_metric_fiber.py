"""Recovering STU horizon data from Berger Ricci curvatures and the ambient trace."""
from itertools import combinations
import mpmath as mp
import numpy as np
import sympy as sp

from check_fixed_moduli_strength import determinant
from check_hopf_stu import gravitational_quartic, polynomial_matrix

R = sp.Rational


def ricci_at_point(metric, coords, at):
    """Calculate the Ricci tensor from metric jets, including the inverse jet."""
    n = len(coords)
    val = lambda x: x.subs(at)
    g = metric.applyfunc(val)
    inv = g.inv()
    dg = [metric.diff(x).applyfunc(val) for x in coords]
    ddg = [[metric.diff(x,y).applyfunc(val) for y in coords] for x in coords]
    dinv = [-inv*row*inv for row in dg]
    def lower(k,i,j):
        return (dg[i][k,j]+dg[j][k,i]-dg[k][i,j])/2
    def dlower(t,k,i,j):
        return (ddg[t][i][k,j]+ddg[t][j][k,i]-ddg[t][k][i,j])/2
    def gamma(k,i,j):
        return sum(inv[k,l]*lower(l,i,j) for l in range(n))
    def dgamma(t,k,i,j):
        return sum(dinv[t][k,l]*lower(l,i,j)+inv[k,l]*dlower(t,l,i,j) for l in range(n))
    G = [[[gamma(k,i,j) for j in range(n)] for i in range(n)] for k in range(n)]
    def ric(i,j):
        return sp.factor(sum(dgamma(k,k,i,j)-dgamma(j,k,i,k)
                    +sum(G[k][k][l]*G[l][i][j]-G[k][j][l]*G[l][k][i] for l in range(n))
                             for k in range(n)))
    return inv,sp.Matrix(n,n,ric)


def metric_and_matter():
    v,r,z,psi,phi=sp.symbols("v r z psi phi")
    a,b,k,d=sp.symbols("a b k d",positive=True)
    cut=sp.Matrix([[a/(1-z*z),0,0],
                   [0,a*(1-z*z)+b*z*z,b*z],[0,b*z,b]])
    inv,ric=ricci_at_point(cut,[z,psi,phi],{z:0})
    horizontal=1/a-b/(2*a**2); vertical=b/(2*a**2)
    assert (inv*ric-sp.diag(horizontal,horizontal,vertical)).applyfunc(sp.factor).is_zero_matrix
    five=sp.zeros(5)
    five[2:,2:]=cut
    five[0,0]=-r*r*d*d; five[0,1]=five[1,0]=1
    five[0,3]=five[3,0]=r*k*z
    five[0,4]=five[4,0]=r*k
    inv5,ric5=ricci_at_point(five,[v,r,z,psi,phi],{r:0,z:0})
    trace=(inv5*ric5).trace()
    assert sp.factor(trace-2*horizontal-vertical+2*d*d+3*k*k/(2*b))==0
    # Independent trace from the STU action and Kunduri-Lucietti potentials.
    g,x,y=sp.symbols("g x y",positive=True)
    X=[x,y,1/(x*y)]
    h=sum(X); U=sum(1/s for s in X); Y=h*h-4*U
    stress=sum((g*g*(h-2*s)**2-d*d)/6 for s in X)-20*g*g*U/3
    curvature=2*g*g*Y-d*d/2-3*g*g*h*h/2
    assert sp.factor(stress-curvature)==0
    D=d*d+g*g*Y
    assert sp.factor(trace.subs({a:1/D,b:d*d/D**2,k:g*h*d/D})-stress)==0
    print("Direct 3D and 5D Christoffel tensors reproduce both Berger Ricci eigenvalues and the independent Maxwell trace.")


def scalar_range_and_regular_models():
    z,x,y,D,g=sp.symbols("z x y D g",positive=True)
    u=sp.Symbol("u",positive=True)
    f=z**2-4*sp.sqrt(z)
    b=z**-4-4/z
    assert sp.factor((u-z)**2-4/z-(u+z)**2+4*(1/z+u*z))==0
    assert sp.simplify(((u-z)**2-4/z).subs(u,2/sp.sqrt(z))-f)==0
    assert sp.factor(((u-z)**2-4/z).subs(u,z+1/z**2)-b)==0
    # Derivative signs follow from 0<z<1.
    assert sp.simplify(f.diff(z)-2*(z**R(3,2)-1)/sp.sqrt(z))==0
    assert sp.factor(b.diff(z)-4*(z**3-1)/z**5)==0
    X=[x,y,1/(x*y)]
    h=sum(X); U=sum(1/s for s in X); Y=h*h-4*U
    mu=[4/(D*s) for s in X]
    a1=sum(mu); a2=sum(s*t for s,t in combinations(mu,2)); a3=sp.prod(mu)
    delta=a3*(1+g*g*a1)-g*g*a2*a2/4
    assert sp.factor(delta-64*(D-g*g*Y)/D**4)==0
    h0=R(7,2); E=sp.Integer(4); Y0=R(-7,4)
    A=1/(E+Y0); B=E/(E+Y0)**2
    assert (A,B)==(R(4,9),R(64,81))
    P=lambda w,h: w**3-h*w*w+(h*h-Y0)*w/4-1
    assert sp.factor(P(z,h0)-(z-2)*(z-1)*(z-R(1,2)))==0
    # On h0 < h < h0+.01 check fixed brackets, including extrema of
    # each quadratic in h. This covers the explicit degree-17 datum.
    for lo,hi in [(R(2,5),R(3,5)),(R(9,10),R(11,10)),(R(19,10),R(21,10))]:
        signs=[]
        for endpoint in [lo,hi]:
            critical=2*endpoint
            tests=[h0,h0+R(1,100)]+([critical] if h0<critical<h0+R(1,100) else [])
            ss={sp.sign(P(endpoint,h)) for h in tests}
            assert len(ss)==1 and 0 not in ss
            signs.append(ss.pop())
        assert signs[0]*signs[1]==-1
    print("Physical scalar intervals and regular KLR areas checked; Berger coefficients 4/9 and 64/81 hold throughout the example.")


def denominator_numerator(h,E,C,J,n):
    W=E+h*h
    U=(W-C)/4
    a=C
    ell=a*J
    shape=W+2*a
    v=ell-n*n*W
    norm=8*U*U/3-8*h
    cube=16*U**3/9-8*h*U+24
    m=v*v-shape*n*n*W/3
    mix=v*v+(W-4*ell)*v-ell*W
    grav=(v**4+(2*W+4*shape/3)*v**3
          +(W*W+8*shape*W/3-10*shape*ell/3)*v*v
          +(4*shape*W*W/3-14*shape*ell*W/3)*v
          +shape**2*ell**2-4*shape*ell*W*W/3)
    return ((grav-24*norm*ell**2)*(m*m-8*norm*n**4*W**2/3)
            +8*mix*mix*(norm*m-4*n*n*cube*W)/3)


def nonzero_resonance_polynomials():
    h,E,C,J,n=sp.symbols("h E C J n")
    # W is first independent to check both complex-pole coefficients
    # without using division by h^2+E.
    W=sp.Symbol("W")
    raw=denominator_numerator(h,W-h*h,C,J,n)
    assert sp.factor(raw.subs(W,0)-C**8*J**6*(J-2)**2)==0
    assert sp.factor(raw.subs(J,2).diff(W).subs(W,0)+9216*n*n*C**4*(4+C*h))==0
    for (X,E0) in [([R(1,2),sp.S.One,sp.Integer(2)],4),
                    ([R(1,3),R(1,2),sp.Integer(6)],1),
                    ([R(1,2),R(1,2),sp.Integer(4)],9),
                    ([sp.S.One]*3,5)]:
        hv=sum(X); U=sum(1/x for x in X); Y=hv*hv-4*U
        C0=E0+Y; assert C0>0
        A=C0/(E0+hv*hv); S=1+2*A
        t=[1/(x*U) for x in X]
        gi=[A+(1-A)*x for x in t]
        centered=[(1-A)*(x-R(1,3))/2 for x in t]
        for j,order in [(1,1),(1,3),(3,2),(5,4)]:
            ell=A*j*(j+1)
            target=(ell-order**2)*sp.eye(8)-sp.Matrix(polynomial_matrix(gi,ell,0,S))
            matrix_det=target.det()
            direct=determinant(ell-order**2,ell,order,S,sum(x*x for x in centered),sum(x**3 for x in centered))
            assert matrix_det==direct
            p=sp.Poly(denominator_numerator(h,E0,C0,j*(j+1),order),h)
            assert p.degree()<=16 and not p.is_zero
            assert p.eval(hv)==(E0+hv*hv)**8*matrix_det
    print("All-order pole certificates and 16 comparisons with the original eight-component angular matrix passed.")


def independent_curvature_example():
    mp.mp.dps=75
    h=mp.mpf(7)/2+(mp.root(2,17)-1)/100
    E=mp.mpf(4); Y=-mp.mpf(7)/4; C=E+Y
    values=mp.polyroots([1,-h,(h*h-Y)/4,-1])
    mu=[4/(C*x) for x in values]
    # Evaluate the area in the original KLR variables.
    U=sum(1/x for x in values)
    pair=sum(s*t for s,t in combinations(mu,2))
    delta=(1+sum(mu))*mp.fprod(mu)-pair**2/4
    trace_stress=sum(((sum(values)-2*x)**2-E)/6 for x in values)-20*U/3
    curvature=2*Y-E/2-3*h*h/2
    err=max(abs(mp.fprod(values)-1),abs(sum(values)**2-4*U-Y),
            abs(trace_stress-curvature),abs(delta-64*E/C**4))
    assert err<mp.mpf("1e-70")
    print("Degree-17 example: scalar sum",mp.nstr(h,18),"; spacetime Ricci scalar",mp.nstr(curvature,18),
          "; independent field/area discrepancy",mp.nstr(err,5))


def round_data_and_crossings():
    v,w,E,p=sp.symbols("v w E p",positive=True)
    q=w*(w+1)
    unscaled=[sp.S.One,w*w,(w+1)**2]
    assert sp.expand(sum(unscaled)**2-4*sum(a*b for a,b in combinations(unscaled,2)))==0
    assert sp.factor(sp.prod(unscaled)-q**2)==0
    assert sp.factor(sum(unscaled)-2*(q+1))==0
    hfun=2*(v+1)/v**R(2,3)
    assert sp.simplify(hfun.diff(v)-2*(v-2)/(3*v**R(5,3)))==0
    A=sp.Symbol("A")
    size=sp.Poly((1-A)**3-3600*A**3,A)
    assert size.is_irreducible and size.count_roots(-sp.oo,sp.oo)==1
    assert R(16,60)==R(4,15) and R(64,60**2)==R(4,225)
    # Independent Sturm and real symmetric matrix evaluations of the
    # two largest radial exponents on one fixed round metric, g=1,d=2.
    floors={}
    for h in map(sp.Integer,(4,5)):
        E=sp.Integer(4); U=h*h/4; A=E/(E+h*h); S=1+2*A
        e2=h/U**2; e3=1/U**3
        norm=(1-A)**2*(R(1,6)-e2/2)
        cub=(1-A)**3*(R(1,36)-e2/8+3*e3/8)
        t_roots=sp.nroots(v**3-v*v+e2*v-e3)
        ts=[float(x) for x in t_roots]
        assert min(ts)>0 and abs(sum(ts)-1)<1e-12
        for j in (40,80,160):
            ell=A*j*(j+1); z=v-ell
            m=v*v+S*z/3; b=v*v+(1-4*ell)*v-ell
            D=((gravitational_quartic(v,ell,0,S)-24*norm*ell**2)*(m*m-8*norm*z*z/3)
               +8*b*b*(norm*m+4*z*cub)/3)
            (lo,hi),_=sp.intervals(sp.Poly(D,v),eps=R(1,10**8))[0]
            fl=int(sp.floor(sp.sqrt(ell-hi)))
            assert sp.floor(sp.sqrt(ell-lo))==fl
            Ad=float(A); ef=float(ell); sf=float(S)
            bvec=np.sqrt(Ad+(1-Ad)*np.array(ts))
            sym=np.zeros((8,8))
            sym[0,0],sym[7,7]=-1,2*Ad
            sym[1:4,1:4]=np.diag(2*bvec*bvec-sf)-np.outer(bvec,bvec)
            sym[4:7,4:7]=-np.outer(bvec,bvec)
            for i in range(3):
                sym[0,1+i]=sym[1+i,0]=bvec[i]*np.sqrt(ef)
                sym[7,4+i]=sym[4+i,7]=bvec[i]*np.sqrt(ef-2*Ad)
                for k in range(3):
                    if i!=k:
                        sym[1+i,4+k]=sym[4+k,1+i]=bvec[3-i-k]*np.sqrt(ef)
            assert int(np.floor(np.sqrt(ef-np.linalg.eigvalsh(sym)[0])))==fl
            floors[h,j]=fl
    print("Fixed round metric, endpoint floors of largest exponent at h=4,5:",
          [(j,floors[4,j],floors[5,j]) for j in (40,80,160)])
    print("At squared electric strength 1 and h^3=60 the exact size polynomial has one real root and two nonreal conjugates.")


if __name__=="__main__":
    metric_and_matter()
    scalar_range_and_regular_models()
    nonzero_resonance_polynomials()
    independent_curvature_example()
    round_data_and_crossings()
