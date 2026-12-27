"""Recognition of the homogeneous equal-field horizon from pointwise cut Ricci."""
from fractions import Fraction
import sympy as sp
from check_homogeneous_sizes import gravity_modes, matter_modes


def algebra():
    x=sp.symbols('x',positive=True); u,v,w=sp.symbols('u v w',nonzero=True)
    linear=sp.Matrix([u+v*x,w*x])
    G=x*sp.eye(2)-linear*linear.T/x**2
    assert sp.factor(G.diff(x,2).det()+4*u**2*w**2/x**6)==0
    h,Y,p,e=sp.symbols('h Y p e')
    scalar=3*e/2+2*Y+2*p*p-2*h*p/3
    survivor=e/2-2*h*p/3
    normal=sp.factor((scalar-survivor)/2)
    assert sp.expand(normal-e/2-Y-p*p)==0
    assert sp.expand(survivor-normal+Y+p*p+2*h*p/3)==0
    assert sp.factor(2*(survivor-normal)**3/9 -
                     ((survivor-scalar/3)**3+2*(normal-scalar/3)**3))==0
    e0,T=sp.symbols('e0 T')
    c=3+4*T+6*p-p*p
    assert sp.factor(c.subs({p:-2,T:(e0+5)/4})-(e0-8))==0
    assert normal.subs({Y:-3,p:-2,e:e0-8})==e0/2-3
    assert survivor.subs({h:3,p:-2,e:e0-8})==e0/2
    assert gravity_modes(Fraction(17,5))==[] and matter_modes(Fraction(17,5))==[]
    print('Negative determinant in the entire minimal principal region; axial eigengap and cubic trace match exactly. The boundary size C=17/5 has empty angular lists.')


def stu_competitor():
    from sympy import Rational as R
    h=U=R(7,2); Y=h*h-4*U
    for p,T,e0,target in [(R(-5,6),R(11,9),4,R(1,9)),
                            (R(-3,2),sp.Integer(5),16,sp.Integer(9))]:
        e=4*(U+T)-(h-p)**2
        assert e==target and e/2-2*h*p/3==R(e0,2)
        assert e/2+Y+p*p==R(e0,2)-3
        L=(T-sp.sqrt(T*T-4*p))/2
        assert -R(1,2)<L<0<(T+sp.sqrt(T*T-4*p))/2
        s=sp.Symbol('s')
        H=(s+1)*(s+2)*(s+R(1,2));M=U+T
        D=M*(s+(h-p)/(2*M))**2+e/(4*M)
        assert sp.factor(H-D-s*(s*s-T*s+p))==0
    print('Two regular three-distinct KLR upper axes mimic exactly the cut Ricci tensors at homogeneous strengths squared 4 and 16.')


if __name__=='__main__':
    algebra()
    stu_competitor()
