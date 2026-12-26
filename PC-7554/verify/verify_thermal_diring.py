"""Directed negative constrained mass Hessian along the thermal black di-ring curve."""

import csv
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

from flint import arb, arb_mat, arb_series, ctx, fmpq, fmpq_series


ROOT = Path(__file__).parent


def ball(q):
    return arb(q.numerator) / q.denominator


def root(value):
    if isinstance(value,fmpq_series):
        leading=value[0]
        return leading.sqrt()*(value/leading).sqrt()
    return value.sqrt()


def thermal_rods(x, end):
    """Positive units and powers of x for the six successive Weyl lengths."""
    t = x if end == "fat" else 1 - x**2
    n = 7*t**3 + 3*t**2 + 5*t + 1
    y = 4*t**2*(1+t)
    common = root((t*t+6*t+1)*(3*t+1)*(5*t*t+2*t+1))
    if end == "fat":
        delta = root(1-t) * common
        d_unit = 8*(1+t)/(n+delta)
        d = t*t*d_unit
        width = 2*delta/(n+delta+2*y)
        ell = width*(1-t)/2
        b, c = 1-ell, d+ell
        sum_unit = ell*(1+d*d+2*d*ell)/(b*d_unit)
        w_unit = t*t*(t*width+ell)+sum_unit
        product_unit = c*ell*width/b
        q_unit = 2*product_unit/(w_unit+root(w_unit*w_unit-4*t**5*product_unit))
        powers = (-2, 0, 1, 3, 0, 2)
        units = (sum_unit-t**5*q_unit, ell, width-t*t*q_unit, q_unit, ell, d_unit)
    else:
        delta = x*common
        width_unit = 2*common/(n+delta+2*y)
        d = 2*y/(n+delta)
        ell_unit = width_unit/2
        gap_unit = width_unit*t
        ell = x**3*ell_unit
        b, c = 1-ell, d+ell
        sum_unit = ell_unit*(1+d*d+2*d*ell)/(b*d)
        w_unit = gap_unit+x*x*(ell_unit+sum_unit)
        product_unit = c*ell_unit*gap_unit/b
        q_unit = 2*product_unit/(w_unit+root(w_unit*w_unit-4*x*x*product_unit))
        powers = (3, 3, 1, 3, 3, 0)
        units = (sum_unit-q_unit, ell_unit, gap_unit-x*x*q_unit, q_unit, ell_unit, d)
    return powers, units, (b, c, d, ell)


def distance_rows(x, powers, units):
    distances, gradients = {}, {}
    for i in range(2, 8):
        for j in range(1, i):
            power = min(powers[j-1:i-1])
            pieces = [x**(powers[k]-power)*units[k] if j-1 <= k < i-1 else 0
                      for k in range(6)]
            unit = sum(pieces)
            distances[i, j] = power, unit
            gradients[i, j] = [part/unit for part in pieces]
    return distances, gradients


