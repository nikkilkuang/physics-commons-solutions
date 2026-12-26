"""Certify the (d,2) cap shooting classification in base dimension d+1.

The compact parameter range uses a cubic Taylor model. In the critical base
dimension eight the Legendre Wronskian controls the remaining small poles.
"""
from concurrent.futures import ProcessPoolExecutor
from ctypes import CDLL, POINTER, byref, cast, c_double, c_int, sizeof
from functools import lru_cache
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import math
import shutil
import subprocess
from flint import arb,ctx,fmpq,fmpq_poly

from matching_certificate import coefficient,convolution,endpoints,horner

PARAM_ORDER=3
POLE_ORDER=18
START=5
TAIL_SECTION=10
TAIL_OCTAVE=TAIL_SECTION+8


def setup(dim,library,refined):
    global d, k, v, half_v, sigma, basis_scale, row_x, row_y, stepper, steps_per_octave, log_two
    ctx.prec=224 if dim>=7 and refined else (192 if refined or dim>=7 else 144)
    d=dim; k=arb(2)/d; v=d+1; half_v=arb(v)/2
    discr=2*v-half_v**2
    sigma=discr.sqrt() if discr>0 else arb(0)
    basis_scale=discr.abs_upper().sqrt() if discr!=0 else arb(1)
    row_x=1/basis_scale
    row_y=(1+(half_v/basis_scale)**2).sqrt()/2
    log_two=arb.const_log2()
    steps_per_octave=32 if dim>=7 and refined else (24 if refined or dim>=7 else 16)
    stepper=CDLL(library)
    stepper.advance_in_basis.argtypes=[POINTER(c_double),POINTER(c_double),c_int,c_int]
    stepper.advance_in_basis.restype=c_int
    stepper.advance_polynomials.argtypes=[POINTER(c_double),POINTER(c_double),c_int,c_int]
    stepper.advance_polynomials.restype=c_int


@lru_cache(None)
def pole_coefficients(dim,fiber=2):
    q,one=fmpq_poly([0,1]),fmpq_poly([1])
    ratio=fmpq(fiber,dim); v0=dim+fiber-1
    a0=fmpq(4*dim,(dim+fiber)*(dim-1))
    x=[-one]; y=[one]
    for n in range(1,POLE_ORDER+1):
        den=[(one if j==0 else 0)+ratio*convolution(y,y,j) for j in range(n+1)]
        xc=[(one if j==0 else 0)+(1-ratio)*coefficient(x,j)-ratio*convolution(x,x,j)
            for j in range(n+1)]
        first=convolution(xc,y,n)-sum(j*x[j]*den[n-j] for j in range(1,n))
        x.append(a0*one if n==1 else first/((n-1)*(1+ratio)))
        shape=[((v0+1)*one if j==0 else 0)-den[j] for j in range(n+1)]
        diff=[q*(coefficient(y,j-1)-coefficient(x,j-1))-coefficient(y,j)-x[j]
              for j in range(n+1)]
        deriv=sum(j*y[j]*(den[n-j]+q*coefficient(den,n-j-1)) for j in range(1,n))
        y.append((convolution(shape,diff,n)-2*deriv)/((1+ratio)*(2*n+dim-1)))
    assert x[1]==a0 and y[1]==(dim-1)*(2*q-a0)/(dim+1)
    for n in range(1,POLE_ORDER+1):
        den=[(one if j==0 else 0)+ratio*convolution(y,y,j) for j in range(n+1)]
        xc=[(one if j==0 else 0)+(1-ratio)*x[j]-ratio*convolution(x,x,j) for j in range(n+1)]
        shape=[((v0+1)*one if j==0 else 0)-den[j] for j in range(n+1)]
        diff=[q*(coefficient(y,j-1)-coefficient(x,j-1))-y[j]-x[j] for j in range(n+1)]
        assert sum(j*x[j]*den[n-j] for j in range(1,n+1))==convolution(xc,y,n)
        assert 2*sum(j*y[j]*(den[n-j]+q*coefficient(den,n-j-1))
                     for j in range(1,n+1))==convolution(shape,diff,n)
    series=(x,y,[p.derivative() for p in x],[p.derivative() for p in y])
    return [[tuple(map(arb,p.coeffs())) for p in block] for block in series]


