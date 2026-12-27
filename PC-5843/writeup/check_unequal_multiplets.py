"""Verification of the two-end STU Maxwell-difference identity on KLR bases."""
from itertools import permutations

import sympy as sp


def radial_identities():
    x, C, D, q, L, Q, s = sp.symbols('x C D q L Q s', nonzero=True)
    S = C+D*x
    euler = lambda h: x*sp.diff(h, x)
    P = lambda h: -euler(S*euler(h))+q*q/S*h
    V = lambda h: -P(h)/x
    lap = lambda h: V(h)+(S*euler(h)-L*h)/x
    h = sp.Function('h')(x)
    left = x*x*(lap(lap(h)+D*h)+2*Q*V(h)/(3*x))
    right = P(P(h))+(2*L+C-2*Q/3)*P(h)+(L*L-q*q)*h
    assert sp.cancel(left-right) == 0
    assert sp.cancel(x*x*(lap(h/x)+D*h/x)+P(h)+S*euler(h)+L*h) == 0
    assert sp.factor((C-2*Q/3).subs(Q,C-1)-(C+2)/3) == 0
    assert sp.factor(s*(s+1)*(s+1)*(s+2)
                     -(s*s+s)*((s+1)**2+s+1)) == 0
    # Near-horizon and outer coefficients of the square, including the first odd power.
    for n in range(-7, 4):
        exponent = sp.Rational(n, 2)
        H = x**exponent
        op = P(P(H))+(2*L+C-2*Q/3)*P(H)+(L*L-q*q)*H
        assert sp.factor(sp.limit(op/H/x**2,x,sp.oo)-D**2*exponent*(exponent+1)**2*(exponent+2)) == 0
        mu=q*q/C-C*exponent**2
        assert sp.factor(sp.limit(op/H,x,0)-((mu+L)**2+(C-2*Q/3)*mu-q*q)) == 0
    print('The exact charged radial identity, scalar reduction and both indicial limits '
          'agree, including all eleven tested integer and half-integer powers.')


def projected_coefficients():
    k1, k2, Q, x, D, a, b = sp.symbols('k1 k2 Q x D a b')
    K=sp.Matrix([k1,k2,-k1-k2]); ones=sp.ones(3,1)
    Phi=D*ones/2+(Q*ones-K/2)/(6*x)
    tau=Phi-D*ones/2
    u1,u2,z1,z2=sp.symbols('u1 u2 z1 z2')
    u=sp.Matrix([u1,u2,-u1-u2]); z=sp.Matrix([z1,z2,-z1-z2]); proj=sp.eye(3)-ones*ones.T/3
    rows=[]
    for i in range(3):
        j,l=(i+1)%3,(i+2)%3
        rows.append(2*(u[j]*Phi[l]+u[l]*Phi[j]-z[j]*tau[l]-z[l]*tau[j]))
    predicted=sp.Matrix([-D*u[i]+(Q+K[i])*(z[i]-u[i])/(3*x) for i in range(3)])
    assert (proj*(sp.Matrix(rows)-predicted)).applyfunc(sp.factor).is_zero_matrix
    eig=sp.symbols('e'); projK=proj*sp.diag(*K)*proj
    assert sp.factor(projK.charpoly(eig).as_expr()-eig*(eig**2-K.dot(K)/6)) == 0
    # a>=b.  The two different lower bounds for the odd sector and the whole charge plane.
    qmin=1-2*a+b; surf_min=4*b-2*a
    assert sp.expand((1+surf_min-qmin)/3-b)==0
    assert sp.expand((1+surf_min-2*qmin)/3-(2*a+2*b-1)/3)==0
    # An exactly regular background where the fixed-base matrix has a negative eigenvalue.
    av=bv=sp.Rational(1,30); kv=sp.Rational(3,4)
    charge=sp.Matrix([-kv,-kv,2*kv]); c1=-charge.dot(charge)/6; c2=sp.prod(charge)
    reg=(-9*av**2*bv**2+6*av*bv*(1+av+bv)**2
         -(1+av+bv)**3*(av+bv-sp.Rational(1,3))
         +4*c2/3-2*c1*(av**2+bv**2-av*bv+c1/2-1))
    lower=(1+2*av-2*kv)/3
    assert reg>0 and min(1-av+k for k in charge)>0 and lower<0
    print(f'Trace-free projection, its two eigenvalues and the scalar-cone bounds hold. '
          f'The adverse regular example has kappa^2={reg}, minimum coefficient={lower}.')


