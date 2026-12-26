"""Check the two-spin system, singular values of the flux and the compact kernel.

The independent scalar solver integrates the original, unrescaled radial
Teukolsky equation. The paired solver integrates in the two opposite-spin
variables, using separate pure-column series to avoid small-constant subtraction.
"""
import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from verify_scattering import angular_L2, jost


def identities():
    k, kp, kpp, beta, d0 = sp.symbols('k kp kpp beta d0', real=True)
    c = sp.symbols('c', positive=True)
    u, up, G = sp.symbols('u up G', complex=True)
    for s in (-1, 1):
        v = (d0-2*k*k-sp.I*s*kp)*u+2*sp.I*s*k*up
        upp = (d0+sp.Rational(1,4)-k*k-2*sp.I*s*kp)*u+G
        def dy(expr):
            return sp.expand(sum(expr.diff(var)*value for var,value in
                                 ((u,up),(up,upp),(k,kp),(kp,kpp))))
        h = k-d0/(2*k)
        H = sp.Matrix([[h,c/(2*k)],[-c/(2*k),-h]])
        w = sp.Matrix([u, v/c])
        forced = sp.Matrix([0, 2*sp.I*s*k*G/c])
        diff = w.applyfunc(dy)-kp/(2*k)*w+sp.I*s*H*w-forced
        # C=d0^2+(k')^2-(k-beta)^2+beta^2; k''=k-beta.
        relation=d0*d0+kp*kp-k*k+2*k*beta
        for entry in diff:
            assert sp.simplify(sp.expand(2*k*c*entry).subs({c*c:relation,kpp:k-beta}))==0
        P = sp.Matrix([[1,c/(2*k*h)],[c/(2*k*h),1]])
        E = sp.diag(1,-1)
        assert (P*H-H.T*P).applyfunc(sp.simplify)==sp.zeros(2)
        assert E*H==H.T*E
        flip=(d0-2*k*k+sp.I*s*kp)*v-2*sp.I*s*k*dy(v)
        assert sp.simplify((flip-relation*u).subs({G:0,kpp:k-beta}))==0
        # Conjugate linear forms and compare the Hermitian flux matrix.
        a = sp.Matrix([[d0-2*k*k-sp.I*s*kp,2*sp.I*s*k]])
        q = sp.Matrix([[k*(k*k-d0-sp.Rational(1,4))+kpp/2,
                        (-kp+sp.I*s*(d0-2*k*k))/2],
                       [(-kp-sp.I*s*(d0-2*k*k))/2,k]])
        assert (a.H*a-sp.diag(relation,0)-4*k*q).subs(kpp,k-beta).applyfunc(sp.simplify)==sp.zeros(2)
    print('Forced system, opposite-spin square, flux matrix and both symmetrizers: exact')


def angular_mp(m, ell, w, dim):
    """Guard-row angular multiplication, shifted inverse iteration at 65 digits."""
    w=mp.mpf(w)
    ls=list(range(max(abs(m),1), max(abs(m),1)+dim+1))
    Z=mp.matrix(dim+1)
    for i,j in enumerate(ls):
        Z[i,i]=-mp.mpf(m)/(j*(j+1))
        if i:
            Z[i,i-1]=Z[i-1,i]=mp.sqrt((j*j-m*m)*(j*j-1))/(j*mp.sqrt(4*j*j-1))
    angular=(2*w*Z-w*w*Z**2)[:dim,:dim]
    for i,j in enumerate(ls[:-1]):
        angular[i,i]+=(mp.mpf(j)+mp.mpf('.5'))**2+w*w-2*m*w
    idx=ell-ls[0]
    shift=mp.mpf(angular_L2(m,ell,float(w),1,dim,True))
    v=mp.matrix(dim,1)
    v[idx]=1
    for _ in range(2):
        v=mp.lu_solve(angular-shift*mp.eye(dim),v)
        v=v/mp.norm(v)
    lam=(v.T*angular*v)[0]
    return lam,(lam-mp.mpf('.25'))**2+4*w*(m-w)


def series(t, phase, spin, e, b, eta, lam, order):
    # Here 2*w-m>0, so k=t+b-eta/t, eta<0, on either end.
    p=e*phase
    exponent=-.5-spin*phase
    terms=[1.+0j]
    for j in range(order):
        mult=(exponent-j)**2-lam+2j*p*b*(exponent-j)
        v=mult*terms[j]
        if j:
            v+=2j*p*eta*(j-1-2*exponent)*terms[j-1]/t
        terms.append(v/(2j*p*(j+1)*t))
    return t**exponent*sum(terms)


def two_spin_column(m,w,lam,C,s,e,positions,scale):
    d,b=2*w-m,2*w
    assert d>0 and w>0
    c=np.sqrt(C)
    t0=scale*(1+abs(lam)+abs(b)+np.sqrt(w*d))+55
    start=np.log(t0/w if e==1 else d/t0)
    def coeffs(y):
        x=np.exp(y)
        return w*x+b+d/x,w*x-d/x
    K,_=coeffs(start)
    spin_vals=np.array([series(t0,e,j,e,b,-w*d,lam,21) for j in (s,-s)])
    # At either end remove the common leading phase and use unit flux.
    spin_vals[1 if e==-s else 0]*=-c/4
    initial=spin_vals/np.sqrt(K)
    def ode(y,vec):
        k,_=coeffs(y)
        h=k-(lam-.25)/(2*k)
        edge=c/(2*k)
        return -1j*s*np.array([h*vec[0]+edge*vec[1],-edge*vec[0]-h*vec[1]])
    stop=max(positions) if e==-1 else min(positions)
    result=solve_ivp(ode,(start,stop),initial,method='DOP853',dense_output=True,
                     rtol=1.5e-11,atol=2e-13*np.array([1 if e==-s else min(c,1.),1 if e==s else min(c,1.)]))
    if not result.success:
        raise ArithmeticError(result.message)
    pairs=result.sol(positions)
    values=[]
    for y,vec in zip(positions,pairs.T):
        k,kp=coeffs(y)
        uv=np.sqrt(k)*vec[0]
        up=kp/(2*k)*uv+np.sqrt(k)*ode(y,vec)[0]
        values.append([uv,up])
    return pairs,np.array(values)


