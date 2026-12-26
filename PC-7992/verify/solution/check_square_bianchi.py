"""Real-parameter rank certificate for the Bianchi derivative of a 5D Weyl square."""
from itertools import combinations, product
import numpy as np
import sympy as sp
import check_curvature_space as jets

pairs=list(combinations(range(5),2))
triples=list(combinations(range(5),3))
eta=np.diag([-1,1,1,1,1])
eye=np.eye(5,dtype='int64')


def form(a,b):
    return np.outer(eye[a],eye[b])-np.outer(eye[b],eye[a])


def derivative(F,B):
    S=F.T@eta@B+B.T@eta@F
    scalar=np.trace(eta@S)
    def w(a,b,c,d):
        productpart=(2*(F[a,b]*B[c,d]+B[a,b]*F[c,d])
                     +F[a,c]*B[b,d]+B[a,c]*F[b,d]-F[a,d]*B[b,c]-B[a,d]*F[b,c])
        ricci=eta[a,c]*S[b,d]-eta[a,d]*S[b,c]-eta[b,c]*S[a,d]+eta[b,d]*S[a,c]
        return 4*(productpart-ricci)+scalar*(eta[a,c]*eta[b,d]-eta[a,d]*eta[b,c])
    return w


def bianchi(F):
    out=np.zeros((100,50),dtype='int64')
    for n,(a,b) in enumerate(pairs):
        w=derivative(F,form(a,b))
        for i,(u,v,z) in enumerate(triples):
            for j,(c,d) in enumerate(pairs):
                out[10*i+j,10*u+n]=w(v,z,c,d)
                out[10*i+j,10*v+n]=w(z,u,c,d)
                out[10*i+j,10*z+n]=w(u,v,c,d)
    return out


def block_components(A,B):
    joint=(A!=0)|(B!=0)
    unseen=set(range(50))
    groups=[]
    while unseen:
        cols={min(unseen)}
        while True:
            rows=np.flatnonzero(np.any(joint[:,list(cols)],axis=1))
            found=set(np.flatnonzero(np.any(joint[rows],axis=0)))
            if found==cols:break
            cols=found
        groups.append((list(rows),sorted(cols)))
        unseen-=cols
    return groups


def flat_derivatives():
    # Cubic metric polynomials with all lower jets zero. Use the coordinate
    # Riemann symbol, independently of F and of the Carter jet computations.
    from itertools import combinations_with_replacement
    triples3=list(combinations_with_replacement(range(5),3))
    sym=list(combinations_with_replacement(range(5),2))
    idx={item:i for i,item in enumerate(product(triples3,sym))}
    def component(n,a,b,c,d):
        row=np.zeros(len(idx),dtype='int64')
        for i,j,k,l,sign in [(a,d,b,c,1),(b,c,a,d,1),(a,c,b,d,-1),(b,d,a,c,-1)]:
            row[idx[tuple(sorted((n,k,l))),tuple(sorted((i,j)))]]+=sign
        return row
    full=np.vstack([component(i,a,b,c,d) for i in range(5) for a,b in pairs for c,d in pairs])
    ric=np.vstack([sum(eta[a,a]*component(i,a,b,a,d) for a in range(5))
                   for i in range(5) for b,d in sym])
    for mat,rank in ((full,175),(ric,70)):
        rows,cols=jets.pivots(mat)
        assert len(rows)==rank
        minor=mat[rows][:,cols]
        assert np.array_equal(minor@jets.invert(minor)%jets.p,np.eye(rank,dtype='int64'))
    print('Homogeneous cubic metric jets: curvature-derivative rank 175, Ricci-derivative rank 70; the vacuum difference is 105.')


def main():
    A,B=bianchi(form(1,0)),bianchi(form(2,3))
    t=sp.symbols('t')
    total=0
    groups=block_components(A,B)
    for rows,cols in groups:
        a,b=A[np.ix_(rows,cols)],B[np.ix_(rows,cols)]
        idx,col=jets.pivots(a+2*b)
        square=sp.Matrix(a[np.ix_(idx,col)])+t*sp.Matrix(b[np.ix_(idx,col)])
        det=sp.factor(square.det(method='domain-ge'))
        poly=sp.Poly(det,t)
        assert all(z*poly.LC()>0 for z in poly.coeffs())
        print(f'Connected block {len(rows)} by {len(cols)}: order-{len(idx)} minor {det}.',flush=True)
        total+=len(idx)
    assert total==45
    print('These minors give rank at least 45 of 50 at every real t>0.')
    flat_derivatives()


if __name__=='__main__':
    main()
