"""Exact curve identities and field-inverse controls for the integral-area theorem."""

import sympy as sp


def geometry():
    S,s,h,u,e,T,Z,Y=sp.symbols("S sigma h u e T Z Y")
    P=S*(S**2-s-h)**2+(e-4*u)*S-8*S**2+4*s
    Q=(S**2-h)**2-8*S+e-4*u
    C=S**3+(u-e/4)*S**2+h*S+1
    assert sp.factor(P.subs(s,0)-S*Q)==0
    assert sp.factor(Q.diff(S)-4*(S**3-h*S-2))==0
    assert sp.factor(Q.diff(S,2)-4*(3*S*S-h))==0
    assert Q.subs({S:-1,h:3,u:3})==e
    ss=(S**3-h*S-2+2*Y)/S
    assert sp.factor(P.subs(s,ss)*S-4*(Y**2-C))==0
    inv=Z**5-2*T*(h*T+1)*Z**3-8*T**3*Z**2+T**2*((h*T+1)**2+(e-4*u)*T**2)*Z+4*T**4
    assert sp.factor(T**5*P.subs({s:1/T,S:Z/T})-inv)==0
    assert sp.degree(inv,Z)==5 and sp.Poly(inv,Z).LC()==1
    assert sp.factor(((2+h*S-S**3)/2)**2-C-S**2*Q/4)==0
    assert sp.series(sp.sqrt(C),S,0,2).removeO()==1+h*S/2
    print("Monic integral-area model, hyperelliptic equation, and the branch "
          "at S=0 verified for symbolic e,h,u.")


def reconstruct(h,u,e,s):
    S,r=sp.symbols('S r')
    P=sp.Poly(S*(S**2-s-h)**2+(e-4*u)*S-8*S**2+4*s,S,domain=sp.QQ)
    denom=sp.Poly(s*(S*S-s-h),S,domain=sp.QQ)
    num=sp.Poly((-3*S**2-2*u*S+2*s-4*h)*(S*S-s-h)-2*h*(u*S+s+2*h),S,domain=sp.QQ)
    R=(num*sp.invert(denom,P))%P
    power=sp.Poly(1,S,domain=sp.QQ)
    cols=[]
    for k in range(5):
        cols.append([power.nth(j) for j in range(5)])
        power=(power*R)%P
    matrix=sp.Matrix(cols).T
    assert matrix.det()!=0
    coeff=matrix.inv()*sp.Matrix([0,1,0,0,0])
    recovered=sum((coeff[k]*R.as_expr()**k for k in range(5)),sp.Integer(0))
    assert sp.rem(recovered-S,P.as_expr(),S).expand()==0
    return matrix.det()


def specialization_controls():
    q=sp.Rational
    controls=[(3,3,27,q(1)),(3,3,3,q(2)),(q(7,2),q(7,2),q(135,4),q(42)),
              (q(7,2),q(7,2),32,q(30)),(3,3,36,q(30))]
    S=sp.Symbol("S")
    C=S**3+(3-q(27,4))*S**2+3*S+1
    assert sp.factor(C-(S-2)**2*(S+q(1,4)))==0
    for h,u,e,s in controls:
        q0=sp.Poly((S**2-h)**2-8*S+e-4*u,S)
        assert q0.sqf_part().degree()>=3
        reconstruct(h,u,e,s)
    print("Five exact inverse-basis reconstructions, including the nodal cubic, "
          "the cubic-tangent case e=3, and several rational coefficient specializations.")


if __name__=="__main__":
    geometry()
    specialization_controls()
