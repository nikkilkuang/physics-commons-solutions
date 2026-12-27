"""Axial weights and finite-group multipoles on the Hopf two-sphere."""

import numpy as np
from scipy.spatial.transform import Rotation
from scipy.special import sph_harm_y
import sympy as sp


def axial_weights():
    for j in range(1,36):
        for d in range(2,44):
            weights=[m for m in range(-j,j+1) if m%d==0]
            assert len(weights)==2*(j//d)+1
            if d>j:
                assert weights==[0]
        # A half-turn about a perpendicular axis sends the axial generator
        # to its negative, also for a field with an added vertical part.
    A=sp.Matrix([[0,-1,0],[1,0,0],[0,0,0]])
    G=sp.diag(1,-1,-1)
    assert G*A*G.T==-A and A!=sp.zeros(3)
    print("Integral axial weights and the action of the dihedral flip checked.")


def exact_characters():
    # chi_j(theta) is the trace on harmonic homogeneous polynomials of degree j.
    # The two primitive order-five angles have equal multiplicity. Their
    # combined trace follows by summing all five powers of the rotation.
    def chi2(j):
        return (-1)**j
    def chi3(j):
        return (1,0,-1)[j%3]
    def chi5_pair(j):
        return (5*(2*(j//5)+1)-(2*j+1))//2
    for j in range(33):
        assert 2*chi5_pair(j)==5*(2*(j//5)+1)-(2*j+1)
    for j in (2,3,8):
        numerator=2*j+1+15*chi2(j)+20*chi3(j)+12*chi5_pair(j)
        assert numerator==0
    # Jordan-free calculation on real quadrupoles via invariant quadrics.
    x,y,z=sp.symbols("x y z",real=True)
    basis=(x*x-y*y,2*z*z-x*x-y*y,x*y,x*z,y*z)
    def rank_after(rotations):
        rows=[]
        variables=sp.Matrix([x,y,z])
        for rotation in rotations:
            components=rotation*variables
            terms=[sp.Poly(p.xreplace(dict(zip(variables,components)))-p,x,y,z) for p in basis]
            rows.extend([[term.coeff_monomial(m) for term in terms]
                         for m in [x*x,y*y,z*z,x*y,x*z,y*z]])
        return len(basis)-sp.Matrix(rows).rank()
    flip_x,flip_y=sp.diag(1,-1,-1),sp.diag(-1,1,-1)
    turn=sp.Matrix([[0,0,1],[1,0,0],[0,1,0]])
    rot3=sp.Matrix([[-sp.Rational(1,2),-sp.sqrt(3)/2,0],
                    [sp.sqrt(3)/2,-sp.Rational(1,2),0],[0,0,1]])
    assert rank_after([flip_x,flip_y])==2
    assert rank_after([flip_x,rot3])==1
    assert rank_after([flip_x,turn])==0
    print("Exact invariant quadrupole dimensions for D2, D3 and tetrahedral rotations: 2, 1, 0. Icosahedral invariant dimensions at degrees 2, 3 and 8: 0, 0, 0.")


def integration_check():
    # Independent Reynolds projection by evaluating the actual rotated functions.
    sample=np.arange(73)+0.5
    Z=1-2*sample/len(sample)
    phase=np.pi*(3-np.sqrt(5))*sample
    points=np.column_stack([np.sqrt(1-Z**2)*np.cos(phase),np.sqrt(1-Z**2)*np.sin(phase),Z])
    errors=[]
    for group,j,expect in [('I',2,0),('I',8,0),('I',6,1),('O',2,0),
                           ('T',2,0),('D2',2,2),('D3',2,1),('D8',8,2),('D9',8,1)]:
        rotations=Rotation.create_group(group).as_matrix()
        moved=np.einsum('aij,bj->abi',rotations,points)
        theta=np.arccos(np.clip(moved[:,:,2],-1,1))
        phi=np.arctan2(moved[:,:,1],moved[:,:,0])
        data=np.stack([sph_harm_y(j,m,theta,phi).mean(axis=0)
                       for m in range(-j,j+1)],axis=1)
        s=np.linalg.svd(data,compute_uv=False)
        assert (s>1.e-9).sum()==expect and s[expect]<1.e-12
        if expect:
            assert s[expect-1]>1
        errors.append(s[expect])
    print("Independent sampled Reynolds projections of nine representations: largest discarded singular value",format(max(errors),".5g"))


if __name__=="__main__":
    axial_weights()
    exact_characters()
    integration_check()