def doppler_rows(x, end):
    """Unspecialized six rod derivatives evaluated on equilibrium shapes."""
    powers, units, shape = thermal_rods(x, end)
    ds, gs = distance_rows(x, powers, units)
    pnum = ((4,3),(5,4),(6,4),(7,4),(2,1))
    pden = ((4,2),(3,1),(5,1),(6,1),(7,1))
    exponent = sum(ds[k][0] for k in pnum)-sum(ds[k][0] for k in pden)
    assert exponent % 2 == 0 and exponent >= 0
    z_unit = 1
    for k, v in zip(pnum, pden):
        z_unit = z_unit * ds[k][1] / ds[v][1]
    z_unit = root(z_unit)
    z_power = exponent//2
    z = x**z_power*z_unit

    def fraction(k, h):
        # a_k z / (a_h+a_k z), after cancellation of its common monomial.
        ea, ua = ds[k]
        eb, ub = ds[h]
        minimum = min(ea+z_power, eb)
        term = x**(ea+z_power-minimum)*ua*z_unit
        return term/(term+x**(eb-minimum)*ub)

    y = fraction((3,1),(4,3))
    k = fraction((4,2),(2,1))
    b, c, d, ell = shape
    f = c*d/(1+(ell+c)*d)  # J_inner / J_ADM on the equilibrium curve
    columns = []
    for h in range(6):
        def g(i,j):
            return gs[i,j][h]
        dA = (g(3,1)+g(5,1)+g(6,1)+g(7,1)-g(2,1))/2
        dB = (g(4,3)+g(5,4)+g(6,4)+g(7,4)-g(4,2))/2
        dX = (dA-z*dB)/(1-z)
        dY = (1-y)*(g(4,3)+dA)+y*(g(3,1)+dB)
        jtotal = (1-k)*(g(2,1)+dA)+k*(g(4,2)+dB)-g(4,1)
        jinner = g(4,1)+dA+dB-dY
        jouter = (jtotal-f*jinner)/(1-f)
        sleft = (3*g(3,2)+g(2,1)+g(4,2)+g(6,2))/2+dX-g(4,1)-g(5,2)-g(7,2)
        sright = ((3*g(6,5)+g(6,1)+g(6,2)+g(6,4)+g(7,1)+g(7,3)+g(7,4))/2
                  -g(6,3)-g(7,2)-g(7,5))
        uleft = (-(g(2,1)+g(4,2)+g(5,3)+g(6,2)+g(7,3)-g(3,1)-g(4,3))/2
                 -dY+g(4,1)+g(5,2)+g(6,3)+g(7,2))
        uright = -(g(7,1)+g(7,3)+g(7,4)+g(7,6))/2+g(7,2)+g(7,5)
        columns.append((jouter,jinner,sleft,sright,uleft,uright))
    lengths = [None]+[x**e*u for e,u in zip(powers[1:],units[1:])]
    return list(map(list,zip(*columns))), lengths, shape


def determinant(rows):
    """Division-free expansion, also valid for truncated power series."""
    if isinstance(rows[0][0],arb):
        return arb_mat(rows).det()
    n = len(rows)
    minors = {0: 1}
    for row in rows:
        result = {}
        for mask, minor in minors.items():
            for j in range(n):
                if mask & (1<<j):
                    continue
                key = mask | (1<<j)
                term = row[j]*minor
                if (mask >> j).bit_count() % 2:
                    term = -term
                result[key] = result.get(key, 0)+term
        minors = result
    return minors[(1<<n)-1]


def cone_test(x,end):
    A, s, shape = doppler_rows(x,end)
    det = determinant(A)
    values = []
    # Evaluate the quadratic numerator in the common horizon mean m.
    for m in (0, x*0+1, (x*0+1)/2):
        modified = [row.copy() for row in A]
        for i in (2,3):
            modified[i] = [a + m*b for a,b in zip(A[i],A[4])]
        modified[4] = [0,m*s[1],s[2],s[3],m*s[4],0]
        values.append(determinant(modified))
    p0, p1, pmid = values
    coef = [p0,2*pmid-(p0+p1)/2,p1]
    if end == 'fat':
        return [-det,*coef]
    return [det,*[-c for c in coef]]


def taylor_end(end, high, order):
    """Exact coefficients at the endpoint, remainder over an entire interval."""
    zeros = [0,1,1,0] if end=='fat' else [7,4,4,4]
    exact = cone_test(fmpq_series([0,1],prec=order+1),end)
    for series, z in zip(exact,zeros):
        assert all(series[j]==0 for j in range(z))
        assert series[z]>0
    print(end,'first nonzero exact coefficients',[(z,str(s[z])) for z,s in zip(zeros,exact)],flush=True)
    domain = arb(0).union(ball(high))
    try:
        full = cone_test(arb_series([domain,1],prec=order+1),end)
    except (ValueError,ZeroDivisionError):
        return None
    margin = []
    for ex,fu,z in zip(exact,full,zeros):
        accum = fu[order]
        for j in range(order-1,z-1,-1):
            accum = arb(ex[j])+domain*accum
        if not accum>0:
            return None
        margin.append(accum.lower())
    return min(margin)


