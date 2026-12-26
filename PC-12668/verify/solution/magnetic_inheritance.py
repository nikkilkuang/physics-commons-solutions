"""Independently test the aligned near-horizon and static electric-level equations."""
import numpy as np
import sympy as sp


def aligned_symbolic():
    # Null coframe with <dv,dn>=1. A change of orientation reverses E.
    e,b,c,d,z=sp.symbols('E b c d z',real=True)
    g=sp.eye(5);g[:2,:2]=sp.Matrix([[0,1],[1,0]])
    h=sp.zeros(5);h[0,1]=e;h[0,2]=b;h[0,3]=c;h[0,4]=d;h[2,3]=z
    h=h-h.T
    cube=h*g*h*g*h
    assert all(cube[1,i]==0 for i in range(2,5))
    assert sp.factor(cube[0,1]-e**3)==0 and sp.factor(cube[2,3]+z**3)==0
    h0=h.subs({b:0,c:0,d:0})
    assert all(v==0 for v in (cube[2:,2:]-h0[2:,2:]*h0[2:,2:]*h0[2:,2:]))
    assert sp.expand(sp.trace((g*h)**4)-sp.trace((g*h0)**4))==0
    mix=cube[0,2:]
    v=sp.Matrix([b,c,d])
    sym=sp.simplify((mix.T.jacobian(v)+mix.T.jacobian(v).T)/2)
    assert sym==sp.diag(e**2-z**2,e**2-z**2,e**2)
    # In ingoing coordinates, sqrt(-g) H^{ir}=-r sqrt(G) (A dE)^i
    # for H_{vi}=r (A dE)_i, with unit external mixed coefficient B.
    B,r,F,X=sp.symbols('B r F X',positive=True)
    metric=sp.Matrix([[-B*r**2,B,0],[B,0,0],[0,0,1]])
    two=sp.Matrix([[0,F,r*X],[-F,0,0],[-r*X,0,0]])
    raised=metric.inv()*two*metric.inv()
    assert sp.factor(B*raised[2,1]+r*X)==0
    assert sp.factor(B*raised[2,0])==0
    print('Null alignment, cubic response, invariants and radial divergence verified symbolically.')


def random_constitutive():
    rng=np.random.default_rng(7341)
    largest=0.
    for n in (3,4,5):
        g=np.eye(n+2);g[0,0]=g[1,1]=0.;g[0,1]=g[1,0]=1.
        for _ in range(12):
            h=rng.normal(size=(n,n));h=(h-h.T)/2
            e=rng.normal()
            # Curvature endomorphism on two-forms of a warped product.
            ricci=rng.normal(size=(n,n));ricci=(ricci+ricci.T)/2
            warp=rng.normal(size=(n,n));warp=(warp+warp.T)/2
            pairs=list(zip(*np.triu_indices(n,1)))
            internal=rng.normal(size=(len(pairs),len(pairs)));internal=(internal+internal.T)/2
            s_ab,K2,scalar=rng.normal(size=3)
            cs=rng.normal(size=5)*.0001
            def constit(v):
                form=np.zeros_like(g)
                form[0,1]=e;form[0,2:]=v
                form-=form.T.copy()
                form[2:,2:]=h
                ric=np.zeros_like(g);ric[:2,:2]=s_ab*g[:2,:2];ric[2:,2:]=ricci
                # Include RF^2, Ric F F, Riem F F and both independent quartics.
                Rform=np.zeros_like(g)
                Rform[0,1]=K2*e;Rform[0,2:]=warp@v
                for ii,(i,j) in enumerate(pairs):
                    Rform[2+i,2+j]=internal[ii,:]@np.array([h[a,b] for a,b in pairs])
                Rform-=Rform.T.copy()
                return ((1+cs[0]*scalar+cs[3]*np.sum(form*(g@form@g)))*form
                        +cs[1]*(ric@g@form+form@g@ric)+cs[2]*Rform+cs[4]*(form@g@form@g@form))
            at_zero=constit(np.zeros(n))
            A=np.column_stack([constit(v)[0,2:] for v in np.eye(n)])
            assert np.linalg.eigvalsh((A+A.T)/2)[0]>.98
            v=rng.normal(size=n)
            out=constit(v)
            largest=max(largest,np.max(abs(out[1,2:])),np.max(abs(out[2:,2:]-at_zero[2:,2:])),
                        np.max(abs(out[0,2:]-A@v)))
            assert np.sum(h*out[2:,2:])>.98*np.sum(h*h)
    assert largest<3e-14
    print(f'36 arbitrary warped-curvature samples: largest mixed/algebraic discrepancy {largest:.3g}.')


