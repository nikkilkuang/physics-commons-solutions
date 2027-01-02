"""Join a complete shortest-line atlas cutoff with its independently checked faces."""
import argparse
from collections import Counter
from pathlib import Path
import json

BASE=Path(__file__).resolve().parent/'data'/'minimal_faces'


def collect(low):
    atlas=json.loads((BASE/f'atlas_check_{low}.json').read_text())
    assert atlas['minimum']==low
    sections_a4=[]
    if atlas['deficient']:
        from check_a4_section import verify
        # Rebuild the integral section identifications and the trace inequality.
        a4=verify()
        assert [(r['type'],r['mask'],10,4) for r in a4['deficient_sections']]==[
            tuple(row) for row in atlas['deficient']]
        assert len(set(tuple(row) for row in atlas['deficient']))==len(atlas['deficient'])
        sections_a4=atlas['deficient']
    ids=atlas['sections']
    assert len(set(ids))==len(ids)
    counts=Counter()
    sections=[]
    for i in ids:
        f=f'{i:03d}.json'
        sim=json.loads((BASE/'covers'/f).read_text())
        chk=json.loads((BASE/'checked'/f).read_text())
        assert sim['section']==chk['section']==i
        assert sim['lines']==chk['lines']>=low
        assert sim['open']==0 and sim['nodes']==chk['nodes']
        assert sim['counts']==chk['leaves']
        assert chk['least_normalized_margin'] is None or chk['least_normalized_margin']>0
        assert bool(sim['whole']) or len(sim['trees'])==len(sim['simplices'])==chk['simplices']
        counts.update(chk['leaves']);counts['nodes']+=chk['nodes'];counts['simplices']+=chk['simplices']
        sections.append(chk)
    z=dict(cutoff=low,atlas=atlas['faces'],representatives=atlas['counts'],individual_sections=sections,totals=dict(counts))
    if sections_a4:
        z['rank_four_A4_sections']=sections_a4
    dest=BASE/f'census_{low}.json'
    dest.write_text(json.dumps(z,indent=2)+'\n')
    print('threshold',low,'sections',ids,'counts',dict(counts))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--low',type=int,default=12)
    collect(p.parse_args().low)
