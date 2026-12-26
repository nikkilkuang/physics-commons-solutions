"""Independent pointwise 5D linearization of the original electric equations.

The inputs are arbitrary off-shell trials. No angular constraint, Ricci
reduction, dualization, eigenvector, or integration by parts is used here.
"""
from functools import lru_cache

import numpy as np
import sympy as sp

from toric_spectrum import operators


@lru_cache(maxsize=3)
def profiles(k):
    x = sp.Symbol('x', positive=True)
    p = k*(1-x)+x/k
    B = p**2/4
    G = sp.diag(p**2/(4*x*(1-x)), k**3*x/p, (1-x)/(k**3*p))
    # Three polynomials per component, in the order of the comparison basis.
    coeff = np.array([2,-1,1, 1,3,-2, -3,1,2, 4,-2,1, 2,1,-3])
    polys = [sp.legendre(j,2*x-1) for j in range(3)]
    a,b,c,P,q = (sum(int(z)*v for z,v in zip(row,polys)) for row in coeff.reshape(5,3))
    P,q = x*P,x*q
    dz = sp.Matrix([1/(2*sp.sqrt(x)),sp.I*sp.sqrt(x),0])
    zdx = sp.Matrix([sp.sqrt(x),0,0])
    H = a*dz*dz.T+b*(dz*zdx.T+zdx*dz.T)/2+c*zdx*zdx.T
    H -= G*sp.trace(G.inv()*H)/3
    g = sp.diag(-B,B,*G.diagonal())
    h = sp.diag(-B*P,B*P,0,0,0)
    h[2:5,2:5] = H

    def table(array):
        return sp.lambdify(x, [sp.factor(sp.diff(f,x,j)) for j in range(3)
                               for f in array], 'numpy', cse=True)

    return table(g),table(h),table([sp.sqrt(3)/4]+[0]*4),table([sp.sqrt(3)*q/4]+[0]*4),coeff


def jet(table, shape, x, y_power, mode):
    # At y=psi=0, exact derivatives of exp(y_power*y+i*mode*psi) times f(x).
    f,fx,fxx = np.asarray(table(x),complex).reshape((3,)+shape)
    first = np.zeros((5,)+shape,complex)
    second = np.zeros((5,5)+shape,complex)
    first[1],first[2],first[3] = y_power*f,fx,1j*mode*f
    second[2,2] = fxx
    for j,rate in ((1,y_power),(3,1j*mode)):
        for i in range(5):
            second[i,j] = second[j,i] = rate*first[i]
    return f,first,second


def geometry(g, dg, ddg, h, dh, ddh):
    """Coordinate Christoffels, their variations and all derivatives."""
    I = np.linalg.inv(g)
    Ix = -I@dg@I
    J = -I@h@I
    Jx = -Ix@h@I-I@dh@I-I@h@Ix
    def stripped(d):
        return (d.transpose(1,0,2)+d.transpose(1,2,0)-d)/2
    # stripped(d)[l,i,j]=(d_i g_lj + d_j g_li - d_l g_ij)/2.
    base, delta = stripped(dg), stripped(dh)
    def raise_index(matrix, lower):
        return np.einsum('kl,lij->kij',matrix,lower)
    conn = raise_index(I,base)
    dc = raise_index(I,delta)+raise_index(J,base)
    dcx = np.array([raise_index(I,stripped(ddh[m]))+raise_index(Ix[m],delta)
                    +raise_index(J,stripped(ddg[m]))+raise_index(Jx[m],base) for m in range(len(g))])
    dric = np.einsum('llij->ij',dcx)-np.einsum('jlil->ij',dcx)
    dric += (np.einsum('llm,mij->ij',dc,conn)+np.einsum('llm,mij->ij',conn,dc)
             -np.einsum('ljm,mil->ij',dc,conn)-np.einsum('ljm,mil->ij',conn,dc))
    return I,J,Ix,Jx,conn,dc,dric


