"""Polynomial interpolation at the two auxiliary poles of a vacuum di-ring."""

import sympy as sp


def main():
    p,l,q,k,g,d=sp.symbols('p l q k g d',positive=True)
    alpha,beta,t=sp.symbols('alpha beta t')
    c=d+k;b=c+g;h=b+l
    x1=h+p-c
    x4=q
    theta=p+q
    Q=(t-x1)*(t-x4)
    U=p*(g+l-q)/l
    V=x1*q/k
    a=(U-theta)/g
    bi=V/g
    S=g+theta+l
    W=g+U-theta
    B=h+k+U
    assert sp.factor(theta-l*a-k*bi)==0
    assert sp.factor(U-(g+l)*a-k*bi)==0
    assert sp.factor(Q-(t*t-S*t+g*k*bi))==0
    assert sp.factor(Q.subs(t,h-c)+l*U)==0
    assert sp.factor(Q.subs(t,g)+l*W)==0
    T=c*c+c*S+g*k*bi
    assert sp.factor(Q.subs(t,-c)-T)==0
    assert sp.factor(Q.subs(t,-k)-k*(k+S+g*bi))==0
    A=alpha*x1+beta;D=alpha*x4+beta
    total=(p*A+(g+l-q)*D)/(x1-x4)
    inner=A*D/(alpha*g+beta)
    assert sp.factor(total-alpha*theta-beta)==0
    assert sp.factor((total-inner)/l+alpha-alpha**2*W/(alpha*g+beta))==0
    assert sp.factor((g-q)*A+(p+l)*D-(x1-x4)*(alpha*g+beta))==0
    assert sp.factor(sp.rem((t-g-l)*(t+W-g)-U*(t-g),Q,t))==0
    C1=c*k+(c+k)*g*a-g*k*bi+B*S
    C0=g*k*(c*a-B*bi)
    assert sp.factor((t+c)*(t+k)*(t+g*a)-(t+B)*Q-C1*t-C0)==0
    # Both original squared soliton amplitudes in the interpolation remainder.
    assert sp.factor(p*(x1+g*a)-U*(p+l))==0
    assert sp.factor((g+l-q)*(q+g*a)-U*(g-q))==0
    assert sp.factor(sp.det(sp.Matrix([a,bi]).jacobian([p,q]))-(x1-q)/(l*k*g))==0
    pr=p*(g+l-q)/((p+l)*(g-q))
    assert sp.factor(pr-U/W)==0
    assert sp.factor((x1+k)*(q+k)-k*(k+S+g*bi))==0
    assert sp.factor((x1+c)*(q+c)-T)==0
    assert sp.factor(p*l*(g+l-q)-l**2*U)==0
    # Opposite-ring disappearance. Use the exact source functions without
    # dividing by the length of the disappearing horizon.
    L,K,g,d,a,beta=sp.symbols('L K g d a beta',positive=True)
    c=d+K; b=c+g; h=b+L; ts=g+L+K
    theta=L*a+K*beta; U=(g+L)*a+K*beta
    S=g+L+theta; T=c*c+c*S+g*K*beta
    prR=T*b*d/(h*h*c*c)
    sr2=2*K**4*(K+S+g*beta)*ts*T*b/((g+K)**2*h*h*c*c)
    def face(expr,subs): return sp.factor(expr.subs(subs))
    # Q=(t-g)(t-theta) on L=0. G(g)^2, G(theta)^2 are known there.
    gg2=2*g*(g+c)*(g+K)*(g+g*a)/U
    gt2=2*theta*(theta+c)*(theta+K)*(theta+g*a)/U
    def left_period(gsquare):
        return U/(g*(1+a))*g*ts*b*gsquare/(2*(g+L)**2*(g+K)**2*h*h)
    assert face(left_period(gg2)-1,{L:0})==0
    assert face(prR-(c+theta)*d/c**2,{L:0})==0
    assert face(sr2-2*K**3*(K+theta)*(c+theta)/c**2,{L:0})==0
    assert face(gt2-2*theta*(theta+c)*(theta+K),{L:0})==0
    # Q=t(t-S) on K=0, whence G(t)=alpha*t. The coordinates d,g
    # of the two contiguous inner axes enter the survivor only as d+g.
    alpha2=2*(S+c)*(S+g*a)/U
    assert face(alpha2-2*(1+a)*(h+theta)/a,{K:0})==0
    assert face(prR-(h+theta)*b/h**2,{K:0})==0
    assert face(left_period(alpha2*g*g)-prR,{K:0})==0
    sl2=L**4*alpha2*U*ts/((g+L)**2*h*h)
    assert face(sl2-L**4*alpha2*a/h**2,{K:0})==0
    # Differentiate the modular square only after removing the background identity.
    G,delta0,delta1,db2,dI=sp.symbols('G delta0 delta1 db2 dI')
    lin=2*G*t*(delta0+delta1*t)-t*(db2*t+dI)
    assert sp.factor(lin.subs({delta0:dI/(2*G),delta1:db2/(2*G)}))==0
    print('Both original pole squares, both areas, both periods, the coordinate Jacobian, and both disappearing-ring identities verified.')


if __name__=='__main__':
    main()
