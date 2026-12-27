"""Page flux, spherical area, charge inversion and boundary angular data.

The horizon quadrature uses the angular gauge potentials, the electric normal
components and the full three-metric of arXiv:2311.06124, independently of the
published infinity and area formulas of hep-th/0601156. Units g=1.
"""
from itertools import combinations

import mpmath as mp
import numpy as np
import sympy as sp


def symmetric_pairs(values):
    return sum(x*y for x,y in combinations(values,2))


def kappa_squared(a,b,k):
    c1 = -sum(t*t for t in k)/6
    c2 = k[0]*k[1]*k[2]
    return (-9*a*a*b*b+6*a*b*(1+a+b)**2-(1+a+b)**3*(3*a+3*b-1)/3
            +4*c2/3-2*c1*(a*a+b*b-a*b+c1/2-1))


def symbolic_check():
    u,v = sp.symbols('u v',positive=True)
    n,m = sp.symbols('n m')
    k = [n,m,-n-m]
    a,b,c = u*u,v*v,u*v
    values = [(1+a+b+t)/(3*c) for t in k]
    w = [z-1 for z in values]
    charges = [w[i]+(w[i]*sum(w[z] for z in range(3) if z!=i)
                      -w[(i+1)%3]*w[(i+2)%3])/2 for i in range(3)]
    for i,j in combinations(range(3),2):
        assert sp.cancel(1+charges[i]+charges[j]-values[i]*values[j])==0
    kap = kappa_squared(a,b,k)
    area = (1+sum(w))*sp.prod(w)-symmetric_pairs(w)**2/4
    area -= (u/v+v/u-2)*sp.prod(values)
    assert sp.cancel(area-kap/(36*a*a*b*b))==0
    assert sp.cancel(sum(values)-u/v-v/u-1/c)==0
    # The homogeneous horizon electric term and the signed angular potential
    # contribution, expressed directly in the three horizon upper scalars.
    X,Y,g,D = sp.symbols('X Y g D',positive=True)
    scalars = [X,Y,1/(X*Y)]
    T = sum(scalars)
    anisotropy = T*T-4*symmetric_pairs(scalars)
    delta_sq = D-g*g*anisotropy
    mu = [4/(D*x) for x in scalars]
    for i in range(3):
        x,y,z = scalars[i],scalars[(i+1)%3],scalars[(i+2)%3]
        page = (delta_sq/x-g*g*y*z*(T-2*y)*(T-2*z))/(D*D)
        v0,v1,v2 = mu[i],mu[(i+1)%3],mu[(i+2)%3]
        assert sp.cancel(page-(v0+g*g*(v0*(v1+v2)-v1*v2)/2)/4)==0
    print('Exact spherical area polynomial, all charge products, the spin-product '
          'inverse and all homogeneous horizon charges agree.')


def horizon_geometry(y,a,b,k):
    A,B = (a+b)/2,(a-b)/2
    Delta1 = A+B*y
    Delta2 = 1-A-3*B*y
    c1 = -sum(t*t for t in k)/6
    Delta3 = 1-2*Delta2+a*b-a*a-b*b-c1
    G = (1-y*y)*Delta1
    L = [Delta2+t for t in k]
    H = mp.fprod(L)
    root = H**(mp.mpf(1)/3)
    kap2 = kappa_squared(a,b,k)
    sigma = mp.matrix([(1-y)/a,(1+y)/b])
    tau = G*mp.matrix([1/a,-1/b])
    orbit = ((4*H-3*Delta3**2)/48*sigma*sigma.T
             +(Delta3**2+kap2)/(16*G)*tau*tau.T
             +3*Delta3*(a-b)/16*(sigma*tau.T+tau*sigma.T))/(root*root)
    vol = mp.sqrt(mp.det(orbit)*root/(12*G))
    electric = [3*mp.sqrt(kap2)*t/(2*H)*vol for t in L]
    return vol,electric


def angular_potential(y,a,b,k,i,regular=True):
    A,B = (a+b)/2,(a-b)/2
    Delta1 = A+B*y
    Q = 1-A-3*B*y
    Delta3 = 1-2*Q+a*b-a*a-b*b+sum(t*t for t in k)/6
    G = (1-y*y)*Delta1
    L = Q+k[i]
    c = (2-a-b-k[i])/6
    sigma = mp.matrix([(1-y)/a,(1+y)/b])
    phase = mp.matrix([1/a,-1/b])
    potential = -Delta3/(4*L)*sigma + (c*y+(a-b)*(3/L+1/Delta1)*G/4)*phase
    if regular:
        potential -= mp.matrix([c/a,c/b])
    return potential


