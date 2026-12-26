"""Certify the full compact rotational shooting curve for PC-000019.

Arb encloses the regular pole expansions and the time coordinates. A compiled
interval Taylor step propagates two Euclidean error bounds in a fixed basis.
The proof of the estimates and the remaining infinite interval is in solution.md.
"""
from concurrent.futures import ProcessPoolExecutor
from ctypes import CDLL, POINTER, c_double, c_int
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import math
import shutil
import subprocess
from flint import arb, ctx, fmpq_poly

POLE_ORDER = 16
START = 5
TAIL_MAX_Q = 2**-26
# Boundaries are exact dyadic values of k=-log_2(p).
ROOT_BANDS = [(a/16, b/16) for a,b in
              [(15,17),(48,50),(86,88),(123,125),(160,162),(198,200)]]
ROOT_BRACKETS = [('0.1177939','0.1177941'),('0.0235710','0.0235711'),
                 ('0.00465644','0.00465646'),('0.000919396','0.000919400'),
                 ('0.0001815270','0.0001815283')]


def setup(library, refined):
    global step_library, steps_per_octave, log_two, beta
    ctx.prec = 192 if refined else 144
    steps_per_octave = 24 if refined else 16
    log_two = arb.const_log2()
    beta = arb(15).sqrt()/2
    step_library = CDLL(library)
    step_library.advance_many.argtypes = [POINTER(c_double), POINTER(c_double), c_int]
    step_library.advance_many.restype = c_int


def endpoints(value):
    """Convert an Arb ball to two binary64 endpoints and verify inclusion."""
    lo = math.nextafter(float(value.lower()), -math.inf)
    hi = math.nextafter(float(value.upper()), math.inf)
    assert math.isfinite(lo) and math.isfinite(hi)
    assert arb(lo) <= value.lower() and arb(hi) >= value.upper()
    return lo, hi


def coefficient(series, j):
    return series[j] if 0 <= j < len(series) else fmpq_poly([])


def convolution(v, w, n):
    return sum((coefficient(v,j)*coefficient(w,n-j) for j in range(n+1)),fmpq_poly([]))


@lru_cache(None)
def pole_coefficients():
    """Exact polynomials in q=p² for the powers of r=exp(2s)/q."""
    q, one = fmpq_poly([0,1]), fmpq_poly([1])
    x, y = [-one], [one]
    for n in range(1, POLE_ORDER+1):
        den = [(one if j==0 else 0)+convolution(y,y,j) for j in range(n+1)]
        numerator = [(one if j==0 else 0)-convolution(x,x,j) for j in range(n+1)]
        first = convolution(numerator,y,n)-sum(j*x[j]*den[n-j] for j in range(1,n))
        x.append(2*one if n==1 else 2*first/(4*n-4))
        factor = [(4*one if j==0 else 0)-den[j] for j in range(n+1)]
        difference = [q*(coefficient(y,j-1)-coefficient(x,j-1))
                      -coefficient(y,j)-coefficient(x,j) for j in range(n+1)]
        deriv = sum(j*y[j]*(den[n-j]+q*coefficient(den,n-j-1)) for j in range(1,n))
        y.append((convolution(factor,difference,n)-2*deriv)/(4*n+2))
    assert x[1]==2 and y[1]==(2*q-2)/3
    # Substitute the finished polynomials back into both undivided equations.
    for n in range(1, POLE_ORDER+1):
        den=[(one if j==0 else 0)+convolution(y,y,j) for j in range(n+1)]
        f=[(one if j==0 else 0)-convolution(x,x,j) for j in range(n+1)]
        g=[(4*one if j==0 else 0)-den[j] for j in range(n+1)]
        e=[q*(coefficient(y,j-1)-coefficient(x,j-1))-y[j]-x[j] for j in range(n+1)]
        assert sum(j*x[j]*den[n-j] for j in range(1,n+1))==convolution(f,y,n)
        assert 2*sum(j*y[j]*(den[n-j]+q*coefficient(den,n-j-1))
                     for j in range(1,n+1))==convolution(g,e,n)
    series=(x,y,[p.derivative() for p in x],[p.derivative() for p in y])
    return [[tuple(map(arb,p.coeffs())) for p in block] for block in series]


