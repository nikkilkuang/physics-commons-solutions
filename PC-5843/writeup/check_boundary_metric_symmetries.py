"""Boundary mean current, STU screen self-duality, and the zero-scalar sector."""

import itertools
import mpmath as mp
import sympy as sp


def symbol_checks():
    U, t, w1, w2, wd = sp.symbols("U t w1 w2 wd", nonzero=True)
    q = sp.Matrix(sp.symbols("q0:3"))
    a = sp.Matrix(sp.symbols("a0:3"))
    initial = q*q.T+a*a.T
    k = sp.Matrix([0, 0, 1])
    w = sp.Matrix([w1, w2, wd])
    chart = initial + t*sp.diag(1, 1, 0) - t*(k*w.T+w*k.T)/U - t*t*(k*k.T)/U**2
    det = sp.Poly(chart.det(), t)
    assert det.degree() == 4 and det.nth(4) == -1/U**2 and det.nth(0) == 0

    # The only order-three entries in the perpendicular magnetic species form
    # are on radial-horizontal and Hopf-horizontal pairs. Test both duality signs.
    q1, q2, s1, s2 = sp.symbols("q1 q2 s1 s2")
    B = sp.zeros(4)
    B[0, 1], B[0, 2], B[3, 1], B[3, 2] = 2*q1, 2*q2, -s1, -s2
    B = B - B.T
    star = sp.Matrix(4, 4, lambda i, j: sum(
        sp.LeviCivita(i, j, c, d)*B[c, d]/2 for c in range(4) for d in range(4)))
    for sign in [-1, 1]:
        solution = sp.solve(list(B-sign*star), (q1,q2))
        assert sp.expand((4*(q1*q1+q2*q2)-s1*s1-s2*s2).subs(solution)) == 0
        assert sp.expand((q1*s1+q2*s2).subs(solution)) == 0

    z, trace_a, trace_b, trace_square = sp.symbols("z A B C")
    mean = z*trace_a + z**3*(2*trace_b-trace_square)
    zz = -sp.diff(mean, z) -z**2*trace_square + mean/z
    assert sp.expand(zz).coeff(z,2) == trace_square-4*trace_b


def frob(matrix):
    return max(abs(v) for v in matrix)


def check_radial_ricci():
    # Use a constant Lorentz boundary chart to isolate the normal Ricci
    # coefficients. Angular Ricci changes involving the sixth coefficient
    # start two orders later in the tangential test.
    mp.mp.dps = 85
    z = mp.mpf("1e-11")
    eta = mp.diag([-1,1,1,1])
    K = mp.matrix([1,1,0,0])
    largest = mp.mpf(0)
    for case in range(1, 5):
        def sym(offset):
            return mp.matrix([[mp.mpf((i+j+offset+1)*(i*j+case)-5)/(7+offset)
                               for j in range(4)] for i in range(4)])
        A,B,C = sym(1),sym(3),sym(4)
        assert frob(A) > 5 and abs((K.T*C*K)[0]) > mp.mpf("0.1")
        def riccis(degree_six):
            gamma = eta+z**2*A+z**4*B+z**6*degree_six
            L = z*A+2*z**3*B+3*z**5*degree_six
            Lp = A+6*z**2*B+15*z**4*degree_six
            inv = gamma**-1
            H = sum((inv*L)[i,i] for i in range(4))
            square = inv*L*inv*L
            trace_sq = sum(square[i,i] for i in range(4))
            Hp = sum((inv*Lp)[i,i] for i in range(4)) - 2*trace_sq
            rr = -Hp - trace_sq + H/z
            ab = -Lp-H*L+2*L*inv*L+(3*L+H*gamma)/z
            return rr, ab
        zero = mp.zeros(4)
        rr,ab = riccis(C)
        _,ab0 = riccis(zero)
        trace_a2 = sum((eta*A*eta*A)[i,i] for i in range(4))
        trace_b = sum((eta*B)[i,i] for i in range(4))
        measured = (K.T*(ab-ab0)*K)[0]/z**4
        largest = max(largest, abs(rr/z**2-(trace_a2-4*trace_b)),
                      abs(measured+6*(K.T*C*K)[0]))
    assert 0 < largest < mp.mpf("1e-16"), largest
    return largest


