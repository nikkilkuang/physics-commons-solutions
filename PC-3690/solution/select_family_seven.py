"""Join independent four-dimensional patch proofs and replay all exceptional exits."""
from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import json
import os
from pathlib import Path
from time import sleep

import audit_hermitian_join as audit
import check_family_leaves as leaves
import check_hermitian_local as local
from check_family_ambient import check_source
from critical_three_cover import read

BASE = local.OUT
DEST = BASE/'selected_7'


def link(source, target):
    target.parent.mkdir(exist_ok=True,parents=True)
    if not target.exists():
        os.link(source,target)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def inspect(path, ambient):
    if ambient:
        witness = check_source(path,DEST)
        output = DEST/'ambient'/path.relative_to(DEST).with_suffix('').with_suffix('.json')
        output.parent.mkdir(exist_ok=True,parents=True)
        output.write_text(json.dumps(witness,separators=(',',':'))+'\n')
        return len(witness)
    leaves.OUT=DEST
    leaves.CACHE=DEST/'exceptional'
    return leaves.check(path)[1]


def ready(family, workers, follow):
    assert family==7
    DEST.mkdir(exist_ok=True)
    remaining = []
    for f in sorted(BASE.glob('chart_07_*.json.gz')):
        chart = f.name.split('.')[0]
        link(f,DEST/f.name)
        for folder in ('domain_audit','physical_audit'):
            rel=Path(folder)/(chart+'.json')
            link(BASE/rel,DEST/rel)
        for head,kind,*_ in read(f)['rows']:
            if kind=='patch':
                for mode in ('models','bernstein'):
                    remaining.append(Path(mode)/chart/((head or 'root')+'.json.gz'))
    assert len(remaining)==5324
    chosen={}
    work={}
    saved={}
    with ProcessPoolExecutor(workers) as pool:
        while remaining or work:
            waiting=[]
            for rel in remaining:
                target=DEST/rel
                opts=[]
                for source in (BASE/'fine_roots'/rel,BASE/rel):
                    if source.is_file():
                        doc=read(source)
                        if not doc['tally'].get('open',0):
                            opts.append((source,doc))
                if target.is_file():
                    opts=[(s,d) for s,d in opts if digest(s)==digest(target)]
                if not opts:
                    waiting.append(rel)
                    continue
                source,doc=opts[0]
                cache=Path('exceptional')/rel.with_suffix('').with_suffix('.json')
                n=doc['tally'].get('saddle',0)+doc['tally'].get('mirror',0)
                valid_cache=(BASE/cache).is_file() and json.loads((BASE/cache).read_text())['sha256']==digest(source)
                if n>60 and not valid_cache and source==BASE/rel and not target.is_file():
                    # Leave a long traversal available while the tighter root calculation is in flight.
                    waiting.append(rel)
                    continue
                link(source,target)
                assert digest(source)==digest(target)
                chosen[str(rel)]=[str(source.relative_to(BASE)),digest(target)]
                if n:
                    if valid_cache:
                        link(BASE/cache,DEST/cache)
                    if not (DEST/cache).is_file():
                        work[pool.submit(inspect,target,False)]=(rel,'restricted',n)
                k=doc['tally'].get('ambient',0)
                if k:
                    out=DEST/'ambient'/rel.with_suffix('').with_suffix('.json')
                    if not out.is_file():
                        work[pool.submit(inspect,target,True)]=(rel,'ambient',k)
                    saved[str(rel)]=k
            remaining=waiting
            for fut in list(work):
                if fut.done():
                    rel,kind,num=work.pop(fut)
                    assert fut.result()==num
                    print(kind,rel,num,flush=True)
            progress=dict(chosen=len(chosen),pending=list(map(str,remaining)),checks_in_flight=len(work))
            (DEST/'progress.json').write_text(json.dumps(progress,indent=2)+'\n')
            if remaining or work:
                print('selected',len(chosen),'missing',len(remaining),'checks in flight',len(work),flush=True)
                if remaining and not follow:
                    return
                sleep(4)
    (DEST/'selection.json').write_text(json.dumps(chosen,indent=2)+'\n')
    local.OUT=DEST
    local.join([7])
    leaves.OUT=DEST
    leaves.CACHE=DEST/'exceptional'
    leaves.join(7)
    audit.OUT=DEST
    audit.main([7],True)
    out=[]
    for rel,num in sorted(saved.items()):
        path=DEST/'ambient'/Path(rel).with_suffix('').with_suffix('.json')
        rec=json.loads(path.read_text())
        assert len(rec)==num and all(r['source']==rel and r['source_sha256']==chosen[rel][1] for r in rec)
        out.extend(rec)
    (DEST/'ambient_replay_7.json').write_text(json.dumps(out,indent=2)+'\n')
    print('verified',len(chosen),len(out),flush=True)


if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--jobs',type=int,default=3)
    parser.add_argument('--follow',action='store_true')
    a=parser.parse_args()
    ready(7,a.jobs,a.follow)