def horner(coeffs, argument):
    value=arb(0)
    for coeff in reversed(coeffs):
        value=value*argument+coeff
    return value


def initial_state(q, r, kappa):
    ratio=64*r.abs_upper()
    assert ratio<1
    error=4*r.abs_upper()*ratio**POLE_ORDER/(1-ratio)
    x,y,dx,dy=[horner([horner(poly,q) for poly in block],r) for block in pole_coefficients()]
    x+=arb(0,error); y+=arb(0,error)
    dx+=arb(0,2*error); dy+=arb(0,2*error)
    fx=2*(1-x*x)*y/(1+y*y)
    fy=(3-y*y)*(kappa*y-x)/(1+y*y)
    return x,y,2*q*dx-fx,2*q*dy-fy


def midpoint_balls(values):
    mid=[float(value.mid()) for value in values]
    err=[(value-arb(point)).abs_upper() for point,value in zip(mid,values)]
    radii=[((beta*err[i])**2+(3*err[i]/2+2*err[i+1])**2).sqrt() for i in (0,2)]
    return (c_double*6)(*mid,*(endpoints(radius)[1] for radius in radii))


@lru_cache(None)
def time_grid(octave, tail):
    length=START+(7 if tail else octave)
    count=steps_per_octave*length
    step=log_two/steps_per_octave
    start=-log_two*(START+(0 if tail else octave))
    def coefficient_at(i):
        displacement=start+i*step
        if tail:
            hmax=arb(TAIL_MAX_Q)*(2*displacement).exp()
            return arb(-1).union((hmax-1)/(hmax+1))
        return displacement.tanh()
    values=[coefficient_at(i) for i in range(count+1)]
    rows=[]
    for a,b in zip(values,values[1:]):
        # tanh(s) increases, including along every trajectory in the tail band.
        rows.extend((*endpoints(a),*endpoints(a.union(b)),*endpoints(step)))
    return (c_double*len(rows))(*rows),count,values[0]