def check_pole():
    radius=arb(1)/128; b=arb(6)
    a=arb(4*d)/((d+2)*(d-1))+arb(1)/2
    offset=k*(2*b*radius+(b*radius)**2)
    low=1+k-offset
    dg=(v+1)*offset/((1+k)*low)
    abound=radius*a*(b*(1-k+k*b*radius)+k*a*(1+b*radius))/low
    bbound=((d-1+dg)*(4/(1-2*radius)+a)
            +b*(dg+(d-1+dg)*4*radius/(1-2*radius)))/(d+1)
    assert low>0 and abound<arb(1)/2 and bbound<b


def initial(q,r,c):
    ratio=128*r.abs_upper()
    assert ratio<1
    error=6*r.abs_upper()*ratio**POLE_ORDER/(1-ratio)
    x,y,dx,dy=[horner([horner(poly,q) for poly in block],r) for block in pole_coefficients(d)]
    x+=arb(0,error); y+=arb(0,error)
    dx+=arb(0,2*error); dy+=arb(0,2*error)
    fx=2*(1+x)*(1-k*x)*y/(1+k*y*y)
    fy=(v-k*y*y)*(c*y-x)/(1+k*y*y)
    values=(x,y,2*q*dx-fx,2*q*dy-fy)
    mid=[float(z.mid()) for z in values]
    err=[(z-arb(m)).abs_upper() for z,m in zip(values,mid)]
    radii=[((2*err[i])**2+(3*err[i]/2+2*err[i+1])**2).sqrt() for i in (0,2)]
    return (c_double*6)(*mid,*(endpoints(z)[1] for z in radii))


@lru_cache(None)
def grid(octave,tail):
    length=START+(TAIL_SECTION if tail else octave)
    count=steps_per_octave*length
    step=log_two/steps_per_octave
    start=-log_two*(START+(0 if tail else octave))
    def value(i):
        time=start+i*step
        if not tail:
            return time.tanh()
        h=arb(2)**(-2*TAIL_OCTAVE)*(2*time).exp()
        return arb(-1).union((h-1)/(h+1))
    values=[value(i) for i in range(count+1)]
    rows=[]
    for a,b in zip(values,values[1:]):
        rows.extend((*endpoints(a),*endpoints(a.union(b)),*endpoints(step)))
    return (c_double*len(rows))(*rows),count,values[0]


