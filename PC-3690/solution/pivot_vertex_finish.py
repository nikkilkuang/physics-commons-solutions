"""Finish closed reflection trees using existing rational records and direct vertices."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
import json
from pathlib import Path

from pivot_chart import OUT
from pivot_fronts import checked_run
from pivot_rational_finish import stored


def finish(j, radius, bank_name, workers):
    origin = OUT / f'10_0_{j}_all_cert'
    old = origin / f'rational_{radius}'
    dest = origin / f'vertices_{radius}'
    dest.mkdir(exist_ok=True)
    folder = OUT / f'10_0_{j}_all_{bank_name}' / f'tube_{radius}'
    inp, pack = folder / 'input.txt', folder / 'packets.txt'
    table = OUT / 'tangent_table.txt'
    exe = OUT.parents[2] / '.build/pivot/batch_vertices'
    root = origin / f'fronts_{radius}/coarse.json'
    if not root.exists():
        root = old / 'coarse.json'
    inventory = dest / 'rational_inputs.txt'
    if not inventory.exists():
        inventory.write_text('\n'.join(map(str, sorted(old.glob('*.json')))) + '\n')
    saved = defaultdict(list)
    for path in map(Path, inventory.read_text().splitlines()):
        row = stored(path)
        if isinstance(row, dict) and 'command' in row and row['command'][4] != 'ROOT':
            saved[Path(row['command'][4])].append((row['first'], row['stop'], path))
    records, todo = [], []

    def queue(path):
        row = stored(path)
        records.append(path)
        src = path.with_suffix('.bin')
        n = row['open']
        last = 0
        for a, b, child in sorted(saved.get(src, ())) + [(n, n, None)]:
            assert last <= a <= b <= n
            for first in range(last, a, 768):
                stop = min(first + 768, a)
                target = dest / f'{path.stem}v{first:07d}'
                childpath = target.with_suffix('.json')
                if childpath.exists():
                    r = stored(childpath)
                    assert r['first'] == first and r['stop'] == stop and Path(r['command'][4]) == src
                    queue(childpath)
                else:
                    todo.append((src, first, stop, target))
            if child is not None:
                queue(child)
            last = b
    queue(root)
    print('initial', j, len(records), len(todo), flush=True)
    nodes = 0
    runs = 0
    with ThreadPoolExecutor(workers) as pool:
        pending = {}
        while todo or pending:
            while todo and len(pending) < workers:
                src, a, b, target = todo.pop()
                f = pool.submit(checked_run, inp, pack, table, src, a, b, 26, 55000, target, 64, exe)
                pending[f] = target.with_suffix('.json')
            for f in wait(pending, return_when=FIRST_COMPLETED).done:
                row = f.result()
                queue(pending.pop(f))
                nodes += row['nodes']
                runs += 1
                if runs % 25 == 0:
                    print('chart', j, 'new', runs, 'nodes', nodes, 'waiting', len(todo), flush=True)
    assert len(set(records)) == len(records)
    result = dict(dim=10, fam=0, chart=j, radius=radius, open=0, records=list(map(str, records)))
    path = origin / f'vertex_completion_{radius}.json'
    path.with_suffix('.new').write_text(json.dumps(result) + '\n')
    path.with_suffix('.new').replace(path)
    print('closed', j, 'records', len(records), 'new', runs, 'nodes', nodes, flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('chart', type=int)
    p.add_argument('--radius', type=int, default=300)
    p.add_argument('--bank', default='cert')
    p.add_argument('--jobs', type=int, default=2)
    a = p.parse_args()
    finish(a.chart, a.radius, a.bank, a.jobs)
