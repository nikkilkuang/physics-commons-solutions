"""Test five-row curvature subspaces using all boost weights at a Carter point."""
from itertools import combinations
import numpy as np
import check_curvature_space as jets

p = jets.p


def matrices(branch):
    inverse, gamma, riemann, geometry = jets.prepare(branch)
    symbols, ricci = jets.raw_symbols(inverse, gamma, riemann)
    lift = jets.weyl_coordinates(inverse)
    orbit = jets.gauge_orbit(inverse, gamma, riemann, list(range(55)))
    frame = jets.frame_map(geometry)
    used, _ = jets.pivots(frame[0] @ lift % p)
    frame = frame[:, used]
    coefficients = jets.annihilator(jets.mm(frame, orbit))
    n = coefficients.shape[1]
    assert n == 25
    curvature = jets.mm(jets.mm(coefficients, frame), symbols.reshape(6, 55, -1))
    curvature = curvature.reshape(6, n, len(jets.mon), 15)
    derivatives = [jets.field_derivative(curvature, i) for i in jets.dim]
    wave = sum((1 + int(i != j)) * inverse[0,i,j] *
               jets.field_derivative(derivatives[i], j)[0]
               for i, j in jets.metric_slots) % p
    r1 = [jets.field_derivative(ricci, i) for i in jets.dim]
    equations = np.vstack([jets.flat_rows(ricci[0])] + [jets.flat_rows(x[0]) for x in r1] +
                          [jets.flat_rows(jets.field_derivative(r1[i], j)[0])
                           for i, j in jets.metric_slots])
    used, _ = jets.pivots(equations)
    assert len(used) == 285
    raised = [sum(inverse[0,a,b] * jets.flat_rows(derivatives[b][0])
                  for b in jets.dim) % p for a in jets.dim]
    return equations[used], jets.flat_rows(curvature[0]), raised, jets.flat_rows(wave)


def check(branch):
    einstein, q, deriv, wave = matrices(branch)
    # The same integral coefficient matrix defines each rational witness:
    # a nonzero product modulo p certifies the characteristic-zero minor.
    matrix = np.random.default_rng(7992).integers(-11,12,size=(12,25),dtype='int64')
    assert len(jets.pivots(matrix)[0]) == 12
    for fixed in [*combinations((0,3,4),2),(0,3,4)]:
        free = [i for i in jets.dim if i not in fixed]
        unrestricted = np.vstack([einstein,q]+[deriv[i] for i in free])
        for n in (5, 12 if len(fixed)==3 else 8):
            witness = matrix[:n]
            first = np.vstack([unrestricted]+[witness @ deriv[i] % p for i in fixed])
            final = np.vstack((first,witness @ wave % p))
            r0,r1 = [len(jets.pivots(m)[0]) for m in (unrestricted,first)]
            rows,cols = jets.pivots(final)
            count = len(rows)
            print(f'S={branch.spin_sum}, fixed {fixed}, n={n}: ranks {r0}/{r1}/{count}, '
                  f'absolute caps {len(unrestricted)}/{len(first)}/{len(final)}.',flush=True)
            assert count == len(final)
            minor = final[:,cols]
            assert np.array_equal(minor @ jets.invert(minor) % p, np.eye(count,dtype='int64'))
    first = np.vstack((einstein,q,*deriv))
    total = len(jets.pivots(first)[0])
    for missing in (0,3,4):
        others = np.vstack([einstein,q]+[deriv[i] for i in jets.dim if i != missing])
        rank = len(jets.pivots(others)[0])
        print(f'S={branch.spin_sum}, omitting raised derivative {missing}: '
              f'{rank} of {total} first-jet rows independent.',flush=True)


if __name__ == '__main__':
    for bg in (jets.metric.ordinary, jets.metric.CarterBranch(jets.QQ(85,9),jets.QQ(16))):
        check(bg)
