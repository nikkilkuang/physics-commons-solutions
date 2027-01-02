"""Render the distinct orbit values and all three-dimensional chart incidences."""
import json
from collections import defaultdict
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR
from itertools import combinations

from critical_three_cover import OUT, read, key
from stratum_orbits import read_points


def label(ref):
    if isinstance(ref[0],int):
        return ref[1] if ref[0]==0 else f"{'line' if ref[0]==1 else 'plane'} {ref[1]}, root {ref[2]}"
    return f"{ref[0]} {ref[1]}.{ref[2]}, {ref[3] or 'root'}.{ref[4]}"


def formatted(interval):
    def end(x,mode):
        return Decimal.from_float(float(x)).quantize(Decimal('.0000001'),rounding=mode)
    return f"[{end(interval[0],ROUND_FLOOR)}, {end(interval[1],ROUND_CEILING)}]"


def table(obj):
    data=json.loads((OUT/f'orbits_{obj}.json').read_text())
    audit=json.loads((OUT/f'audit_{obj}.json').read_text())
    assert audit['complete'] and not data['conflicts']
    pts={tuple(p['ref']):p for p in [*read_points(obj,False),*data['points']]}
    reps=sorted((tuple(t) for t in data['representatives']),key=lambda t:sum(pts[t]['value']))
    matches={t:t for t in reps}
    matches.update({tuple(m['target']):tuple(m['source']) for m in data['matches']})
    ordinals={t:i+1 for i,t in enumerate(reps)}
    byrep=defaultdict(set);bychart=defaultdict(list);boxes=defaultdict(list)
    for p in data['points']:
        ref=tuple(p['ref']);target=matches[ref];r=p['restricted']['index']
        byrep[target].add(r)
        center=[(a+b)/2 for a,b in zip(*p['box'])]
        bychart[ref[:3]].append((ordinals[target],r,center))
        boxes[ref[:3]].append(p['box'])
    for chart_boxes in boxes.values():
        for a,b in combinations(chart_boxes,2):
            assert any(x>y or z>w for x,y,z,w in zip(a[0],b[1],b[0],a[1]))
    rows=["| Orbit | Objective enclosure | Ambient negative index | Three-dimensional negative indices | Representative |",
          "|---:|---|---:|---|---|"]
    for ref in reps:
        p=pts[ref];ix=', '.join(map(str,sorted(byrep[ref]))) or '—'
        rows.append(f"| {ordinals[ref]} | {formatted(p['value'])} | {p['full']} | {ix} | {label(ref)} |")
    return rows,bychart,data['charts']


if __name__=='__main__':
    E,ce,charts=table('E3');W,cw,charts2=table('Wilson')
    keys=lambda r:(r['mode'],r['i'],r['j'])
    assert [keys(r) for r in charts]==[keys(r) for r in charts2]
    out=["# Critical orbits through fixed dimension three","",
         "Each objective has its own orbit numbering, ordered by increasing midpoint value. The interval endpoints in this table are rounded outward. The positive ambient index is fourteen minus the negative index. Each null index is zero. The three-dimensional column gives the set of restricted indices over all represented embeddings. A dash means that the orbit occurs only in the lower-dimensional census. [Proof](critical_three.md) · [Lower-dimensional incidences](planes.md)","",
         "## Third weight","",*E,"","## Wilson coefficient","",*W,"","## Occurrences on each chart","",
         "An entry gives the objective-specific orbit number, the restricted negative index in parentheses, and the midpoint parameter triple rounded to five places. The certified interval parameters and integral orbit maps are in the two data files. The same orbit can have several parameter triples on a chart. [Third-weight boxes](data/critical_three/orbits_E3.json) · [Wilson boxes](data/critical_three/orbits_Wilson.json)","",
         "| CARAT locus | Chart | Third weight | Wilson coefficient |","|---|---|---|---|"]
    for ch in charts:
        ref=keys(ch);name=read((OUT/key(*ref)).with_suffix('.json.gz'))['name']
        def column(b):
            return '<br>'.join(f"{i} ({j}) {' '.join(f'{x:.5f}' for x in p)}" for i,j,p in sorted(b[ref])) or '—'
        out.append(f"| {name} | {ref[0]} {ref[1]}.{ref[2]} | {column(ce)} | {column(cw)} |")
    (OUT.parents[1]/'critical_three_table.md').write_text('\n'.join(out)+'\n')