def compact_test(m,ell,w,s,lam,C,name):
    d=2*w-m
    center=.5*np.log(d/w)
    # Match at the radial minimum, then compare the ordered kernel at two
    # radii on opposite sides of the minimum. Take its observation derivative.
    positions=np.array([center-.18,center,center+.23])
    p1,l=two_spin_column(m,w,lam,C,s,-1,positions,3.1)
    p2,r=two_spin_column(m,w,lam,C,s,1,positions,3.1)
    det=p1[0]*p2[1]-p1[1]*p2[0]
    assert abs(det[1])>1-2e-7
    W=np.sqrt(C)/(2j*s)*det[1]
    kernel=l[0]*r[-1,0]/W
    raw=[]
    for e,ys in [(-1,positions[:2]),(1,positions[1:])]:
        raw.append([jost(m,None,s,e,e,lam,True,y,4.8,18,frequency_pair=(w,-d)) for y in ys])
    left,right=raw
    Wraw=left[1][0]*right[0][1]-left[1][1]*right[0][0]
    other=left[0]*right[-1][0]/Wraw
    error=max(abs(kernel-other)/(1+abs(other)))
    flux_defect=max(max(abs(abs(p[0])**2-abs(p[1])**2-sign)) for p,sign in
                    ((p1,s),(p2,-s)))
    small=p1 if s==-1 else p2
    kmin=2*w+2*np.sqrt(w*d)
    conversion=max(abs(small[0]))*kmin**2/np.sqrt(C)
    print(f'{name}, s={s:+d}, m={m}, ell={ell}, w={w:.11g}, C={C:.7e}, '
          f'|K|={abs(kernel[0]):.9g}, scaled error={error:.3e}, '
          f'flux defect={flux_defect:.3e}, kmin^2 max|psi_small,1|/sqrt(C)={conversion:.6g}')
    assert flux_defect<2e-7 and error<1e-7
    if C<.001:
        assert conversion<2


def moving_top(m, x_min, s):
    """Auxiliary angular parameter with a double turning point down the throat."""
    # Specify d separately in the scalar solver to avoid subtractive loss.
    w=m/(2-x_min*x_min)
    d=2*w-m
    kmin=2*w+2*np.sqrt(w*d)
    lam=kmin*kmin
    cval=(lam-.25)**2+4*w*(m-w)
    top=.5*np.log(d/w)
    observer=np.log(1.3)
    positions=np.array([top,observer])
    pleft,left=two_spin_column(m,w,lam,cval,s,-1,positions,3.3)
    pright,right=two_spin_column(m,w,lam,cval,s,1,positions,3.3)
    det=pleft[0,1]*pright[1,1]-pleft[1,1]*pright[0,1]
    a=left[0,0]*right[1]/(np.sqrt(cval)/(2j*s)*det)
    raw=lambda end,y:jost(m,None,s,end,end,lam,True,y,4.7,20,frequency_pair=(w,-d))
    li,lo,ro=raw(-1,top),raw(-1,observer),raw(1,observer)
    wr=lo[0]*ro[1]-lo[1]*ro[0]
    b=li[0]*ro/wr
    err=np.max(abs(a-b)/(1+abs(b)))
    print(f'Auxiliary moving double turning point, m={m}, s={s:+d}, x_min={np.exp(top):.6g}, '
          f'x_min^(1/4)|K|={np.exp(.25*top)*abs(a[0]):.8g}, scaled difference={err:.3e}')
    assert err<5e-7


def main():
    identities()
    for m,ell in [(2,6),(-2,10)]:
        ev=lambda w:angular_L2(m,ell,w,1,44,False)
        top=lambda w:(2*w+2*np.sqrt(w*(2*w-m)))**2-ev(w)
        w=brentq(top,max(0,m/2),10,xtol=4e-15)
        lam=ev(w)
        assert abs(top(w))<2e-11
        assert abs(lam-angular_L2(m,ell,w,-1,40,True))<4e-11
        for s in (-1,1):
            compact_test(m,ell,w,s,lam,(lam-.25)**2+4*w*(m-w),'trapping top')
    for x_min in (.09, .003, .00012):
        moving_top(8,x_min,1)
    mp.mp.dps=65
    for w in (6,10):
        lam,C=angular_mp(1,1,w,38)
        l2,c2=angular_mp(1,1,w,31)
        assert C>0 and abs(c2/C-1)<mp.mpf('1e-12')
        assert abs(lam-l2)<mp.mpf('1e-21')
        print(f'Angular dimension 31/38 at w={w}: relative C difference {float(abs(c2/C-1)):.3e}')
        for s in (-1,1):
            compact_test(1,1,w,s,float(lam),float(C),'small constant')


if __name__=='__main__':
    main()
