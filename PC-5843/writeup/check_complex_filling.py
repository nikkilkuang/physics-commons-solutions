"""Local estimates used when filling the spherical horizon and gluing the CR cut."""

import mpmath as mp
import sympy as sp


def normal_jets():
    I=sp.Matrix([[0,1,0,0],[-1,0,0,0],[0,0,0,-1],[0,0,1,0]])
    du=sp.Matrix([[1,0,0,0]])
    K=sp.eye(4)[:,1]
    N=I*K
    variables=sp.symbols('a0:16')
    A=sp.Matrix(4,4,variables)
    unit=sp.eye(4)
    eq=list(A*I+I*A)
    # Nijenhuis difference when all tangential derivatives already agree.
    for i in range(4):
        for j in range(i):
            v,w=unit[:,i],unit[:,j]
            eq+=list((du*I*v)[0]*A*w-(du*I*w)[0]*A*v
                     -(du*v)[0]*I*A*w+(du*w)[0]*I*A*v)
    solutions=sp.linsolve(eq,variables)
    B=sp.Matrix(4,4,list(next(iter(solutions))))
    assert len(set().union(*(e.free_symbols for e in B)))==4
    assert B[:,2:]==sp.zeros(4,2)
    M=(B*K)*du
    assert B+I*M-M*I==sp.zeros(4,4)
    assert sp.det(sp.eye(4))==1 and N==unit[:,0]
    # Critical curve of the local point blowup; degree one alone permits it.
    z,w=sp.symbols('z w')
    assert sp.Matrix([z,z*w]).jacobian([z,w]).det()==z
    print("Nijenhuis first-normal symbol has four free coefficients;"
          " the quadratic coordinate change removes all four. Point-blowup Jacobian z.")


def weighted_point():
    mp.mp.dps=70
    small,large=mp.mpf('0.23'),mp.mpf('0.41')
    weights=[small,small,large,large]
    I=mp.matrix([[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]])
    # A real nonholomorphic diffeomorphism of the rescaled annulus.
    # Its pullback of the standard structure is integrable.
    y=mp.matrix([mp.mpf('0.6'),0,0,mp.mpf('0.8')])
    def dil(t):
        return mp.diag([mp.exp(w*t) for w in weights])
    def change(z,t0):
        def level(t):
            return sum(z[i]**2*mp.exp(-2*weights[i]*t) for i in range(4))-1
        t=mp.findroot(level,t0,solver="newton")
        v=dil(-t)*z
        G=mp.matrix([v[2]+v[3]/3,v[2]*v[3],v[1],-v[0]*v[1]])
        return z+mp.mpf('.2')*mp.exp(t)*dil(t)*G
    def structure(z,t0):
        jac=mp.matrix(4,4)
        for i in range(4):
            direction=mp.eye(4)[:,i]
            for j in range(4):
                jac[j,i]=mp.diff(lambda u: change(z+u*direction,t0)[j],0)
        return jac**-1*I*jac
    def norm(M): return max(abs(v) for v in M)
    measured=[]
    for x in [mp.mpf('1e-3'),mp.mpf('1e-6'),mp.mpf('1e-9')]:
        t=mp.log(x)
        z=dil(t)*y
        E=structure(z,t)-I
        h=x**large*mp.mpf('0.00001')
        v=mp.matrix([0,0,0,1])
        derivative=(structure(z+h*v,t)-structure(z-h*v,t))/(2*h)
        ex=1+small-large
        measured.append((norm(E)/x**ex,norm(derivative)/x**(ex-large)))
        assert norm((I+E)*(I+E)+mp.eye(4))<mp.mpf('1e-60')
    assert all(mp.mpf('0.1')<q[0]<3 and mp.mpf('0.1')<q[1]<5 for q in measured)
    print("Integrable distorted cone: maximum scaled tensor and derivative norms",
          mp.nstr(max(q[0] for q in measured),8),mp.nstr(max(q[1] for q in measured),8))


if __name__=="__main__":
    normal_jets()
    weighted_point()
