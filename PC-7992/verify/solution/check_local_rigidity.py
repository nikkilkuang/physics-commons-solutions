"""The doubled-Weyl kernel, intrinsic parameter readout and fourth-jet test."""
from itertools import combinations_with_replacement
from math import factorial, prod

import numpy as np
import sympy as sp

import check_curvature_space as jet
from check_curvature_closure import metric_variations
from check_square_bianchi import bianchi, form


def curvature_normalization():
    r,y,S,c,mu=sp.symbols('r y S c mu',positive=True)
    sig=r**2+y**2
    X=r*r+S+c*c/r**2-mu
    Y=S-y*y-c*c/y**2
    base=sp.eye(5)
    t,dr,dy,p,w=[base[:,j] for j in range(5)]
    A,B=t+y*y*p,t-r*r*p
    chi=r*y*w-c/(r*y)*(t+(y*y-r*r)*p)
    n0=r*r*t+p+c/r**2*w
    n3=y*y*t-p+c/y**2*w
    g=-X/sig*A*A.T+sig/X*dr*dr.T+sig/Y*dy*dy.T+Y/sig*B*B.T+chi*chi.T
    gi=-n0*n0.T/(X*sig)+X/sig*dr*dr.T+Y/sig*dy*dy.T+n3*n3.T/(Y*sig)+w*w.T/(r*y)**2
    fac=lambda z:sp.factor(sp.cancel(z))
    assert (g*gi-base).applyfunc(fac)==sp.zeros(5)
    def partial(v,i):
        return v.diff((r,y)[i-1]) if i in (1,2) else sp.S.Zero
    def lower(a,b):
        return sp.Matrix([(partial(g[b,i],a)+partial(g[a,i],b)-partial(g[a,b],i))/2
                          for i in range(5)])
    # All-lowered R_{rQ rQ}, computed without the doubling formula.
    connection=lower(1,4)
    R=fac(-g[4,4].diff(r,2)/2+(connection.T*(gi*connection).applyfunc(fac))[0]
          -(lower(1,1).T*(gi*lower(4,4)).applyfunc(fac))[0])
    F=r*(dr*A.T-A*dr.T)+y*(dy*B.T-B*dy.T)
    Sij=(F.T*gi*F).applyfunc(fac)
    sc=fac(sp.trace(gi*Sij))
    square=fac(-(g[1,1]*Sij[4,4]+g[4,4]*Sij[1,1])/3+sc*g[1,1]*g[4,4]/12)
    assert square!=0 and fac(R/square)==-6*mu/sig**3
    dchi=sp.Matrix(5,5,lambda i,j:partial(chi[j],i)-partial(chi[i],j))
    twist=fac((dr.T*dchi*n0)[0]/sig)
    assert twist==2*c/(r*r*y)
    print('Symbolic Carter metric: R_rQrQ/W(F)_rQrQ = -6 mu/Sigma^3; the kernel-line twist on the Lorentzian plane is 2c/(r^2 y).')


def parameter_recovery():
    r,y,s,c,m=sp.symbols('r y S c m',positive=True)
    sigma=r*r+y*y
    electric=m**2*r*r/sigma**3
    magnetic=m**2*y*y/sigma**3
    R=sp.simplify(electric/(electric+magnetic)**sp.Rational(3,2))
    Y=sp.simplify(magnetic/(electric+magnetic)**sp.Rational(3,2))
    assert sp.simplify(R-r*r/m)==0 and sp.simplify(Y-y*y/m)==0
    R,Y=r*r/m,y*y/m
    d=sp.factor(R**2*Y*(2*c/(r*r*y))**2/4)
    qr=(r*r+s+c*c/r**2-m*m)/(m*sigma)
    qy=(s-y*y-c*c/y**2)/(m*sigma)
    mrec=sp.factor((R+Y)/((qr-qy)*(R+Y)-d*(1/R+1/Y)+1))
    crec=sp.factor(mrec**3*d)
    srec=sp.factor(mrec**2*(qy*(R+Y)+Y/mrec+d/Y))
    assert (mrec,crec,srec)==(m,c*c,s)
    obs=sp.Matrix([R,Y,qr,qy,d])
    jac=sp.factor(obs.jacobian((r,y,s,c,m)).det())
    assert jac!=0
    for data in [{r:4,y:sp.Rational(3,2),s:5,c:2,m:sp.sqrt(12)},
                 {r:5,y:sp.Rational(5,3),s:sp.Rational(85,9),c:-2,m:4}]:
        assert jac.subs(data)!=0
    print(f'Intrinsic first-derivative inversion recovers sqrt(mu), c^2, S symbolically; Jacobian of the five observables is {jac}.')


def prolongation():
    B=bianchi(8*form(1,0)+3*form(2,3))
    two=list(combinations_with_replacement(range(5),2))
    M=np.zeros((500,150),dtype='int64')
    for k in range(5):
        for i in range(5):
            j=two.index(tuple(sorted((k,i))))
            M[100*k:100*(k+1),10*j:10*(j+1)]=B[:,10*i:10*(i+1)]
    rows,cols=jet.pivots(M)
    assert len(cols)==150
    minor=M[rows][:,cols]%jet.p
    assert np.array_equal(minor @ jet.invert(minor)%jet.p,np.eye(150,dtype='int64'))
    print('At y/r=3/8 the symmetric second prolongation of the square Bianchi equations has full column rank 150 of 150 (verified inverse modulo 1009).')


def all_fourth_jets(branch):
    I,G,R,geometry=jet.prepare(branch)
    S,ricci=jet.raw_symbols(I,G,R)
    frame=jet.frame_map(geometry)
    orbit=jet.gauge_orbit(I,G,R,list(range(55)))
    rows,_=jet.pivots(frame[0] @ jet.weyl_coordinates(I)%jet.p)
    selected=frame[:,rows]
    C=jet.annihilator(jet.mm(selected,orbit))
    Q=jet.mm(jet.mm(C,selected),S.reshape(6,55,-1)).reshape(6,25,len(jet.mon),15)
    Z=np.concatenate((ricci,Q),axis=1)
    first=[jet.field_derivative(Z,i) for i in jet.dim]
    M=np.vstack([jet.flat_rows(Z[0]),*[jet.flat_rows(x[0]) for x in first],
                 *[jet.flat_rows(jet.field_derivative(first[i],j)[0]) for i,j in jet.metric_slots]])
    rr,cc=jet.pivots(M)
    assert len(cc)==630 and len(jet.pivots(M[:,840:])[1])==420
    minor=M[rr][:,cc]
    assert np.array_equal(minor @ jet.invert(minor)%jet.p,np.eye(630,dtype='int64'))
    params=metric_variations(4+jet.dr,jet.QQ(3,2)+jet.dy,geometry)
    columns=np.zeros((1890,3),dtype='int64')
    for j,al in enumerate(jet.mon):
        if al[0] or al[3] or al[4]:
            continue
        fac=prod(factorial(a) for a in al)
        for n,(a,b) in enumerate(jet.metric_slots):
            columns[15*j+n]=[fac*jet.reduce_fraction(h[a][b].get(tuple(al[1:3]),jet.QQ.zero))
                             for h in params]
    assert not np.any(M @ columns%jet.p)
    print(f'S={branch.spin_sum}, mass={branch.mass}: full metric four-jet rank 630 on 1890 columns, homogeneous rank 420; every row kills all three parameter jets.')


if __name__=='__main__':
    curvature_normalization()
    parameter_recovery()
    prolongation()
    for bg in (jet.metric.ordinary,jet.metric.CarterBranch(jet.QQ(85,9),jet.QQ(16))):
        all_fourth_jets(bg)
