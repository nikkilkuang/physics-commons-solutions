"""Replay the two catalogue censuses and the necessary plane tests in degrees 32 through 47."""
from argparse import ArgumentParser
from collections import Counter, deque
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations
from pathlib import Path
from shutil import which
from subprocess import run
from tempfile import TemporaryDirectory
import os
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SEARCH = ROOT / 'search'
WORK = SEARCH / 'mirror_range'
MIXED = SEARCH / 'thirty_two_gluings'
sys.path.insert(0, str(WORK))
from screen import COUNTS, catalogue, records
from priority import order_blocks
from run_catalogue import CHUNK, TOTAL, partition
from geometry_export import maps
from proper import residual
from block_characters import pair_orbits


def command(args, **kw):
    return run(list(map(str, args)), cwd=ROOT, check=True, capture_output=True, **kw)


def compile_cpp(source, dest, degree=None):
    cc = which('c++')
    compiler = [cc] if cc else [ROOT / '.software/zigstore/ziglang/zig', 'c++']
    flags = [] if degree is None else [f'-DTRANSITIVE_DEGREE={degree}']
    env = os.environ.copy()
    env.update(ZIG_GLOBAL_CACHE_DIR=str(ROOT / '.software/zigcache'),
               ZIG_LOCAL_CACHE_DIR=str(ROOT / '.software/zig-local'))
    command([*compiler, '-std=c++17', '-O3', '-UNDEBUG', *flags, source, '-o', dest], env=env)


def new_ranges(n):
    if n == 32:
        for first, count in sorted(order_blocks().items()):
            path = partition(first, min(TOTAL, first + CHUNK - 1))
            rows = []
            for line in path.open('rb'):
                order = int(line.split(b' ', 3)[2])
                if order & (order - 1):
                    rows.append(line)
            assert len(rows) == count
            prefix = MIXED / 'mixed-order'
            yield rows, prefix / f'mates-{first:07d}.txt', prefix / f'partition-{first:07d}.txt'
        return
    with (SEARCH / 'small_degree' / f'degree-{n}.txt').open('rb') as data:
        for (path, counts), first in zip(catalogue(n), range(1, COUNTS[n]+1, 300), strict=True):
            rows = [next(data) for _ in range(min(300, COUNTS[n]+1-first))]
            assert sum(counts.values()) == len(rows)
            yield rows, path, WORK / 'audit' / f'{n}-{first}.txt'
        assert data.readline() == b''


def verify_actions(n, row, actions):
    degree, _, _, k, *raw = map(int, row.split())
    assert degree == n and len(raw) == n*k
    source = [bytes(raw[j*n:(j+1)*n]) for j in range(k)]
    assert actions[0] == source or maps(source, actions[0])
    root_rank = len(pair_orbits(source, source))
    for a in actions:
        assert len(a) == k and all(sorted(g) == list(range(n)) for g in a)
        reached = {0}
        q = deque([0])
        while q:
            x = q.popleft()
            for p in a:
                if p[x] not in reached:
                    q.append(p[x])
                    reached.add(p[x])
        assert len(reached) == n
        assert root_rank + len(pair_orbits(a, a)) == 2*len(pair_orbits(source, a))
    assert all(not maps(a, b) for a, b in combinations(actions, 2))


def check_batch(args):
    n, rows, primary, second, temp = args
    inputs = {int(s.split(b' ', 2)[1]): s for s in rows}
    assert len(inputs) == len(rows)
    sizes = dict.fromkeys(inputs, 1)
    for degree, i, order, actions in records(primary):
        assert degree == n and sizes[i] == 1 and len(actions) >= 2
        assert int(inputs[i].split(b' ', 3)[2]) == order
        sizes[i] = len(actions)
        if len(actions) >= 3:
            verify_actions(n, inputs[i], actions)
    stored = dict(tuple(map(int, s.split())) for s in second.read_bytes().splitlines())
    assert stored == sizes
    if temp is not None:
        blob = b''.join(rows)
        out = temp / f'{n}-{min(inputs)}.txt'
        command([temp / 'product', '/dev/stdin', out], input=blob)
        fresh = dict.fromkeys(inputs, 1)
        for degree, i, _, a in records(out):
            assert degree == n and fresh[i] == 1
            fresh[i] = len(a)
        p = command([temp / f'partition-{n}', '/dev/stdin'], input=blob)
        rank = dict(tuple(map(int, s.split())) for s in p.stdout.splitlines())
        assert fresh == rank == sizes
    return Counter(sizes.values())


def main(jobs, full):
    degrees = [32, *[n for n in range(33, 48) if n != 40]]
    with TemporaryDirectory(dir=WORK) as directory:
        temp = Path(directory)
        if full:
            compile_cpp(SEARCH/'forty_gluings/fast_mates.cpp', temp/'product')
        for n in degrees:
            if full:
                compile_cpp(SEARCH/'forty_gluings/partition_audit.cpp', temp/f'partition-{n}', n)
            with ThreadPoolExecutor(jobs) as pool:
                data = ((n, *batch, temp if full else None) for batch in new_ranges(n))
                counts = sum(pool.map(check_batch, data), Counter())
            assert sum(counts.values()) == (63789 if n == 32 else COUNTS[n])
            print(n, 'per-model agreement', sorted(counts.items()), flush=True)
        compile_cpp(WORK/'cut_search.cpp', WORK/'cut_search')
        for name in ('solver.py', 'cut_inputs.py'):
            print(command([sys.executable, WORK/name, jobs]).stdout.decode(), end='', flush=True)
        count = 0
        for n, i, order, actions in residual():
            decision = (WORK/'maximals'/f'solver-{n}-{i}.txt').read_text().splitlines()
            assert len(decision) == len(list(combinations(actions, 3)))
            assert all(' unsat ' in s and ' models 0 candidate None' in s for s in decision)
            count += len(decision)
        assert count == 75
        out = command([sys.executable, WORK/'finish.py']).stdout
        assert out == (WORK/'decisions.txt').read_bytes()
        print(*out.decode().splitlines()[-2:], sep='\n')
        print('75 solver decisions without angular pruning; all direct searches had zero ends')


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--jobs', type=int, default=6)
    parser.add_argument('--full', action='store_true')
    options = parser.parse_args()
    main(options.jobs, options.full)
