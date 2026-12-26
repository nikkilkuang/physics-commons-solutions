"""Finite polynomial tensor packet for the physical ring crossing."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod

import numpy as np

import enclose_ring_finite_wall as wall
from validated.series import CAP, LD, Poly, magnitude, up
from validated.arrayball import Ball, contract, sqrt as ball_sqrt

REFERENCE = Fraction("0.5527931886")
SREF = (REFERENCE-wall.SIGMA_MID)/wall.SIGMA_RADIUS
SMALL = (3, 9, 9)


def trim(value):
    if not isinstance(value, Poly):
        return value
    keep = tuple(slice(n) for n in SMALL)
    if all(n <= lim for n, lim in zip(value.c.shape, SMALL)):
        return value
    tail = value.c.copy()
    tail[keep] = 0
    return Poly.from_array(value.c[keep].copy(), up(value.err+magnitude(tail)))


def indexed_product(rule, first, second):
    """Multiply and sum the nonzero series with equal contracted slot indices."""
    left, right = rule.split("->")[0].split(",")
    target = rule.split("->")[1]
    shared = [s for s in left if s in right]
    li, ri = [left.index(s) for s in shared], [right.index(s) for s in shared]
    select = [left.index(s) if s in left else len(left)+right.index(s) for s in target]
    groups = {}
    for ids, v in np.ndenumerate(second):
        if isinstance(v, Poly):
            groups.setdefault(tuple(ids[j] for j in ri), []).append((ids, v))
        else:
            assert v == 0
    result = np.zeros((5,)*len(target), dtype=object)
    for ids, v in np.ndenumerate(first):
        if isinstance(v, Poly):
            for js, w in groups.get(tuple(ids[j] for j in li), ()):
                indices = ids+js
                key = tuple(indices[k] for k in select)
                result[key] += trim(v*w)
        else:
            assert v == 0
    return result


def curvature_series(geom):
    # The coordinate convention for R_abcd and the dV term is (2) of the
    # finite-wall proof. Every intermediate product has an l1 remainder.
    inv, dg, ddg = [np.vectorize(trim, otypes=[object])(x) for x in geom[1:4]]
    def lower(g):
        return (g.transpose(1,0,2)+g.transpose(1,2,0)-g)*.5
    lo = lower(dg)
    gam = indexed_product("st,tab->sab",inv,lo)
    riem = (ddg.transpose(2,0,1,3)+ddg.transpose(0,2,3,1)
            -ddg.transpose(2,0,3,1)-ddg.transpose(0,2,1,3))*.5
    quad = indexed_product("mad,mbc->abcd",lo,gam)
    riem += quad-quad.swapaxes(2,3)
    dv = np.zeros((5,5), dtype=object)
    for i in (3,4):
        dinv = -indexed_product("st,tp->sp",inv,dg[i])
        dinv = indexed_product("sp,pq->sq",dinv,inv)
        dgam = indexed_product("st,tab->sab",dinv,lo)+indexed_product("st,tab->sab",inv,lower(ddg[i]))
        dv[i] = indexed_product("ab,pab->p",dinv,gam)+indexed_product("ab,pab->p",inv,dgam)
    left = indexed_product("ab,pai->pbi",inv,gam)
    whole = -2*indexed_product("pbi,qbj->ijpq",left,gam)
    raised = indexed_product("ipjq,pa->iajq",riem,inv)
    whole -= 2*indexed_product("iajq,qb->ijab",raised,inv)
    for i,j,p in product(range(5), repeat=3):
        whole[i,j,p,j] += dv[i,p]
        whole[i,j,i,p] += dv[j,p]
    raw = np.zeros((15,15,*CAP),dtype=LD)
    error = np.zeros((15,15),dtype=LD)
    for b,(i,j) in enumerate(wall.PAIRS):
        for a,(p,q) in enumerate(wall.PAIRS):
            entry = whole[i,j,p,q]
            if p!=q:
                entry += whole[i,j,q,p]
            if isinstance(entry,Poly):
                raw[b,a] = entry.dense()
                error[b,a] = entry.err
    f,fi = wall.basis_balls()
    # Transform polynomial coefficients and their l1 tails separately so that
    # the tail of each original entry is counted just once.
    flat = Ball(raw.reshape(15,15,-1))
    co = contract("ab,bck->ack",fi,contract("abk,bc->ack",flat,f))
    tail = contract("ab,bc->ac",Ball(fi.abs_upper()),
                    contract("ab,bc->ac",Ball(error),Ball(f.abs_upper()))).abs_upper()
    return co.mid.reshape(15,15,*CAP), up(np.sum(co.rad,axis=2)+tail)


def separated_series():
    from verify_ring_frame import metric_polynomial
    from validated.series import number
    with np.load(wall.HERE/"ring_trial_32768.npz",allow_pickle=False) as data:
        x0,j0 = map(Fraction.from_float, data["center"])
        kx,kj = [Fraction.from_float(data["frame"][i,i])*wall.WIDTH[i-3] for i in (3,4)]
    t0 = Fraction(".945850540797048463205")-wall.SIGMA_MID/wall.N
    t = number(t0)-number(wall.SIGMA_RADIUS/wall.N)*Poly.variable(0)
    t.err = up(t.err+LD("5.1e-21"))
    u = 2*t.sqrt()/(2*(1+t)+(4*(1+t)**2-4*t).sqrt())
    u0 = Fraction.from_float(float(u.c[0,0,0]))
    x,j = number(x0)+number(kx)*Poly.variable(1), number(j0)+number(kj)*Poly.variable(2)
    y = -1-(1-u)*j/u
    lam, nu = u*(1+t), u**2*t
    h = (1+lam**2-nu**2+2*lam*nu*(1-x**2)*y+2*x*lam*(1-y**2*nu**2)
         +x**2*y**2*nu*(1-lam**2-nu**2))
    denom = 2*lam**2*(1-x**2)*(1+u*x)*(1+u*t*x)*(y**2-1)*(1+u*t*y)*h
    # Translate the exact numerator one variable at a time before enclosing
    # it. This preserves the cancellations at the nearly null orbit.
    terms = {tuple(ids):Fraction(int(c)) for ids,c in metric_polynomial().terms()}
    for axis,mid in enumerate((u0,t0,x0,j0)):
        moved = {}
        for index,value in terms.items():
            k = index[axis]
            for i in range(k+1):
                key = index[:axis]+(i,)+index[axis+1:]
                moved[key] = moved.get(key,0)+value*comb(k,i)*mid**(k-i)
        terms = moved
    numerator = wall.number(0)
    dt = -number(wall.SIGMA_RADIUS/wall.N)*Poly.variable(0)
    dt.err = up(dt.err+LD("5.1e-21"))
    s = (u-number(u0), dt, Poly.variable(1), Poly.variable(2))
    maxdegree = tuple(max(index[i] for index in terms) for i in range(4))
    powers = [[v**i for i in range(degree+1)] for v,degree in zip(s,maxdegree)]
    for ids,value in terms.items():
        val = number(value*kx**ids[2]*kj**ids[3])
        for axis,i in enumerate(ids):
            if i:
                val *= powers[axis][i]
        numerator += val
    result = numerator*((x-y)*u*(1-nu))**2/denom
    return wall.scalar_coeff(wall.N*result)


def improved_parts(geom):
    kin,_,(spin,serr),drift = wall.wave_parts(geom)
    z,zerr = curvature_series(geom)
    pot = separated_series()
    print("Separated scaled potential remainder", float(pot[1]),flush=True)
    a = Ball(spin)+Ball(z)/wall.N
    err = up(serr+zerr/wall.N+np.sum(a.rad,axis=(2,3,4)))
    print("Zeroth-order absolute series remainder, max slot and Frobenius norm",
          float(zerr.max()),float(np.linalg.norm(zerr)),flush=True)
    return kin,pot,(a.mid,err),drift


@lru_cache(maxsize=None)
def hermite_transform(size):
    transform = Ball.zeros((size,size))
    for n in range(size):
        for k in range(n%2,n+1,2):
            value = Fraction(factorial(n),2**n*factorial((n-k)//2)*factorial(k))
            transform[k,n] = wall.rb(value)*wall.rb(Fraction(2**k*factorial(k))).sqrt()
    return transform


def exact_gaussian_norm(polynomial):
    a,b,_=polynomial.mid.shape
    # Each contraction here has up to 36 terms; use two blocks so that
    # each dot respects the at-most-25-products rule of the Ball kernel.
    h0,h1=hermite_transform(a),hermite_transform(b)
    first = sum(contract("ki,ija->kja",h0[:,i:i+20],polynomial[i:i+20])
                for i in range(0,a,20))
    both = sum(contract("lj,kja->kla",h1[:,j:j+20],first[:,j:j+20])
               for j in range(0,b,20))
    return up(np.sqrt(np.sum(both.abs_upper()**2)))


@lru_cache(maxsize=None)
def tail_moment(axis,k,harmonic=None,widths=None):
    # Two-sided normal integral over y^2>a, via one integration by parts.
    widths=wall.WIDTH if widths is None else widths
    harmonic=wall.N if harmonic is None else harmonic
    a=(Fraction(17,20)*widths[axis])**2*harmonic*wall.W[axis]
    upper=1/sum(a**j/factorial(j) for j in range(129))
    edge=wall.rb(upper)/wall.rb(3*a).sqrt()
    value=edge
    for j in range(1,k+1):
        value=wall.rb(a**j)*edge+wall.rb(Fraction(2*j-1,2))*value
    return value.sqrt().abs_upper()


def tail_norm(field,axis,harmonic=None,widths=None):
    total=LD(0)
    for i,j in np.ndindex(field.mid.shape[:2]):
        powers=i,j
        total+=np.linalg.norm(field[i,j].abs_upper())*tail_moment(axis,powers[axis],harmonic,widths)*wall.gaussian_moment(powers[1-axis])
    return up(total)


def polarization(geom):
    bank=wall.Bank()
    ids=[bank.add(a) for a in geom[:2]]
    bank.prepare()
    b0=wall.basis_balls()[0][:,0]
    h=Ball.zeros((5,5))
    for v,(i,j) in enumerate(wall.PAIRS):
        h[i,j]=h[j,i]=b0[v]
    lower,upper=LD(50),LD(0)
    for mono in wall.grid(16,64):
        vals=bank.evaluate(mono)
        g,q=[bank.unpack(vals,k) for k in ids]
        det=sum(g[:,0,i]*(g[:,1,(i+1)%3]*g[:,2,(i+2)%3]-g[:,1,(i+2)%3]*g[:,2,(i+1)%3]) for i in range(3))
        mu=ball_sqrt(-det*g[:,3,3]*g[:,4,4])
        def mass(inv):
            uph=contract('nai,ij->naj',inv,h)
            uph=contract('naj,njb->nab',uph,inv)
            return mu*contract('ab,nab->n',h,uph)
        val=mass(q)
        lower=min(lower,np.min(val.mid-val.rad))
        normal=-q[:,:,0]/ball_sqrt(-q[:,0,0,None])
        plus=q+2*normal[:,:,None]*normal[:,None,:]
        upper=max(upper,np.max(mass(plus).abs_upper()))
    assert lower>LD(".587001") and upper<LD("2.313999")
    print("Natural Lorentzian ground contraction lower and reflected upper",float(lower),float(upper))


def saved_packet():
    degree = 10
    expected = {(i,n-i) for n in range(degree+1) for i in range(n+1)}
    values = np.zeros((degree+1,degree+1,15),dtype=np.int64)
    for line in (wall.HERE/"ring_physical_packet.txt").read_text().splitlines()[1:]:
        i,j,*coeffs = map(int,line.split())
        expected.remove((i,j))
        assert len(coeffs)==15 and max(map(abs,coeffs))<2**53
        values[i,j]=coeffs
    assert not expected
    return values


def test(parts):
    integers = saved_packet()
    degree = len(integers)-1
    proposed,_ = wall.propose_packet(parts,float(SREF),degree)
    regeneration = int(np.max(np.abs(proposed-integers)))
    print("Degree-ten packet regeneration, maximum dyadic integer discrepancy",regeneration,flush=True)
    assert regeneration <= 4
    p = Ball(integers.astype(LD)*LD(2)**-44)
    d = [wall.gauss_derivative(p,i) for i in range(2)]
    dd = [wall.gauss_derivative(d[i],i) for i in range(2)]
    kin,pot,spin,drift = parts
    polys = []
    errors=[]
    for power in range(3):
        result = Ball.zeros((CAP[1]+degree+4,CAP[2]+degree+4,15))
        loss = wall.add_product(result,wall.oscillator_coeff(pot,0,power),p,Ball(1))
        loss += wall.add_product(result,wall.oscillator_coeff(spin,0,power),p,Ball(1))
        for i in (0,1):
            loss += wall.add_product(result,wall.oscillator_coeff(kin[i],0,power),dd[i],-wall.rb(wall.W[i]))
            loss += wall.add_product(result,wall.oscillator_coeff(drift[i],0,power),d[i],wall.rb(wall.W[i]/wall.N).sqrt())
        polys.append(result)
        errors.append(loss)
    s0 = wall.rb(SREF)
    central = polys[0]+s0*(polys[1]+s0*polys[2])
    var = polys[1]+s0*polys[2]
    var[0,0,0] = var[0,0,0]-wall.rb(wall.B*wall.SIGMA_RADIUS)
    # p0+p1*S+p2*S^2 = central + (S-S0)(p1+(S+S0)p2)
    poly0 = exact_gaussian_norm(central)
    slope_error = up((exact_gaussian_norm(var)+exact_gaussian_norm(polys[2]))/wall.rb(wall.SIGMA_RADIUS).abs_lower())
    cut = LD(0)
    gaussian = Ball(np.ones((1,1,1),dtype=LD))
    row_loss = LD(0)
    tails = LD(0)
    for i,(l,w) in enumerate(zip(wall.WIDTH,wall.W)):
        pa = tail_norm(p,i)
        da = tail_norm(d[i],i)
        d1,d2 = [wall.rb(v).abs_upper() for v in (2/(Fraction(3,20)*l),10/(Fraction(3,20)*l)**2)]
        kmax = up(kin[i][1]+magnitude(kin[i][0]))
        bmax = up(np.linalg.norm(np.sum(abs(drift[i][0]),axis=(2,3,4))+drift[i][1]))
        cut += kmax*(2*d1*wall.rb(wall.N*w).sqrt().abs_upper()*da+d2*pa)/wall.N+bmax*d1*pa/wall.N
        tails += tail_norm(gaussian,i)
        row_loss += pa
    ev = Fraction(0)
    for i,j in np.ndindex(integers.shape[:2]):
        if i%2==j%2==0:
            ev += Fraction(int(integers[i,j,0]),2**44)*Fraction(prod(range(1,i,2))*prod(range(1,j,2)),2**((i+j)//2))
    assert ev > 0
    difference = Ball(p.mid.copy(),p.rad.copy())
    difference[0,0,0] = difference[0,0,0]-1
    distance = exact_gaussian_norm(difference)+tails+LD(".000012000001")
    assert distance<LD(".0167299")
    row = wall.rb(ev).abs_lower()-row_loss-LD(".0001400000001")*wall.gaussian_norm(p)
    assert row>.9998
    eps0 = up(poly0 + sum(errors)+cut)
    eps1 = up(slope_error + wall.rb(wall.B).abs_upper()*(tails+LD(".0001400000001")))
    c = wall.rb(Fraction(".0315"))
    eta = wall.rb(wall.LIFT)
    denominator = c*wall.rb(wall.B)-eta*eps1
    assert denominator.mid > denominator.rad
    radius = (eta*eps0/denominator).abs_upper()
    print("Degree, central polynomial, model tails, cutoff, total defect intercept, slope",
          degree,*map(float,(poly0,sum(errors),cut,eps0,eps1)),flush=True)
    print("Root radius about",float(REFERENCE),"is below",float(radius),flush=True)
    assert eps0<LD("1.99999e-9") and eps1<LD(".0099999") and radius<LD("1.39999e-8")
    allowed = Fraction("1.4e-8")
    forcing = Fraction("2e-9")+Fraction(".010")*allowed
    c, outer = Fraction(".0315"), Fraction(".085")
    assert wall.LIFT*Fraction("2e-9") < allowed*(c*wall.B-wall.LIFT*Fraction(".010"))
    assert forcing/c < Fraction("6.8e-8")
    assert forcing**2 < 4*c*outer*Fraction("2.1e-8")**2
    least = Fraction(".00575")/(1+Fraction(".00575"))
    assert forcing/(c*least)<Fraction("1.2e-5")
    # w=1 on D and 0<w<=2R outside. NP>.17R there since c>1.
    # The positive contraction norm bounds both mixed Lorentzian terms.
    q = Fraction
    d = q(".01673")
    cross = q("5.49")
    assert cross**2 > 13*q("2.314")
    outside = 2*q("2.1e-8")**2/q(".17")
    signature = q(".587")*(1-q(".00014")**2)-2*cross*d-13*d**2-outside
    assert signature>q(".39")
    print("Lower bound on the weighted natural Lorentz contraction",float(signature),flush=True)
    print("PASS  physical seed |32768(t_*-t)-0.5527931886| < 1.4e-8")
    print("Certified tensor error in the squared-matrix norm and square-root exterior weighted mass: <6.8e-8, <2.1e-8")


if __name__ == "__main__":
    geometry = wall.step_geometry()
    polarization(geometry)
    test(improved_parts(geometry))
