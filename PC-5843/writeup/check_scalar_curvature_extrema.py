"""Minimal inhomogeneous horizons from two cut scalar-curvature extrema."""
from itertools import combinations
import numpy as np
import sympy as sp

from check_berger_metric_fiber import ricci_at_point

R = sp.Rational
y,z,x = sp.symbols("y z x")
s1=1+y+z
s2=y+z+y*z
s3=y*z
delta=s1*s3-s2**2/4
curve=-s2/x**2+6*s3/x**3-delta/x**4
A=curve.subs(x,1)
B=curve.subs(x,y)


def curvature_and_range():
    k,C,m,x0=sp.symbols("k C m x0",positive=True)
    sig=x
    G=sp.Matrix([[m*x-k*k/x**2,-k*(x-x0)/x**2],
                 [-k*(x-x0)/x**2,4*x/m-(x-x0)**2/x**2]])
    E=sp.factor(G.det())
    direct=sp.factor(-E.diff(x,2)+G.diff(x).det()/2)
    poly=direct.subs({m:4*s1,x0:s2/(2*s1),k**2:4*delta})
    # Only k squared enters the metric trace.
    assert sp.factor(poly-2*(curve-3))==0
    v,l,u=sp.symbols("v l u")
    assert sp.factor(4*delta.subs(y,v*v)+(v-1)**2*(v+1)**2*(z-v*v/(v-1)**2)*(z-v*v/(v+1)**2))==0
    N=sp.factor(x**5*curve.diff(x))
    target=2*s2*x**2-18*s3*x+4*delta
    assert sp.expand(N-target)==0
    for end in [1,y]:
        at=sp.Poly(sp.expand(N.subs(x,end).subs({z:1+l+u,y:1+l})),l,u)
        if end==y:
            # l^4-6l^3 <0 for 0<l<3.
            at-=sp.Poly(l**4-6*l**3,l,u)
        assert all(c<0 for c in at.coeffs())
    print("Scalar curvature from the angular Gram metric, positive discriminant range, and strict decrease including both axes checked.")


def inverse_and_boundary():
    l,t,v=sp.symbols("l t v")
    J=sp.factor(2*y**5*(A.diff(y)*B.diff(z)-A.diff(z)*B.diff(y)))
    C=sp.Poly(J.subs(z,y+t).subs(y,1+l),t).all_coeffs()
    expected=[l**4,l*l*(l**3+8*l*l+27*l+18),
              (1+l)*(60+120*l+71*l*l+29*l**3+15*l**4-l**5),
              (9-l)*(1+l)**3*(l**3+7*l+6)]
    assert all(sp.expand(a-b)==0 for a,b in zip(C,expected))
    assert sp.factor(2*A.diff(z).subs(z,y+t).subs(y,1+l)-(l*l*t+l**3+7*l+6))==0
    assert sp.factor(2*y**4*B.diff(z).subs(z,y+t)-((y-1)**2*t+y*y*(7-y)))==0
    Au=2*v*v*(v+1)*(2*v-1)/(v-1)**2
    Bu=2*(2-v)*(v+1)/(v*v*(v-1)**2)
    for f,g in [(A,Au),(B,Bu)]:
        assert sp.factor(f.subs({y:v*v,z:v*v/(v-1)**2})-g)==0
    assert sp.factor(Au.diff(v)-2*v*(v-2)*(4*v*v+v-1)/(v-1)**3)==0
    assert sp.factor(Bu.diff(v)-2*(2*v-1)*(v*v-v-4)/(v**3*(v-1)**3))==0
    assert sp.factor(A.subs(z,y).diff(y)-(y**3-3*y*y+10*y-2))==0
    assert A.subs({y:4,z:4})==72 and B.subs({y:4,z:4})==0
    L,S=sp.symbols("L S")
    assert sp.expand(4*A.subs({y:1+L,z:1+S})-9
                     -(12*(L+S)+14*L*S+(L*S)**2))==0
    # Treating root y as unit instead interchanges which endpoint is measured.
    assert sp.factor(A.subs({y:1/y,z:z/y},simultaneous=True)-B)==0
    print("Jacobian has a positive coefficient certificate; the exact open image boundaries and both fixed-endpoint identities hold.")


