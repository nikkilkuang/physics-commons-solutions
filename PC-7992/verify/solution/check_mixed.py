"""Independent exact and real-ray checks for the two-principal-direction test."""
from itertools import combinations, product
import numpy as np
import sympy as sp
from scipy.linalg import expm


def null_metric(d):
    g = np.eye(d+2, dtype=object)
    g[0,0] = g[1,1] = 0
    g[1,0] = g[0,1] = -1
    return g


def frame_jet(d, rng):
    # Lowered connection indices: metric compatibility, geodesic ell and n.
    rot = rng.integers(-3,4,size=(d+2,d+2,d+2)).astype(object)
    rot = rot-np.swapaxes(rot,1,2)
    for a in (0,1):
        rot[a,2:,a] = 0
        rot[a,a,2:] = 0
    g = null_metric(d)
    return np.array([g@m for m in rot], dtype=object)


def screen_data(z):
    d = len(z)
    f = z@z
    v = np.array([1,f//2,*z], dtype=object)
    E = np.vstack((np.zeros(d,dtype=object), z, np.eye(d,dtype=object)))
    return v,E


def bivectors(k, basis):
    return np.array([k[a]*basis[:,b]-k[b]*basis[:,a]
                     for a,b in combinations(range(len(k)),2)], dtype=object)


def values(z, rotations, Q, output_oneform):
    d = len(z)
    g = null_metric(d)
    identity = np.eye(d+2,dtype=object)
    v,E = screen_data(z)
    k = g@v
    rotate = np.tensordot(v,rotations,axes=(0,0))
    dk = k@rotate
    du = -dk[1]
    dz = dk[2:]-du*z
    screen = E.T@g
    dscreen = np.zeros_like(screen)
    dscreen[:,0] = -dz
    B = bivectors(k,screen)
    dB = bivectors(dk,screen)+bivectors(k,dscreen)
    omega = screen@rotate@E
    assert not np.any(omega+omega.T)
    dQ = omega.T@Q+Q@omega
    W = B@Q@B.T
    dW = dB@Q@B.T+B@Q@dB.T+B@dQ@B.T
    # A connection on a scalar output; differentiating an output coefficient
    # adds another term of the same degree in the direction.
    dW += (output_oneform@v)*W

    # Direct ambient derivative: hold the wave covector and the physical
    # amplitude fixed, differentiate the four spacetime frame slots.
    h = screen.T@Q@screen
    amb = bivectors(k,identity)
    damb = bivectors(dk,identity)+bivectors(k,rotate)
    check = damb@h@amb.T+amb@h@damb.T+(output_oneform@v)*(amb@h@amb.T)
    assert np.array_equal(dW,check)
    return W,dW


def polynomial_checks(rng):
    # Interpolate with a single integer matrix (common denominator); samples
    # off the interpolation nodes check the resulting polynomials as well.
    nodes = list(range(8))
    inv = sp.Matrix([[t**j for j in nodes] for t in nodes]).inv()
    denominator = sp.ilcm(*(sp.denom(a) for a in inv))
    coeffs = np.array((denominator*inv).tolist(),dtype=object).astype('int64').astype(object)
    all_degrees = [set() for _ in range(5)]
    for d in range(3,7):
        rot = frame_jet(d,rng)
        direction = 2*rng.integers(1,4,size=d).astype(object)
        Q = rng.integers(-3,4,size=(d,d)).astype(object)
        Q = Q+Q.T
        Q[-1,-1] -= np.trace(Q)
        output = rng.integers(-3,4,size=d+2).astype(object)
        weights = np.array([1,-1]+[0]*d)
        pair = np.array([weights[a]+weights[b] for a,b in combinations(range(d+2),2)])
        degrees = (2+pair[:,None]+pair[None,:]).ravel()
        raw = [values(t*direction,rot,Q,output) for t in nodes]
        for is_derivative in (0,1):
            sampled = np.array([x[is_derivative].ravel() for x in raw],dtype=object)
            poly = coeffs@sampled
            for power,row in enumerate(poly):
                allowed = (degrees<=power) & (power<=degrees+2*is_derivative)
                assert not np.any(row[~allowed])
                if is_derivative:
                    for w in range(5):
                        if np.any(row[degrees==w]):
                            all_degrees[w].add(power)
            extra = -2
            compare = values(extra*direction,rot,Q,output)[is_derivative]
            assert np.array_equal(denominator*compare.ravel(),
                                  np.array([extra**j for j in nodes],dtype=object)@poly)
    print("Exact screen and ambient frame derivatives agree for every curvature slot in d=3..6.")
    for w,degrees in zip(range(-2,3),all_degrees):
        assert degrees==set(range(w+2,w+5))
        print(f"Boost weight {w:+d}, observed transport-defect powers {sorted(degrees)}")


def isotropic_rows():
    # Check the complex symbol on isotropic directions, with STF traces kept.
    for d in range(3,8):
        for j in range(1,d-1):
            z = sp.zeros(d,1)
            z[0], z[j], z[-1] = 1-j*j,sp.I*(1+j*j),2*j
            assert z.dot(z)==0
            basis = (-z).row_join(sp.zeros(d,1)).row_join(sp.eye(d))
            k = [0,-1,*z]
            weights = [1,-1]+[0]*d
            pairs = list(combinations(range(d+2),2))
            B = [k[a]*basis[:,b]-k[b]*basis[:,a] for a,b in pairs]
            rows = []
            for i,jj in combinations(range(len(pairs)+1),2):
                h = jj-1
                if sum(weights[a] for a in (*pairs[i],*pairs[h]))<=0:
                    continue
                t = (B[i]*B[h].T+B[h]*B[i].T)/2
                assert sp.trace(t) == 0
                if t != sp.zeros(d):
                    rows.append(t.reshape(1,d*d))
            mat = sp.Matrix.vstack(*rows)
            # Exact Gram in the bilinear form, without conjugating z.
            assert mat*mat.T==sp.zeros(mat.rows)
    print("Exact: all +1 and +2 row pairings vanish on tested complex null divisors, d=3..7.")


def finite_difference(rng):
    # Independent continuous rotation of an ambient null frame along a fixed
    # real ray in flat tangent space. Fractional changes are tested directly.
    largest = 0.
    for d in range(3,7):
        g = np.array(null_metric(d),float)
        rotations = np.array(frame_jet(d,rng),float)
        z = 2*rng.integers(-1,2,size=d).astype(object)
        Q = rng.integers(-2,3,size=(d,d)).astype(object)
        Q = Q+Q.T
        Q[-1,-1] -= np.trace(Q)
        _,exact = values(z, rotations.astype(object),Q,np.zeros(d+2,dtype=object))
        v,E = (np.array(x,float) for x in screen_data(z))
        k = g@v
        h = g@E@np.array(Q,float)@E.T@g
        rate = np.tensordot(v,rotations,axes=(0,0))
        step = 2e-5/max(np.linalg.norm(rate,ord=2),1)
        def curvature(s):
            frame = expm(s*rate)
            a = np.array(bivectors(k@frame,frame),float)
            return a@h@a.T
        diff = (curvature(step)-curvature(-step))/(2*step)
        exact = np.array(exact,float)
        err = np.max(np.abs(diff-exact))/max(1,np.max(np.abs(exact)))
        largest = max(err,largest)
    assert largest < 5e-8
    print(f"Independent exponential-frame differences: max scaled absolute error {largest:.3e}.")


if __name__ == "__main__":
    rng = np.random.default_rng(7992004)
    polynomial_checks(rng)
    isotropic_rows()
    finite_difference(rng)
