"""Complete a reflection chart with the frozen physical binary-shape support."""
import argparse
from collections import defaultdict
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from hashlib import sha256
import json
from pathlib import Path

from marked_production import BUILDS, TARGET, digest
from pivot_chart import OUT
from pivot_fronts import checked_run


def finish(chart, bank, workers, batch, classic, heat=False):
    root = OUT / f'10_0_{chart}_all_cert'
    stage = root / ('heatonly_300' if heat else 'center_300' if classic else 'fixed_300')
    stage.mkdir(exist_ok=True)
    data = OUT / f'10_0_{chart}_all_{bank}' / 'tube_300'
    base = root / 'fronts_300/coarse.json'
    if not base.exists():
        base = root / 'rational_300/coarse.json'
    frozen = stage / 'inherited.txt'
    if not frozen.exists():
        candidates = (root / 'vertices_300/rational_inputs.txt').read_text().splitlines()
        candidates.extend(str(f) for f in (root/'vertices_300').glob('*.json'))
        chosen = []
        for name in sorted(set(candidates)):
            r = json.loads(Path(name).read_text())
            if isinstance(r, dict) and 'command' in r and r['open'] < 100000:
                chosen.append(name)
        frozen.write_text('\n'.join(chosen)+'\n')
    if classic or heat:
        exe = OUT.parents[2]/'.build/pivot_replay_pinned/batch_vertices'
        build=json.loads((OUT/'ten_replay_build.json').read_text())
        assert digest(exe)==build['executables']['batch_vertices']['executable_sha256']
    else:
        exe = TARGET / 'fixed' / 'batch_fixed'
        assert digest(exe) == json.loads((BUILDS/'fixed.json').read_text())['original_executable']
    table = OUT / 'tangent_table.txt'
    if heat:
        from reflection_heat_input import TABLE, verify_table
        table=TABLE/'table.txt';verify_table(data/'input.txt',table)
    index = defaultdict(list)
    for path in map(Path, frozen.read_text().splitlines()):
        r = json.loads(path.read_text())
        if r['command'][4] != 'ROOT':
            index[Path(r['command'][4])].append((r['first'], r['stop'], path))
    records, queue = [], []

    def enqueue(path):
        r = json.loads(path.read_text())
        records.append(path)
        src = path.with_suffix('.bin')
        n = r['open']
        key = sha256(str(src.relative_to(OUT)).encode()).hexdigest()[:43]
        start = 0
        for left, right, child in sorted(index.get(src, ())) + [(n, n, None)]:
            assert start <= left <= right <= n
            for first in range(start, left, batch):
                stop = min(first+batch, left)
                dest = stage / f'{key}_{first:07d}'
                if dest.with_suffix('.json').exists():
                    doc = json.loads(dest.with_suffix('.json').read_text())
                    assert (doc['first'], doc['stop'], doc['command'][4]) == (first, stop, str(src))
                    enqueue(dest.with_suffix('.json'))
                else:
                    queue.append((src, first, stop, dest))
            if child is not None:
                enqueue(child)
            start = right

    enqueue(base)
    print('start', chart, len(records), len(queue), flush=True)
    count = nodes = 0
    with ThreadPoolExecutor(workers) as pool:
        futures = {}
        while queue or futures:
            while queue and len(futures) < workers:
                src, a, b, dest = queue.pop(0 if heat else -1)
                f = pool.submit(checked_run, data/'input.txt', data/'packets.txt', table, src,
                                a, b, 46, 18000, dest, 0, exe)
                futures[f] = dest.with_suffix('.json')
            for f in wait(futures, return_when=FIRST_COMPLETED).done:
                row = f.result()
                enqueue(futures.pop(f))
                count += 1
                nodes += row['nodes']
                if count % 25 == 0:
                    print('chart', chart, 'new', count, 'nodes', nodes, 'ranges', len(queue), flush=True)
    assert len(set(records)) == len(records)
    result = dict(dim=10, fam=0, chart=chart, radius=300, open=0, records=list(map(str, records)))
    out = root / ('heatonly_completion_300.json' if heat else 'center_completion_300.json' if classic else 'fixed_completion_300.json')
    tmp = out.with_suffix('.new')
    tmp.write_text(json.dumps(result)+'\n')
    tmp.replace(out)
    print('closed', chart, len(records), count, nodes, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('chart', type=int)
    parser.add_argument('--bank', default='cert')
    parser.add_argument('--jobs', type=int, default=2)
    parser.add_argument('--batch', type=int, default=192)
    parser.add_argument('--classic',action='store_true');parser.add_argument('--heat',action='store_true')
    args = parser.parse_args()
    finish(args.chart, args.bank, args.jobs, args.batch,args.classic,args.heat)
