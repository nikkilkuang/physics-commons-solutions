"""Continue every retained Wilson box from the first marked-plane sweep."""
import argparse
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
import fcntl
from functools import lru_cache
from hashlib import sha256
import heapq
import json
from pathlib import Path
from time import monotonic, sleep

from marked_production import BUILDS, DATA, DOMAIN, digest, run_one


@lru_cache(maxsize=None)
def read_record(path):
    return json.loads(path.read_text())


def inputs():
    files = [
        DOMAIN / 'input.txt', DOMAIN / 'packets.txt', DOMAIN / 'physical_charges.txt',
        DOMAIN.parent / 'tangent_table.txt', DOMAIN.parent / 'aux_centers.bin',
    ]
    return {str(p.relative_to(DATA.parent)): digest(p) for p in files}


def atomic_json(path, value):
    tmp = path.with_suffix('.new')
    tmp.write_text(json.dumps(value, indent=2) + '\n')
    tmp.replace(path)


def inventory(stage, forest, first_files=None):
    root = forest / 'root' / 'part_000000.json'
    root_record = read_record(root)
    assert root_record['source'] == 'ROOT' and root_record['first'] == 0 and root_record['stop'] == 1
    todo, seen, totals = [], set(), [0, 0, 0]
    pending_first = root_record['open']
    last_end = 0
    start_nodes = 0

    def visit(path):
        assert path not in seen
        seen.add(path)
        r = read_record(path)
        totals[0] += r['nodes']
        totals[1] += r['stop'] - r['first']
        if r['open'] == 0:
            return
        src = path.with_suffix('.bin')
        # A digest of the logical parent path keeps the continuation address short.
        relative = str(src.relative_to(DATA))
        key = sha256(relative.encode()).hexdigest()
        folder = stage / 'parts' / key[:2] / key
        next_index = 0
        for child in sorted(folder.glob('part_*.json')):
            c = read_record(child)
            a, b = c['first'], c['stop']
            assert Path(c['source']) == src and next_index <= a < b <= r['open']
            if next_index < a:
                todo.append((src, next_index, a, folder))
            next_index = b
            visit(child)
        if next_index < r['open']:
            todo.append((src, next_index, r['open'], folder))

    for path in sorted((forest / 'first_sweep').glob('part_*.json') if first_files is None else first_files):
        r = read_record(path)
        assert Path(r['source']) == root.with_suffix('.bin')
        assert last_end <= r['first'] < r['stop'] <= root_record['open']
        last_end = r['stop']
        pending_first -= r['stop'] - r['first']
        start_nodes += r['nodes']
        visit(path)
    totals[0] += root_record['nodes']
    totals[1] += 1
    totals[2] = sum(b - a for _, a, b, _ in todo)
    return todo, pending_first, len(seen) + 1, totals, start_nodes


def finish(args):
    forest = DATA / 'third' if args.third else DATA
    stage = forest / args.stage
    stage.mkdir(exist_ok=True, parents=True)
    with (stage / 'scheduler.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        root_tag=read_record(forest/'root/part_000000.json')['tag']
        indexes = {'inputs': inputs(), 'first_build': digest(BUILDS / (root_tag+'.json'))}
        evidence = stage / 'input_identity.json'
        if evidence.exists():
            assert json.loads(evidence.read_text()) == indexes
        else:
            atomic_json(evidence, indexes)
        run_schedule(args, stage, forest)


def run_schedule(args, stage, forest):
    params = [3 if args.third else 12, args.rounds, 1, args.split, args.period, 1, 2, args.area,
              args.tolerance, 1, int(args.vertices), args.bank]
    first_dir=forest/'first_sweep'
    seen_first=set(first_dir.glob('part_*.json'))
    todo,first,records,totals,start_nodes=inventory(stage,forest,seen_first)
    live,queue={},[]
    timer=last_scan=0.
    def push(src,a,end,folder):
        for i in range(a,end,args.batch):
            stop=min(i+args.batch,end)
            dest=folder/f'part_{i:07d}'
            heapq.heappush(queue,(sha256(str(dest).encode()).digest(),src,i,stop,dest))
    def push_output(path,r):
        if r['open']:
            src=path.with_suffix('.bin')
            key=sha256(str(src.relative_to(DATA)).encode()).hexdigest()
            push(src,0,r['open'],stage/'parts'/key[:2]/key)
    for entry in todo:push(*entry)
    jobs_path = stage / 'workers.txt'
    if not jobs_path.exists():
        jobs_path.write_text(str(args.jobs) + '\n')
    with ThreadPoolExecutor(max_workers=16) as executor:
        while True:
            workers = int(jobs_path.read_text().strip())
            assert 1 <= workers <= 16
            if first and monotonic()-last_scan>=5:
                last_scan=monotonic()
                for path in sorted(set(first_dir.glob('part_*.json'))-seen_first):
                    r=read_record(path)
                    assert Path(r['source'])==forest/'root/part_000000.bin'
                    seen_first.add(path);n=r['stop']-r['first'];first-=n
                    records+=1;totals[0]+=r['nodes'];totals[1]+=n;totals[2]+=r['open']
                    start_nodes+=r['nodes'];push_output(path,r)
                assert first>=0
            if monotonic() - timer >= 30 or (not first and not queue and not live):
                state = dict(records=records, nodes=totals[0], inputs=totals[1],
                             pending_first=first, pending_continuation=totals[2],
                             first_nodes=start_nodes, workers=workers)
                atomic_json(stage / 'progress.json', state)
                print(json.dumps(state, separators=(',', ':')), flush=True)
                timer = monotonic()
            if not live and not queue and not first:
                return
            config=stage/'route.json'
            policy=json.loads(config.read_text()) if config.exists() else {}
            tag=policy.get('tag',args.tag);options=list(params)
            options[7]=policy.get('area',args.area);options[8]=policy.get('tolerance',args.tolerance)
            while queue and len(live)<workers and not (stage/'pause').exists():
                _,src,i,j,dest=heapq.heappop(queue)
                assert dest not in live and not dest.with_suffix('.json').exists()
                live[dest] = executor.submit(run_one, tag, src, i, j, dest,
                                             args.depth, args.cap, options)
            if not live and (stage/'pause').exists():return
            if live:
                done = wait(live.values(), timeout=15, return_when=FIRST_COMPLETED).done
                for dest in list(live):
                    if live[dest] in done:
                        r=live.pop(dest).result()
                        consumed=r['stop']-r['first']
                        records+=1;totals[0]+=r['nodes'];totals[1]+=consumed
                        totals[2]+=r['open']-consumed
                        push_output(dest.with_suffix('.json'),r)
            else:
                sleep(5)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('tag')
    p.add_argument('--stage', default='continuation')
    p.add_argument('--third',action='store_true')
    p.add_argument('--jobs', type=int, default=2)
    p.add_argument('--batch', type=int, default=8)
    p.add_argument('--depth', type=int, default=65)
    p.add_argument('--cap', type=int, default=18000)
    p.add_argument('--rounds', type=int, default=22)
    p.add_argument('--split', type=int, default=3)
    p.add_argument('--period', type=int, default=2)
    p.add_argument('--area', type=float, default=2.5)
    p.add_argument('--tolerance', type=float, default=.2)
    p.add_argument('--vertices', action='store_true')
    p.add_argument('--bank', type=int, choices=(0, 1, 2), default=0)
    args = p.parse_args()
    assert args.batch > 0 and args.cap >= 10 and args.depth >= 1
    finish(args)