def direct_quadrature(a,b,k,count):
    nodes,weights = mp.gauss_quadrature(count,'legendre')
    vol_sum, el_sum, cs_sum, raw_cs = 0,mp.matrix(3,1),mp.matrix(3,1),mp.matrix(3,1)
    for y,weight in zip(nodes,weights):
        vol,el = horizon_geometry(y,a,b,k)
        vol_sum += weight*vol
        el_sum += weight*mp.matrix(el)
        pots = [angular_potential(y,a,b,k,i) for i in range(3)]
        raw = [angular_potential(y,a,b,k,i,False) for i in range(3)]
        deriv = [mp.matrix([mp.diff(lambda z:angular_potential(z,a,b,k,i)[s],y)
                            for s in (0,1)]) for i in range(3)]
        for i in range(3):
            j,h = (i+1)%3,(i+2)%3
            for known,out in [(pots,cs_sum),(raw,raw_cs)]:
                val = (known[j][1]*deriv[h][0]-known[j][0]*deriv[h][1]
                       +known[h][1]*deriv[j][0]-known[h][0]*deriv[j][1])/4
                out[i] += weight*val
    # Divide the flux by 2*pi^2 and the area by 2*pi^2 respectively.
    return 2*vol_sum,2*(el_sum+cs_sum),2*el_sum,2*(el_sum+raw_cs)


def recovered(area,qs):
    pairs = [1+qs[(i+1)%3]+qs[(i+2)%3] for i in range(3)]
    v = [mp.sqrt(pairs[(i+1)%3]*pairs[(i+2)%3]/pairs[i]) for i in range(3)]
    w = [t-1 for t in v]
    ceiling = (1+sum(w))*mp.fprod(w)-symmetric_pairs(w)**2/4
    h = 2+(ceiling-area*area)/mp.fprod(v)
    c = 1/(sum(v)-h)
    r = (h+mp.sqrt(max(0,h*h-4)))/2
    a,b = c*r,c/r
    return a,b,[3*c*t-1-a-b for t in v]


def direct_checks():
    mp.mp.dps = 65
    examples = [
        (5,17,8,17,[mp.mpf(0)]*3),
        (3,10,3,10,[mp.mpf(1)/11,-mp.mpf(2)/13]),
        (5,17,8,17,[mp.mpf(1)/20,-mp.mpf(1)/9]),
        (8,17,5,17,[mp.mpf(1)/20,-mp.mpf(1)/9]),
    ]
    for an,ad,bn,bd,short in examples:
        a,b = mp.mpf(an)/ad,mp.mpf(bn)/bd
        k = short if len(short)==3 else [*short,-sum(short)]
        U = [(1+a+b+i)/(3*mp.sqrt(a*b)) for i in k]
        w = [u-1 for u in U]
        ref = mp.matrix([w[i]+(w[i]*(w[(i+1)%3]+w[(i+2)%3])
                             -w[(i+1)%3]*w[(i+2)%3])/2 for i in range(3)])
        ref_area = mp.sqrt((1+sum(w))*mp.fprod(w)-symmetric_pairs(w)**2/4
                           -(a+b-2*mp.sqrt(a*b))/mp.sqrt(a*b)*mp.fprod(U))
        for n in [18,36]:
            area,flux,el,raw = direct_quadrature(a,b,k,n)
            err = max(abs(ref_area-area),mp.norm(ref-flux,mp.inf))
            assert err < (mp.mpf('1e-17') if n==18 else mp.mpf('1e-35')), (n,err)
        bad_el = mp.norm(el-ref,mp.inf)
        bad_raw = mp.norm(raw-ref,mp.inf)
        assert bad_el>mp.mpf('.001') and bad_raw>mp.mpf('.001')
        astar,bstar,kstar = recovered(area,flux)
        assert max(abs(astar-max(a,b)),abs(bstar-min(a,b)),
                   max(abs(i-j) for i,j in zip(k,kstar))) < mp.mpf('1e-22')
        for i in range(3):
            assert abs(angular_potential(1,a,b,k,i)[0])<mp.mpf('1e-55')
            assert abs(angular_potential(-1,a,b,k,i)[1])<mp.mpf('1e-55')
        print(f"a={an}/{ad} b={bn}/{bd} max charge/area discrepancy "
              f"{float(err):.2e}, dropping angular flux {float(bad_el):.6f}, "
              f"unrepaired axis gauge {float(bad_raw):.6f}")


def boundary_modes():
    # Round Hopf quotient S^2 with normalized round area measure. All lifts
    # are smooth Hopf-invariant functions, so their multiple of the unit
    # Hopf field is divergence-free. Two orthogonal species directions.
    g0 = np.array([1.,2.,-3.])
    transverse = np.cross(np.ones(3),g0)/np.sqrt(3)
    x,weights = np.polynomial.legendre.leggauss(84)
    phi = 2*np.pi*np.arange(120)/120
    X = np.sqrt(1-x[:,None]**2)*np.cos(phi)
    Y = np.sqrt(1-x[:,None]**2)*np.sin(phi)
    phase = 3*X*Y*x[:,None]
    data = np.cos(phase)[:,:,None]*g0 + np.sin(phase)[:,:,None]*transverse
    assert np.max(abs(np.sum(data,axis=2)))<2e-15
    assert np.max(abs(np.sum(data*data,axis=2)-14))<2e-14
    mean = np.sum(weights[:,None]*np.mean(data,axis=1),axis=0)/2
    variance = 14-np.dot(mean,mean)
    direct = np.sum(weights[:,None]*np.mean(np.sum((data-mean)**2,axis=2),
                                 axis=1,keepdims=True))/2
    assert abs(direct-variance)<4e-14 and variance>1
    print(f"Charge-preserving boundary multipole: norm squared 14, "
          f"integrated variance {variance:.8f}.")


if __name__=='__main__':
    symbolic_check()
    direct_checks()
    boundary_modes()
