"""Regenerate the small-degree action comparisons for the two-block tree proof."""
import importlib.util
import re
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DEGREES = (2, 3, 4, 5, 7, 10, 11, 13, 15, 23)
SMALL = ROOT / 'solution/small_degree'
spec = importlib.util.spec_from_file_location('small_degree_verifier', SMALL / 'verify.py')
catalogue = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalogue)


def two_transitive(generators, n):
    queue = [(0, 1)]
    seen = set(queue)
    for a, b in queue:
        for s in generators:
            pair = (s[a], s[b])
            if pair not in seen:
                seen.add(pair)
                queue.append(pair)
    return len(queue) == n * (n-1)


def cycle_and_cost(generators, n, order):
    # Work directly in the permutations, independently of GAP class functions.
    identity = bytes(range(n))
    seen = {identity}
    queue = [identity]
    tables = [bytes.maketrans(identity, s) for s in generators]
    full_cycle = False
    costs = set()
    for p in queue:
        for s in tables:
            q = p.translate(s)
            if q not in seen:
                seen.add(q)
                queue.append(q)
        v = p[0]
        length = 1
        while v:
            v = p[v]
            length += 1
        full_cycle |= length == n
        if p != identity and all(p[p[i]] == i for i in range(n)):
            costs.add(sum(i != x for i, x in enumerate(p)) // 2)
    assert len(seen) == order
    return full_cycle, sorted(costs)


def run():
    with TemporaryDirectory(dir=ROOT) as folder:
        work = Path(folder)
        gap = catalogue.gap_command()
        degrees = '[' + ','.join(map(str, DEGREES)) + ']'
        script = f'DEGREES:={degrees};OUTDIR:=".";Read("{SMALL}/export.g");'
        catalogue.execute([*gap, '-A', '-q', '-c', script], work)
        catalogue.compile_at(work)
        exceptional = {(11,660), (11,7920), (23,10200960)}
        gap_check = catalogue.execute([*gap, '-A', '-q', HERE / 'cases.g'], work)
        gap_rows = {}
        for line in gap_check.splitlines():
            match = re.fullmatch(r'small (\d+) (\d+) (true|false) \[ ([0-9, ]+) \]', line)
            if match:
                n, i, flag, costs = match.groups()
                gap_rows[int(n),int(i)] = (flag == 'true', [int(x) for x in costs.split(',')])
        matched = {}
        for n in DEGREES:
            file = work / f'degree-{n}.txt'
            sizes, models = catalogue.natural_models(file, n)
            for degree, size in sorted(exceptional):
                if degree != n:
                    continue
                ids = [i for i in sizes if sizes[i] == size]
                assert len(ids)==1 and two_transitive(models[ids[0]], n)
                assert f'exceptional {n} {ids[0]} {size} rank 2' in gap_check
            families = []
            for name in ('actions','fixed_word'):
                path = work / f'{name}-{n}.txt'
                catalogue.execute([work/name, file, path, '1', str(len(sizes))], work)
                rows = {i: {catalogue.canonical(a) for a in actions}
                        for i, order, actions in catalogue.read_matches(path,n)
                        if two_transitive(actions[0], n)}
                families.append(rows)
            assert families[0] == families[1]
            for i, actions in sorted(families[0].items()):
                numerical = cycle_and_cost(models[i],n,sizes[i])
                assert numerical == gap_rows[n,i]
                matched[n,i] = len(actions)
                print('degree',n,'model',i,'order',sizes[i],'actions',len(actions),
                      'full cycle',numerical[0],'involution costs',numerical[1],flush=True)
        assert matched == {(7,5):2, (11,5):2, (13,7):2, (15,47):2, (15,72):2}
        assert set(gap_rows) == set(matched)
        print('All listed exceptional primitive actions have rank two.')
        print('The two action lists and the independently computed cycle tests agree.')


if __name__ == '__main__':
    run()
