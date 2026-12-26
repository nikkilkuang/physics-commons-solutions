"""Compare ingoing Maxwell evolution through the horizon with its radial inverse.

The time calculation evolves a closed self-dual spatial two-form on v-r slices.
The frequency calculation starts independently from its tensor components and
projects the Heaviside data source of the regular spin +1 equation.
"""
import numpy as np
import sympy as sp
from functools import lru_cache
from scipy import sparse
from scipy.integrate import simpson, solve_ivp
from scipy.linalg import eig
from scipy.sparse.linalg import splu
from scipy.special import betainc, eval_jacobi, roots_jacobi, roots_legendre


X_OBS = 1.1
CASES = ((.5+.16j, 1), (.44+.11j, 1), (.20+.13j, 2), (-.09+.14j, 1), (.91, 1), (-.67, 2))


def sbp_derivative(size, step):
    """Diagonal-norm fourth-order first derivative with second-order closures."""
    mat = sparse.diags([1/12, -2/3, 2/3, -1/12],[-2,-1,1,2],shape=(size,size)).tolil()
    boundary = ((-24/17,59/34,-4/17,-3/34),(-1/2,0,1/2),
                (4/43,-59/86,0,59/86,-4/43),(3/98,0,-59/98,0,32/49,-4/49))
    for i, row in enumerate(boundary):
        mat[i,:] = 0
        mat[-1-i,:] = 0
        for j, coeff in enumerate(row):
            mat[i,j] = coeff
            mat[-1-i,-1-j] = -coeff
    diagonal=np.ones(size)
    diagonal[:4]=np.array([17,59,43,49])/48
    diagonal[-4:]=diagonal[:4][::-1]
    weighted=sparse.diags(diagonal)@mat.tocsr()
    check=weighted+weighted.T-sparse.diags(np.r_[-1,np.zeros(size-2),1])
    assert np.max(abs(check.data),initial=0) < 8e-16
    return mat.tocsr()/step


def polynomial_derivative(z):
    n=len(z)
    V=np.polynomial.legendre.legvander(z,n-1)
    prime=np.zeros_like(V)
    for j in range(1,n):
        coeff=np.zeros(j+1)
        coeff[-1]=1
        prime[:,j]=np.polynomial.legendre.legval(z,np.polynomial.legendre.legder(coeff))
    return np.linalg.solve(V.T,prime.T).T


def angular(w, ell, size, recurrence):
    ls=np.arange(1,size+1.)
    if recurrence:
        levels=np.arange(1,size+2.)
        zmat=np.diag(-1/(levels*(levels+1)))
        j=levels[1:]
        edge=(j*j-1)/(j*np.sqrt(4*j*j-1))
        zmat+=np.diag(edge,1)+np.diag(edge,-1)
        term=(2*w*zmat-w*w*zmat@zmat)[:-1,:-1]
    else:
        z,g=roots_jacobi(size+4,2,0)
        S=polynomials(z,size)
        term=(S*(g*(2*w*z-w*w*z*z)))@S.T
    vals,vec=eig(np.diag((ls+.5)**2+w*w-2*w)+term)
    j=np.argsort(vals.real)[ell-1]
    c=vec[:,j]/np.sqrt(np.dot(vec[:,j],vec[:,j]))
    if c[ell-1].real < 0:
        c=-c
    return vals[j], c


def polynomials(z,size):
    return np.array([np.sqrt((2*j+3)/8)*eval_jacobi(j,2,0,z) for j in range(size)])


@lru_cache(None)
def tensor_source():
    x,z=sp.symbols('x z')
    r=1+x
    si=sp.sqrt(1-z*z)
    H=r*r+z*z
    A=r*r+1
    f=sp.exp(-x)*(1+sp.Rational(3,10)*x)
    fp=sp.diff(f,x)
    b=(-2*sp.I*f*si**2,sp.I*fp*si*(1-z),fp*(1-z))
    assert sp.simplify(sp.diff(b[0],x)-si*sp.diff(b[1],z)+sp.I*b[2])==0
    F=2*r/H
    shift=F/(1+F)
    hrr=1+F
    hrp=-(1+F)*si**2
    hpp=(A+F*si**2)*si**2
    def electric(twoform):
        br,bt,bp=twoform
        factor=-sp.I/(H*(1+F)*si)
        return (factor*(hrr*br+hrp*bp), factor*H*bt+shift*bp,
                factor*(hrp*br+hpp*bp)-shift*bt)
    def regular_phi(twoform):
        e=electric(twoform)
        l=(2*A-x*x,x*x,0,2)
        m=(sp.I*si,0,1,sp.I/si)
        value=sum((l[0]*m[j+1]-m[0]*l[j+1])*e[j] for j in range(3))
        for j in range(3):
            i,k=(j+1)%3,(j+2)%3
            value+=(l[i+1]*m[k+1]-l[k+1]*m[i+1])*twoform[j]
        return value/((1-z)*2*sp.sqrt(2)*(r+sp.I*z))
    er,et,ep=electric(b)
    bt=(-si*sp.diff(ep,z)-sp.I*et, sp.I*er-sp.diff(ep,x),sp.diff(et,x)+si*sp.diff(er,z))
    V=regular_phi(b)
    Vt=regular_phi(bt)
    mass=H+2*r
    g0=-mass*Vt+4*r*sp.diff(V,x)+(-2-2*x-2*sp.I*z)*V
    return sp.lambdify((x,z),(V,Vt,g0,mass*V),'numpy',cse=True)