def direct_spacetime(a,b,k,x0,y0,k1,k2):
    """Exact spacetime divergence in (v,x,psi,eta,varphi), at a principal point."""
    I=range(5); x,y=sp.symbols('x y',positive=True,real=True)
    dt,dx,dpsi,dy,dvarphi=[sp.eye(5)[:,i] for i in I]
    sigma=dpsi+y*dvarphi
    q=(a*k1+b*k2)/2; p=(b*k2-a*k1)/2
    d1=(a+b+(a-b)*y)/2; Q=1-(a+b+3*(a-b)*y)/2; G=(1-y*y)*d1
    S=1+4*x; U=x*S; c1=-k*k; d3=1-2*Q+a*b-a*a-b*b-c1
    om0=2*x+(1-d1)/2-d3/(48*x); om1=(a-b)*(4/d1-1/x)*G/16
    theta=dt+om0*sigma+om1*dvarphi
    electric=lambda K:12*x/(12*x+Q+K)
    ua,uc=electric(k),electric(-2*k); f3=ua**2*uc
    def spatial(K):
        return -2*x*sigma-((a-b)*(1-y*y)/4+(2-a-b-K)*y/6)*dvarphi
    def diff_at(i,h,charged):
        if i==0:return h*0
        if i==1:return h.diff(x)
        if i==3:return h.diff(y)
        return (sp.I*(q if i==2 else p)*h if charged else h*0)
    def curl(one,charged):
        return sp.Matrix(5,5,lambda i,j:diff_at(i,one[j],charged)-diff_at(j,one[i],charged))
    F=curl(ua*theta+spatial(k),False); Fc=curl(uc*theta+spatial(-2*k),False)
    vert=dpsi-om0*dt; hor=dvarphi-y*dpsi-om1*dt
    # inverse metric / f, and the Maxwell density multiplied by f^2.
    inv=(-dt*dt.T/f3+U*(dx*dx.T)+vert*vert.T/U+G/x*(dy*dy.T)+hor*hor.T/(x*G))
    density=x*f3/ua**2
    def evaluate(h):
        return h.subs({x:x0,y:y0})
    gi=evaluate(inv); den=evaluate(density)
    def divergence(B,charged):
        out=sp.zeros(5,1); form=evaluate(B)
        for i in range(1,5):
            dgi=evaluate(diff_at(i,inv,False)); dden=evaluate(diff_at(i,density,False))
            dform=evaluate(diff_at(i,B,charged))
            deriv=dden*gi*form*gi+den*(dgi*form*gi+gi*dform*gi+gi*form*dgi)
            out+=deriv[i,:].T
        return out.applyfunc(sp.factor)
    def dual_wedge(A,B):
        out=sp.zeros(5,1)
        for i,j,l,m,n in permutations(I):
            if j<l and m<n:out[i]+=sp.LeviCivita(i,j,l,m,n)*A[j,l]*B[m,n]
        return out
    bg=divergence(F,False); cs=dual_wedge(evaluate(F),evaluate(Fc))
    sign=1 if bg==cs else -1
    assert not cs.is_zero_matrix and (bg-sign*cs).is_zero_matrix
    V=lambda h:(U*h.diff(x)).diff(x)-q*q/U*h
    L=lambda h:-(G*h.diff(y)).diff(y)+(p-y*q)**2/G*h
    lap=lambda h:V(h)+(U*h.diff(x)-L(h))/x
    fourth=sp.symbols('fourth'); d=x-x0
    trial=(1+y+y*y)*(1-2*d+d*d/2)+d*y**3+d**3/6+fourth*d**4/24
    u=-lap(trial)/2
    # k3=-2k. The coefficient in the species difference is Q-k3/2.
    row=lap(lap(trial)+4*trial)+2*(Q+k)*V(trial)/(3*x)
    selected=sp.solve(evaluate(row),fourth)[0]
    dc=U*trial.diff(x)*sigma-sp.I*q/U*trial*dx+G*trial.diff(y)*dvarphi-sp.I*(p-y*q)/G*trial*dy
    dF=curl(ua**2*u*theta+dc,True)
    lhs=divergence(dF-2*ua*u*F,True)+sign*dual_wedge(evaluate(Fc),evaluate(dF))
    zero=lhs.subs(fourth,selected).applyfunc(sp.factor)
    assert zero.is_zero_matrix and not lhs.subs(fourth,selected+1).applyfunc(sp.factor).is_zero_matrix
    print(f'Five spacetime Maxwell components pass at (x,eta)=({x0},{y0}), '
          f'character ({k1},{k2}), pair charge {k}; shifting the fourth derivative by 1 fails.')


if __name__=='__main__':
    radial_identities()
    projected_coefficients()
    rat=sp.Rational
    direct_spacetime(rat(5,17),rat(8,17),rat(0),rat(2,3),rat(1,4),2,-1)
    direct_spacetime(rat(5,17),rat(8,17),rat(1,35),rat(3,4),rat(-2,7),-1,3)
