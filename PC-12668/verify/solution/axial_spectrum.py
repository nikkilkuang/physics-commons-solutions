"""Five-dimensional spin-two indicial equations on an EFT-corrected axial throat."""
from functools import lru_cache

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.linalg import null_space
from scipy.optimize import least_squares

from asymmetric_bolt import axial_profile
from coordinate_mode import field_equations
from crossover import radial_factor
from radial_metric import Jet, jc, je, js


@lru_cache(maxsize=4)
def profile(s):
    sol, equation, _, _ = axial_profile(s)
    return sol, equation, 2*sol.t_events[0][0]/np.pi


def unpack(table):
    fields = np.asarray(table, dtype=object)
    return np.array([[getattr(Jet.cast(value), name) for value in fields.flat]
                     for name in ('v', 'z', 'h', 'zz', 'zh', 'hh')],
                    dtype=complex).reshape((6,)+fields.shape)


def chart(s, n, theta, chi):
    sol, equation, length_scale = profile(s)
    ell = length_scale*theta
    b, bp, u, up = state = sol.sol(ell)
    _, bpp, _, upp = equation(ell, state)
    b = Jet(b, length_scale*bp, zz=length_scale**2*bpp)
    u = Jet(u, length_scale*up, zz=length_scale**2*upp)
    return metric_basis(n, theta, chi, b, u, length_scale, 1/4, np.sqrt(3)/4)


def metric_basis(n, theta, chi, b, u, length_scale, reference_warp, electric):
    warp = reference_warp*je(u)
    R = je(-u)*b
    polar_length = je(-u)*length_scale
    theta = Jet(theta, z=1)
    chi = Jet(chi, h=1)
    G = [polar_length**2, R**2, (R*js(chi))**2]
    background = np.diag(np.array([-warp, warp, *G], dtype=object))

    # z=n4 and zeta=n1+i n3, with the exp(i psi) phase suppressed.
    z = jc(theta)
    zeta = js(theta)*js(chi)
    dzeta = (z*js(chi), js(theta)*jc(chi), 1j*zeta)
    zeta_dz = (-zeta*js(theta), 0, 0)
    raw = []
    for which in range(3):
        entry = []
        for i in range(3):
            row = []
            for j in range(3):
                options = (dzeta[i]*dzeta[j],
                           z*(dzeta[i]*zeta_dz[j]+dzeta[j]*zeta_dz[i])/2,
                           zeta_dz[i]*zeta_dz[j])
                row.append(options[which])
            entry.append(row)
        trace = sum(entry[i][i]/G[i] for i in range(3))
        for i in range(3):
            entry[i][i] -= G[i]*trace/3
        raw.append(entry)

    variable = jc(2*theta)
    basis = [Jet(1), variable]
    for j in range(2, n):
        basis.append(((2*j-1)*variable*basis[-1]-(j-1)*basis[-2])/j)
    tensors, potentials = [], []
    for block in range(5):
        for poly in basis[:n]:
            h = np.zeros((5, 5), dtype=object)
            q = np.zeros(5, dtype=object)
            if block < 3:
                for i,j in np.ndindex(3,3):
                    h[2+i,2+j] = raw[block][i][j]*poly
            elif block == 3:
                h[1,1] = warp*zeta**2*poly
                h[0,0] = -h[1,1]
            else:
                q[0] = electric*zeta**2*poly
            tensors.append(unpack(h))
            potentials.append(unpack(q))
    return unpack(background), tensors, potentials


def spacetime(table, rate, spin):
    f, ft, fc, ftt, ftc, fcc = table
    d = np.zeros((5,)+f.shape,complex)
    dd = np.zeros((5,5)+f.shape,complex)
    d[1],d[2],d[3],d[4] = rate*f,ft,fc,1j*spin*f
    dd[2,2],dd[2,3],dd[3,2],dd[3,3] = ftt,ftc,ftc,fcc
    for j, multiple in ((1,rate),(4,1j*spin)):
        for i in range(5):
            dd[i,j] = dd[j,i] = multiple*d[i]
    return f,d,dd


