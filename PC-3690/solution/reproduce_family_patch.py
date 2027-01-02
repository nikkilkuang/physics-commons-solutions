"""Recompute a selected four-dimensional patch in a separate output directory."""
from argparse import ArgumentParser
from pathlib import Path

import screen_hermitian_patches as screening
from critical_three_cover import read
from hermitian_model_cover import run

parser=ArgumentParser()
parser.add_argument('sample',type=Path)
parser.add_argument('destination',type=Path)
a=parser.parse_args()
doc=read(a.sample)
i,j,head=doc['i'],doc['j'],doc['head']
low,high=doc['box']
folder=a.sample.parent.parent.name
assert folder in ('models','bernstein')
original=doc['models'][0] if doc['models'] else {}
if original.get('outer')==[9.,4.5]:
    screening.OUT=a.destination.resolve()
    inner=original['inner']
    screening.screen((i,j,head,low,high,doc['n'],*inner,4,False))
else:
    # Nine-node initial interpolants on this family invoked the extra root pass.
    opts=['fine-roots'] if doc['n']==9 else []
    run((i,j,head,low,high,doc['n'],a.destination.resolve()/folder,True,18000,
         doc.get('packet_policy','sparse'),doc['basis'],*opts))
target=a.destination/folder/a.sample.parent.name/a.sample.name
fresh=read(target)
assert fresh['box']==doc['box'] and not fresh['tally'].get('open',0)
print(fresh['i'],fresh['j'],fresh['head'],fresh['nodes'],fresh['tally'])
