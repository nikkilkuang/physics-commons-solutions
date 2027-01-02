"""Bind the two scalar tables, centers, reference levels and marked root to the final input files."""
from hashlib import file_digest,sha256
import json
from pathlib import Path
import tarfile

import numpy as np
from flint import arb,ctx

from audit_convex_heat import audit as heat_audit
from check_marked_centers import audit as center_audit
from check_marked_pivot import audit_root
from check_pivot_inputs import check_charge_packet,check_table
from check_pooled_labels import check as check_pool
from check_rational_pivot import audit as check_columns
from check_reflection_coordinates import integral_pairs,scalar
from embed_convex_heat import generate
from pivot_chart import OUT as P,base

DATA=P.parent
M=DATA/'marked_tree'
ROOT=P/'14_0_0_least'


def load(f):
    return json.loads(f.read_text())


def digest(f):
    with f.open('rb') as h:return file_digest(h,'sha256').hexdigest()


def run():
    ctx.prec=180
    identities=[load(d/'continuation/input_identity.json')['inputs'] for d in (M,M/'third')]
    assert identities[0]==identities[1]
    files={DATA/k:v for k,v in identities[0].items()}
    assert set(files)=={ROOT/'input.txt',ROOT/'physical_charges.txt',ROOT/'packets.txt',P/'aux_centers.bin',P/'tangent_table.txt'}
    heat=M/'convex_heat/table7'
    for f in [heat/'base.txt',heat/'table.txt',heat/'sources.json',ROOT/'charges.npz',ROOT/'centers.json']:
        files[f]=digest(f)
    for src in load(heat/'sources.json'):
        f=heat.parent/src;files[f]=digest(f)
    assert all(digest(f)==a for f,a in files.items())
    site=base(14,0,0)
    audit=audit_root(ROOT,site)
    templates,rows=check_charge_packet(ROOT,site,[np.eye(5,dtype=np.int64)]*2,[1,1])
    old=load(ROOT/'marked_input_audit.json')
    assert all(audit[k]==old[k] for k in audit)
    assert (templates,rows)==(old['templates'],old['charge_rows'])
    assert check_columns(ROOT)==old['physical'];check_pool()
    center_audit();ctr=load(ROOT/'auxiliary_audit.json')
    reflect=load(P/'radius300_input_checks/reflection_transfer.json')
    assert integral_pairs()==reflect['involutions'] and scalar()==reflect['scalar']
    print('root',audit,'packets',templates,rows,'auxiliary centers',ctr['total'],flush=True)
    original=check_table()
    print('original scalar table',original,flush=True)
    header=generate(heat).encode()
    with tarfile.open(M/'builds/convex7.tar.gz') as archive:
        found=[n for n in archive.getnames() if archive.extractfile(n).read()==header]
    assert len(found)==1
    assert sha256(header).hexdigest()==reflect['scalar']['header_sha256']
    ctx.prec=177
    heat_audit(heat)
    ht=load(heat/'independent.json')
    assert [(v['objective'],v['slot']) for v in ht]==[(n,k) for n in ('E3','Wilson') for k in range(4)]
    assert all(min(v['integer_slack'])>=0 and len(v['tests'])==3 for v in ht)
    levels=load(M/'comparison_anchors.json')['levels']
    assert arb(levels['D5']['Wilson'])<arb('26.231529092')
    assert arb(levels['D5dual']['E3'])<arb('68.831070127')
    assert all(digest(f)==a for f,a in files.items())
    out=dict(inputs={str(f.relative_to(DATA)):a for f,a in files.items()},root=audit,templates=templates,
             physical_rows=rows,auxiliary_centers=ctr['total'],ordinary_tangents=original['directed_tangents'],
             convex_tangents=sum(v['knots'] for v in ht),heat_header=sha256(header).hexdigest(),
             reflections=reflect['involutions'],anchors=digest(M/'comparison_anchors.json'))
    (M/'comparison_inputs.json').write_text(json.dumps(out,indent=2)+'\n')
    print('completed',out['ordinary_tangents'],out['convex_tangents'],out['reflections'],flush=True)


if __name__=='__main__':run()
