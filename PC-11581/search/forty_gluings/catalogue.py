"""Stream independent product-action batches and compare earlier complete cases."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from subprocess import run
import sys
from time import monotonic

HERE=Path(__file__).resolve().parent
SMALL=HERE.parent/'small_degree'
DEST=HERE/'batches'

def histogram(line):
    terms=line.split()
    assert terms[0]=='groups' and terms[2]=='multiplicities'
    result=Counter(dict(tuple(map(int,v.split('='))) for v in terms[3:]))
    assert sum(result.values())==int(terms[1])
    return result

def compute(number,chunk,rerun=False):
    prefix=DEST/f'{number:06d}'
    log=prefix.with_suffix('.log')
    output=prefix.with_suffix('.txt')
    if rerun or not log.exists():
        staged=prefix.with_suffix('.tmp')
        p=run([HERE/'fast_mates','/dev/stdin',staged],input=chunk,check=True,capture_output=True)
        counts=histogram(p.stdout.decode())
        assert sum(counts.values())==chunk.count(b'\n')
        staged.replace(output)
        log.write_bytes(p.stdout)
    counts=histogram(log.read_text())
    previous=SMALL/'wide'/f'case-40-{number:06d}.log'
    if previous.exists():
        assert counts==histogram(previous.read_text()),number
    return number,counts

def main(workers,rerun=False):
    DEST.mkdir(exist_ok=True)
    futures=[]
    start=monotonic()
    with ThreadPoolExecutor(workers) as pool:
        with (SMALL/'degree-40.txt').open('rb') as f:
            block=[]
            for i,row in enumerate(f,1):
                assert int(row.split(b' ',2)[1])==i
                block.append(row)
                if len(block)==300 or i==315842:
                    futures.append(pool.submit(compute,i-len(block)+1,b''.join(block),rerun))
                    block=[]
            assert i==315842 and not block
        total=Counter()
        for i,future in enumerate(as_completed(futures),1):
            number,c=future.result()
            total.update(c)
            if i%20==0 or i==len(futures):
                print('finished batches',i,'of',len(futures),'groups',sum(total.values()),
                      'multiplicities',sorted(total.items()),'seconds',round(monotonic()-start),flush=True)

if __name__=='__main__':
    main(int(sys.argv[1]),'--rerun' in sys.argv)
