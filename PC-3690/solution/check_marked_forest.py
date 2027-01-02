"""Verify the marked Wilson frontier files and join the actual parent ranges."""
import argparse
from collections import Counter, defaultdict
from hashlib import file_digest
import json
from pathlib import Path
import tarfile

import numpy as np

from pivot_chart import OUT


DATA = OUT.parent / 'marked_tree'
DOMAIN = OUT / '14_0_0_least'
BOX = np.dtype([('depth', '<i4'), ('lo', '<f8', (15,)), ('hi', '<f8', (15,))])
assert BOX.itemsize == 244


def digest(path):
    with path.open('rb') as fp:
        return file_digest(fp, 'sha256').hexdigest()


def source_build(tag):
    base = DATA / 'builds'
    meta = json.loads((base / (tag + '.json')).read_text())
    archive = base / (tag + '.tar.gz')
    assert digest(archive) == meta['archive_sha256']
    with tarfile.open(archive) as files:
        assert set(files.getnames()) == set(meta['files'])
        for name, h in meta['files'].items():
            assert file_digest(files.extractfile(name), 'sha256').hexdigest() == h
    exe = OUT.parents[2] / '.build' / 'marked_release' / tag / 'tree'
    assert digest(exe) == meta['original_executable']
    assert '-UNDEBUG' in meta['flags'] and '-ffp-contract=off' in meta['flags']
    return digest(base / (tag + '.json'))


def boxes(path):
    assert path.stat().st_size % BOX.itemsize == 0
    return np.fromfile(path, dtype=BOX)


def check(stage, complete, third=False):
    forest=stage.parent
    identity = json.loads((stage / 'input_identity.json').read_text())
    for name, given in identity['inputs'].items():
        assert digest(OUT.parent / name) == given
    assert len(identity['inputs']) == 5
    root_box = np.empty(1, dtype=BOX)
    with (DOMAIN / 'input.txt').open() as fp:
        next(fp)
        root_box[0] = (0, list(map(float, next(fp).split())), list(map(float, next(fp).split())))
    files = [*(forest / 'root').glob('*.json'), *(forest / 'first_sweep').glob('part_*.json'),
             *(stage / 'parts').rglob('part_*.json')]
    children = defaultdict(list)
    tags = {}
    for path in files:
        rec = json.loads(path.read_text())
        if rec['tag'] not in tags:
            tags[rec['tag']] = source_build(rec['tag'])
        children[rec['source']].append((rec['first'], rec['stop'], path, rec))
    assert len(children['ROOT']) == 1
    assert tags[children['ROOT'][0][3]['tag']] == identity['first_build']
    seen = set()
    marks, missing = [], []
    bins = Counter()
    leaves = np.zeros(9, dtype=np.int64)
    nparent = nodes = open_boxes = max_depth = 0
    queue = [('ROOT', root_box)]
    while queue:
        src, available = queue.pop()
        end = 0
        for first, stop, path, rec in sorted(children.get(src, ())):
            assert path not in seen and end <= first < stop <= len(available)
            seen.add(path)
            if end < first:
                missing.append((src, end, first))
            end = stop
            assert rec['params'][0] == (3 if third else 12) and rec['params'][2] == 1
            assert rec['depth'] >= 1 and rec['cap'] >= 10
            assert digest(path.with_suffix('.tsv')) == rec['report_sha256']
            assert digest(path.with_suffix('.bin')) == rec['frontier_sha256']
            info = np.loadtxt(path.with_suffix('.tsv'), dtype=np.int64, ndmin=2)
            assert info.shape == (stop - first, 15) and np.all(info >= 0)
            assert np.array_equal(info[:, 0], np.arange(first, stop))
            assert np.array_equal(info[:, 2], available['depth'][first:stop])
            assert np.all(info[:, 2] <= info[:, 3]) and np.all(info[:, 3] <= info[:, 2] + rec['depth'])
            assert info[0, 4] == 0 and np.array_equal(info[1:, 4], info[:-1, 5])
            assert np.array_equal(info[:, 5] - info[:, 4], info[:, -1])
            assert np.array_equal(info[:, 1], 2 * info[:, 6:].sum(axis=1) - 1)
            assert rec['nodes'] == int(info[:, 1].sum()) and rec['maxlevel'] == int(info[:, 3].max())
            assert rec['roots_complete'] == int(np.count_nonzero(info[:, -1] == 0))
            output = boxes(path.with_suffix('.bin'))
            assert len(output) == info[-1, 5] == rec['open']
            assert np.isfinite(output['lo']).all() and np.isfinite(output['hi']).all()
            assert np.all(output['lo'] <= output['hi'])
            for i, _, level, deep, lo, hi, *_ in info:
                subset = output[lo:hi]
                assert np.all(subset['depth'] > level) and np.all(subset['depth'] <= deep)
                assert np.all(subset['lo'] >= available['lo'][i]) and np.all(subset['hi'] <= available['hi'][i])
            if len(output):
                queue.append((str(path.with_suffix('.bin')), output))
            nparent += len(info)
            nodes += rec['nodes']
            open_boxes += len(output)
            max_depth = max(max_depth, rec['maxlevel'])
            bins[rec['tag']] += 1
            leaves += info[:, 6:].sum(axis=0)
            marks.append((str(path.relative_to(DATA)), digest(path)))
        if end < len(available):
            missing.append((src, end, len(available)))
    assert len(seen) == len(files)
    gap_count = sum(end - start for _, start, end in missing)
    assert nparent + gap_count == 1 + open_boxes
    assert nodes == sum(2 * leaves) - nparent
    if complete:
        assert gap_count == 0, (gap_count, 'unjoined input boxes')
    result = dict(records=len(marks), builds=dict(bins), executables=tags, consumed_inputs=nparent,
                  nodes=nodes, retained_boxes=open_boxes, terminal_unjoined=gap_count, depth=max_depth,
                  leaf_counts=leaves.tolist())
    if complete:
        (stage / 'joined_records.json').write_text(json.dumps(sorted(marks)) + '\n')
    (stage / ('census.json' if complete else 'interim_census.json')).write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, separators=(',', ':')))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--stage', default='continuation')
    p.add_argument('--require', action='store_true')
    p.add_argument('--third',action='store_true')
    a = p.parse_args()
    check((DATA/'third' if a.third else DATA)/a.stage, a.require, a.third)