def component_rows(s, table, gamma, a=None, e=np.sqrt(3)/4, spin=2):
    if a is None:
        a = s/36
    bg, tensors, potentials = table
    rate = np.zeros((5,5))
    rate[0,0]=2
    g, dg, ddg = spacetime(bg,rate,0)
    inverse = np.linalg.inv(g)
    phi = np.zeros((6,5)); phi[0,0] = e
    _, Ap, App = spacetime(phi,1,0)
    F, Fx = Ap-Ap.T, App-App.transpose(0,2,1)
    FF = F@inverse@F.T
    FU = inverse@F@inverse
    I = np.sum(FF*inverse)
    warp = g[1,1]
    I_theta = -2*I*dg[2,1,1]/warp
    scale = np.sqrt(abs(np.diag(inverse)))
    cols = []
    for tensor,potential in zip(tensors,potentials):
        h,dh,ddh = spacetime(tensor,rate+gamma,spin)
        _, dA, ddA = spacetime(gamma*potential,1+gamma,spin)
        dF, dFx = dA-dA.T,ddA-ddA.transpose(0,2,1)
        E,J = field_equations(g,dg,ddg,h,dh,ddh,F,dF,Fx,dFx)
        di = -inverse@h@inverse
        dFF = dF@inverse@F.T+F@di@F.T+F@inverse@dF.T
        dI = np.sum(di*FF)+np.sum(inverse*dFF)
        dFU = di@F@inverse+inverse@dF@inverse+inverse@F@di
        # Convert the raw R-F^2 electric rows to R+12s-I+a I^2.
        E += 4*a*(I*dFF+dI*FF)-2*a*I*dI*g+(4*s-a*I**2)*h
        Jt = (1-2*a*I)*J[0]-2*a*(I_theta*dFU[2,0]+gamma*dI*FU[1,0])
        E *= scale[:,None]*scale[None,:]
        rows = [E[0,0], E[1,1], Jt/(gamma*scale[0])]
        rows += [E[1,i]/gamma for i in range(2,5)]
        rows += [E[i,j] for i in range(2,5) for j in range(i,5)]
        # Each row evaluates either the cosine or sine phase.
        rows = np.array(rows)
        rows[[5,8,10]] *= -1j
        assert np.max(abs(rows.imag)) < 1e-8*(1+np.max(abs(rows.real)))
        cols.append(rows.real)
    return np.array(cols).T


def scalar_curvature(g,d,dd):
    """Direct three-dimensional coordinate Ricci scalar, including the trace variation."""
    inv = np.linalg.inv(g)
    dinv = -inv@d@inv
    def first_kind(a):
        return (a.transpose(1,0,2)+a.transpose(1,2,0)-a)/2
    lower = first_kind(d)
    conn = np.einsum('kl,lij->kij',inv,lower)
    cx = np.array([np.einsum('kl,lij->kij',inv,first_kind(dd[i]))
                   +np.einsum('kl,lij->kij',dinv[i],lower) for i in range(3)])
    ric = np.einsum('llij->ij',cx)-np.einsum('jlil->ij',cx)
    ric += np.einsum('llm,mij->ij',conn,conn)-np.einsum('ljm,mil->ij',conn,conn)
    return np.sum(inv*ric)


def action_check(s, c, resolution):
    """Independently differentiate the fixed-charge angular action on the trial."""
    n = len(c)//5
    a, e = s/36, np.sqrt(3)/4
    x, wt = leggauss(resolution)
    zc, wc = leggauss(5)
    numerator = np.zeros(2)
    kinetic = 0.
    volume = 0.
    for theta,tw in zip((1+x)*np.pi/4,wt*np.pi/4):
        for cos_chi,cw in zip(zc,wc):
            chi = np.arccos(cos_chi)
            bg, tensors, pots = chart(s,n,theta,chi)
            base = spacetime(bg,0,0)
            mode = spacetime(np.tensordot(c,tensors,axes=(0,0)),0,2)
            potential = spacetime(np.tensordot(c,pots,axes=(0,0)),0,2)
            angular = (slice(2,None),)
            G,dG,ddG = [v[angular*(j+2)].real for j,v in enumerate(base)]
            inv = np.linalg.inv(G)
            B = base[0][1,1].real
            dB = base[1][2:,1,1].real
            density0 = np.sqrt(np.linalg.det(G))
            f0 = e/B
            C = 1+4*a*f0*f0
            displacement = C*f0
            dC = -8*a*f0*f0*dB/B
            lower = (dG.transpose(1,0,2)+dG.transpose(1,2,0)-dG)/2
            conn = np.einsum('kl,lij->kij',inv,lower)
            # Two samples average the quadratic form of a real Fourier mode.
            for phase in (1,1j):
                H,dH,ddH = [(phase*v[angular*(j+2)]).real for j,v in enumerate(mode)]
                delta_B = (phase*mode[0][1,1]).real
                d_delta_B = (phase*mode[1][2:,1,1]).real
                dq = (phase*potential[1][2:,0]).real
                ddq = (phase*potential[2][2:,2:,0]).real
                laplace_q = np.sum(inv*(ddq-np.einsum('kij,k->ij',conn,dq)))
                delta_flux = -C*laplace_q-dC@inv@dq
                w = tw*cw*density0/(2*np.sin(chi))
                volume += w
                kinetic += w*(np.trace(inv@H@inv@H)/2+4*C*(dq@inv@dq))

                def density(amplitude):
                    metric = G+amplitude*H
                    ratio = np.sqrt(np.linalg.det(metric))/density0
                    b = (displacement+amplitude*delta_flux)/ratio
                    field = f0
                    for _ in range(4):
                        field -= (field+4*a*field**3-b)/(1+12*a*field**2)
                    warp = B+amplitude*delta_B
                    gradient = dB+amplitude*d_delta_B
                    ric = scalar_curvature(metric,dG+amplitude*dH,ddG+amplitude*ddH)
                    return ratio*(warp*ric+gradient@np.linalg.solve(metric,gradient)/(2*warp)
                                  -2+warp*(12*s-2*field**2-12*a*field**4))

                at_zero = density(0)
                for j,step in enumerate((.003,.0015)):
                    differences = [density(k*step)+density(-k*step)-2*at_zero for k in (1,2,3)]
                    numerator[j] -= w*np.dot([270,-27,2],differences)/(180*step**2)
    return numerator/kinetic, kinetic/(2*volume)