def field_equations(g,dg,ddg,h,dh,ddh,F,dF,Fx,dFx):
    I,J,Ix,Jx,conn,dc,ric = geometry(g,dg,ddg,h,dh,ddh)
    FF = F@I@F.T
    dFF = dF@I@F.T+F@J@F.T+F@I@dF.T
    finv,dfinv = np.sum(FF*I),np.sum(dFF*I+FF*J)
    einstein = ric-2*dFF+(dfinv*g+finv*h)/3

    up = I@F@I
    dup = J@F@I+I@dF@I+I@F@J
    dupx = (Jx@F@I+J@Fx@I+J@F@Ix + Ix@dF@I+I@dFx@I+I@dF@Ix
            +Ix@F@J+I@Fx@J+I@F@Jx)
    maxwell = (np.einsum('mmj->j',dupx)+np.einsum('llm,mj->j',conn,dup)
               +np.einsum('llm,mj->j',dc,up))
    return einstein,maxwell


def constant_warp_check():
    """The spatially constant warp supplies the omitted angular trace."""
    k = sp.Integer(2)
    gtab,_,atab,_,_ = profiles(k)
    gamma = -.5+.8j
    mass=gamma*(1+gamma)
    rate=np.zeros((5,5))
    rate[0,0]=2
    for x in (.13,.43,.78):
        g,dg,ddg=jet(gtab,(5,5),x,rate,0)
        h,dh,ddh=jet(gtab,(5,5),x,rate+gamma,0)
        for arr in (h,dh,ddh):
            arr[...,2:,:]=0
            arr[...,:,2:]=0
        _,dA,ddA = jet(atab,(5,),x,1,0)
        _,dv,ddv = jet(atab,(5,),x,1+gamma,0)
        F, Fx = dA-dA.T, ddA-ddA.transpose(0,2,1)
        dF, dFx = (dv-dv.T)/(1+gamma), (ddv-ddv.transpose(0,2,1))/(1+gamma)
        raw, current=field_equations(g,dg,ddg,h,dh,ddh,F,dF,Fx,dFx)
        ein = raw - g*np.trace(np.linalg.solve(g,raw))/2
        expected=np.zeros_like(g)
        expected[2:,2:]=(mass-2)*g[2:,2:]/(2*g[1,1])
        assert np.max(abs(ein-expected))/(1+np.max(abs(expected)))<2e-12
        assert np.max(abs(current))<2e-12
    print('Full Einstein-tensor trace correction of the unrestricted test verified.')


def compare(shape, gamma, x):
    gtab, htab, atab, datb, coeff = profiles(sp.Rational(shape))
    powers = np.zeros((5,5))
    powers[0,0] = 2
    g,dg,ddg = jet(gtab,(5,5),x,powers,0)
    h,dh,ddh = jet(htab,(5,5),x,powers+gamma,2)
    _,dA,ddA = jet(atab,(5,),x,1,0)
    _,dpert,ddpert = jet(datb,(5,),x,1+gamma,2)
    dpert,ddpert = gamma*dpert,gamma*ddpert
    F,dF = dA-dA.T,dpert-dpert.T
    Fx,dFx = ddA-ddA.transpose(0,2,1),ddpert-ddpert.transpose(0,2,1)
    einstein,maxwell = field_equations(g,dg,ddg,h,dh,ddh,F,dF,Fx,dFx)

    _,_,_,_,E,EM,_,C,fibre,em = operators(np.array([x]),float(shape),3)
    mass = gamma*(gamma+1)
    expected = np.zeros((5,5),complex)
    expected[2:,2:] = (E[:,:,0,:]+mass*EM[:,:,0,:])@coeff
    expected[1,2:] = expected[2:,1] = gamma*(C[:,0,:]@coeff)/2
    expected[0,0] = ((fibre[0]+mass*fibre[1])@coeff)[0]/2
    expected[1,1] = -expected[0,0]
    expected_current = np.zeros(5,complex)
    B,e = g[1,1],np.sqrt(3)/4
    expected_current[0] = -e*gamma*((em[0]+mass*em[1])@coeff)[0]/B**2
    errs = [np.max(abs(a-b))/(1+np.max(abs(b))) for a,b in
            ((einstein,expected),(maxwell,expected_current))]
    return errs


if __name__ == '__main__':
    constant_warp_check()
    for k, gamma in ((1,-.14),(2,-.5+1.03j),(sp.Rational(5,4),.71)):
        errors = np.max([compare(k,gamma,x) for x in (.11,.43,.78)],axis=0)
        print(f'k={k}, gamma={gamma}: off-shell 5D Einstein/Maxwell relative errors '
              f'{errors[0]:.3g}, {errors[1]:.3g}')
        assert max(errors)<2e-11