def cell_cone(end,lo,hi,order=5):
    left,right=ball(lo),ball(hi)
    mid=(left+right)/2
    domain=left.union(right)
    raw=cone_test(domain,end)
    if all(k>0 for k in raw):
        return min(k.lower() for k in raw)
    if hi-lo > Fraction(1,128):
        return None
    center=cone_test(arb_series([mid,1],prec=order+1),end)
    wide=cone_test(arb_series([domain,1],prec=order+1),end)
    displacement=(left-mid).union(right-mid)
    values=[]
    for c,w in zip(center,wide):
        value=w[order]
        for j in reversed(range(order)):
            value=c[j]+displacement*value
        values.append(value)
    if all(v>0 for v in values):
        return min(v.lower() for v in values)
    return None


@lru_cache(maxsize=None)
def trigonometric_panels(count):
    step = arb.pi()/(2*count)
    panels = []
    for i in range(count):
        low=(i*step).sin()**2
        high=((i+1)*step).sin()**2
        panels.append(low.union(high))
    return step,panels


def harmonic_means(shape, count=192):
    b,c,d,ell = shape
    gap=b-c
    step,panels=trigonometric_panels(count)
    sums=[arb(0) for i in range(5)]
    for sn in panels:
        cs=1-sn
        weight=2/((gap+ell*cs)*(gap+ell+ell*cs)).sqrt()
        left=1/(1-ell*sn)
        right=1/(d+ell*sn)
        terms=[weight,weight*cs,weight*left,weight*left*cs,weight*right*sn]
        for i,value in enumerate(terms):
            sums[i]+=value
    total,cosine,left,left_cos,right_sin=sums
    m=cosine/total
    av=left/total
    pole=(b*c*d).sqrt()/arb.pi()
    return m,-pole*step*(left_cos-av*cosine),pole*step*(right_sin-av*(total-cosine))


def middle_cell(lo,hi):
    x=ball(lo).union(ball(hi))
    A,s,shape=doppler_rows(x,'fat')
    m,f,g=harmonic_means(shape)
    constrained=[A[0][:5],A[1][:5]]
    for i,n in ((2,f),(3,g)):
        constrained.append([A[i][k]+m*A[4][k]+n*A[5][k] for k in range(5)])
    # Fix log(gap between a3 and a4) velocity = 1, log(d) velocity = 0.
    columns=(0,1,3,4)
    square=arb_mat([[row[k] for k in columns] for row in constrained])
    try:
        rhs=arb_mat([[-row[2]] for row in constrained])
        solution=square.solve(rhs).entries()
    except (ZeroDivisionError,ValueError):
        return None
    v=[solution[0],solution[1],1,solution[2],solution[3],0]
    z1,z2=[sum(a*b for a,b in zip(row,v)) for row in A[4:]]
    mech=z1*(s[2]+s[3]*v[3])+(m*z1+f*z2)*s[1]*v[1]+(m*z1+g*z2)*s[4]*v[4]
    if mech<0:
        return -mech.upper()
    return None


def cover(label,lo,hi,fn):
    stack=[(lo,hi)]
    count=0
    margin=arb(100)
    while stack:
        a,b=stack.pop()
        try:
            value=fn(a,b)
        except (ValueError,ZeroDivisionError):
            value=None
        if value is not None and value>0:
            count+=1
            margin=min(margin,value)
        else:
            assert b-a > Fraction(1,2**39),(label,a,b)
            mid=(a+b)/2
            stack.extend(((mid,b),(a,mid)))
    return [label,str(lo),str(hi),count,margin.lower().str(8,more=True)]


def main():
    ctx.prec=170
    ctx.cap=22
    rows=[]
    for end,upper in (('fat',Fraction(1,5)),('thin',Fraction(3,5))):
        cutoff=Fraction(1,32)
        while (value:=taylor_end(end,cutoff,18)) is None:
            cutoff/=2
            assert cutoff>=Fraction(1,65536)
        rows.append([end+' endpoint','0',str(cutoff),1,value.str(8,more=True)])
        result=cover(end,cutoff,upper,lambda a,b:cell_cone(end,a,b))
        rows.append(result)
        print(result,flush=True)
    result=cover('physical charge kernel',Fraction(1,5),Fraction(2,3),middle_cell)
    rows.append(result)
    print(result,flush=True)
    with (ROOT/'thermal_diring_energy_cover.csv').open('w',newline='') as output:
        w=csv.writer(output)
        w.writerow(('test','parameter_lo','parameter_hi','boxes','positive_margin_enclosure'))
        w.writerows(rows)


if __name__=='__main__':
    main()
