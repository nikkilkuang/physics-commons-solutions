"""Exact branch parameter, Komar orientations and six-component conical first law."""

from collections import defaultdict
import sympy as sp


def shape_curve():
    d,t=sp.symbols('d t')
    l=(1-d)*(1-t)/2
    b,c=1-l,d+l
    cubic=((4-7*d+4*d**2)*c**3-(8-8*d-d**2+4*d**3)*c**2
           +(5-2*d-2*d**2+d**3+d**4)*c-1)
    n=7*t**3+3*t*t+5*t+1
    y=4*t*t*(1+t)
    even=y*(1+d*d)-n*d
    assert sp.factor(cubic/even) == (d-1)**3/8
    assert sp.factor(n*n-4*y*y-(1-t)*(t*t+6*t+1)*(3*t+1)*(5*t*t+2*t+1))==0
    sm=l*(c*c+2*b-b*b)/(b*d)
    assert sp.factor(sm-l*(1+d*d+2*d*l)/(b*d))==0
    assert sp.factor(c*c/(b*d)-(1+sm)*c-c*l*(b-c)/b)==0
    print('Source cubic, discriminant, and rationalized auxiliary-root identities verified.')


def first_law():
    # Six physical pole spacings are free before imposing the two period equations.
    s=sp.symbols('p l u q k d',positive=True)
    p,l,u,q,k,d=s
    def a(i,j):
        return sum(s[j-1:i-1])
    A,B,da,db,y,dy,dU,dH,dV=sp.symbols('A B dA dB y dy dU dH dV')
    H=a(3,1);V=a(4,1);g=a(5,3)
    X=A-B;Y=u*A+H*B
    total=(p*A+a(4,2)*B)/V
    left=X*(p*u*A-H*a(4,2)*B)/(V*Y)
    inner=V*A*B/Y
    assert sp.factor(total-left-inner)==0
    assert sp.factor(V*left/X-(p-V*H*B/Y))==0
    assert sp.factor((H*a(5,1)/A+u*q/B)*inner/V-(q+V*H*B/Y))==0
    assert sp.factor((l+p-V*H*B/Y)/X-H*u/Y)==0
    # Remaining contributions involving A,B,Y and the two rod combinations.
    # da and db are logarithmic derivatives of A,B, while dU,dH,dV
    # are logarithmic derivatives of u,H,V. Substitute the two-term log derivative.
    dY=(1-y)*(dU+da)+y*(dH+db)
    dy=y*(1-y)*(dH+db-dU-da)
    expression=(H*(1-y)*da-u*y*db+(q+V*y)*(da+db)
                +(u-V*y)*dY-V*dy+V*(y-1)*dV)
    assert sp.factor(expression-(a(5,1)*da+q*db+u*(1-y)*dU-H*y*dH-V*(1-y)*dV))==0
    # Since V=u+H and H=p+l, the last three terms plus dp sum to -dl.
    logs=defaultdict(int)
    def add(factor,terms):
        for ij,weight in terms:
            logs[ij]+=factor*weight/2
    add(l,[((3,2),3),((2,1),1),((4,2),1),((6,2),1),((5,2),-2),((7,2),-2)])
    add(k,[((6,5),3),((6,1),1),((6,2),1),((6,4),1),((7,1),1),((7,3),1),
           ((7,4),1),((6,3),-2),((7,2),-2),((7,5),-2)])
    add(g,[((2,1),1),((4,2),1),((5,3),1),((6,2),1),((7,3),1),((3,1),-1),
           ((4,3),-1),((5,2),-2),((6,3),-2),((7,2),-2)])
    add(d,[((7,1),1),((7,3),1),((7,4),1),((7,6),1),((7,2),-2),((7,5),-2)])
    add(a(5,1),[((3,1),1),((5,1),1),((6,1),1),((7,1),1),((2,1),-1)])
    add(q,[((4,3),1),((5,4),1),((6,4),1),((7,4),1),((4,2),-1)])
    derivs=[]
    for h in s:
        differential=sum(sp.cancel(v/a(*ij))*a(*ij).diff(h) for ij,v in logs.items())-l.diff(h)
        derivs.append(sp.factor(differential))
    assert derivs==[sp.Rational(3,2)*(a(3,1)+a(6,4)).diff(h) for h in s]
    print('ADM minus outer Komar orientation and all off-balance differential components:',derivs)


if __name__=='__main__':
    shape_curve()
    first_law()