def maxwell_grid(nnear, nang, outer=128.):
    z, weights=roots_legendre(nang)
    dy=np.arcsinh(X_OBS/3)/nnear
    ys=dy*np.arange(1+int(np.ceil(np.arcsinh(outer/3)/dy)))
    x=3*np.sinh(ys)
    nr=len(x)
    D1=sparse.diags(1/(3*np.cosh(ys)))@sbp_derivative(nr,dy)
    Dr=sparse.kron(D1,sparse.eye(nang),format='csr')
    Dz=sparse.kron(sparse.eye(nr),polynomial_derivative(z),format='csr')
    r,zz=np.broadcast_arrays(1+x[:,None],z[None,:])
    H=r*r+zz**2
    diag=lambda a:sparse.diags(a.ravel(),format='csr')
    eye=sparse.eye(nr*nang,format='csr')
    plus,minus=diag(1+zz),diag(1-zz)
    zeros=0*eye
    # State order is (v,a,b). C=(1-z)a/2+(1+z)b/2, D=(v-C)/H.
    D=sparse.hstack([diag(1/H),diag(-(1-zz)/(2*H)),diag(-(1+zz)/(2*H))],format='csr')
    p=sparse.hstack([zeros,eye,zeros],format='csr')-plus@D
    n=sparse.hstack([zeros,zeros,diag((2*r-H)/(2*r+H))],format='csr')+minus@D
    E=-1j*D
    vout=((2*eye-minus@Dz)@p+(2*eye+plus@Dz)@n)/(2j)
    aout=Dr@p+(eye+plus@Dz)@E
    bout=Dr@n+(-eye+minus@Dz)@E
    op=sparse.vstack([vout,aout,bout],format='csr')
    # Sponge and a frozen outer boundary only beyond the causal test region.
    damp=np.minimum(1,np.maximum(0,(r-1-.85*outer)/(.1*outer)))**2
    sponge=diag(damp)
    op=op-3*sparse.block_diag([sponge]*3)
    mask=np.ones((nr,nang)); mask[-1]=0
    op=sparse.block_diag([diag(mask)]*3)@op
    f=np.exp(-x)*(1+.3*x)
    fp=np.exp(-x)*(-.7-.3*x)
    make=lambda v:np.broadcast_to(v[:,None],(nr,nang)).ravel()
    state=np.r_[make(-2j*f),make(2*fp),make(np.zeros_like(x))]
    # Project the six-component tensor locally to x^2 phi_0/(1-z).
    A=r*r+1
    vfield=sparse.hstack([eye,zeros,zeros],format='csr')
    obs=diag(1/(2*np.sqrt(2)*(r+1j*zz)))@(diag(2*A-(1-zz**2))@p+plus@plus@n-2*plus@vfield)
    obs=obs[nnear*nang:(nnear+1)*nang].tocsr()
    return z,weights,op,state,obs


def time_moments(nnear, nang, dt, stop):
    z,wz,L,initial,obs=maxwell_grid(nnear,nang)
    val0,vt0,*_=tensor_source()(X_OBS,z)
    diff0=np.max(abs(obs@initial-val0))
    diff1=np.max(abs(obs@(L@initial)-vt0))
    assert diff0 < 1e-12 and diff1<6e-4
    moments=[]
    for w,ell in CASES:
        _,cc=angular(w,ell,nang+4,False)
        moments.append((cc@polynomials(z,len(cc)))*wz*(1-z)**2)
    local=(sparse.csr_matrix(np.array(moments))@obs).tocsr()
    I=sparse.eye(L.shape[0],format='csc',dtype=complex)
    times=np.linspace(0,stop,1+int(np.ceil(stop/dt)))
    step=times[1]
    d1=3+1j*np.sqrt(3)
    one=splu((I-step/d1*L).tocsc())
    two=splu((I-step/d1.conjugate()*L).tocsc())
    state=initial.copy()
    signal=np.empty((len(times),len(CASES)),complex)
    for j in range(len(times)):
        signal[j]=local@state
        if j+1<len(times):
            state+=step*(L @ two.solve(one.solve(state)))
    out=[]; tail=[]
    for j,(w,ell) in enumerate(CASES):
        weighted=signal[:,j]*np.exp(1j*w*times)
        if np.imag(w)==0:
            # A smooth time taper approximates the real boundary value at a
            # fixed nonthreshold frequency. It is identically one near zero.
            weighted*=1-betainc(7,7,np.clip(2*times/stop-1,0,1))
        out.append(simpson(weighted,x=times))
        n=len(times)//8
        tail.append(abs(simpson(weighted[-n:],x=times[-n:])))
    print(f'time grid {nnear}/{nang}, Cauchy-jet errors {diff0:.3e}, {diff1:.3e}; '
          f'largest last-eighth moment={max(tail):.3e}',flush=True)
    return np.array(out)


