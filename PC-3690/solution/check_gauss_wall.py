"""Compare the integral blade labels returned by the two generic enumerations."""
import json
from pathlib import Path
from time import perf_counter

from flint import arb, ctx
import numpy as np

from box_charges import enumerate_box
from check_stationary_neighborhood import ball_metric
from ewald import basis_weight_charges, compound, energy, examples, generic, plane_contents
from scipy.linalg import expm
from validated_value import evaluate_ball

DATA = Path(__file__).resolve().parent / 'data'


def canonical(rows):
    assert np.all(np.any(rows != 0, axis=1))
    first = rows[np.arange(len(rows)), np.argmax(rows != 0, axis=1)]
    return rows * np.sign(first)[:, None]


def sorted_bank(rows, weights):
    labels, reverse = np.unique(canonical(rows), axis=0, return_inverse=True)
    assert len(weights) * int(weights.max()) < 2**50
    return labels, np.bincount(reverse, weights=weights).astype(np.int64)


def check_side(metric):
    vc, area = 14.5, 5.5
    _, candidates, wall = basis_weight_charges(metric, area, vc)
    blades, weights = plane_contents(candidates)
    labels, actual = sorted_bank(blades, weights)
    old_labels, sixths = sorted_bank(candidates, np.rint(6 * wall))
    assert np.array_equal(labels, old_labels)
    u, (_, (direct, mult)) = enumerate_box(ball_metric(metric.tolist()), vc, area)
    exterior = compound(u)
    assert np.max(np.abs(direct)) * 10 * (1 + int(np.max(np.abs(exterior)))) < 2**60
    reference, target = sorted_bank(direct @ exterior.T, mult)
    assert np.array_equal(labels, reference)
    assert np.array_equal(actual, target) and len(actual) == len(blades)
    error = sixths-6*target
    return dict(labels=len(labels), total=int(actual.sum()), different=int(np.count_nonzero(error)),
                maximum_old_error_in_sixths=int(np.abs(error).max()))


def run():
    ctx.prec = 160
    f = DATA / 'stationary_basin_search/start_0393.json'
    p = DATA / 'stationary_basin_search/neighborhoods/start_0393.json'
    metric = np.asarray(json.loads(f.read_text())['stationary_H'])
    metric = (metric+metric.T)/2
    metric = metric / np.linalg.det(metric)**.2
    V = np.linalg.cholesky(metric).T
    rec = json.loads(p.read_text())
    S = np.array(rec['S_numerator']) / rec['denominator']
    cases = {'generic':generic(), 'root':examples()['D5'], 'dual':examples()['D5dual']}
    for name,t in [('minus',-4.e-5),('center',0.),('plus',4.e-5)]:
        cases[name] = V.T @ expm(t*S) @ V
    results = {}
    for name,h in cases.items():
        results[name] = [check_side(h), check_side(np.linalg.inv(h))]
        hball = ball_metric(h.tolist())
        intervals,_ = evaluate_ball(hball,15,6.5)
        floating = energy(h,6.5,15.)
        assert all((z-arb(float(v))).abs_upper() < arb('0.000001')
                   for v,z in zip(floating,intervals,strict=True))
        print(name,results[name],flush=True)
    h = generic()
    times = []
    energy(h,5.5,13.)
    for _ in range(11):
        t = perf_counter()
        values = energy(h,5.5,13.)
        times.append(perf_counter()-t)
    out = dict(cases=results, area=5.5, vector=13, times=times,
               median_seconds=float(np.median(times)), values=values.tolist())
    (DATA/'gauss_wall_check.json').write_text(json.dumps(out,indent=2)+'\n')
    print('median',out['median_seconds'],flush=True)


if __name__ == '__main__':
    run()
