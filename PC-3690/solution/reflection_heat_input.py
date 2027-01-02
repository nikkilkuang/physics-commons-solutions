"""Select the reviewed convex scalar table in the unstrengthened reflection comparison."""
from functools import lru_cache
from hashlib import sha256
import json
import os
from pathlib import Path
import tarfile

from flint import arb,ctx

from ambient import bounds
from embed_convex_heat import generate
from pivot_chart import OUT


TABLE=OUT.parent/'marked_tree/convex_heat/table7'
MANIFEST=OUT.parent/'marked_tree/builds/convex7.json'


@lru_cache(1)
def checked_constants():
    m=json.loads(MANIFEST.read_text())
    header=generate(TABLE).encode()
    assert sha256(header).hexdigest()==m['files']['pivot_heat_table7.hpp']
    with tarfile.open(MANIFEST.with_suffix('.tar.gz')) as a:
        assert a.extractfile('pivot_heat_table7.hpp').read()==header
    return list(map(float,(TABLE/'base.txt').read_text().split()))


def create():
    ctx.prec=176
    src=OUT/'10_0_13_all_center300';dest=OUT/'10_0_13_all_heatonly300'
    dest.mkdir(exist_ok=True);tube=dest/'tube_300';tube.mkdir(exist_ok=True)
    for name in ('centers.json','charges.npz','domain.json','input.txt','packets.json',
                 'packets.txt','physical_charges.txt','support_points.npy'):
        if not (dest/name).exists():os.link(src/name,dest/name)
    # The input audit tools write to the proof directory, so keep their outputs separate.
    for name in ('input_audit.json','physical_audit.json'):
        if not (dest/name).exists():
            doc=json.loads((src/name).read_text())
            if 'folder' in doc:doc['folder']=dest.name
            (dest/name).write_text(json.dumps(doc)+'\n')
    if not (tube/'input.txt').exists():os.link(src/'tube_300/input.txt',tube/'input.txt')
    old=(src/'packets.txt').read_text().splitlines();n=old[0].split()[0]
    floor=[bounds(arb(x)-m*(arb(3)/10)**4/24)[0] for x,m in zip(checked_constants(),(399,149))]
    old[0]=' '.join([n,*[format(x,'.17g') for x in floor]])
    result='\n'.join(old)+'\n'
    if (tube/'packets.txt').exists():assert (tube/'packets.txt').read_text()==result
    else:(tube/'packets.txt').write_text(result)
    z=dict(source=src.name,table=str((TABLE/'table.txt').resolve()),base=checked_constants(),
           header=sha256(generate(TABLE).encode()).hexdigest())
    target=dest/'reflection_heat.json'
    if target.exists():assert json.loads(target.read_text())==z
    else:target.write_text(json.dumps(z)+'\n')
    return dest


def verify_table(inp,table):
    folder=Path(inp).resolve().parent
    if folder.name.startswith('tube_'):folder=folder.parent
    doc=folder/'reflection_heat.json'
    if not doc.exists():assert Path(table).resolve()==OUT/'tangent_table.txt';return
    z=json.loads(doc.read_text())
    assert Path(z['table']).resolve()==Path(table).resolve()==(TABLE/'table.txt').resolve()
    assert z['base']==checked_constants() and z['header']==sha256(generate(TABLE).encode()).hexdigest()


if __name__=='__main__':print(create())