def radial_moment(w,ell,start_scale=130.,trim=False):
    lam,cc=angular(w,ell,26,True)
    z,wz=roots_jacobi(44,2,0)
    law=(cc@polynomials(z,len(cc)))*wz
    def full(x):
        x=np.asarray(x)
        _,_,g0,g1=tensor_source()(x[...,None],z)
        value=(g0+1j*w*g1)@law
        if trim:
            if np.iscomplexobj(x):
                return np.zeros_like(value)
            return value*betainc(7,7,np.clip((x-.4)/.6,0,1))
        return value
    # Independent interpolation on fixed ordinary-radius pieces. Taylor data
    # for the inner particular are evaluated on a complex circle instead.
    cuts=np.array([0,.4,1,2,4,8,16,32,64.])
    pol=[]
    for a,b in zip(cuts,cuts[1:]):
        pol.append(np.polynomial.Chebyshev.interpolate(full,24,domain=[a,b]))
    def source(x):
        if x>cuts[-1]:return 0j
        idx=min(len(pol)-1,np.searchsorted(cuts[1:],x))
        return pol[idx](x)
    d=2*w-1; power=-.5-2j*w
    gamma=.25+2j*w+2*w*d-lam
    c1=2*w*(2*w+1j)
    xt=abs(d)/(start_scale+3*abs(lam))
    n=18
    rho=.28
    circle=rho*np.exp(2j*np.pi*np.arange(64)/64)
    g=np.fft.fft(full(circle))[:n]/64*(xt/rho)**np.arange(n)
    def start(hom):
        terms=[1.+0j if hom else 0j]
        for j in range(n):
            row=(j*j+2*power*j+gamma)*terms[j]
            if j:row+=c1*xt*terms[j-1]
            if j>=2:row+=(w*xt)**2*terms[j-2]
            terms.append(xt*(row-(0 if hom else g[j]))/(2j*d*(j+1)))
        return [sum(terms),sum(j*v for j,v in enumerate(terms))]
    def advance(a,b,v,forced):
        def ode(y,field):
            x=np.exp(y)
            return field[1], (-(2*power-2j*d/x)*field[1]
                -(gamma+c1*x+(w*x)**2)*field[0]+(source(x) if forced else 0))
        sol=solve_ivp(ode,(np.log(a),np.log(b)),v,method='DOP853',rtol=9e-12,atol=2e-14)
        if not sol.success:raise ArithmeticError(sol.message)
        return sol.y[:,-1]
    left=advance(xt,X_OBS,start(True),False)
    inhom=advance(xt,X_OBS,start(False),True)
    # Outgoing solution in the signed complex t_R=w*x variable. Convert
    # its initial first derivative to the regular variable before propagation.
    xmax=(start_scale+3*abs(lam)+2*abs(w))/abs(w)
    t=w*xmax
    terms=[1.+0j]
    for j in range(n):
        now=((-1.5-j)**2-lam+4j*w*(-1.5-j))*terms[j]
        if j:now-=2j*w*d*(j+2)*terms[j-1]/t
        terms.append(now/(2j*(j+1)*t))
    uv=sum(terms)
    der=(-1.5+1j*(t+2*w+w*d/t)-power+1j*d/xmax)*uv-sum(j*v for j,v in enumerate(terms))
    right=advance(xmax,X_OBS,[uv,der],False)
    right/=np.max(abs(right))
    outer=advance(cuts[-1],X_OBS,[0j,0j],True)
    amp=np.linalg.solve(np.column_stack((left,-right)),outer-inhom)
    answer=inhom[0]+amp[0]*left[0]
    return answer,full(0.)


def main():
    stationary=[]; original=[]
    for w,ell in CASES:
        value,g0=radial_moment(w,ell)
        other,_=radial_moment(w,ell,154.)
        assert abs(g0)>1e-3
        print(f'z={w}, ell={ell}, |regular horizon source|={abs(g0):.7g}, '
              f'radial moment={value:.10g}, end refinement={abs(value-other):.3e}',flush=True)
        stationary.append(value); original.append(other)
    wrong,_=radial_moment(*CASES[0],trim=True)
    print(f'First moment with the horizon source removed through x=.4: {wrong:.10g}, '
          f'difference={abs(wrong-stationary[0]):.3e}',flush=True)
    assert abs(wrong-stationary[0])>.05
    coarse=time_moments(24,12,.12,144.)
    fine=time_moments(52,14,.08,172.)
    for j,(w,ell) in enumerate(CASES):
        print(f'z={w}, ell={ell}, |Maxwell time-Laplace minus radial|={abs(fine[j]-stationary[j]):.3e}, '
              f'time refinement={abs(fine[j]-coarse[j]):.3e}',flush=True)
    assert np.max(abs(np.array(stationary)-original))<1e-7
    assert np.max(abs(fine-stationary))<2e-4


if __name__=='__main__':
    main()