def geometry(y):
    # Unit round sphere in Euler angles. K = d_tau + 2 d_psi.
    _, theta, _, _ = y
    g = mp.diag([-1, mp.mpf(1)/4, mp.mpf(1)/4, mp.mpf(1)/4])
    g[2,3] = g[3,2] = mp.cos(theta)/4
    return g


def derivative(function, y, i):
    def vary(t):
        args = list(y)
        args[i] = t
        return function(tuple(args))
    return mp.diff(vary, y[i])


def phase(y):
    tau, t, phi, psi = y
    return (mp.cos(t/2)*mp.cos((psi+phi)/2-tau) +
            mp.sin(t/2)**2*mp.sin(psi-phi-2*tau))


def current(y, species):
    s = 1 if species is None else mp.sqrt(mp.mpf(2)/3)*mp.cos(phase(y)+2*mp.pi*species/3)
    return s*geometry(y)*mp.matrix([1,0,0,2])


def exterior_derivative(y, species):
    value = mp.zeros(4)
    for a,b in itertools.combinations(range(4),2):
        value[a,b] = (derivative(lambda x: current(x,species)[b], y, a)
                      - derivative(lambda x: current(x,species)[a], y, b))
        value[b,a] = -value[a,b]
    return value


def coefficient_tensor(y, species):
    # Differentiate the one-form, raise *both* two-form indices with the
    # full nondiagonal boundary metric, then take the density divergence.
    g = geometry(y)
    inv = g**-1
    density = mp.sqrt(-mp.det(g))
    def up_density(x, c, a):
        gx = geometry(x)
        gu = gx**-1
        return mp.sqrt(-mp.det(gx))*(gu*exterior_derivative(x,species)*gu)[c,a]
    divergence = mp.matrix([sum(derivative(lambda x: up_density(x,c,a), y, c)
                             for c in range(4) if c!=a)/density for a in range(4)])
    C = -g/2
    C[0,0] = -mp.mpf(1)/2
    tr = sum((inv*C)[i,i] for i in range(4))
    j = current(y,species)
    l = C*inv*j/2 - tr*j/4 - g*divergence/8
    field = exterior_derivative(y,species)
    return 8*(j*l.T+l*j.T) + field*inv*field.T


def check_round_currents():
    mp.mp.dps = 45
    worst = mp.mpf(0)
    values = []
    for args in [("0.12","0.7","0.1","-0.83"),("-0.35","1.9","1.05","0.41")]:
        y=tuple(map(mp.mpf,args))
        g=geometry(y)
        k=current(y,None)
        dphase=mp.matrix([derivative(phase,y,i) for i in range(4)])
        norm=(dphase.T*g**-1*dphase)[0]
        assert norm > 0 and abs(dphase[0]+2*dphase[3]) < mp.mpf("1e-35")
        tensor=sum((coefficient_tensor(y,i) for i in range(3)),mp.zeros(4))
        observed=tensor-coefficient_tensor(y,None)
        expected=3*norm*(k*k.T)
        worst=max(worst,frob(observed-expected))
        values.append(observed[0,0])
    assert worst < mp.mpf("1e-35") and abs(values[0]-values[1]) > mp.mpf("0.01")
    return worst


if __name__=="__main__":
    symbol_checks()
    print("Exact general-orbit quartic, both magnetic duality signs, and radial trace passed.")
    print("Four independent small-radius Ricci comparisons; largest coefficient error",
          mp.nstr(check_radial_ricci(),6))
    print("Round-cylinder divergence and full two-form stress tests at two angular points;"
          " maximum error",mp.nstr(check_round_currents(),6))
