"""Differentiate the charged Nester current on an exact rotating STU spacetime."""
from itertools import combinations
import mpmath as mp

from check_spin_energy import matrices


GAMMA = [mp.matrix([[complex(x) for x in row] for row in gamma.tolist()])
         for gamma in matrices()]
UP = [-GAMMA[0], *GAMMA[1:]]
PAIRS = list(combinations(range(5), 2))
ZERO = mp.zeros(4)
IDENTITY = mp.eye(4)


def geometry(radius, mu):
    """Gutowski--Reall, hep-th/0401129, section 3.2, in AdS units."""
    harmonic = [1 + charge/radius**2 for charge in mu]
    f = mp.fprod(harmonic)**(-mp.mpf(1)/3)
    v = 1 + sum(mu) + radius**2
    pairs = sum(a*b for a, b in combinations(mu, 2))
    rotation = (radius**2 + sum(mu) + pairs/(2*radius**2))/2
    scalars = [1/(f*h) for h in harmonic]
    potentials = [(1/h, rotation/h-(radius**2+sum(mu)-mu[i])/2)
                  for i, h in enumerate(harmonic)]
    a = radius/(2*mp.sqrt(f))
    b = mp.sqrt(a*a*v-f*f*rotation**2)
    radial_speed = mp.sqrt(f*v)
    shift = -f*f*rotation/(b*b)
    lapse = mp.sqrt(f*f+shift*shift*b*b)
    # Columns are spacetime frame vectors in (dt, sigma_1, sigma_2, sigma_3, dR)'s
    # dual basis. The sign on e_1 gives orientation dt,dR,sigma_1,sigma_2,sigma_3.
    frame = mp.diag([1/lapse, -1/a, 1/a, 1/b, radial_speed])
    frame[3, 0] = -shift/lapse
    return frame, scalars, potentials, a*a*b, radial_speed


def trial_spinor(radius):
    return mp.matrix([1+mp.j*radius/3, mp.exp(-radius/3)+2*mp.j,
                      (2-radius*mp.j)/5, mp.sin(radius)+mp.j/2])


def current_and_squares(radius, mu, signs):
    frame, scalars, potentials, orbit_volume, radial_speed = geometry(radius, mu)
    frame_d = mp.zeros(5)
    for i in range(5):
        for j in range(5):
            if frame[i,j]:
                frame_d[i,j] = mp.diff(lambda r: geometry(r,mu)[0][i,j], radius)
    inverse = frame**-1
    brackets = {}
    for i in range(5):
        for j in range(5):
            vector = frame[4,i]*frame_d[:,j] - frame[4,j]*frame_d[:,i]
            for p,q,k in [(1,2,3),(2,3,1),(3,1,2)]:
                vector[k] += frame[p,i]*frame[q,j] - frame[q,i]*frame[p,j]
            vector = inverse*vector
            for k in range(5):
                brackets[i,j,k] = (-1 if k==0 else 1)*vector[k]

    connection_form = mp.zeros(5,1)
    weighted_fields = []
    for i, ((time, angular), sign) in enumerate(zip(potentials, signs)):
        field = mp.zeros(5)
        field[4,0] = mp.diff(lambda r: geometry(r,mu)[2][i][0], radius)
        field[4,3] = mp.diff(lambda r: geometry(r,mu)[2][i][1], radius)
        field[1,2] = -angular
        field -= field.T
        weighted_fields.append(frame.T*field*frame*sign/scalars[i])
        connection_form += sign*frame.T*mp.matrix([time,0,0,angular,0])
    mean = sum(weighted_fields, mp.zeros(5))/3
    c = sum(scalars)/6
    psi = trial_spinor(radius)
    psi_d = mp.matrix([mp.diff(lambda r: trial_spinor(r)[i], radius) for i in range(4)])
    derivatives = []
    for a in range(1,5):
        spin = sum(((brackets[a,d,b]-brackets[d,b,a]+brackets[b,a,d])*UP[b]*UP[d]/4
                    for b,d in PAIRS), ZERO)
        flux = 2*sum((GAMMA[a]*UP[i]*UP[j]*mean[i,j] for i,j in PAIRS if a not in (i,j)), ZERO)
        flux -= 4*sum((UP[j]*mean[a,j] for j in range(5)), ZERO)
        connection = spin+c*GAMMA[a]+mp.j*flux/8-mp.j*connection_form[a]*IDENTITY/2
        derivatives.append(frame[4,a]*psi_d+connection*psi)
    slash = sum((GAMMA[a+1]*derivatives[a] for a in range(4)), mp.zeros(4,1))
    radial_current = (psi.H*(derivatives[3]-GAMMA[4]*slash))[0].real
    squares = sum(mp.norm(v)**2 for v in derivatives)-mp.norm(slash)**2
    for i, field in enumerate(weighted_fields):
        gradient = radial_speed*mp.diff(lambda r: mp.log(geometry(r,mu)[1][i]), radius)
        gaugino = GAMMA[4]*gradient-2*(scalars[i]-2*c)*IDENTITY
        gaugino -= mp.j*sum((UP[a]*UP[b]*(field[a,b]-mean[a,b]) for a,b in PAIRS), ZERO)
        squares += mp.norm(gaugino*psi)**2/8
    return radial_current*orbit_volume, squares


def main():
    mp.mp.dps = 42
    mu = list(map(mp.mpf, ['0.6','1','1.3']))
    assert 4*mp.fprod(mu)*(1+sum(mu)) > sum(a*b for a,b in combinations(mu,2))**2
    worst = mp.mpf(0)
    cases = [('0.8',(1,1,1)), ('1.4',(-1,1,-1)), ('2.2',(1,-1,-1)), ('3.1',(-1,-1,1))]
    for radius, signs in cases:
        radius = mp.mpf(radius)
        _, _, _, area, speed = geometry(radius, mu)
        # The invariant angular vector fields have zero divergence on SU(2).
        divergence = speed/area*mp.diff(lambda r: current_and_squares(r,mu,signs)[0], radius)
        squares = current_and_squares(radius,mu,signs)[1]
        assert abs(divergence)>1 and abs(squares)>1
        worst = max(worst, abs(divergence-squares))
    assert worst < mp.mpf('1e-36')
    print('Four direct charged Nester divergences on the rotating three-charge metric.')
    print('Maximum absolute kinetic-plus-gaugino residual', mp.nstr(worst,9))


if __name__ == '__main__':
    main()
