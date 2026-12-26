"""Finite overlap, Gaussian truncation and endpoint signs for the full PS exterior."""
from fractions import Fraction as F
from math import comb, factorial
import numpy as np
import sympy as sp

from enclose_ring_finite_wall import (
    Bank, B, LIFT, N, PAIRS, W, WIDTH, basis, grid, step_geometry, saved_packets, gaussian_norm,
)
from validated.arrayball import Ball, LD, contract
from enclose_ring_trial import lower_connection
from validated.exterior_bernstein import Interval as I, down, up


def interval(ball):
    return I(down(np.asarray(ball.mid-ball.rad,dtype=float)),up(np.asarray(ball.mid+ball.rad,dtype=float)))


def positive_definite(matrix):
    return all(matrix[:k,:k].det(method='domain-ge')>0 for k in range(1,matrix.rows+1))


def local_constants(n=16,geom=None):
    geom=step_geometry() if geom is None else geom
    bank=Bank()
    ids=[bank.add(a) for a in geom[:3]]
    bank.prepare()
    f,_=basis()
    flat=f.T*sp.diag(*[1 if a==b else 2 for a,b in PAIRS])*f
    lower,upper=sp.Rational(3,50),sp.Rational(63,10)
    assert positive_definite(flat-lower*sp.eye(15)) and positive_definite(upper*sp.eye(15)-flat)
    klo, khi, covdrift, curv=[],[],[],[]
    amin,amax=[],[]
    for mono in grid(n,64):
        vals=bank.evaluate(mono)
        g,inv,dg=[bank.unpack(vals,k) for k in ids]
        gam=contract('nst,ntab->nsab',inv,lower_connection(dg))
        drift=contract('nab,niab->ni',inv,gam)
        for i in [3,4]:
            sh=drift[:,i]-inv[:,i,i]*inv[:,i,i]*dg[:,i,i,i]
            arrays=[]
            for a in range(5):
                for p in range(5):
                    b=2*inv[:,i,i]*gam[:,p,i,a]
                    arrays.append((interval(b+sh) if a==p else interval(b)).sq())
            covdrift.append(sum(arrays,I(0)).root().hi.max())
        gmat=[[interval(g[:,a,b]) for b in range(5)] for a in range(5)]
        q=[[interval(inv[:,a,b]) for b in range(5)] for a in range(5)]
        normal=[-q[a][0]/(-q[0][0]).root() for a in range(5)]
        Q=[[q[a][b]+2*normal[a]*normal[b] for b in range(5)] for a in range(5)]
        rows=[sum((I(Q[a][b].absmax()) for b in range(5) if b!=a),I(0)) for a in range(5)]
        evlo=np.minimum.reduce([(Q[i][i]-rows[i]).lo for i in range(5)])
        evhi=np.maximum.reduce([(Q[i][i]+rows[i]).hi for i in range(5)])
        assert (evlo>0).all()
        det=sum((gmat[0][i]*(gmat[1][(i+1)%3]*gmat[2][(i+2)%3]-gmat[1][(i+2)%3]*gmat[2][(i+1)%3])
                 for i in range(3)),I(0))
        mu=(-det*gmat[3][3]*gmat[4][4]).root()
        amin.extend([(I(evlo)*mu).lo.min(),(I(evlo).sq()*mu*I.exact(F(3,50))).lo.min()])
        amax.extend([(I(evhi)*mu).hi.max(),(I(evhi).sq()*mu*I.exact(F(63,10))).hi.max()])
        gf=gmat[1][1]*gmat[2][2]-gmat[1][2].sq()
        ksq=I(0)
        for i in (3,4):
            b=[sum((interval(dg[:,i,k,a])*normal[k] for k in range(3)),I(0)) for a in (1,2)]
            ksq=ksq+q[i][i]*(gmat[2][2]*b[0].sq()-2*gmat[1][2]*b[0]*b[1]+gmat[1][1]*b[1].sq())/(4*gf)
            klo.append(q[i][i].lo.min());khi.append(q[i][i].hi.max())
        curv.append(ksq.root().hi.max())
    info=min(amin),max(amax),max(khi),max(covdrift),max(curv)
    print("Overlap ADM mass ratios, kinetic upper, covector drift upper, K0 upper",
            *("%.13g"%v for v in info),flush=True)
    return info


