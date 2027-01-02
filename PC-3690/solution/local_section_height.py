"""Directed upper bounds at arbitrary third-weight local minima, by squared systole."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
from time import perf_counter

from flint import ctx

from audit_quotient_heat import Replay
from quotient_heat import MarkedSection, OUT
from quotient_heat_loss import PackingProof


def prove(args):
    i, side, cap = args
    ctx.prec = 176
    lo, hi = i/64, (i+1)/64
    folder = OUT/'local_height'
    folder.mkdir(exist_ok=True)
    tag = f'bound_{i}_{side}_{cap:g}'
    path = folder/(tag+'.json')
    if path.exists():
        saved = json.loads(path.read_text())
        if saved.get('checked'):
            return tag, saved['upper'], 'saved'
    start = perf_counter()
    attempts = []
    for heat, order, mixed, sec, ts, step, margin in [
        (10, 5, 6, 7, [1.,1.25], .10, .06),
        (11, 6, 7, 7, [1.,1.25], .075, .042),
        (12, 6, 7, 8, [1.,1.2,1.4], .055, .025),
    ]:
        model = MarkedSection('E3', side, lo, hi, lo, heat, order, mixed, sec, ts, local_ceiling=True)
        # Work with -F, keeping the Hessian multipliers for +F nonnegative.
        goal = -cap
        trial = goal + .014
        w = model.fit(step, 3, margin, trial)
        if 'error' in w:
            attempts.append(w['error'])
            continue
        w['parameters'] = dict(objective='E3', orientation=side, lo=lo, hi=hi, other=lo,
                               heat=heat, order=order, mixed=mixed, section=sec, scales=ts,
                               step=step, sub=3, margin=margin, goal=trial, fibres=False,
                               local_ceiling=True)
        try:
            a = PackingProof(w).run_losses(goal, .00003, 12)
            b = Replay(w).run(goal, .000025, 13, False)
        except (ArithmeticError, AssertionError) as exc:
            attempts.append(str(exc))
            continue
        assert min(a['lower'], b['lower']) > goal
        upper = -min(a['lower'], b['lower'])
        result = dict(checked=True, upper=upper, goal=goal, witness=w, primary=a, replay=b,
                      attempts=attempts, seconds=perf_counter()-start)
        path.write_text(json.dumps(result, separators=(',',':'))+'\n')
        return tag, upper, result['seconds']
    path.write_text(json.dumps(dict(checked=False, attempts=attempts))+'\n')
    return tag, 'open', attempts


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('bins', nargs='+', type=int)
    parser.add_argument('--sides', type=int, nargs='+', default=[0,1])
    parser.add_argument('--cap', type=float, required=True)
    parser.add_argument('--jobs', type=int, default=1)
    a = parser.parse_args()
    assert all(72 <= i <= 90 for i in a.bins)
    assert all(side in (0,1) for side in a.sides)
    work = [(i,side,a.cap) for i in a.bins for side in a.sides]
    with ProcessPoolExecutor(a.jobs) as pool:
        for f in as_completed([pool.submit(prove, t) for t in work]):
            print('height', *f.result(), flush=True)
