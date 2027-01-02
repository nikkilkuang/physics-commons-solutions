"""Export complete 5,000-model library blocks and screen them in independent shards."""
from concurrent.futures import ThreadPoolExecutor,as_completed
from collections import Counter
from pathlib import Path
from subprocess import run
import sys
from tempfile import NamedTemporaryFile
from time import monotonic
import fcntl

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
GAP=ROOT/'.software/gapsite/gap'
PACKAGE=GAP/'pkg/transgrp/dat32'
STORE=HERE/'batches'
TOTAL=2801324
CHUNK=5000

def alphabet(i):
    # GAP WordAlp gives a,...,z,aa,ab,... .
    name=''
    while i:
        i,r=divmod(i-1,26)
        name=chr(97+r)+name
    return name

def partition(first,stop):
    with (STORE/f'input-{first:07d}.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        return export_block(first,stop)

def export_block(first,stop):
    folder=STORE
    inp=folder/f'input-{first:07d}.txt'
    if inp.exists():
        assert sum(1 for _ in inp.open('rb'))==stop-first+1
        return inp
    raw=PACKAGE/f'trans32{alphabet(1+(first-1)//CHUNK)}.grp'
    assert raw.exists(),raw
    staged=inp.with_suffix('.partial')
    with NamedTemporaryFile('w',suffix='.g',dir=STORE) as script:
        print(f'FIRST:={first};;LAST:={stop};;',file=script)
        print(f'INPUT:="{raw}";;OUTPUT:="{staged}";;',file=script)
        print('Read("search/thirty_two_gluings/export.g");',file=script,flush=True)
        cmd=[GAP/'gap','-l',GAP,'-A','-q','-T',script.name]
        p=run(cmd,cwd=ROOT,capture_output=True)
        assert p.returncode==0 and p.stdout.decode().strip()==f'exported {first} through {stop}' and not p.stderr,(raw,p.stdout,p.stderr)
    rows=staged.read_bytes().splitlines()
    assert [int(s.split(b' ',2)[1]) for s in rows]==list(range(first,stop+1))
    staged.replace(inp)
    return inp

def scan(first,stop):
    path=partition(first,stop)
    out=STORE/f'mates-{first:07d}.txt';log=out.with_suffix('.log')
    if not log.exists():
        staged=out.with_suffix('.partial')
        p=run([ROOT/'search/forty_gluings/fast_mates',path,staged],capture_output=True,check=True)
        assert not p.stderr,p.stderr
        staged.replace(out);log.write_bytes(p.stdout)
    words=log.read_text().split()
    assert words[:3]==['groups',str(stop-first+1),'multiplicities']
    counts=Counter({int(k):int(v) for k,v in (p.split('=') for p in words[3:])})
    assert sum(counts.values())==stop-first+1
    return first,counts

def main(jobs,skip,limit):
    STORE.mkdir(exist_ok=True)
    blocks=[(i,min(i+CHUNK-1,TOTAL)) for i in range(1,TOTAL+1,CHUNK)]
    blocks=blocks[skip:limit]
    with ThreadPoolExecutor(jobs) as pool:
        futures=[pool.submit(scan,*x) for x in blocks]
        all_counts=Counter();start=monotonic()
        for j,f in enumerate(as_completed(futures),1):
            first,counts=f.result();all_counts.update(counts)
            print('completed',j,'of',len(blocks),'start',first,'total',sum(all_counts.values()),
                  'classes',sorted(all_counts.items()),'seconds',round(monotonic()-start),flush=True)
if __name__=='__main__':
    main(int(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 0,int(sys.argv[3]) if len(sys.argv)>3 else None)