def polynomial_lower(expr,x,tiles=16):
    low=None
    for k in range(tiles):
        lo=sp.Rational(1,2)+sp.Rational(k,2*tiles)
        y=sp.Symbol('y')
        poly=sp.Poly(expr.subs(x,lo+y/(2*tiles)),y)
        degree=poly.degree()
        for h in range(degree+1):
            value=sum(poly.nth(i)*sp.Rational(comb(h,i),comb(degree,i)) for i in range(h+1))
            low=value if low is None else min(low,value)
    return low


def gluing():
    amin,amax,hmax,covdrift,kmax=local_constants()
    assert amin>.0230001 and amax<12.9999 and hmax<1.159999 and covdrift<4.81 and kmax<.409999
    # Inner C_i bound for rank two comes from (3) in finite-wall.md.
    width=min(WIDTH)
    hmax,drift,kmax=map(F,('1.16','4.81','.41'))
    basic,linear,boost=map(F,('.00554','.00184','.00068'))
    assert 4*hmax/(N*width**2)<basic
    assert 2*drift/(N*width)<linear
    assert (8*kmax/ (N*width))**2*hmax<boost**2
    assert min(N*(w*l)**2 for w,l in zip(W,WIDTH))>F('5.85')
    # The Gaussian support is inside s_D<1/2 and its plateau contains
    # s_D<=0.48. The exact integral tail is bounded using pi>3.
    tail2=F(0)
    for w,l in zip(W,WIDTH):
        a=N*w*(l*F('.48'))**2
        assert a>16
        tail2+=F(3,20)/sum(a**k/F(factorial(k)) for k in range(65))
    eps=F('.00014')
    assert tail2<eps**2
    delta=F('.018')
    ct=F('.0403')-delta*(sum(W)+2*min(W))-2*LIFT*eps
    cv=F('.0209')-delta*sum(W)
    higher=F('.283')-delta*sum(W)
    assert ct>F('.0315') and cv>F('.015') and higher>ct
    x=sp.Symbol('s',real=True)
    chi,psi=2*(1-x),2*x-1
    margins=[]
    for c0,desired in ((ct,F('.0315')),(cv,F('.015'))):
        for ratio in (F('.00575'),F('3.25')):
            inside=chi**2*(c0+delta*F('5.85')*x**2)-basic-linear*chi
            outside=psi**2*F('.34')*(F('.373')+F('.78')*F('5.85')*x**2)-basic-boost*psi
            diff=inside+ratio*outside-desired*(chi**2+ratio*psi**2)**2
            minimum=polynomial_lower(diff,x)
            assert minimum>0
            margins.append(minimum)
    c=F('.0315')
    print("Cropped Gaussian tail upper, tensor and covector core lower",float(eps),float(ct),float(cv))
    print("Least overlap Bernstein coefficient after reserving the squared testing matrix",float(min(margins)))
    for side,(co,integer) in sorted(saved_packets().items()):
        assert gaussian_norm(Ball(co.astype(LD)*LD(2)**-44))<LD('1.1')
        lam=F(integer,2**40)
        assert F('.9999999')-F('1.1')*eps>F('.9998')
        if side:
            defect=F('.000899') if side<0 else F('.000888')
            margin=side*lam-LIFT*(defect+abs(lam)*eps)/c
            assert margin>F('.0048') if side<0 else margin>F('.0079')
            print("Physical endpoint",side,"rigorous sign margin",float(margin))
        else:
            lam_max=abs(lam)+B*F('.015')
            shift=F('.555')-lam/B
            err=LIFT*(F('.001111')+lam_max*eps)/(c*B)
            assert F('.5456')<shift-err<shift+err<F('.5600')
            print("Enclosure for any global zero in the shape interval",float(shift-err),float(shift+err))
    print("PASS  N=32768 stationary vacuum bifurcation with the physical horizon and flat end")


if __name__=="__main__":
    gluing()
