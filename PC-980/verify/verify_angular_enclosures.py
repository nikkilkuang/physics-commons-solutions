"""Rational certificates for the physical spin-one ground angular eigenvalue.

All comparisons, Gram matrices and Schur complements use Python fractions.
No floating point, special functions or angular eigensolver are used.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from math import comb


def zentry(row,col):
    """Multiply the Jacobi polynomial P_col^(2,0) by z."""
    if min(row,col)<0:
        return Q(0)
    n=col
    if row==n:
        return Q(-1,(n+1)*(n+2))
    if row==n+1:
        return Q(2*(n+1)*(n+3),(2*n+3)*(2*n+4))
    if row==n-1:
        return Q(2*n*(n+2),(2*n+2)*(2*n+3))
    return Q(0)


def check_basis(dim):
    # Independent terminating polynomial formula in t=(1+z)/2.
    pol=[[(-1)**(n+j)*comb(n,j)*comb(n+j+2,j) for j in range(n+1)]
         for n in range(dim+3)]
    def coeff(n,j):
        return pol[n][j] if 0<=j<=n and n>=0 else 0
    moment=lambda j:Q(16,(j+1)*(j+2)*(j+3))
    for n in range(dim+2):
        for j in range(n+2):
            assert 2*coeff(n,j-1)-coeff(n,j)==sum(
                zentry(h,n)*coeff(h,j) for h in range(max(0,n-1),n+2))
            if j<=n:
                assert (j+1)**2*coeff(n,j+1)+(n*(n+3)-j*(j+3))*coeff(n,j)==0
        moments=[sum(a*moment(i+j) for i,a in enumerate(pol[n])) for j in range(n+1)]
        assert all(v==0 for v in moments[:-1])
        assert sum(a*v for a,v in zip(pol[n],moments))==Q(8,2*n+3)
    print('Finite Jacobi polynomials: angular ODE, orthogonality, norms and z-recurrence exact')


def inertia(w,target,dim,lower):
    # A(0)=diag((n+3/2)^2); the added potential is
    # w^2(1-z^2) + 2w*z - 2w in m=s=1.
    tail=(dim+Q(3,2))**2-4*w
    assert tail>target
    correction=(w*w+2*w)**2/(tail-target) if lower else Q(0)
    def gram(i,j):
        zz=sum(zentry(i,k)*zentry(k,j) for k in range(max(0,j-1),j+2))
        entry=2*w*zentry(i,j)-w*w*zz
        if i==j:
            entry+=(j+Q(3,2))**2+w*w-2*w-target
            if j>=dim-2:
                entry-=correction
        return Q(8,2*i+3)*entry
    # Unpivoted LDL^t of the rational symmetric five-diagonal matrix.
    piv=[]
    L={}
    for i in range(dim):
        for j in range(max(0,i-2),i):
            assert gram(i,j)==gram(j,i)
            v=gram(i,j)-sum(L.get((i,h),0)*piv[h]*L.get((j,h),0)
                            for h in range(max(0,i-2),j))
            L[i,j]=v/piv[j]
        diag=gram(i,i)-sum(L[i,h]**2*piv[h] for h in range(max(0,i-2),i))
        assert diag!=0
        piv.append(diag)
    return sum(x<0 for x in piv)


def outward(value,digits,upper):
    k=(value*10**digits).__ceil__() if upper else (value*10**digits).__floor__()
    with localcontext() as ctx:
        ctx.prec=digits+12
        return str(Decimal(k).scaleb(-digits))


def main():
    cases=((Q(1,2),'0.85260844621473189195115763793245','0.85260844621473189195115763793246'),
           (Q(6),'-10.70445115109997271951077062501255','-10.70445115109997271951077062501254'),
           (Q(10),'-18.72366596101027617136859852124324','-18.72366596101027617136859852124323'))
    dim=42
    check_basis(dim)
    for w,lo,hi in cases:
        a,b=Q(lo),Q(hi)
        assert a<b
        neg_lower=inertia(w,a,dim,True)
        neg_upper=inertia(w,b,dim,False)
        assert neg_lower==0 and neg_upper==1
        constant=lambda lam:(lam-Q(1,4))**2+4*w*(1-w)
        ca,cb=sorted((constant(a),constant(b)))
        assert (a-Q(1,4))*(b-Q(1,4))>0 and ca>0
        print(f'w={w}, m=ell=s=1: {lo} < lambda < {hi}; '
              f'negative LDL pivots {neg_lower}/{neg_upper}')
        print(f'  certified C interval [{outward(ca,31,False)}, {outward(cb,31,True)}]')
        if w==Q(1,2):
            q0,q1=Q('0.38391607648'),Q('0.38391607650')
            assert q0**2 < 1-b < 1-a < q1**2
            print('  certified synchronous index 0.38391607648 < nu < 0.38391607650')


if __name__=='__main__':
    main()