def enclose(exponent, octave, tail=False):
    rows,count,kappa=time_grid(octave,tail)
    if tail:
        q=arb(0).union(arb(TAIL_MAX_Q))
        r=arb(2)**(-2*START)
    else:
        q=(-2*exponent*log_two).exp()
        r=arb(2)**(-2*(START+octave))/q
    state=midpoint_balls(initial_state(q,r,kappa))
    if step_library.advance_many(state,rows,count)!=count:
        return None
    # Euclidean norms of the rows of L^{-1} are below .52 and .64.
    return [arb(state[i],(arb('0.52') if i%2==0 else arb('0.64'))*state[4+i//2])
            for i in range(4)]


def verified_cell(lo, hi, octave):
    for left,right in ROOT_BANDS:
        if lo<left<hi or lo<right<hi:
            return False
    values=enclose(arb(lo).union(arb(hi)),octave)
    if values is None:
        return False
    x,y,zx,zy=values
    if not (x.abs_upper()<1 and y.abs_upper()<arb(3).sqrt()):
        return False
    denergy=x*zx/(1-x*x)+2*y*zy/(3-y*y)
    oriented_area=x*zy-y*zx
    margin=(x*x+y*y)/8
    if not (denergy>margin and oriented_area>margin):
        return False
    if any(left<=lo and hi<=right for left,right in ROOT_BANDS):
        return zy>0 or zy<0
    return y>0 or y<0


def subdivide(lo, hi, octave, depth=0):
    if verified_cell(lo,hi,octave):
        return 1
    if depth>=22:
        raise ArithmeticError(f'Unverified exponent interval [{lo},{hi}]')
    mid=(lo+hi)/2
    return subdivide(lo,mid,octave,depth+1)+subdivide(mid,hi,octave,depth+1)


def check_octave(octave):
    return subdivide(octave-1,octave,octave)


def check_constants():
    # Complex pole bidisk |r|<=1/64, |q|<=2, |A-2|<=1/2, |B|<=4.
    rad=arb(1)/64; a=arb(5)/2; b=arb(4); q=arb(2)
    offset=2*rad*b+(rad*b)**2; den=2-offset; change=2*offset/den
    abound=rad*a*(rad*b*b+a*(1+rad*b))/den
    bbound=((1+change)*(2*q/(1-q*rad)+a)
            +(change+(1+change)*2*q*rad/(1-q*rad))*b)/3
    assert abound<arb(1)/2 and bbound<4
    assert 1/beta<arb('.52') and (1+(arb('1.5')/beta)**2).sqrt()/2<arb('.64')
    # Uniform linear and nonlinear error constants in the outer transfer.
    assert 4*arb(2).sqrt()*7*arb(8)/3*8 < 850
    assert 4*arb(2).sqrt()*40*arb(8)/3*8 < 4900
    low=arb('.89'); high=arb('1.42'); ratio=high/low
    assert (arb('.8').sqrt()*arb('.999')>low and arb(2).sqrt()*arb('1.001')<high)
    assert low**2*(arb('1.5')-beta*(ratio-1/ratio)/2)>arb('.4')
    assert beta*low**2>arb('1.5')


def check_tail():
    x,y,zx,zy=enclose(None,0,tail=True)
    size=((beta*x)**2+(3*x/2+2*y)**2).sqrt()
    ex=zx+2*y; ey=zy-3*x-3*y
    defect=((beta*ex).abs_upper()**2+(3*ex/2+2*ey).abs_upper()**2).sqrt()
    assert size>0 and size<arb('0.001') and defect<size/50
    print('Tail input norm',size.str(6),'upper relative derivative defect',(defect/size).upper().str(6))


def check_exact_and_roots():
    # p=1 has x=tanh(s), y=1, and exact variational center (-1,π/4).
    exact=enclose(arb(0),0)
    assert all(v.contains(a) for v,a in zip(exact,[arb(0),arb(1),arb(-1),arb.pi()/4]))
    homogeneous=enclose(arb(1),1)
    assert homogeneous[0].contains(arb(1)/3) and homogeneous[1].contains(arb(0))
    print('Exact round-sphere value and sensitivity, and homogeneous product match enclosed.')
    for bracket,band in zip(ROOT_BRACKETS,ROOT_BANDS[1:]):
        values=[]
        for endpoint in bracket:
            k=-arb(endpoint).log()/log_two
            assert k>band[0] and k<band[1]
            values.append(enclose(k,math.ceil(band[1]))[1])
        assert values[0]*values[1]<0
        print('Nonconstant pole bracket',*bracket)
    # Exchanging the two equal-dimensional spheres at the other pole reverses
    # the x coordinate at the center. These intervals isolate the first three
    # nonround sphere closures, between consecutive product closures.
    for left, right in [('0.25355424','0.25355427'),
                        ('0.05304980','0.05304983'),
                        ('0.01050310','0.01050315')]:
        signs = []
        for endpoint in [left,right]:
            exponent = -arb(endpoint).log()/log_two
            octave = math.ceil(float(exponent.upper()))
            assert octave-1 < exponent < octave
            signs.append(enclose(exponent,octave)[0])
        assert signs[0]*signs[1] < 0
        print('Opposite-factor pole bracket',left,right)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refined',action='store_true',help='Smaller steps, order 12, 192-bit Arb')
    parser.add_argument('--workers',type=int,default=4,help='Number of local verification processes')
    args=parser.parse_args()
    compiler=shutil.which('c++') or shutil.which('clang++') or shutil.which('leanc')
    if compiler is None:
        raise RuntimeError('A C++17 compiler or the supplied leanc driver is required.')
    with TemporaryDirectory(prefix='horizon-matching-') as tmp:
        library=str(Path(tmp)/'shape_flow.so')
        source=str(Path(__file__).with_name('shape_flow.cpp'))
        cmd=[compiler,'-x','c++','-std=c++17','-O2','-shared','-fPIC','-ffp-contract=off',
             '-fno-fast-math','-fno-exceptions','-fno-rtti',
             '-DTAYLOR_ORDER='+('12' if args.refined else '10'),source,'-o',library]
        subprocess.run(cmd,check=True)
        setup(library,args.refined)
        check_constants(); check_tail(); check_exact_and_roots()
        with ProcessPoolExecutor(max_workers=args.workers,initializer=setup,
                                 initargs=(library,args.refined)) as pool:
            leaves=list(pool.map(check_octave,range(1,14)))
        print('Verified leaves for -log2(p) in each successive unit interval',*leaves)
        print('Total',sum(leaves),'closed intervals. Center energy and angle are strictly increasing in p.')

if __name__=='__main__':
    main()
