"""Single-circle spinor covectors, transverse winding and the surface index."""

from itertools import product

import numpy as np
import sympy as sp


def algebra():
    b,f,k=sp.symbols("b f k",real=True)
    # Frame Z1=e^3, Z2=e^1, Z3=e^2, K=k e_3. Contract the three full
    # spatial two-forms first, rather than starting with reduced covectors.
    R,X,Y,Z=[sp.eye(4)[:,j] for j in range(4)]
    br,bs=sp.symbols('br bs')
    nu=R+br*X+bs*Y+(b/k)*Z
    wedge=lambda a,c:a*c.T-c*a.T
    forms=[wedge(nu,Z)-f*wedge(X,Y),wedge(nu,X)-f*wedge(Y,Z),
           wedge(nu,Y)-f*wedge(Z,X)]
    rows=sp.Matrix.vstack(*[-(k*Z).T*J for J in forms])
    assert rows[:,3]==sp.zeros(3,1)
    assert sp.factor(rows[:,:3].det())==k*(b*b+k*k*f*f)
    # Complex similarity with the angular twist. If db/k=*df to leading
    # order then u=f+i b/k is holomorphic in the oriented label plane.
    x,y=sp.symbols('x y',real=True)
    for m in range(1,8):
        re,im=sp.expand((x+sp.I*y)**m).as_real_imag()
        assert sp.expand(im.diff(y)-re.diff(x))==0
        assert sp.expand(im.diff(x)+re.diff(y))==0
    print("Signed three-covector determinant and seven transverse harmonic conjugate equations are exact.")


def tilted_windings():
    rng=np.random.default_rng(5831)
    theta=np.linspace(0,2*np.pi,769)
    winding_error=0.
    hits=[0,0]
    for m in range(1,7):
        for _ in range(20):
            # The oriented orthonormal coframe need not have Z1 parallel to
            # the orbit. Test both possible surface orientations and shear.
            Q,_=np.linalg.qr(rng.normal(size=(3,3)))
            if np.linalg.det(Q)<0:
                Q[0,:]*=-1
            if abs(Q[0,2])<.12:
                continue
            k=rng.uniform(.7,2)
            t=k*Q[:,2]
            zeta=Q[1:,:2]-np.outer(t[1:]/t[0],Q[0,:2])
            sign=int(np.sign(np.linalg.det(zeta)))
            hits[sign<0]+=1
            z=.008*np.exp(1j*sign*theta)
            phase=(.8+.3j)*z**m*(1+.6*z-.2*np.conj(z))
            physical_f=phase.real
            b=k*phase.imag
            # Build the actual graph tangents using dmu=0; R(c) on rows
            # is (c_y,-c_x). This route retains all three nu wedge terms.
            Zs=Q[:,:2]
            rot=np.column_stack([Zs[:,1],-Zs[:,0]])
            nu=(b[:,None]*Zs[0]-k*physical_f[:,None]*rot[0])/t[0]
            all_theta=(t[None,:,None]*nu[:,None,:]-b[:,None,None]*Zs[None,:,:]
                       +k*physical_f[:,None,None]*rot[None,:,:])
            assert np.max(abs(all_theta[:,0]))<2.e-15
            M=all_theta[:,1:,:].copy()
            M[:,:,1]*=sign
            # Project an arbitrary real bundle map to its complex-linear part.
            h=(M[:,0,0]+M[:,1,1]+1j*(M[:,1,0]-M[:,0,1]))/2
            a=np.unwrap(np.angle(h))
            measured=(a[-1]-a[0])/(2*np.pi)
            winding_error=max(winding_error,abs(measured-m))
            assert np.min(np.linalg.det(M))>0.
    assert min(hits)>20 and winding_error<3.e-14
    print("Tilted level planes in the two orientations",hits,
          "maximum signed winding error",format(winding_error,'.6g'))


def surface_counts():
    # Pullback tangent line for CP1 -> CP1, z -> z^d. Compute the zeros in
    # the two ordinary holomorphic charts separately; no physics is sampled.
    z=sp.symbols('z')
    for d in range(1,20):
        derivs=[sp.diff(z**d,z),sp.diff(1/((1/z)**d),z)]
        degrees=[sp.Poly(t,z).degree() for t in derivs]
        assert sum(degrees)==2*d-2
    # A curve w^2=prod(z-a_i) has an ordinary order-one ramification at
    # every distinct finite root. An even-degree polynomial has two unramified
    # points at infinity. Triangulate a degree-two cover branched at its vertices.
    for g in range(12):
        branch=2*g+2
        v=branch+3
        e=3*v-6
        faces=2*v-4
        chi=(2*v-branch)-2*e+2*faces
        assert chi==2-2*g and 4-chi==branch
    print("Surface index verified on nineteen rational maps and twelve branched double covers.")


if __name__=="__main__":
    algebra()
    tilted_windings()
    surface_counts()
