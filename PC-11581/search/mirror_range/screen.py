"""Reuse completed small-degree inputs and test their candidate triples for a common type system."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from subprocess import run
import json,sys

HERE=Path(__file__).resolve().parent
SEARCH=HERE.parent
sys.path.insert(0,str(SEARCH/'thirty_two_gluings'))
from block_characters import one
from action_screen import records
sys.path.insert(0,str(SEARCH/'small_degree'))
from wide import COUNTS

def catalogue(n):
    folder=SEARCH/'small_degree'/'wide'
    supplement=HERE/'completed';supplement.mkdir(exist_ok=True)
    with (SEARCH/'small_degree'/f'degree-{n}.txt').open('rb') as f:
        for begin in range(1,COUNTS[n]+1,300):
            name=f'case-{n}-{begin:06d}.txt'
            lines=[f.readline() for _ in range(min(300,COUNTS[n]-begin+1))]
            path=folder/name
            if not path.with_suffix('.log').exists():
                path=supplement/name
                if not path.with_suffix('.log').exists():
                    staged=path.with_suffix('.tmp')
                    p=run([SEARCH/'forty_gluings'/'fast_mates','/dev/stdin',staged],input=b''.join(lines),capture_output=True,check=True)
                    assert not p.stderr;staged.replace(path);path.with_suffix('.log').write_bytes(p.stdout)
            terms=path.with_suffix('.log').read_text().split()
            assert terms[:3]==['groups',str(len(lines)),'multiplicities']
            yield path,Counter({int(k):int(v) for k,v in (x.split('=') for x in terms[3:])})
        assert not f.read(1)

def main(ns):
    residual=HERE/'witnesses';residual.mkdir(exist_ok=True)
    for k in ns:
        distribution=Counter();undone=0;triples=0
        for path,classes in catalogue(k):
            distribution.update(classes)
            if max(classes)<3:continue
            for n,i,o,a in records(path):
                if len(a)<3:continue
                dest=residual/f'{n}-{i}.json'
                if not dest.exists():
                    result=one(i,o,a)
                    dest.write_text(json.dumps(result)+'\n')
                else:result=json.loads(dest.read_text())
                _,_,m,w,miss=result
                triples+=w+len(miss);undone+=len(miss)
        print(k,'catalogue',sorted(distribution.items()),'triples',triples,'without common fiber witness',undone,flush=True)

if __name__=='__main__':main([int(x) for x in sys.argv[1:]])
