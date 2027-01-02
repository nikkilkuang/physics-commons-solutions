"""Match an absolute-minimum conclusion with its hypotheses and rooted terminal counts."""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction as Q
from hashlib import file_digest
from itertools import combinations
import json
from pathlib import Path

from flint import arb, ctx

DATA = Path(__file__).resolve().parent / 'data'
MARKED = DATA/'marked_tree'
PIVOT = DATA/'pivot_charts'


def load(path):
    return json.loads(path.read_text())


def digest(path):
    with path.open('rb') as f:
        return file_digest(f,'sha256').hexdigest()


def rational_root():
    with (PIVOT/'14_0_0_least/input.txt').open() as f:
        axes, products, *_ = map(int,next(f).split())
        lo,hi = [[Q.from_float(float(s)) for s in next(f).split()] for _ in range(2)]
        index = [tuple(map(int,next(f).split())) for _ in range(axes)]
        cuts = {}
        for _ in range(products):
            mask,t = next(f).split()
            cuts[int(mask)] = Q.from_float(float(t))
    assert index==list(combinations(range(5),2)) and len(lo)==len(hi)==15
    low,high,q=Q(151,128),Q(327,250),Q(39,32)
    for i,floor in enumerate((q,3*q/4,1,Q(3,4),Q(9,16))):
        assert 0<lo[i]<=floor<=hi[i]
    assert 3*hi[0]**2>=4*high**2 and hi[1]*q>=high**2
    assert hi[2]**3*low**2>=Q(4,3)**3 and 3*hi[3]**2*low**2>=4
    assert hi[4]*q>=1
    for j,(a,b) in enumerate(index,5):
        assert lo[j]==(0 if b==a+1 else -Q(1,2)) and hi[j]==Q(1,2)
    bounds={3:low**2,28:1/high**2,4:1,12:q/high**2}
    assert cuts.keys()==bounds.keys() and all(0<cuts[k]<=v for k,v in bounds.items())


def final(name):
    ctx.prec=160
    e3=name=='E3'
    d=MARKED/'third' if e3 else MARKED
    src=d/'continuation'
    conclusion=load(src/'global_conclusion_join.json')
    production=load(src/'census.json')
    required=load(MARKED/f'hypotheses_{name}.json')
    reflection=load(PIVOT/'reflection_conclusion.json')
    assert conclusion['replay_complete'] and conclusion['reflection']==reflection
    assert reflection['charts']==list(range(15)) and reflection['terminal_boxes']==282125213
    assert conclusion['mask']==(3 if e3 else 12) and conclusion['orientations']==2
    assert conclusion['root']=='ROOT/0' and conclusion['objective']==required['objective']==name
    assert production['terminal_unjoined']==0 and production['nodes']==conclusion['nodes']
    for key,val in required['antecedents'].items():
        assert digest(DATA/key)==val
    for f,field in [(src/'joined_records.json','records_sha256'),(d/'replay/final.json','replay_sha256')]:
        assert digest(f)==conclusion[field]
    anchors=load(MARKED/'comparison_anchors.json')['levels']
    separate=load(MARKED/'comparison_anchor_shells.json')['forms']
    ref='D5dual' if e3 else 'D5'
    opp='D5' if e3 else 'D5dual'
    level=Q(required['comparison_ceiling'])
    upper=arb(level.numerator)/level.denominator
    assert ref==required['reference']
    for v in (anchors[ref][name],separate[ref][name][0]):
        assert arb(v)<upper
    for v in (anchors[opp][name],separate[opp][name][0]):
        assert upper<arb(v)
    m=required['upper_second'];b=required['upper_third_at_minimum'];fourth,mirror=required['fourth_bounds']
    assert 12*m+Q(fourth,16)<b and mirror*Q(3,10)**4/24==Q(required['mirror_allowance'])
    rational_root()

    # Count terminal descendants backwards. A child may itself become a run input.
    # Strict increase of depth makes the bottom-up recursion finite.
    rows=[]
    for rel,expected in load(src/'joined_records.json'):
        path=MARKED/rel
        rec=load(path)
        assert digest(path)==expected and rec['params'][0]==conclusion['mask']
        assert rec['params'][3]==3  # Each actual branch splits one coordinate at its midpoint.
        for words in path.with_suffix('.tsv').read_text().splitlines():
            i,visits,depth,deepest,start,end,*counts=map(int,words.split())
            assert len(counts)==9 and counts[-1]==end-start
            assert not counts[0] and visits==2*sum(counts)-1 and depth<=deepest
            rows.append((depth,(rec['source'],i),str(path.with_suffix('.bin')),start,end,counts[:-1]))
    weights={}
    categories=Counter()
    for depth,key,target,start,end,counts in sorted(rows,reverse=True):
        leaves=sum(counts)
        for i in range(start,end):
            child_depth,child_leaves=weights.pop((target,i))
            assert child_depth>depth
            leaves+=child_leaves
        assert key not in weights
        weights[key]=depth,leaves
        categories.update({i:n for i,n in enumerate(counts)})
    terminal=weights[('ROOT',0)][1]
    assert weights=={('ROOT',0):(0,conclusion['terminal_boxes'])}
    assert dict(categories)=={int(k):v for k,v in conclusion['terminals'].items()}
    assert terminal==sum(categories.values())
    assert len(rows)==conclusion['retained']+1 and 2*terminal-1==conclusion['effective_nodes']
    result=dict(objective=name,reference=ref,nodes=conclusion['nodes'],terminal=terminal,
                root_inputs=len(rows),physical_orientations=conclusion['orientations'],
                comparison_sha256=digest(src/'global_conclusion_join.json'),
                hypotheses_sha256=digest(MARKED/f'hypotheses_{name}.json'),
                reflection_sha256=digest(PIVOT/'reflection_conclusion.json'))
    (src/'final_minimum_check.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result,flush=True)


if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('name',choices=['Wilson','E3'])
    final(p.parse_args().name)
