"""Finite-frequency Dirichlet form and packet tests on a balanced black ring."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from pathlib import Path

import numpy as np
import sympy as sp

from enclose_ring_second import ring
from enclose_ring_trial import curvature_linear, lower_connection, quadratic
from validated.arrayball import Ball, contract
from validated.series import CAP, LD, Poly, U, magnitude, number, up


N = 32768
WIDTH = (Q(23,100), Q(16,100))
SHRINK = Q(4,5)
W = (Q('.23284483'), Q('.08356263'))
B = Q('.69342720')
SPIN = Q('.69971095')
ALPHA = Q('.78')
GAP = Q('.17')
LIFT = Q('.14')
DOMAIN = range(5)
ORB = range(3)
MER = (3,4)
PAIRS = list(zip(*np.triu_indices(5)))
HERE = Path(__file__).resolve().parent
SIGMA_MID, SIGMA_RADIUS = Q('.555'), Q('.015')


def zero_matrix(*dims):
    return np.full(dims,0,dtype=object)


def step_geometry(shape=None, meridian_center=None, widths=None, ratio=2, factored_determinant=False):
    frame_file = np.load(HERE/'ring_trial_32768.npz',allow_pickle=False)
    frame, center = frame_file['frame'], frame_file['center']
    variables = [Poly.variable(i) for i in range(3)]
    if shape is None:
        sigma = number(SIGMA_MID)+number(SIGMA_RADIUS)*variables[0]
        shape = number('.945850540797048463205')-sigma/N
        # The contact enclosure in §8 is narrower than this symmetric addition.
        shape.err = up(shape.err+LD('5.1e-21'))
    origin = [number(v) for v in center] if meridian_center is None else meridian_center
    radii = tuple(w/SHRINK for w in (WIDTH if widths is None else widths))
    x,j = [origin[i]+number(radii[i])*frame[3+i,3+i]*variables[i+1] for i in range(2)]
    orbit,meridian = ring(shape,x,j,root=lambda p:p.sqrt(),ratio=ratio)
    g = zero_matrix(5,5)
    for i,k in product(ORB,repeat=2):
        g[i,k] = sum(orbit[a,b]*number(frame[a,i])*number(frame[b,k])
                     for a,b in product(ORB,repeat=2) if frame[a,i] and frame[b,k])
    for i in range(2):
        g[3+i,3+i] = meridian[i]*number(frame[3+i,3+i])**2
    def derivative(p,i=0,j=0):
        return p.derivative_on_smaller_box((i,j),radii,SHRINK) if isinstance(p,Poly) else p
    if factored_determinant:
        # Cortier's Eq. (5.45), in the fixed binary frame and PS scale 1/u.
        u = 2*shape.sqrt()/((1+shape)*ratio+((1+shape)**2*ratio**2-4*shape).sqrt())
        y = -1-(1-u)/u*j
        def G(v):
            return (1-v*v)*(1+u*v)*(1+u*shape*v)
        F = [[Q(float(frame[a,b])) for b in ORB] for a in ORB]
        determinant = sum(F[0][b]*(F[1][(b+1)%3]*F[2][(b+2)%3]-
                                    F[1][(b+2)%3]*F[2][(b+1)%3]) for b in ORB)
        det_inv = derivative(u**4*(1-u**2*shape)**2*(x-y)**4 /
                             (number(4*determinant**2)*G(x)*G(y)))
    first, second = zero_matrix(5,5,5), zero_matrix(5,5,5,5)
    for a,b in product(DOMAIN,repeat=2):
        if not isinstance(g[a,b],Poly):
            continue
        for i in MER:
            first[i,a,b] = derivative(g[a,b],int(i==3),int(i==4))
            for k in MER:
                second[i,k,a,b] = derivative(g[a,b],int(i==3)+int(k==3),int(i==4)+int(k==4))
        g[a,b] = derivative(g[a,b])
    inv, cof = zero_matrix(5,5), zero_matrix(3,3)
    for i,j in product(ORB,repeat=2):
        a,b,c,d = (i+1)%3,(i+2)%3,(j+1)%3,(j+2)%3
        cof[i,j] = g[a,c]*g[b,d]-g[a,d]*g[b,c]
    if not factored_determinant:
        det_inv = sum(g[0,b]*cof[0,b] for b in ORB).inverse()
    for i,j in product(ORB,repeat=2):
        inv[i,j] = cof[j,i]*det_inv
    for i in MER:
        inv[i,i] = g[i,i].inverse()
    k = [number(frame[1,i])*ratio-number(frame[2,i]) for i in ORB]
    ray = [sum(inv[a,b]*k[b] for b in ORB) for a in ORB]
    potential = sum(ray[a]*k[a] for a in ORB)
    gamma = zero_matrix(5,5,5)
    for p,a,b in product(DOMAIN,repeat=3):
        terms = []
        for c in DOMAIN:
            if not isinstance(inv[p,c],Poly):
                continue
            lower = first[a,c,b]+first[b,c,a]-first[c,a,b]
            if isinstance(lower,Poly):
                terms.append(inv[p,c]*lower/2)
        if terms:
            gamma[p,a,b] = sum(terms)
    spin = zero_matrix(5,5)
    for i,p in product(DOMAIN,repeat=2):
        spin[i,p] = -sum(gamma[p,a,i]*ray[a] for a in ORB if isinstance(gamma[p,a,i],Poly))
    drift = [sum(inv[a,b]*gamma[i,a,b] for a,b in product(DOMAIN,repeat=2)
                 if isinstance(inv[a,b],Poly) and isinstance(gamma[i,a,b],Poly)) for i in MER]
    single = [zero_matrix(5,5) for _ in MER]
    for d,i in enumerate(MER):
        for a,p in product(DOMAIN,repeat=2):
            if isinstance(gamma[p,i,a],Poly):
                single[d][a,p] = 2*inv[i,i]*gamma[p,i,a]
    hdiff = [-inv[i,i]**2*first[i,i,i] for i in MER]
    return g,inv,first,second,potential,spin,single,drift,hdiff


@lru_cache(maxsize=1)
def basis():
    rows = [list(map(int,l.split())) for l in (HERE/'ring_finite_basis.txt').read_text().splitlines()]
    f = sp.Matrix(rows)/10**9
    return f, f.inv()


def mid_rational(q):
    return LD(str(sp.numer(q)))/LD(str(sp.denom(q)))


@lru_cache(maxsize=2)
def slot_maps(spin):
    """Linear map from a covector endomorphism to the real tensor basis."""
    f, fi = basis()
    output = np.zeros((15,15,5,5),dtype=LD)
    for a,p in product(DOMAIN,repeat=2):
        if ((a in ORB)!=(p in ORB)) != spin:
            continue
        lift = sp.zeros(15)
        for i,(s,t) in enumerate(PAIRS):
            for before,other in ((s,t),(t,s)):
                if a==before:
                    j = PAIRS.index(tuple(sorted((p,other))))
                    # -2i times the phase of input over output in the spin term.
                    mixed_input = (p in ORB)!=(other in ORB)
                    lift[i,j] += (2 if mixed_input else -2) if spin else 1
        result = fi*lift*f
        output[:,:,a,p] = [[mid_rational(v) for v in row] for row in result.tolist()]
    return output


def map_tensor(small, is_spin, scalar=0):
    weights = slot_maps(is_spin).reshape(225,25)
    coeff = np.stack([(p if isinstance(p,Poly) else number(p)).dense().ravel() for p in small.flat])
    errors = np.array([(p.err if isinstance(p,Poly) else 0) for p in small.flat])
    out = weights@coeff
    norm = np.sum(np.abs(coeff),axis=1)
    error = (abs(weights)@(errors+256*U*(norm+errors))+LD('1e-245'))*(1+LD('1e-10'))
    if isinstance(scalar,Poly):
        a = scalar.dense().ravel()
        diag = np.arange(15)*16
        out[diag] += a
        error[diag] += up(scalar.err+8*U*(magnitude(a)+np.max(abs(weights)@norm)))
    return out.reshape(15,15,*CAP),error.reshape(15,15)


def check_series(geom):
    g,inv,dg,ddg,p,spin,single,drift,hdiff=geom
    m,me = map_tensor(spin,True)
    first = [map_tensor(s,False,b) for s,b in zip(single,drift)]
    print('l1 model errors: potential, kinetic, spin, drift',float(p.err),
          [float(inv[k,k].err) for k in MER],float(me.max()),[float(e.max()) for _,e in first],flush=True)
    assert p.err<LD('5.65e-12') and me.max()<LD('3.5e-10')
    for name,vals in [('g',g),('inv',inv),('dg',dg),('ddg',ddg)]:
        print(name, 'largest coefficient norm and tail',*[float(max(
           (getattr(z,prop)() if prop=='norm' else z.err) for z in vals.flat if isinstance(z,Poly)))
           for prop in ('norm','err')],flush=True)



def powers(lo,hi,count):
    """Monomial range on intervals with dyadic endpoints in [-1,1]."""
    a,b = np.ones_like(lo),np.ones_like(hi)
    lowers,uppers = [],[]
    for k in range(count):
        low,high = np.minimum(a,b), np.maximum(a,b)
        if k and k%2 == 0:
            low = np.where((lo<=0)&(hi>=0),0,low)
        lowers.append(low)
        uppers.append(high)
        a,b = a*lo,b*hi
    return np.stack(lowers,axis=1),np.stack(uppers,axis=1)


def box_monomials(xlo,xhi,ylo,yhi,slo=-1.,shi=1.,complex_shape=False):
    n = len(xlo)
    lo,hi = np.ones((n,1)),np.ones((n,1))
    for ends,deg in zip(((np.full(n,slo),np.full(n,shi)),(xlo,xhi),(ylo,yhi)),CAP):
        a,b = powers(*ends,deg)
        values = [u[:,:,None]*v[:,None,:] for u in (lo,hi) for v in (a,b)]
        lo = np.minimum.reduce(values).reshape(n,-1)
        hi = np.maximum.reduce(values).reshape(n,-1)
    mid,rad=(lo+hi)/2,(hi-lo)/2
    if complex_shape:
        assert slo==-1 and shi==1
        # All positive shape powers lie in the unit complex disk. Its product
        # with a real monomial lies in the zero-centered disk of this radius.
        skip=CAP[1]*CAP[2]
        mid[:,skip:]=0
        rad[:,skip:]=np.maximum(abs(lo[:,skip:]),abs(hi[:,skip:]))
    return mid,rad


class Bank:
    def __init__(self):
        self.mids,self.errors = [],[]

    def add(self, arr):
        ids = np.empty(arr.shape,dtype=int)
        for index,value in np.ndenumerate(arr):
            if isinstance(value,Poly):
                ids[index] = len(self.errors)
                self.mids.append(value.dense().ravel())
                self.errors.append(value.err)
            else:
                assert value == 0
                ids[index] = -1
        return ids

    def add_dense(self, arr, errors):
        begin = len(self.errors)
        self.mids.extend(arr.reshape(-1,np.prod(CAP)))
        self.errors.extend(errors.ravel())
        return np.arange(begin,len(self.errors)).reshape(errors.shape)

    def prepare(self):
        self.rows = np.asarray(self.mids,dtype=float)
        self.absolute = abs(self.rows)
        # At most 969 terms in a binary64 sum, at most 36 factors in a
        # monomial, and |s|, |x|, |y| <= 1. This covers conversion, endpoint
        # powers, products, sums, midpoints and radii in the entire evaluation.
        assert np.prod(CAP) < 1000 and sum(CAP) < 40
        self.guard = np.asarray(self.errors,float)*(1+1.e-11) + 1.e-11*(1+self.absolute.sum(axis=1))

    def evaluate(self, monomials):
        mid,rad = monomials
        values,radii = mid@self.rows.T, rad@self.absolute.T+self.guard
        return Ball(values,radii)

    @staticmethod
    def unpack(vals, indices):
        out = Ball.zeros((len(vals.mid),*indices.shape))
        good = indices >= 0
        out.mid[:,good] = vals.mid[:,indices[good]]
        out.rad[:,good] = vals.rad[:,indices[good]]
        return out


def geometry_bank(geom):
    bank = Bank()
    keys = [bank.add(a) for a in geom[:4]]
    bank.prepare()
    return bank,keys


@lru_cache(maxsize=1)
def basis_balls():
    out = []
    for mat in basis():
        m = np.array([[mid_rational(q) for q in row] for row in mat.tolist()],dtype=LD)
        out.append(Ball(m,up(8*U*abs(m))))
    return tuple(out)


def zeroth_matrix(g,inv,dg,ddg,include_covectors=False):
    """Use the coordinate-one-form identity -Box dx^p=d(g^ab Gamma^p_ab)."""
    count = len(g.mid)
    lower = lower_connection(dg)
    gamma = contract('nst,ntab->nsab',inv,lower)
    riem = curvature_linear(ddg)+quadratic(lower,gamma)
    dinv = -contract('nst,nitp->nisp',inv,dg)
    dinv = contract('nisp,npq->nisq',dinv,inv)
    dv = Ball.zeros((count,5,5))
    for i in MER:
        dgamm = contract('nst,ntab->nsab',dinv[:,i],lower)+contract(
            'nst,ntab->nsab',inv,lower_connection(ddg[:,i]))
        dv[:,i,:] = contract('nab,npab->np',dinv[:,i],gamma)+contract('nab,npab->np',inv,dgamm)
    # For a constant symmetric tensor, both derivatives which hit distinct
    # slots give -2 I^ab Gamma^p_ai Gamma^q_bj. The final term is -2 Riem(h).
    data = contract('nab,npai->npbi',inv,gamma)
    whole = -2*contract('npbi,nqbj->nijpq',data,gamma)
    data = contract('nipjq,npa->niajq',riem,inv)
    whole = whole-2*contract('niajq,nqb->nijab',data,inv)
    ident = Ball(np.eye(5,dtype=LD))
    dterm = contract('nip,jq->nijpq',dv,ident)
    whole = whole+dterm+dterm.transpose(0,2,1,4,3)
    mat = Ball.zeros((count,15,15))
    for b,(i,j) in enumerate(PAIRS):
        for a,(p,q) in enumerate(PAIRS):
            mat[:,b,a] = whole[:,i,j,p,q] if p==q else whole[:,i,j,p,q]+whole[:,i,j,q,p]
    f,fi = basis_balls()
    tensor = contract('nab,bc->nac',contract('ab,nbc->nac',fi,mat),f)
    return (tensor,dv) if include_covectors else tensor


def grid(n,batch=128):
    assert n > 0 and n&(n-1)==0
    for start in range(0,n*n,batch):
        ids = np.arange(start,min(start+batch,n*n))
        x,y = -1+2*(ids//n)/n, -1+2*(ids%n)/n
        yield box_monomials(x,x+2/n,y,y+2/n,complex_shape=True)


def zero_bound(geom,n):
    bank,keys = geometry_bank(geom)
    upper = np.zeros(2,dtype=LD)
    for mono in grid(n):
        vals = bank.evaluate(mono)
        jets = [bank.unpack(vals,k) for k in keys]
        for i,mat in enumerate(zeroth_matrix(*jets,include_covectors=True)):
            norms = np.sqrt(np.sum(mat.abs_upper()**2,axis=(1,2)))
            upper[i] = max(upper[i],up(norms.max()))
    print('Zeroth-order Frobenius bounds (tensor, covector), subdivisions',
          n,*map(float,upper),flush=True)
    return upper


def wall_form(geom,zeroth,n,comparisons=None):
    tensor_zero,covector_zero=zeroth
    _,inv,_,_,pot,spin,single,drift,hdiff = geom
    kins = [inv[i,i] for i in MER]
    sigma = number(SIGMA_MID)+number(SIGMA_RADIUS)*Poly.variable(0)
    osc = sum((number(w*d)*Poly.variable(i+1))**2 for i,(w,d) in enumerate(zip(W,WIDTH)))
    differences = ([N*(pot-number(ALPHA)*osc)-number(B)*sigma]
                   if comparisons is None else comparisons)
    m,me = map_tensor(spin,True)
    # The imaginary skew-symmetric part also contributes to the Hermitian
    # part on a complex shape disk. Its Frobenius norm is bounded by the
    # nonconstant shape coefficients and the full coefficient error.
    def imaginary_bound(co,er):
        vals=np.sum(abs(co[...,1:,:,:]),axis=(-3,-2,-1))+er
        return up(np.sqrt(np.sum(vals*vals)))
    imag_spin=imaginary_bound(m,me)
    # Symmetrize after transformation to the fixed positive Euclidean pairing.
    m = (m+m.swapaxes(0,1))/2
    me = up((me+me.T)/2+8*U*np.sum(np.abs(m),axis=(2,3,4)))
    for j in range(15):
        val = number(SPIN-(GAP if j else 0))
        m[j,j,0,0,0] += val.c.item()
        me[j,j] += up(val.err+8*U*abs(m[j,j,0,0,0]))
    bank = Bank()
    ks = bank.add(np.array(kins+differences,dtype=object))
    ms = bank.add_dense(m,me)
    cb = [bank.add_dense(*map_tensor(s,False,b+d)) for s,b,d in zip(single,drift,hdiff)]
    # The covector phase convention multiplies the meridional slots by i.
    m1=zero_matrix(5,5)
    for a,p in product(DOMAIN,repeat=2):
        if (a in ORB)!=(p in ORB):
            m1[a,p]=(2 if p in MER else -2)*spin[a,p]
    cm1=np.stack([(v if isinstance(v,Poly) else number(v)).dense() for v in m1.flat])
    em1=np.array([v.err if isinstance(v,Poly) else 0 for v in m1.flat])
    imag_one=imaginary_bound(cm1,em1)
    sm1=bank.add((m1+m1.T)/2)
    c1=[]
    for sm,b,d in zip(single,drift,hdiff):
        mat=sm.copy()
        for i in DOMAIN:
            mat[i,i]=mat[i,i]+b+d
        c1.append(bank.add(mat))
    bank.prepare()
    cov_low=LD(1e6)
    pot_low=LD(1e6)
    low=LD(1e6)
    mink=np.ones(2,dtype=LD)*10
    maxc=np.zeros(2,dtype=LD)
    for mono in grid(n,256):
        vals = bank.evaluate(mono)
        kinetic = vals[:,ks[:2]]
        potdiff = vals[:,ks[2:]]
        potential_lower = (potdiff.mid-potdiff.rad).min(axis=1)
        sym = vals[:,ms]
        rows = sym.abs_upper()
        diag = np.arange(15)
        rows[:,diag,diag] = 0
        row_lower = (sym.mid[:,diag,diag]-sym.rad[:,diag,diag]
                     -(1+1e-12)*np.sum(rows,axis=2)-1e-12)
        margin = potential_lower+row_lower.min(axis=1)-tensor_zero/N-imag_spin
        lower_shift=LD(float(B*(SIGMA_MID-SIGMA_RADIUS)))-LD('1e-12')
        npart=potential_lower+lower_shift
        pot_low=min(pot_low,npart.min()-LD('1e-10'))
        one=bank.unpack(vals,sm1)
        ddiag=np.arange(5)
        off=one.abs_upper()
        off[:,ddiag,ddiag]=0
        onespin=(one.mid[:,ddiag,ddiag]-one.rad[:,ddiag,ddiag]
                 -(1+1e-12)*off.sum(axis=2)).min(axis=1)
        cov=npart+onespin-covector_zero/N-imag_one
        for i,idx in enumerate(cb):
            norm2 = up(np.sum(vals[:,idx].abs_upper()**2,axis=(1,2)))
            ki = kinetic.mid[:,i]-kinetic.rad[:,i]-LD('1e-12')
            assert ki.min() > float(ALPHA)+1e-12
            mink[i] = min(mink[i],ki.min())
            maxc[i] = max(maxc[i],np.sqrt(norm2.max()))
            margin -= up(norm2/(4*N*(ki-LD('.780000000001'))))
            nc=up(np.sum(bank.unpack(vals,c1[i]).abs_upper()**2,axis=(1,2)))
            cov-=up(nc/(4*N*(ki-LD('.780000000001'))))
        cov_low=min(cov_low,cov.min()-LD('1e-10'))
        low = min(low,margin.min()-LD('1e-10'))
    model = ALPHA*sum(W)-SPIN+B*(SIGMA_MID-SIGMA_RADIUS)+min(2*ALPHA*min(W),GAP,LIFT)
    print('Gershgorin correction, kinetic lower, drift bounds, model lower',
          float(low),mink.astype(float),maxc.astype(float),float(model),flush=True)
    # For ell >= 2N the extra potential pays for removing the lift. The
    # order-zero and Young losses decrease with ell.
    higher=low+pot_low+LD(float(ALPHA*sum(W)-SPIN+B*(SIGMA_MID-SIGMA_RADIUS)))-LD('1e-10')
    cov_low+=LD(float(ALPHA*sum(W)))-LD('1e-10')
    print('N(P-alpha V), higher tensor and covector form lower',
          *map(float,(pot_low,higher,cov_low)),flush=True)
    lifted = low+LD(model.numerator)/LD(model.denominator)-LD('1e-10')
    if comparisons is not None:
        return lifted, pot_low, higher, cov_low, max(maxc)
    assert pot_low>LD('.373') and higher>LD('.283') and cov_low>LD('.0209')
    return lifted



def scalar_coeff(p):
    return p.dense(),p.err


def wave_parts(geom,harmonic=None):
    _,inv,_,_,p,spin,single,drift,_ = geom
    kins = [scalar_coeff(inv[i,i]) for i in MER]
    return kins,scalar_coeff((N if harmonic is None else harmonic)*p),map_tensor(spin,True),[map_tensor(s,False,b) for s,b in zip(single,drift)]


def propose_packet(parts,side,deg=3,harmonic=None,widths=None):
    """Propose a polynomial amplitude. Only the subsequent defect test is used."""
    from math import factorial
    from scipy.special import eval_hermite
    kin,pot,spin,drift = parts
    nodes,weights = np.polynomial.hermite.hermgauss(12)
    y1,y2 = [v.ravel() for v in np.meshgrid(nodes,nodes,indexing='ij')]
    weights = np.outer(weights,weights).ravel()/np.pi
    freq = np.array(W,float)
    harmonic = N if harmonic is None else harmonic
    scale = np.sqrt(harmonic*freq)*np.array(WIDTH if widths is None else widths,float)
    def sample(data):
        co,_ = data
        co = (co[...,0,:,:]+side*co[...,1,:,:]+side**2*co[...,2,:,:]).astype(float)
        return np.einsum('ni,nj,...ij->n...',np.vander(y1/scale[0],CAP[1],increasing=True),
                         np.vander(y2/scale[1],CAP[2],increasing=True),co,optimize=True)
    mass = sample(spin)+sample(pot)[:,None,None]*np.eye(15)
    first = [np.sqrt(w/harmonic)*sample(c) for w,c in zip(freq,drift)]
    second = [-w*sample(k) for w,k in zip(freq,kin)]
    modes = [(i,n-i) for n in range(deg+1) for i in range(n+1)]
    def herm(j,y):
        return 0*y if j<0 else eval_hermite(j,y)/np.sqrt(2**j*factorial(j))
    def jet(j,y):
        v = herm(j,y)
        d = np.sqrt(2*j)*herm(j-1,y)
        d2 = np.sqrt(max(0,4*j*(j-1)))*herm(j-2,y)
        return v,d-y*v,d2-2*y*d+(y*y-1)*v
    basis_values = np.array([herm(i,y1)*herm(j,y2) for i,j in modes])
    matrix = np.empty((len(modes),15,len(modes),15))
    for k,(i,j) in enumerate(modes):
        x,dx,dxx = jet(i,y1)
        y,dy,dyy = jet(j,y2)
        col = ((second[0]*dxx*y+second[1]*x*dyy)[:,None,None]*np.eye(15)
               +(dx*y)[:,None,None]*first[0]+(x*dy)[:,None,None]*first[1]
               +(x*y)[:,None,None]*mass)
        matrix[:,:,k,:] = np.einsum('an,n,nij->aij',basis_values,weights,col,optimize=True)
    matrix = matrix.reshape(len(modes)*15,-1)
    coeff = np.r_[1.,np.linalg.solve(matrix[1:,1:],-matrix[1:,0])]
    lam = float(matrix[0]@coeff)
    result = np.zeros((deg+1,deg+1,15))
    def monomials(m):
        return np.polynomial.hermite.herm2poly(np.eye(m+1)[m])/np.sqrt(2**m*factorial(m))
    for a,(i,j) in enumerate(modes):
        outer = np.outer(monomials(i),monomials(j))
        result[:i+1,:j+1,:] += outer[:,:,None]*coeff.reshape(-1,15)[a]
    # The proof evaluates the polynomial with these exact dyadic coefficients.
    return np.rint(result*2**44).astype(np.int64), int(round(lam*2**40))


@lru_cache(maxsize=2)
def saved_packets(path=HERE/'ring_finite_packets.txt', sides=(-1,0,1)):
    rows=path.read_text().splitlines()
    packets={}
    expected={(i,n-i) for n in range(4) for i in range(n+1)}
    for n in range(1,len(rows),11):
        tag,side,lam=rows[n].split()
        assert tag=='side' and int(side) not in packets
        table=np.zeros((4,4,15),dtype=np.int64)
        indices=set()
        for row in rows[n+1:n+11]:
            i,j,*coeff=map(int,row.split())
            assert (i,j) in expected and (i,j) not in indices and len(coeff)==15
            indices.add((i,j))
            table[i,j]=coeff
        assert indices==expected and abs(table).max()<2**52
        packets[int(side)]=(table,int(lam))
    assert set(packets)==set(sides)
    return packets


def rb(q):
    p=number(q)
    return Ball(p.c.item(),p.err)


def times_y(p,axis):
    sizes = list(p.mid.shape)
    sizes[axis] += 1
    result = Ball.zeros(sizes)
    index=[slice(None)]*3
    index[axis]=slice(1,None)
    result[tuple(index)] = p
    return result


def gauss_derivative(p,axis):
    out = -times_y(p,axis)
    n=p.mid.shape[axis]
    if n>1:
        src=[slice(None)]*3
        dst=src.copy()
        src[axis],dst[axis]=slice(1,None),slice(0,n-1)
        dims=[1,1,1]
        dims[axis]=n-1
        out[tuple(dst)]=out[tuple(dst)]+p[tuple(src)]*np.arange(1,n).reshape(dims)
    return out


@lru_cache(maxsize=None)
def gaussian_moment(n):
    """L2 norm of y^n for the probability density exp(-y^2)/sqrt(pi)."""
    from math import prod
    q=Q(prod(range(1,2*n,2)),2**n)
    mid=LD(float(q))
    return up(np.sqrt(mid)*(1+LD('1e-14')))


def gaussian_norm(field,tail_axis=None):
    bound = LD(0)
    if tail_axis is not None:
        # On the cutoff derivative support |y|^2 >= (17/20)^2 N w_i width_i^2.
        threshold=(Q(17,20)*WIDTH[tail_axis])**2*N*W[tail_axis]
        # exp(-3 threshold/8) <= (1+3 threshold/(8*256))^(-256).
        tail = LD(float((1+3*threshold/(8*256))**(-256)))*(1+LD('1e-14'))
    for i,j in np.ndindex(field.mid.shape[:2]):
        norm=np.sqrt(np.sum(field[i,j].abs_upper()**2))
        term=norm*gaussian_moment(i)*gaussian_moment(j)
        if tail_axis is not None:
            # Integrating the remaining Gaussian with variance multiplied by 4
            # costs 2^(power+1/2) in one L2 factor.
            term *= tail*2**((i,j)[tail_axis]+1)
        bound += term
    return up(bound)


def oscillator_coeff(data,side,power=None,harmonic=None,widths=None):
    c,e=data
    b=Ball(c)
    if power is None:
        selected=b[...,0,:,:]+side*b[...,1,:,:]+side**2*b[...,2,:,:]
    else:
        selected=b[...,power,:,:]
        if power:
            e=0  # Count the error of the complete shape polynomial once.
    factors=[]
    harmonic = N if harmonic is None else harmonic
    for w,width,n in zip(W,WIDTH if widths is None else widths,CAP[1:]):
        invscale=1/(rb(harmonic*w).sqrt()*rb(width))
        chain=[Ball(1)]
        for i in range(1,n):
            chain.append(chain[-1]*invscale)
        factors.append(Ball(np.array([v.mid.item() for v in chain]),np.array([v.rad.item() for v in chain])))
    selected=selected*factors[0][:,None]*factors[1][None,:]
    return selected,up(np.sqrt(np.sum(np.asarray(e,dtype=LD)**2)))


def add_product(result,data,field,scale):
    c,remainder=data
    is_matrix=c.mid.ndim==4
    if is_matrix:
        c=c.transpose(2,3,0,1)
    dx,dy=c.mid.shape[:2]
    for i,j in np.ndindex(field.mid.shape[:2]):
        v=field[i,j]
        if not np.any(v.mid) and not np.any(v.rad):
            continue
        product_value=contract('xyab,b->xya',c,v) if is_matrix else c[:,:,None]*v
        ix=(slice(i,i+dx),slice(j,j+dy))
        result[ix]=result[ix]+scale*product_value
    return up(scale.abs_upper()*remainder*gaussian_norm(field))


def packet_check(parts,side,cz):
    integers,lam_int=saved_packets()[side]
    p=Ball(integers.astype(LD)*LD(2)**-44)
    lam=LD(lam_int)*LD(2)**-40
    # A proposed binary polynomial with a known full-plane ground overlap.
    from math import prod
    a=Q(0)
    for i,j in np.ndindex(integers.shape[:2]):
        if i%2==j%2==0:
            a+=Q(int(integers[i,j,0]),2**44)*Q(prod(range(1,i,2))*prod(range(1,j,2)),2**((i+j)//2))
    d=[gauss_derivative(p,i) for i in range(2)]
    dd=[gauss_derivative(d[i],i) for i in range(2)]
    kin,pot,spin,drift=parts
    lam1=rb(B*SIGMA_RADIUS)
    uniform=(side==0)
    tail=base=LD(0)
    for power in (range(3) if uniform else (None,)):
        res=Ball.zeros((CAP[1]+p.mid.shape[0]+2,CAP[2]+p.mid.shape[1]+2,15))
        if power is None or power==0:
            res[0,0,0]=-lam
        elif power==1:
            res[0,0,0]=-lam1
        tail+=add_product(res,oscillator_coeff(pot,side,power),p,Ball(1))
        tail+=add_product(res,oscillator_coeff(spin,side,power),p,Ball(1))
        for i in range(2):
            tail+=add_product(res,oscillator_coeff(kin[i],side,power),dd[i],-rb(W[i]))
            tail+=add_product(res,oscillator_coeff(drift[i],side,power),d[i],rb(W[i]/N).sqrt())
        base+=gaussian_norm(res)
    curvature=up(cz*gaussian_norm(p)/N)
    cut_error=LD(0)
    overlap_error=abs(LD(float(a-1)))+LD('1e-12')
    one=Ball(np.ones((1,1,1),dtype=LD))
    p_minus_first=Ball(p.mid.copy(),p.rad.copy())
    p_minus_first[0,0,0]=p_minus_first[0,0,0]-1
    distance=gaussian_norm(p_minus_first)
    for i,(width,w) in enumerate(zip(WIDTH,W)):
        pa=gaussian_norm(p,i)
        da=gaussian_norm(d[i],i)
        overlap_error+=pa
        # Quintic smoothstep on 17/20 < |z_i/width_i| < 1.
        d1,d2=[LD(float(v))*(1+LD('1e-13')) for v in (2/(Q(3,20)*width),10/(Q(3,20)*width)**2)]
        kmax=up(kin[i][1]+magnitude(kin[i][0]))
        dn=np.sum(abs(drift[i][0]),axis=(2,3,4))+drift[i][1]
        bmax=up(np.sqrt(np.sum(dn*dn)))
        cut_error+=kmax*(2*d1*rb(N*w).sqrt().abs_upper()*da+d2*pa)/N+bmax*d1*pa/N
        cut_error+=(abs(lam)+(lam1.abs_upper() if uniform else 0))*gaussian_norm(one,i)
        distance+=gaussian_norm(one,i)
    defect=up(base+tail+curvature+cut_error)
    overlap_lower=1-up(overlap_error)
    print('Shape disk' if uniform else 'Endpoint',side,'lambda',float(lam),'overlap lower',float(overlap_lower),
          'polynomial, model tails, curvature, cutoff, total defect',
          *[float(z) for z in (base,tail,curvature,cut_error,defect)],flush=True)
    assert overlap_lower>LD('.9999999') and abs(lam)<LD('.02')
    if uniform:
        c=LD('.0403')
        eta=LD('.140000000001')
        edge=lam1.abs_lower()-abs(lam)
        margin=edge-eta*defect/c
        # At the root the normalized right nullvector v=eta G r satisfies
        # (a+lambda/eta)v = u-GE. The normalized left vector has norm <=eta/c.
        discrepancy=up(distance+overlap_error+2*defect/c)/(1-overlap_error-defect/c)
        pairing=1-eta*up(discrepancy)/c
        print('Rouche margin, packet distance, right nullvector distance, left-right pairing lower',
              *map(float,(margin,distance,discrepancy,pairing)),flush=True)
        assert defect<LD('.001111') and margin>LD('.005') and discrepancy<LD('.081') and pairing>LD('.72')
        center=SIGMA_MID-Q(lam_int,2**40)/B
        radius=LIFT*Q('.001111')/(Q('.0403')*B)
        assert Q('.547216')<center-radius<center+radius<Q('.558348')
        print('PASS  unique transverse shape in (0.547216, 0.558348), algebraically simple eigenvalue',flush=True)
        return
    assert side*lam>LD('.008')
    assert defect < (LD('.000899') if side<0 else LD('.000888'))
    sign_margin = side*lam-LD('.140000000001')*defect/LD('.0403')
    assert sign_margin>LD('.0001')
    print('Endpoint sign numerator absolute lower',float(sign_margin-LD('1e-12')),flush=True)
    return sign_margin


def wall_gauge(geom):
    first=geom[2]
    with np.load(HERE/'ring_trial_32768.npz',allow_pickle=False) as data:
        frame=sp.Matrix([[sp.Rational(*v.as_integer_ratio()) for v in row] for row in data['frame']])
    inv_frame=frame.inv()
    raw=[inv_frame*sp.Matrix(v) for v in ((1,0,0,0,0),(0,1,2,0,0),(0,1,0,0,0))]
    vec=[[number(Q(int(sp.numer(q)),int(sp.denom(q)))) for q in a] for a in raw]
    dgr=[]
    for a in vec[:2]:
        dgr.append([sum(first[i,c,b]*a[c]*a[b] for c,b in product(ORB,repeat=2))
                    for i in MER])
    minor=dgr[0][0]*dgr[1][1]-dgr[0][1]*dgr[1][0]
    bank=Bank()
    idx=bank.add(np.array([minor],dtype=object))
    bank.prepare()
    bound=LD(1e9)
    for mono in grid(16):
        val=bank.evaluate(mono)[:,idx[0]]
        bound=min(bound,(val.mid-val.rad).min()-LD('1e-10'))
    assert bound>LD('4')
    # At this one interior orbit, Killing transport excludes a 2N-character
    # Killing jet even when its time dependence is initially unrestricted.
    bank,keys=geometry_bank(geom)
    pt=np.zeros(1)
    vals=bank.evaluate(box_monomials(pt,pt,pt,pt))
    _,iv,dgv,ddgv=[bank.unpack(vals,key) for key in keys]
    lower=lower_connection(dgv)
    gam=contract('nst,ntab->nsab',iv,lower)
    rr=curvature_linear(ddgv)+quadratic(lower,gam)
    rr=contract('npa,nabcd->npbcd',iv,rr)
    phi=Ball(np.array([v.c.item() for v in vec[2]]),np.array([v.err for v in vec[2]]))
    dphi=contract('npab,b->npa',gam,phi)
    frob=lambda a: up(np.sqrt(np.sum(a.abs_upper()**2)))
    ph,dp,curve=map(frob,(phi,dphi,rr))
    test=max(dp+ph*curve,2*dp+ph)
    print('Orbit Gram gradient determinant lower, Killing jet frequency upper',
          float(bound),float(up(test)),flush=True)
    assert up(test)<1000 and 1000<2*N


def check(nzero=8,nform=64):
    geom=step_geometry()
    check_series(geom)
    cz=zero_bound(geom,nzero)
    cform=wall_form(geom,cz,nform)
    print('Lifted form lower',float(cform),flush=True)
    assert cz[0]<LD('16') and cform>LD('.0403')
    wall_gauge(geom)
    parts=wave_parts(geom)
    for side in (-1,1,0):
        packet_check(parts,side,cz[0])
    print('PASS  N=32768 Dirichlet crossing for 0.54 < N(t*-t) < 0.57',flush=True)


if __name__=='__main__':
    check()
