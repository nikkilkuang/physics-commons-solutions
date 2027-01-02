"""Compare frozen continuations on the same retained marked-plane boxes."""
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import json

import numpy as np

from check_marked_forest import BOX, DATA
from marked_production import run_one


def sample(forest, count, seed):
    candidates = []
    for f in sorted((forest / 'first_sweep').glob('part_*.json')):
        info = json.loads(f.read_text())
        if info['open']:
            src = f.with_suffix('.bin')
            rows = np.fromfile(src, dtype=BOX)
            candidates.extend((str(src), j, int(row['depth'])) for j, row in enumerate(rows)
                              if 15 <= row['depth'] <= 45)
    rng = np.random.default_rng(seed)
    return [candidates[rng.integers(i*len(candidates)//count, (i+1)*len(candidates)//count)]
            for i in range(count)]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('tags', nargs='+')
    p.add_argument('--third', action='store_true')
    p.add_argument('--count', type=int, default=24)
    p.add_argument('--cap', type=int, default=4200)
    p.add_argument('--seed', type=int, default=369071)
    p.add_argument('--jobs', type=int, default=2)
    a = p.parse_args()
    forest = DATA/'third' if a.third else DATA
    out = forest/'route_trials'/f's{a.seed}_n{a.count}_c{a.cap}'
    out.mkdir(exist_ok=True, parents=True)
    manifest = out/'inputs.json'
    if not manifest.exists():
        manifest.write_text(json.dumps(sample(forest, a.count, a.seed), indent=1)+'\n')
    inputs = json.loads(manifest.read_text())
    mask = 3 if a.third else 12
    options = [mask, 22, 1, 3, 2, 1, 2, 2.7, .2, 1, 1, 1]

    def trial(tag, i):
        path, j, _ = inputs[i]
        r = run_one(tag, path, j, j+1, out/tag/f'input_{i:04d}', 64, a.cap, options)
        return tag, (i, r['nodes'], r['open'], r['elapsed'])

    rows = {tag: [] for tag in a.tags}
    with ThreadPoolExecutor(a.jobs) as ex:
        jobs = [ex.submit(trial, tag, i) for i in range(a.count) for tag in a.tags]
        for f in as_completed(jobs):
            tag, r = f.result()
            rows[tag].append(r)
    for tag, tests in rows.items():
        record = dict(inputs=sorted(tests), nodes=sum(r[1] for r in tests),
                      retained=sum(r[2] for r in tests), closed=sum(r[2]==0 for r in tests),
                      seconds=sum(r[3] for r in tests))
        (out/(tag+'.json')).write_text(json.dumps(record, indent=1)+'\n')
        print(tag, a.count, record['closed'], record['nodes'], record['retained'], record['seconds'], flush=True)


if __name__ == '__main__':
    main()