def levels():
    # Check the transverse Maxwell density on non-round spherical level slices.
    u,t=sp.symbols('u t',positive=True)
    g00=(1+u*t)**2;G=sp.diag(1+t**2,1+u**2,(1+u*t*t)**2)
    N=1+u+t;w=1+t*t
    inv=sp.diag(1/g00,*[1/G[i,i] for i in range(3)])
    B=sp.zeros(4);B[1,2]=u+t;B[2,1]=-B[1,2]
    full=w*N*sp.sqrt(g00*G.det())*(inv*B*inv)
    leaf=w*N*sp.sqrt(G.det())/(1/sp.sqrt(g00))*(G.inv()*B[1:,1:]*G.inv())
    assert all(sp.simplify(v)==0 for v in full[1:,1:]-leaf)
    s,M,c0,c2=sp.symbols('s M c0 c2',positive=True)
    surf=(c0+c2*s*s)/s
    assert sp.expand(sp.diff(surf*sp.diff(s*s+M*s**4,s),s)).coeff(s,1)==8*M*c0+4*c2
    print('Level-set Hodge weight and the positive-temperature collar barrier verified.')


def static_quartics():
    # Compare Hilbert stress and displacement obtained by varying the original
    # two invariant polynomials to the two decomposed static equations.
    rng=np.random.default_rng(20261225)
    largest=0.
    for n in (3,4,5):
        metric=np.diag([-1.]+[1.]*n)
        for _ in range(8):
            electric=rng.normal(size=n)
            D=rng.normal(size=(n,n));D=(D-D.T)/2
            a,b=rng.normal(size=2)*.00013
            def density(inv,form):
                mixed=form@inv
                square=mixed@mixed
                I=-np.trace(square)
                J=np.trace(square@square)
                return -I+a*I*I+b*J
            def make_form(D):
                form=np.zeros((n+1,n+1))
                form[0,1:]=electric;form[1:,0]=-electric
                form[1:,1:]=D
                return form
            form=make_form(D)
            I=np.sum(form*(metric@form@metric))
            w=1-2*a*I
            S=w*np.eye(n)+2*b*((electric@electric)*np.eye(n)+D@D)
            assert np.linalg.eigvalsh(S)[0]>.98
            predicted=-4*S@D@electric
            for j in range(n):
                perturb=np.zeros_like(metric)
                perturb[j+1,0]=perturb[0,j+1]=1.
                varied=density(metric+1j*1.e-25*perturb,form).imag/1.e-25
                largest=max(largest,abs(varied-predicted[j]))
            # The tangential magnetic block survives when D e=0.
            tangent=np.eye(n)-np.outer(electric,electric)/(electric@electric)
            D=tangent@D@tangent
            form=make_form(D)
            w=1-2*a*np.sum(form*(metric@form@metric))
            field=make_form(w*D+2*b*D@D@D)
            field[0,1:]=(w+2*b*(electric@electric))*electric
            field[1:,0]=-field[0,1:]
            basis=rng.normal(size=form.shape)
            basis=(basis-basis.T)/2
            varied=density(metric,form+1j*1.e-25*basis).imag/1.e-25
            largest=max(largest,abs(varied+2*np.sum(basis*(metric@field@metric))))
            assert np.sum(D*field[1:,1:])>=.98*np.sum(D*D)
    assert largest<2.e-13,largest
    print(f'Independent inverse-metric and field variations on 24 static samples: worst error {largest:.2g}.')


if __name__=='__main__':
    aligned_symbolic()
    random_constitutive()
    levels()
    static_quartics()
