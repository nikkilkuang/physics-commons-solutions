"""Regenerate all simple subquartic graphs by edge addition, using only standard Python."""
from argparse import ArgumentParser
from collections import Counter
import gzip
import json
from pathlib import Path

from finite_reference import DATA, INNER, analyze, comparator, decode, strict_disk
from size17_reference import ordinary


def relabeled(rows, order):
    return tuple(sum(((rows[v] >> w) & 1) << i for i,w in enumerate(order)) for v in order)


def refine(rows, cells):
    while True:
        masks = [sum(1 << v for v in cell) for cell in cells]
        result = []
        for cell in cells:
            groups = {}
            for v in cell:
                signature = tuple((rows[v] & mask).bit_count() for mask in masks)
                groups.setdefault(signature, []).append(v)
            result.extend(groups[key] for key in sorted(groups))
        if len(result) == len(cells):
            return result
        cells = result


def canonical(rows):
    def visit(cells):
        cells = refine(rows,cells)
        options = [(len(cell),i) for i,cell in enumerate(cells) if len(cell)>1]
        if not options:
            return relabeled(rows, [cell[0] for cell in cells])
        _,i = min(options)
        cell = cells[i]
        trials = []
        tried = []
        for v in cell:
            # Vertices interchangeable by their transposition give identical subtrees.
            if any((rows[v]^rows[w]) & ~((1<<v)|(1<<w)) == 0 for w in tried):
                continue
            tried.append(v)
            rest = [w for w in cell if w != v]
            trials.append(visit(cells[:i] + [[v],rest] + cells[i+1:]))
        return min(trials)
    return visit([list(range(len(rows)))])


def graph6(rows):
    n = len(rows)
    bits = [int(rows[j] >> i & 1) for j in range(n) for i in range(j)]
    bits += [0]*(-len(bits)%6)
    blocks = [sum(bit << (5-k) for k,bit in enumerate(bits[i:i+6])) for i in range(0,len(bits),6)]
    return ''.join(chr(63+x) for x in [n,*blocks])


def successors(rows):
    n = len(rows)
    available = [i for i in range(n) if rows[i].bit_count()<4]
    for j,v in enumerate(available):
        for w in available[:j]:
            if rows[v] >> w & 1:
                continue
            adj = list(rows)
            adj[v] |= 1 << w
            adj[w] |= 1 << v
            yield tuple(adj)


def run(n, out):
    if not 1<=n<=10:
        raise ValueError('Supported small orders are 1 through 10.')
    expected=json.loads((DATA/'own-census'/f'{n:02d}.json').read_bytes())
    benchmark=comparator()
    layer={(0,)*n}
    by_edges={}
    cases=[]
    output=out/f'order-{n:02d}.jsonl.gz'
    temporary=output.with_suffix('.part')
    out.mkdir(parents=True,exist_ok=True)
    with gzip.open(temporary,'wt',encoding='ascii',compresslevel=6) as archive:
        m=0
        while layer:
            by_edges[str(m)]=len(layer)
            nxt=set()
            for graph in sorted(layer):
                full,copies,_=analyze(graph,benchmark)
                assert ordinary(graph)==full
                tests=tuple(strict_disk(full,*circle) for circle in INNER)
                assert tests==(not copies,not copies)
                word=graph6(graph)
                if copies:
                    cases.append([word, list(full)])
                archive.write(json.dumps([word,full],separators=(',',':'))+'\n')
                for h in successors(graph):
                    nxt.add(canonical(h))
            layer=nxt
            m+=1
    assert by_edges==expected['by_edges'] and sum(by_edges.values())==expected['count']
    assert sorted(v[1] for v in cases)==sorted(v['coeff'] for v in expected['exceptions'])
    temporary.replace(output)
    info=dict(order=n,count=sum(by_edges.values()),by_edges=by_edges,biclique_cases=cases)
    (out/f'order-{n:02d}.json').write_text(json.dumps(info,indent=2)+'\n')
    print(n,info['count'],len(cases),flush=True)


def audit(n, out):
    expected=json.loads((DATA/'own-census'/f'{n:02d}.json').read_bytes())
    recorded=json.loads((out/f'order-{n:02d}.json').read_bytes())
    counts=Counter()
    seen=set()
    cases=[]
    benchmark=comparator()
    with gzip.open(out/f'order-{n:02d}.jsonl.gz','rt',encoding='ascii') as archive:
        for line in archive:
            word, coeff=json.loads(line)
            graph=decode(word)
            assert len(graph)==n and all(v.bit_count()<=4 for v in graph)
            assert canonical(graph)==graph and word not in seen
            seen.add(word)
            counts[str(sum(v.bit_count() for v in graph)//2)]+=1
            polynomial=tuple(coeff)
            full,copies,_=analyze(graph,benchmark)
            assert ordinary(graph)==full==polynomial
            assert tuple(strict_disk(full,*circle) for circle in INNER)==(not copies,not copies)
            if copies:
                cases.append([word,coeff])
    assert dict(counts)==expected['by_edges']==recorded['by_edges']
    assert len(seen)==expected['count']==recorded['count']
    assert cases==recorded['biclique_cases']
    assert sorted(v[1] for v in cases)==sorted(v['coeff'] for v in expected['exceptions'])
    print('audit',n,len(seen),len(cases),flush=True)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('orders',type=int,nargs='+')
    parser.add_argument('--out',type=Path,required=True)
    parser.add_argument('--audit',action='store_true')
    a=parser.parse_args()
    if not __debug__:
        parser.error('Run with assertions enabled.')
    for n in a.orders:
        (audit if a.audit else run)(n,a.out)
