"""Symbolic Fourier-polynomial checks, independent heat sums and systole exclusions."""
from math import exp, pi
import json
import numpy as np
import sympy as sp
from flint import arb,ctx
from verify_spectral import Functional,DATA
from spectral_bound import rational_lag
from fractions import Fraction as F
from ewald import charges,generic,examples,compound
from scipy.special import eval_genlaguerre,binom,expn,gammaincc,gamma
from certify import PI

def symbolic(n):
    y=sp.symbols('y')
    for d in [sp.Rational(5,2),sp.Integer(3)]:
        pol=sp.Poly(1,y);basis=[]
        for j in range(n+1):
            basis.append(pol)
            pol=sp.Poly((d+j-y)*pol.as_expr()+y*pol.diff().as_expr(),y)
        for j in range(n+1):
            cc=rational_lag(j,F(d))
            p=sp.Poly(sum(sp.Rational(c)*y**h for h,c in enumerate(cc)),y)
            check=sum((q*sp.Rational(c) for q,c in zip(basis,cc)),sp.Poly(0,y))
            assert check==(-1)**j*p
            if d==3:
                assert sum(c*sp.rf(4,h) for h,c in enumerate(cc))==(-1)**j*(1+sp.Rational(2*j,3))
                assert cc[0]-(cc[1] if j else 0)==1+sp.Rational(2*j,3)

def numeric(h,n,vc,rc):
    dat=[];Fs=[]
    for m in [h,np.linalg.inv(h)]:
        v,p,w=charges(m,rc,vc)
        x=pi*((v@m)*v).sum(axis=1);a=np.sqrt(((p@compound(m))*p).sum(axis=1));y=2*pi*a
        dat.append((x,a,y,w))
        Fs.append([np.sum(np.exp(-x)/x),np.sum(gammaincc(1.5,x)*gamma(1.5)/x**1.5)])
    Fv=np.array([-.833333333333333333+Fs[i][0]+Fs[1-i][1] for i in range(2)])
    out=[]
    for j in (0,1,3,n):
        vs=[];ps=[];e=(-1)**j
        for x,a,y,w in dat:
            vs.append(np.sum(np.exp(-x)*eval_genlaguerre(j,1.5,2*x)/binom(j+1.5,j)))
            ps.append(np.sum(w*np.exp(-y)*eval_genlaguerre(j,2,2*y)/(a*binom(j+2,j))))
        out.append([j,float(vs[0]-e*vs[1]-(e-1)/2),
                    float(ps[0]-e*ps[1]+(Fv[0]-e*Fv[1])/2-pi/12*(e-1)*(1+2*j/3))])
    return out

def high_order_check(n=19):
    # Stream the reduced-pair histogram, so the high cutoff does not require
    # keeping millions of Plücker coordinates.
    from certify import integer_multiple,shells
    c=sp.eye(5)+sp.diag(0,0,1,0,0)
    c[0,1]=c[1,0]=1;c[0,0]=2
    arrays=[];ff=[]
    for mat in (c,integer_multiple(c.inv())):
        sc,ell,v,p=shells(mat,[],arb(44),arb(19))
        sc=float(sc.mid());iv=np.flatnonzero(v[:,0]);ip=np.flatnonzero(p[:,0])
        x=pi*iv*sc;a=np.sqrt(ip)*sc;y=2*pi*a;cv=v[iv,0]/6;cp=p[ip,0]/6
        arrays.append((np.sum(cv*np.exp(-x)*eval_genlaguerre(n,1.5,2*x)/binom(n+1.5,n)),
                       np.sum(cp*np.exp(-y)*eval_genlaguerre(n,2,2*y)/(a*binom(n+2,n)))))
        ff.append([np.sum(cv*np.exp(-x)/x),np.sum(cv*gammaincc(1.5,x)*gamma(1.5)/x**1.5)])
    fs=[-5/6+ff[i][0]+ff[1-i][1] for i in (0,1)]
    e=(-1)**n
    dv=arrays[0][0]-e*arrays[1][0]-(e-1)/2
    dp=arrays[0][1]-e*arrays[1][1]+(fs[0]-e*fs[1])/2-pi/12*(e-1)*(1+2*n/3)
    assert max(abs(dv),abs(dp))<1e-11
    return dict(degree=n,area=19,vector=44,gram=c.tolist().__str__(),vector_discrepancy=dv,plane_discrepancy=dp)

def systoles(f):
    d=arb('26.231529092')-f.lower
    mins=[1.009,.995]
    checks=[]
    for slot,limit in enumerate(mins):
        top=np.nextafter(float((arb(str(limit))*PI).upper()),np.inf)
        todo=[(0.,top)];count=0
        while todo:
            l,r=todo.pop()
            v=f.residual_lower(slot,l,r)
            if v is not None and v>d*arb(r).exp():
                count+=1;continue
            assert r-l>1e-12
            t=(l+r)/2
            todo.extend([(l,t),(t,r)])
        checks.append([limit,count])
    # Any Minkowski basis, using its first j-1 primitive vectors.
    # Determinant of the projected rank-m lattice is the reciprocal
    # of their covolume. Hermite <= (2/sqrt(3))^(m-1) by the projected
    # shortest-basis recurrence.
    c=2/arb(3).sqrt();q=arb('1.009');qd=arb('.995')
    b=[]
    for k in range(5):
        m=5-k
        v=c**(2*(m-1))/qd
        cov=q**(arb(k)/2)/c**(arb(k*(k-1))/2)
        v=min(v.upper(),(c**(m-1)/cov**(arb(2)/m)).upper())
        b.append(v+sum(b)/4)
    assert max(b)<4
    return checks,list(map(str,b))

if __name__=='__main__':
    ctx.prec=192
    f=Functional(DATA/'lp_Wilson_19.json')
    symbolic(19)
    num={k:numeric(h,19,18,8) for k,h in [('generic',generic()),('D5',examples()['D5'])]}
    ch,diag=systoles(f)
    out=dict(symbolic='verified through 19, d=5/2 and 3',numerical=num,high_cutoff=high_order_check(),systoles=ch,
             reduced_diagonal_bounds=diag)
    (DATA/'spectral_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