def enclose(exponent,octave,tail=False):
    rows,count,c=grid(octave,tail)
    if tail:
        q=arb(0).union(arb(2)**(-2*TAIL_OCTAVE)); r=arb(2)**(-2*START)
    else:
        q=(-2*exponent*log_two).exp(); r=arb(2)**(-2*(START+octave))/q
    state=initial(q,r,c)
    first=START*steps_per_octave
    if stepper.advance_in_basis(state,rows,first,1)!=first:
        return None
    factor=((basis_scale/2)**2+((half_v-arb(3)/2)/2)**2+1).sqrt()
    for i in (4,5):
        state[i]=endpoints(arb(state[i])*factor)[1]
    remaining=cast(byref(rows,6*first*sizeof(c_double)),POINTER(c_double))
    if stepper.advance_in_basis(state,remaining,count-first,0)!=count-first:
        return None
    return [arb(state[i],(row_x if i%2==0 else row_y)*state[4+i//2]) for i in range(4)]


@lru_cache(None)
def pole_in_inverse_q(octave):
    """Truncated pole values at fixed s are polynomials in t=1/q. Z=-2t*d/dt."""
    eps=arb(2)**(-2*(START+octave))
    values=[]
    for block in pole_coefficients(d)[:2]:
        terms=[arb(0) for _ in range(POLE_ORDER+1)]
        for n,poly in enumerate(block):
            for k0,coeff in enumerate(poly):
                assert k0<=n
                terms[n-k0]+=eps**n*coeff
        values.append(terms)
    return values+[[-2*i*w for i,w in enumerate(terms)] for terms in values]


def poly_cell(lo,hi,octave):
    size=PARAM_ORDER+1; offset=4*size
    outer=(2*arb(lo).union(arb(hi))*log_two).exp()
    mid=outer.mid(); width=(outer-mid).abs_upper()
    bound_r=arb(2)**(-2*(START+octave))*outer.upper(); rate=128*bound_r
    assert rate<1
    value_tail=6*bound_r*rate**POLE_ORDER/(1-rate)
    deriv_tail=2*value_tail*(2+POLE_ORDER+1+rate/(1-rate))
    state=(c_double*(offset+2))(); err=[]
    for i,block in enumerate(pole_in_inverse_q(octave)):
        # Translate about mid using Horner. Each step retains all degrees here.
        coeffs=[block[-1]]
        for a in reversed(block[:-1]):
            expanded=[a+mid*coeffs[0]]
            expanded.extend(mid*coeffs[j]+width*coeffs[j-1] for j in range(1,len(coeffs)))
            expanded.append(width*coeffs[-1]); coeffs=expanded
        rem=(value_tail if i<2 else deriv_tail)+sum(z.abs_upper() for z in coeffs[size:])
        for j,a in enumerate(coeffs[:size]):
            b=float(a.mid()); state[i*size+j]=b; rem+=(a-arb(b)).abs_upper()
        err.append(rem)
    for i in (0,2):
        rr=((2*err[i])**2+(3*err[i]/2+2*err[i+1])**2).sqrt()
        state[offset+i//2]=endpoints(rr)[1]
    rows,count,_=grid(octave,False)
    first=min(count,(START+2)*steps_per_octave)
    if stepper.advance_polynomials(state,rows,first,1)!=first:
        return None
    factor=((basis_scale/2)**2+((half_v-arb(3)/2)/2)**2+1).sqrt()
    for i in (offset,offset+1):
        state[i]=endpoints(arb(state[i])*factor)[1]
    remaining=cast(byref(rows,6*first*sizeof(c_double)),POINTER(c_double))
    if stepper.advance_polynomials(state,remaining,count-first,0)!=count-first:
        return None
    result=[]
    for i in range(4):
        center=arb(state[i*size]); rad=sum(abs(arb(state[i*size+j])) for j in range(1,size))
        rad+=(row_x if i%2==0 else row_y)*state[offset+i//2]
        result.append(center+arb(0,rad))
    return result


def energy_value(x,y):
    return -(2*(1+x).log()+d*(1-k*x).log())/(d+2)-(1-k*y*y/v).log()



@lru_cache(None)
def product_window():
    if d==7:
        return 1.5,1.6875
    root=arb(d+2).log()/(2*log_two)
    grid_index=math.floor(16*float(root.mid()))
    lo,hi=(grid_index-1)/16,(grid_index+2)/16
    assert lo<root and root<hi
    return lo,hi


def verify_real_root_tail():
    # For tanh(s) <= -63/65 every cap satisfies 1 <= -y/x <= 2.
    # Integrate the scalar log(-x/F(x)) comparison up to s=-log(8).
    kap=k; amp=arb(16)*(d-1)*arb(2)**(-2*TAIL_OCTAVE)
    assert 2*arb(2)/65*v < v-8 and 4*kap<=1
    assert amp*(5+2*arb(v)).sqrt()<arb('0.01')
    assert 2*kap*amp**2 < energy_value(arb(1)/v,arb(0))
    # The unique even linear x solution with E(0)=1 is hypergeometric
    # in -sinh(s)^2. Only its input value and derivative enter this test.
    gamma=(half_v**2-2*v).sqrt()
    a=(-half_v+gamma)/2; b=(-half_v-gamma)/2
    z=-arb(63)/16; ch=arb(65)/16; t=-z**2; m=ch**v
    P=t.hypgeom_2f1(a,b,arb(1)/2)/m
    derivative=-2*z*ch*v*t.hypgeom_2f1(a+1,b+1,arb(3)/2)/m
    if d==8:
        E=1-9*z**2+3*z**4+z**6/5
        Ez=-18*z+12*z**3+6*z**5/5
        assert P.overlaps(E/m) and derivative.overlaps(ch*Ez/m)
    incoming=4*P+derivative
    # Damped adjoint energy bounds |P| and |P'| throughout the strip.
    error=6*log_two*(5+2*v)*((v+2)*(arb(3)/2).sqrt()+arb(3*v).sqrt())*amp
    assert P>0 and incoming+error<0
    print('d',d,'tail upper linear input per amplitude',incoming.upper().str(7),
          'quadratic error per amplitude',error.upper().str(7),flush=True)


def verify_cell(lo,hi,octave):
    if d>=7:
        lower,upper=product_window()
    if d>=7 and (lo<lower<hi or lo<upper<hi):
        return False
    values=poly_cell(lo,hi,octave)
    if values is None:
        return False
    x,y,zx,zy=values
    den_x=(1+x)*(1-k*x); den_y=v-k*y*y
    if not (den_x>0 and den_y>0):
        return False
    energy=x*zx/den_x+2*y*zy/den_y
    if d>=7:
        if lo>=lower and hi<=upper:
            return energy>0 and zy>0
        home=energy_value(arb(1)/v,arb(0)); actual=energy_value(x,y)
        if hi<=lower:
            return y>0 and actual>home
        return y<0 and actual<home
    area=x*zy-y*zx
    margin=(x*x+y*y)/16
    if not (energy>margin and area>margin):
        return False
    # The phase at the homogeneous root is zero using its principal lift at p=1.
    return lo>=2 or x>0 or y>0


def subdivide(lo,hi,octave,depth=0):
    if verify_cell(lo,hi,octave):
        return 1
    if depth>=22:
        raise ArithmeticError(f'd={d}, unverified cell [{lo},{hi}]')
    mid=(lo+hi)/2
    return subdivide(lo,mid,octave,depth+1)+subdivide(mid,hi,octave,depth+1)


def cover(octave):
    return subdivide(octave-1,octave,octave)


def verify_tail():
    if d>=8:
        verify_real_root_tail()
        return
    x,y,zx,zy=enclose(None,0,True)
    if d==7:
        radius=(x.abs_upper()**2+y.abs_upper()**2).sqrt()
        c=arb(-1).union(arb(-1)+arb(1)/32768)
        pol=(35*c**4-30*c**2+3)/8
        deriv=(1-c*c)*(140*c**3-60*c)/8
        incoming=pol*(2*y-4*c*x)-deriv*x
        # P_4, P_4', R=Q_4-sP_4, R' have bounds 1,3,3,4.
        # The polynomial bounds are independently checked in check_dimension.py.
        transfer=arb(520); envelope=2*transfer; integral=arb(13)/2
        assert 7**2*arb(21).sqrt()*(arb(21)/4).sqrt()<transfer
        assert envelope*radius*4<arb('0.01')  # sup (1+t)b(t) < 4 here
        assert 2*envelope**2*integral*radius<1
        error=18*envelope**2*integral*radius**2
        assert incoming+error<0
        assert energy_value(x,y)<energy_value(arb(1)/v,arb(0))
        print('d',d,'critical input mW',incoming.str(7),'outer error',error.upper().str(6),flush=True)
        return
    size=((basis_scale*x)**2+(half_v*x+2*y)**2).sqrt()
    ex=zx+2*y; ey=zy-v*x-v*y
    diff=((basis_scale*ex).abs_upper()**2+(half_v*ex+2*ey).abs_upper()**2).sqrt()
    assert size>0 and size<arb('1e-6') and diff<size/40
    cshift=arb(1)/32768
    distortion=((1+half_v*(half_v+1)*2*cshift/sigma**2).sqrt()-1)**2+(half_v*cshift/sigma)**2
    assert distortion<arb('0.001')**2
    K=((2*v+half_v)/sigma**2).sqrt(); low=arb('.89'); high=arb('1.001')*K
    assert (arb('.8').sqrt()*arb('.999'))>low
    binv=((1+half_v**2/4)/sigma**2+arb(1)/4).sqrt()
    assert binv<arb('1.61') and (2*v+half_v+4).sqrt()<5
    integral=log_two+1/half_v
    assert integral<arb('1.4') and K*5*4*(4*binv)**2*integral<3700
    assert high+3700*size<4 and 4*binv*size<arb('.01')
    defect=(diff/size).upper(); speed=arb(2*v).sqrt()
    err_x=1900*size.upper(); err_z=high*defect+3700*size.upper()*(speed+defect)
    change=high*err_z+high*speed*err_x+err_x*err_z
    exact_change=arb('.001')*(high+err_x)*(high*speed+err_z)
    assert (high+err_x)*size<arb('.0001')
    ecc=high/low
    radial=low**2*(half_v-sigma*(ecc-1/ecc)/2)
    assert radial>change+exact_change and sigma*low**2>change
    print('d',d,'tail norm',size.str(6),'relative derivative defect',defect.str(6),
          'radial and angular margins',(radial-change-exact_change).lower().str(4),
          (sigma*low**2-change).lower().str(4),flush=True)

def verify_known_caps():
    # Both a scalar enclosure and a parameter polynomial must recover the
    # exact round-sphere and homogeneous center in every dimension.
    homogeneous_exp=arb(d+2).log()/(2*log_two)
    centers=[(arb(0),(k-1)/2,1/k.sqrt()),(homogeneous_exp,arb(1)/v,arb(0))]
    for exponent,exact_x,exact_y in centers:
        octave=max(1,math.ceil(float(exponent.upper())))
        if exponent==0:
            lo,hi=0,1/128
        else:
            low_endpoint,high_endpoint=endpoints(exponent)
            lo=math.floor(128*low_endpoint)/128
            hi=math.ceil(128*high_endpoint)/128
        assert arb(lo)<=exponent and exponent<=arb(hi)
        scalar=enclose(exponent,octave)
        polynomial=poly_cell(lo,hi,octave)
        for values in (scalar,polynomial):
            assert values and values[0].contains(exact_x) and values[1].contains(exact_y)
        assert all(a.overlaps(b) for a,b in zip(scalar,polynomial))
    # Separate point propagation also tests all four jets away from the two
    # exact solutions. The fixed-s sensitivities have nonzero values there.
    exponent=arb(9)/2
    scalar=enclose(exponent,5)
    polynomial=poly_cell(4.5,4.5+1/128,5)
    assert scalar and polynomial and all(a.overlaps(b) for a,b in zip(scalar,polynomial))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--d',type=int,choices=range(3,25),required=True,help='Collapsing sphere dimension (horizon dimension minus one)')
    parser.add_argument('--workers',type=int,default=4)
    parser.add_argument('--refined',action='store_true')
    args=parser.parse_args()
    compiler=shutil.which('c++') or shutil.which('clang++') or shutil.which('leanc')
    source=Path(__file__).with_name('shape_flow.cpp')
    if compiler is None:
        raise RuntimeError('A C++17 compiler or the supplied leanc driver is required.')
    with TemporaryDirectory(prefix='high-horizon-') as tmp:
        library=str(Path(tmp)/'shape_flow.so')
        subprocess.run([compiler,'-x','c++','-std=c++17','-O2','-shared','-fPIC','-ffp-contract=off',
                        '-fno-fast-math','-fno-exceptions','-fno-rtti',f'-DFIRST_SPHERE_DIM={args.d}',
                        f'-DPARAMETER_DEGREE={PARAM_ORDER}','-DTAYLOR_ORDER='+('14' if args.d>=7 and args.refined else ('12' if args.refined or args.d>=7 else '10')),str(source),'-o',library],check=True)
        setup(args.d,library,args.refined); check_pole(); verify_known_caps()
        verify_tail()
        with ProcessPoolExecutor(max_workers=args.workers,initializer=setup,
                                 initargs=(args.d,library,args.refined)) as pool:
            leaves=list(pool.map(cover,range(1,TAIL_OCTAVE+1)))
        print('d',d,'counts by octave',*leaves,'total',sum(leaves),flush=True)

if __name__=='__main__':
    main()
