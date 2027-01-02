"""Add integral D witnesses found at saved reflection-chart boxes and recheck the input."""
import argparse
import json
from pathlib import Path
import shutil

from flint import ctx
import numpy as np

from check_pivot_inputs import audit, center
from check_rational_pivot import audit as physical_audit
from pivot_chart import OUT, add_centers, base, metric_proxy, real_coeff
from pivot_fronts import inputs


def prepare(chart, bank, budget, tag):
    source = OUT / f'10_0_{chart}_all_{bank}'
    original = OUT / f'10_0_{chart}_all_cert'
    target = OUT / f'10_0_{chart}_all_{tag}'
    assert not target.exists(), target
    ctx.prec = 160
    model = base(10, 0, chart)
    saved = json.loads((source/'centers.json').read_text())
    rows = {(r['dual'], tuple(np.array(r['raw'], np.int64).flat)): r for r in saved}
    before = len(rows)
    rng = np.random.default_rng(369057+chart)
    choices = []
    for directory in ['fronts_300', 'rational_300', 'vertices_300', 'fixed_300']:
        for record in sorted((original/directory).glob('*.json')):
            meta = json.loads(record.read_text())
            if isinstance(meta, dict) and meta.get('open',0) and 'command' in meta:
                choices.append((record.with_suffix('.bin'), meta['open']))
    assert choices
    paths = []
    for j in range(budget):
        i = int(rng.integers(len(choices)))
        path, n = choices[i]
        k = int(rng.integers(n))
        if j < len(choices):
            path, n = choices[j]
            k = n//2
        paths.append((path, k))
    for base_path in (source, original):
        found = base_path/'retained_gap_samples.json'
        if found.exists():
            for r in json.loads(found.read_text())['rows']:
                add_centers(rows, metric_proxy(model,np.asarray(r['mid'])), True)
    for path,k in paths:
        with path.open('rb') as fp:
            fp.seek(k*176)
            box=np.fromfile(fp,dtype='<f8',count=22).reshape(2,11)
        add_centers(rows, metric_proxy(model,box.mean(axis=0)), True)
    target.mkdir()
    for name in ('charges.npz', 'physical_charges.txt', 'packets.json', 'packets.txt', 'support_points.npy'):
        (target/name).hardlink_to(source/name)
    lines = (source/'input.txt').read_text().splitlines()
    header = list(map(int,lines[0].split()))
    assert header[-2:] == [before, 0]
    header[-2] = len(rows)
    lines[0] = ' '.join(map(str,header))
    for r in list(rows.values())[before:]:
        T = real_coeff(model, r)
        T = (T+T.transpose(0,2,1))/2
        for part in T:
            part.flat[::6] += 1.e-9*(1+np.max(abs(part)))
        center(r, T, model)
        lines.append(' '.join(format(x,'.17g') for x in T.flat))
    (target/'input.txt').write_text('\n'.join(lines)+'\n')
    (target/'centers.json').write_text(json.dumps(list(rows.values()))+'\n')
    meta=json.loads((source/'domain.json').read_text())
    meta['centers']=len(rows)
    (target/'domain.json').write_text(json.dumps(meta)+'\n')
    (target/'center_search.json').write_text(json.dumps(dict(source=source.name,initial=before,
        total=len(rows),samples=[(str(f.relative_to(OUT)),i) for f,i in paths]))+'\n')
    audit(target)
    physical_audit(target)
    inputs(target,300)
    print(chart,before,len(rows),budget,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('chart',type=int)
    p.add_argument('bank')
    p.add_argument('--samples',type=int,default=650)
    p.add_argument('--tag',default='center300')
    a=p.parse_args()
    prepare(a.chart,a.bank,a.samples,a.tag)