def independent_primitive_values():
    # The published near-horizon metric in eta and primitive angles, with
    # rotational parameters substituted before taking Christoffel symbols.
    eta,p1,p2=sp.symbols("eta p1 p2")
    for yy,zz in [(R(5,4),sp.Integer(3)),(R(5,4),sp.Integer(87)),(R(3,2),sp.Integer(3))]:
        a=(zz-1)/(1+yy+zz); b=(zz-yy)/(1+yy+zz)
        C=(a+b+(a-b)*eta)/2
        G=(1-eta*eta)*C
        D=1-(a+b)/2-3*(a-b)*eta/2
        T=1-2*D+a*b-a*a-b*b
        K2=(-9*a*a*b*b+6*a*b*(a+b+1)**2
            -(a+b+1)**3*(a+b-R(1,3)))
        sigma=sp.Matrix([(1-eta)/a,(1+eta)/b])
        tau=sp.Matrix([G/a,-G/b])
        angular=((T*T+K2)*(tau*tau.T)/(16*G)+(4*D**3-3*T*T)*(sigma*sigma.T)/48
                 +3*T*(a-b)*(sigma*tau.T+tau*sigma.T)/16)/D**2
        for q in [R(-5,7),R(1,3),R(999,1000)]:
            # Keep these exact rational functions manageable before inversion.
            metric=sp.diag(sp.factor(D/(12*G)),1,1)
            metric[1:,1:]=angular.applyfunc(sp.factor)
            inv,ric=ricci_at_point(metric,[eta,p1,p2],{eta:q})
            actual=(inv*ric).trace()
            st=1+(yy-1)*(1-q)/2
            expected=2*(curve.subs({y:yy,z:zz,x:st})-3)
            assert actual==expected
        pair=[sp.factor(2*(f.subs({y:yy,z:zz})-3)) for f in (A,B)]
        print("Independent primitive angular curvature at three latitudes; exact extrema for roots",yy,zz,":",pair)


def path_identities():
    t,w,V=sp.symbols("t w V",nonzero=True)
    F=(V-14*t*t-t**4)/(12*t)
    assert sp.factor(F.diff(t)+(V+14*t*t+3*t**4)/(12*t*t))==0
    assert sp.factor(F.subs(V,-14*t*t-3*t**4)+t*(7+t*t)/3)==0
    b=sp.Symbol("b",real=True)
    u=-R(7,3)+sp.I*b
    assert sp.expand_complex(u*(u+7)**2).as_real_imag()[1].expand()==-b**3
    assert R(3,5)*(7+R(3,5))**2<36 and 14*R(3,5)+3*R(3,5)**2>9
    L=t*w; S=t/w; M=3+L+S; a=S/M; bb=(S-L)/M
    assert sp.factor(bb/a-(1-w*w))==0
    assert sp.factor(1-3/M-a-L/M)==0
    assert sp.factor(1-3/M-bb-2*L/M)==0
    s=sp.Symbol("s",positive=True)
    drift=S*(3+6*L+2*L*L+L*S)/((S-L)*(3-L*S))
    assert sp.factor((drift+1).subs({t:sp.I*s,w:sp.I})-3*(s*s-2*s+3)/(2*(3+s*s)))==0
    print("All-orders Fredholm path algebra, critical-value exclusion and nonconstant projective drift verified.")


def lift_control():
    # Continue tau and the two-sheet square-root variable by the original
    # polynomial equations. Critical values need not be avoided on other
    # paths, so this is a check of representative paths, not the path proof.
    out=[]
    for V in [-8.,-1.,0.,9/16,49/3,100.]:
        s0=np.sqrt(7+np.sqrt(49+V))
        tau=1j*s0; w=1j
        radius=.04
        path=list(np.linspace(0,.26j,27))
        path+=list(np.linspace(.26j,2-radius+.26j,180)[1:])
        path+=list(np.linspace(2-radius+.26j,2-radius,50)[1:])
        loop=[2+radius*np.exp(1j*t) for t in np.linspace(np.pi,3*np.pi,400)]
        full=path+loop[1:]+list(reversed(path[:-1]))
        margin=1.; worst=0.
        for T in full:
            roots=np.roots([1,0,14,12*T,-V])
            tau=min(roots,key=lambda z:abs(z-tau))
            w=min(np.roots([1,-T,1]),key=lambda z:abs(z-w))
            q=w*w
            h=np.clip(q.real/abs(q)**2,0,1)
            margin=min(margin,abs(1-q*h))
            assert abs(3+T*tau)>1e-8 and abs(tau)>1e-8
            worst=max(worst,abs(tau**4+14*tau*tau+12*T*tau-V)/(1+abs(tau)**4+abs(V)))
        assert abs(tau-1j*s0)<1e-10 and abs(w+1j)<1e-10 and margin>1e-4
        for s in (20.,40.,80.):
            G=(s**4-14*s*s-V)/(12*s)
            wsmall=-2j/(np.hypot(G,2)+G)
            L=1j*s*wsmall; S=1j*s/wsmall
            M=3+S+L
            aa=S/M; bb=(S-L)/M; flat=1-3/M
            assert abs((aa-flat)/(flat-1)-L/3)<1e-7
            assert abs((bb-flat)/(flat-1)-2*L/3)<1e-7
            assert abs(L)*s*s<13
        out.append((V,margin,worst))
    print("Six independent root-sheet continuations, smallest sampled ellipticity margin",
          min(v[1] for v in out),"; normalized residual",max(v[2] for v in out))


if __name__=="__main__":
    curvature_and_range()
    inverse_and_boundary()
    independent_primitive_values()
    path_identities()
    lift_control()