def equatorial_curvature(s,n,c):
    bg,tensors,_ = chart(s,n,np.pi/2,np.pi/2)
    v = np.tensordot(c,tensors,axes=(0,0))
    g = spacetime(bg,0,0)
    h = spacetime(v,0,2)
    step = 1e-20
    args = [(t+1j*step*w.real)[(slice(2,None),)*(j+2)] for j,(t,w) in enumerate(zip(g,h))]
    return scalar_curvature(*args).imag/step


def solve(s,n):
    nodes, weights = leggauss(2*n+3)
    tables = [chart(s,n,(x+1)*.67+.13,1.01) for x in nodes]
    def rows(gamma):
        return np.vstack([np.sqrt(w)*component_rows(s,t,gamma) for w,t in zip(weights,tables)])
    g1, g2 = -.09, .12
    lambda1, lambda2 = g1*(1+g1), g2*(1+g2)
    left, right = rows(g1), rows(g2)
    slope = (right-left)/(lambda2-lambda1)
    const = left-lambda1*slope
    norm = np.zeros(5*n); norm[3*n:4*n] = (-1.)**np.arange(n)
    free = null_space(norm[None,:]); lift = norm/(norm@norm)
    def equations(variables):
        return (const+variables[-1]*slope)@(lift+free@variables[:-1])
    def jacobian(variables):
        op = const+variables[-1]*slope
        return np.column_stack((op@free, slope@(lift+free@variables[:-1])))
    start = np.zeros(5*n); start[-1] = -5*s/3
    start[:-1] = np.linalg.lstsq((const+start[-1]*slope)@free,
                                 -(const+start[-1]*slope)@lift,rcond=None)[0]
    fit = least_squares(equations,start,jac=jacobian,xtol=2e-14,ftol=2e-14,gtol=2e-14)
    assert fit.success
    c = lift+free@fit.x[:-1]
    mass = fit.x[-1]; gamma = (np.sqrt(1+4*mass)-1)/2
    errors = []
    for t in (.21,.44,.78,1.18,1.49):
        eq = component_rows(s,chart(s,n,t,.72),gamma)
        errors.append(np.max(abs(eq@c)))
    return gamma,equatorial_curvature(s,n,c),max(errors),c


def main():
    for s in (.004,.002):
        runs = [solve(s,n) for n in (4,6)]
        for n,(gamma,R,err,_) in zip((4,6),runs):
            print(f's={s:g}, n={n}, gamma={gamma:.12f}, '
                  f'equatorial curvature split per unit polar fraction {R:.10f}, '
                  f'max independent five-dimensional row {err:.3g}')
        g,R,err,c = runs[-1]
        assert g < 0 and R < -15 and err < 1e-6
        assert abs(g-runs[0][0]) < 3e-7 and abs(R-runs[0][1]) < 2e-4
        action, shape_norm = action_check(s,c,19)
        difference = np.max(abs(action-g*(g+1)))
        print(f'Independent fixed-charge action masses {action[0]:.12f}, {action[1]:.12f}; '
              f'max difference from the electric pencil {difference:.3g}')
        assert difference < 2e-7
        J,_ = radial_factor(-g)
        print(f'Fractional bolt area-loss coefficient at this pole normalization '
              f'{J*shape_norm:.12f} (angular factor {shape_norm:.11f}).')


if __name__ == '__main__':
    main()
